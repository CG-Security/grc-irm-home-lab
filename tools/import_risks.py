"""Load the Cedar Valley risks into a local CISO Assistant lab.

First upload both YAML files from ciso-assistant/ under Catalog > Libraries.
Then run: python3 tools/import_risks.py
Needs the requests package. Only talks to https://localhost:8443.
"""
import getpass
import sys
from pathlib import Path

import requests
import urllib3

urllib3.disable_warnings()  # the local lab uses a self-signed certificate
BASE = "https://localhost:8443/api/"
DOMAIN = "Cedar Valley Services (fictional)"
PERIMETER = "AI assistant pilot"
CSV_FILE = Path(__file__).resolve().parent.parent / "ciso-assistant" / "risk-scenarios-import.csv"

s = requests.Session()
s.verify = False
s.trust_env = False


def call(method, path, **kw):
    r = s.request(method, BASE + path, timeout=60, **kw)
    if not r.ok:
        sys.exit(f"{method} {path} failed: {r.status_code} {r.text[:300]}")
    return r.json()


def find(path, name):
    return next((x["id"] for x in call("GET", path)["results"] if x["name"] == name), None)


email = input("CISO Assistant email: ")
login = call("POST", "_allauth/app/v1/auth/login", json={"email": email, "password": getpass.getpass()})
s.headers["Authorization"] = "Token " + login["meta"]["access_token"]

matrix = find("risk-matrices/", "Cedar Valley 5x5")
if not matrix:
    sys.exit("Upload ciso-assistant/risk-matrix-cedar-valley-5x5.yaml under Catalog > Libraries first.")
if find("folders/", DOMAIN):
    sys.exit(f"The domain '{DOMAIN}' already exists, so nothing was imported.")

root = call("GET", "folders/", params={"content_type": "GL"})["results"][0]["id"]
folder = call("POST", "folders/", json={"name": DOMAIN, "parent_folder": root})["id"]
perimeter = call("POST", "perimeters/", json={"name": PERIMETER, "folder": folder})["id"]
result = call("POST", "data-wizard/load-file/", data=CSV_FILE.read_bytes(), headers={
    "Content-Type": "application/octet-stream",
    "Content-Disposition": "attachment; filename=risks.csv",
    "X-Model-Type": "RiskAssessment", "X-Folder-Id": folder,
    "X-Perimeter-Id": perimeter, "X-Matrix-Id": matrix})["results"]
print(f"Risks created: {result['created']}, failed: {result['failed']}")
