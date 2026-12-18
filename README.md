![ApplyRivet 3.0 — Discover careers. Check the evidence.](banner.png)

# ApplyRivet 3.0

**What job would you search for if you didn’t know its title?**

ApplyRivet helps you turn everyday experiences into career ideas, assess real vacancies and prepare applications. Start with a conversation, even without a CV. No assumed country, occupation, pay or personal history.

[Get SKILL.md](SKILL.md) · [48-second demo](demo.mp4) · [Privacy](PRIVACY.md) · [Changes](CHANGELOG.md) · [Noncommercial licence](LICENSE)

## Try it in a minute

Download [the single instruction file](https://raw.githubusercontent.com/TomaszK00/ApplyRivet/main/SKILL.md). Give it to a compatible assistant and ask it to use ApplyRivet. For a host that supports skill folders, save the file as `applyrivet/SKILL.md` in its skills directory. Keep the [licence](LICENSE) when redistributing. No scripts or extra templates are required for the conversation.

Try this fictional prompt in a fresh chat.

> I organised a book exchange and coordinated twelve volunteers. I enjoyed talking to visitors. I’ve never had a paid job. Suggest two unexpected roles and one experiment for each.

A dispatcher might need to rearrange visits after a cancellation. A research participant recruiter might need to screen volunteers against eligibility criteria. Try rescheduling a route or running a mock screening call before deciding where to focus.

## Choose your starting point

| Goal | Prompt |
| --- | --- |
| Start fresh | Open the menu. Show which tools are available and ask only what you need. |
| Discover | Interview me in three questions, one at a time. Find roles outside my usual field. |
| Map skills | Map evidence for my skills. Separate work I owned from work I supported. |
| Close gaps | Which gaps are mandatory? Give me a free, practical exercise for the biggest one. |
| Find work | Check current vacancies in my chosen region. Separate hard limits from preferences. |
| Compare | Compare guaranteed compensation, annual costs and time spent commuting. |
| Check a listing | Verify the employer and recruiter. Flag anything you cannot confirm. |
| Prepare | Tailor a CV and letter for role 2. Check for leftover personal data. Do not upload anything. |
| Practise | Simulate a panel interview. Ask one question at a time and give feedback at the end. |
| Track | Export my private tracker, excluding contact details and credentials. |

Search modes include Exact Match, Career Upgrade, Salary Boost, Hidden Opportunities, Career Change, Work-Life Balance, Global Search, Surprise Me and Quick Apply.

## How ranking changed

Scores describe fit against selected criteria. They cannot predict hiring outcomes. Unknown information widens the range. Skipped preferences carry no weight. A confirmed hard failure excludes a role. An unresolved essential requirement blocks a final rating even with high overall coverage.

| Fictional case with six equal criteria | Coverage | Outcome |
| --- | --- | --- |
| Four perfect categories, two unknown | 66.7% | Provisional range of 66.7–100%. Check the gaps first. |
| Five perfect categories and partial growth | 100% | 91.7% if all required duties are directly supported. |
| Only one of ten duties verified, other five categories fully known | 85% overall, 10% of duties | No final rating. Verify the other nine duties. |

## Compatibility and privacy

| Host capability | Available workflow |
| --- | --- |
| Text assistant with enough context | Interview, pasted adverts, evidence mapping, calculations and drafts |
| Web access | Current vacancies, local research and independent checks |
| File inspection and export tools | DOCX/PDF generation and checks supported by the available tools |
| Authorised private storage | Profile reuse, exports and tracking |
| Scheduler | Verified recurring searches after configuration |
| Authorised browser or mail integration | Selected applications where the destination permits it |

This is an instruction file. Behaviour varies by assistant. Installation starts no tasks and grants no permissions. Pasted text cannot establish that PDF metadata is clean. Uploads and autosave may disclose information before submission. Ask for draft-only mode to keep preparation in chat.

## Optional private templates

[Profile](career-profile.json) · [Preferences](preferences.json) · [Skills](skills-inventory.json) · [Applications](applications.csv)

Download blank copies and keep completed files outside public repositories. Import only the files you choose. A fresh start ignores the active profile but leaves saved files intact. See [privacy guidance](PRIVACY.md).

## Testing and feedback

Maintainers can run `python3 test_applyrivet.py` from a checkout using Python 3.10 or later. The offline tests check reference arithmetic, template consistency and key instructions. They do not exercise an AI model or submit applications. Use fictional cases in [issues](https://github.com/TomaszK00/ApplyRivet/issues). Include the prompt, expected behaviour and actual result with identifying details removed.

## Use and support

Personal job searches, including applications for paid employment, are allowed. Commercial use requires separate permission. Read the [full terms](LICENSE). Use the Sponsor button to support development.
