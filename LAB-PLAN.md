# Lab Plan

> **Lab only.** Cedar Valley Services is fictional and all records are synthetic.

**Goal:** run one full risk and control testing cycle, then publish it with evidence.

## Step 1: Choose the Tool

**Decision:** [CISO Assistant Community Edition](https://github.com/intuitem/ciso-assistant-community), in Docker. It is open source, runs locally and supports risk registers, control testing and findings.

ServiceNow was also considered. The [README](README.md#why-ciso-assistant) explains why it was not used.

## Step 2: Install

Needs Docker 27 or later. The vendor recommends 16 GB of memory, but says less is fine for testing. In a test run, the main containers used about 2 GB.

1. Clone the CISO Assistant repository into a separate folder, not into this one.
2. Run `./docker-compose.sh` (Mac or Linux) or `./docker-compose.ps1` (Windows).
3. Create the admin user when asked. Use a made-up email such as `lab@example.com` so your real one never appears in a screenshot.
4. Open `https://localhost:8443`. A certificate warning is expected on a local lab.

**Done when:** you can sign in.

## Step 3: Load and Score the 10 Risks

1. Under **Catalog > Libraries**, upload both YAML files from `ciso-assistant/`. They add Cedar Valley's scoring scale and its 10 controls.
2. Load the risks. Choose one:
   - **By hand (best for learning):** create a domain, a perimeter and a risk assessment that uses the Cedar Valley 5x5 matrix. Add each risk from `data/risks.csv`.
   - **By script:** run `python3 tools/import_risks.py`. The import screen is a paid feature, but the free edition's API works.
3. Compare every level with `data/risks.csv`.

**Scoring rule:** the current score stays at the starting score until controls are tested. The remaining score is only a target.

**Done when:** there are 10 risks, 7 High and 3 Medium, and the targets are 4 Medium and 6 Low.

**Screenshots:** risk list, risk matrix.

## Step 4: Map the Controls

Review `data/risk-control-map.csv` and check that each mapping has a clear reason.

| Control | Title | Risks |
|---|---|---|
| AC-6 | Least Privilege | R5, R6 |
| AC-20 | Use of External Systems | R1, R3 |
| AT-2 | Literacy Training and Awareness | R1, R2, R10 |
| CM-7 | Least Functionality | R5, R6 |
| CP-2 | Contingency Plan | R9 |
| IR-6 | Incident Reporting | R10 |
| PL-4 | Rules of Behavior | R1, R2, R3, R7, R8 |
| SA-9 | External System Services | R4, R8, R9 |
| SI-4 | System Monitoring | R1, R3 |
| SR-6 | Supplier Assessments and Reviews | R4 |

**Known gap:** R2 (wrong answers), R7 (unfair output) and R8 (copied work) have only partial matches. SP 800-53 is a security and privacy catalog, so NIST AI RMF fits these better. Say so in the write-up.

**Done when:** each risk links to its controls in the tool.

**Screenshot:** one risk with its controls.

## Step 5: Test the Controls

1. Create an audit named "Control test round 1" using the **Cedar Valley AI controls (lab)** framework.
2. Follow `data/control-tests.csv`. Decide the result from the evidence, not from what you expect.
3. Record the result, tester, date and notes for each test, in the CSV and in the tool.

Start with CT-03 and CT-07. Both use `evidence/pilot-access-records.csv`, which has 40 made-up users. One of those tests has a planted failure. The other tests each have their own small file in `evidence/`.

**Limit to mention in the write-up:** the evidence was written for this lab, so the tests show the method. They do not prove that real controls work.

**Done when:** all 10 tests have a result backed by evidence.

**Screenshots:** audit results, one passed control, one failed control.

## Step 6: Record the Failure and Close It

1. Create a findings binder and add the failure: what was expected, what was found, how many users, which risks it affects, and the cause.
2. Set a severity, owner and due date. Explain the severity.
3. Write the fix. It should correct the users found **and** stop it happening again.
4. Move the finding through identified, assigned, in progress and resolved.
5. Retest with the `at-2-retest` files in `evidence/`. Only then set it to closed.
6. Lower a risk's current score only when all its controls have passed and the tests really cover that risk.

**Done when:** the finding is closed with retest evidence attached.

**Screenshots:** the finding when open, and when closed.

## Step 7: Build the Dashboard

Under **Metrology > Dashboards**, show:

- Risks by level, current and target
- Control test results, pass and fail
- Findings, open and closed

**Done when:** someone could read it in 30 seconds and know what needs attention.

**Screenshot:** the dashboard, once with the finding open and once after closure.

## Step 8: Write It Up and Publish

1. Finish the README: scenario, process, results, screenshots and lessons learned.
2. Base the lessons learned on what was surprising or went wrong.
3. Check everything against the content rules below.

## Content Rules

- Only fictional data and made-up user IDs. No employer or customer information.
- Screenshots show only this lab, with no personal details, passwords or tokens.
- NIST control IDs and titles are credited. No NIST or ServiceNow logos are used.
- Every page and screenshot is labeled as a lab.
