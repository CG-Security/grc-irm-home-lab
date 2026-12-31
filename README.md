# GRC Home Lab: AI Risk and Control Testing

> **This is a lab.** Cedar Valley Services, its people, records, scores and test results are fictional. Nothing here comes from an employer or a real organization.

I ran a small risk and compliance cycle in [CISO Assistant](https://github.com/intuitem/ciso-assistant-community), an open-source GRC tool. I scored 10 AI risks, linked them to 10 NIST SP 800-53 Rev 5 controls, tested each control, and tracked one failure until it was fixed and retested.

The scenario: a company is giving its staff an AI assistant and wants to do it safely. The risks come from my [Enterprise AI Adoption](https://github.com/CG-Security/enterprise-ai-adoption) case study.

## Results

| | Start | After testing |
|---|---|---|
| High risks | 7 | 2 |
| Medium risks | 3 | 4 |
| Low risks | 0 | 4 |

- **Control tests:** 9 of 10 passed the first time. The failed control passed its retest.
- **Still High:** wrong AI answers (R2) and unfair AI output (R7). My tests did not show that these are under control, so I did not lower their scores.

![Dashboard with four charts: risk today, risk target, control tests and findings](screenshots/09-dashboard.png)

## The Failure I Found

**Control:** AT-2, Literacy Training and Awareness. Every user must finish AI training before getting access.

| Step | What happened |
|---|---|
| **Found** | 3 of 40 pilot users had access before finishing training. One had no training recorded |
| **Rated** | High, because nothing stopped untrained users and 360 more employees were due to get access |
| **Fixed** | Access was removed from the untrained user until training was done. New users now need a signed policy and completed training first |
| **Retested** | All 40 pilot users are trained. Nine new users met both rules, and a tenth was refused access |
| **Closed** | A review found no sensitive data in the three users' earlier activity |

![The closed finding with its description, retest result and recommendation](screenshots/07-finding-closed.png)

## Before and After

**Before testing**

![Ten risks before testing: 7 High and 3 Medium](screenshots/03-risks-with-controls.png)

**After testing**

![Ten risks after testing: 2 High, 4 Medium and 4 Low](screenshots/08-risks-after.png)

## Lessons Learned

- **Risk scores move.** I was surprised by how much a score can change once a problem is fixed. But a score should only drop after a retest shows the fix works.
- **Writing up a result is a skill.** At first I wasn't sure how to lay out my answers or what to say. Using the same order each time helped: result, rule, evidence and why it matters.
- **There is more to test.** Next I would test whether staff catch AI mistakes (R2), and whether the AI treats people fairly (R7).

## Limits

- The evidence was written for this lab. The tests show my method, not that real controls work.
- One failure was planted for me to find.
- SP 800-53 covers security and privacy. It only partly fits wrong answers, unfair output and copied work.

## What Is in This Repository

| Folder or file | Contents |
|---|---|
| [LAB-PLAN.md](LAB-PLAN.md) | The steps, so anyone can repeat the lab |
| [data](data) | Risks, controls, mapping and [test results](data/control-tests.csv) |
| [evidence](evidence) | Synthetic records used in the tests |
| [ciso-assistant](ciso-assistant) | Files to load into the tool |
| [screenshots](screenshots) | Every screenshot from the lab |

## How I Used AI

Claude, an AI assistant, helped me plan the lab, draft the control mapping and tests, and create the sample evidence. It also gave me feedback on my test answers and helped edit this page. I set up the tool, reviewed the evidence, judged each test, rated the finding and proposed the fix.

## Why CISO Assistant

ServiceNow was considered first. Section 5.2 of its [developer agreement](https://developer.servicenow.com/connect.do#!/legal_agreement?v=87a07be8db8610107ebac9fb0b9619ca) (version 2.0) does not allow screen captures of a developer instance. This project relies on screenshots, so it uses an open-source tool instead. It contains no ServiceNow screenshots, exports or product content.

## Disclaimer

This is an educational project. It is not affiliated with or endorsed by NIST, intuitem or ServiceNow. Product names belong to their owners.
