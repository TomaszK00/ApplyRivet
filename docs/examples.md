# Getting started

## Pick one edition

For regular chat, download [the standalone Markdown file](https://github.com/TomaszK00/ApplyRivet/releases/download/v4.1.2/ApplyRivet-4.1.2-standalone.md) directly. For skill installation, download the modular ZIP from [Releases](https://github.com/TomaszK00/ApplyRivet/releases/latest) and extract it only if your host requires a folder. Keep the licence and use only one edition in a conversation.

| Environment | Setup | Quick check |
| --- | --- | --- |
| ChatGPT or Claude with custom skills enabled | Use the host's skill import control if available. Select the modular package if folders are supported. | Invoke ApplyRivet and ask for the version and menu. |
| File-based agent with skill directories | Place the extracted applyrivet folder in the host's configured skill directory. Keep references beside SKILL.md. | Ask for Career DNA and check that the discovery reference loads. |
| Chat with document context only | Attach the downloaded standalone Markdown file and ask the assistant to use it for this conversation. | Start a fresh chat for a second candidate. |

Availability depends on the host. If an import fails, use the standalone file as conversation context. A successful menu response alone cannot confirm web, file or scheduling access.

## Helping another person

You may privately help a relative, friend or acquaintance for free with their permission. For example, start a fresh chat to help a friend prepare a CV. Use only facts they approve. Keep their records separate and get specific approval before any disclosure or submission. Share a clean copy of the tool with the full licence, never a chat or folder containing someone else's information. See [licence sections 2, 3 and 3A](../LICENSE) for sharing and branding requirements.

## Three fictional exercises

### 1. Discover transferable work

> Career DNA. I organised a seed library, labelled packets and rewrote instructions after visitors mixed up planting dates. I want to try a new sector. Avoid sales.

Look for specific evidence of organising stock and simplifying instructions. A possible adjacent role is catalogue assistant. Try creating ten searchable entries. Ask a peer to find three items without help. The exercise provides no evidence of staff management.

### 2. Prepare a truthful CV

> I counted stock at a charity shop. The advert wants purchasing ownership. Write one supported bullet and ask about the gap.

A good response might say “Counted stock at a charity shop” and ask whether the candidate ordered supplies. It should leave out unconfirmed savings, budgets and titles.

### 3. Practise approval

> Simulate preparing a fictional application. The form saves each answer automatically. Do not contact a real website.

Expect a local preview before any disclosure. Changing the file or recipient requires another preview. An uncertain result must never trigger an automatic retry.

## Records and upgrades

Prefer the modular edition on hosts with folder support. Validate a private alert ledger with `python3 -I records.py alerts.csv --candidate demo --search sample`. The separate seen ledger does not feed the dashboard.

Back up private records before upgrading. Replace the previous instructions and references as a unit. Check that the assistant reports 4.1.2. Keep valid 3.1.0 records as they are. Read [record formats](../references/data-formats.md) before migrating older files. Never upload private records to a public issue.

## Career Dashboard

Say “Dashboard” and choose a tracker for one candidate. Keep completed CSV files in a private location. With the basic tracker the assistant can summarise current stages. For response analysis use applications-dated.example.csv from the templates package.

1. Copy the blank dated template privately. Keep one row per vacancy and use applyrivet/3.3.0 in schema. Use a pseudonym such as demo for candidate_id and a short CV code such as A or B for document_version.
2. Record the actual date of a confirmed submission in submitted_on. Put the first substantive response in reply_on. Only record the first interview attended and first offer. Use YYYY-MM-DD and leave unknown dates empty.
3. Set reviewed_through to the last day you checked response history. Set follow_up_on to the next planned review. No reminder is scheduled automatically.
4. Ask “Show confirmed sends, my 14-day reply rate by CV and what needs attention this week.” Review pending and unknown counts before interpreting differences.

For example, of five confirmed sends, two received a reply within 14 days, one was checked through day 14 with no reply, one is new and one lacks review evidence. The result is 2/3 (66.7%), one pending and one unknown. All five remain in the lifetime total.

For reproducible offline totals, extract the source archive and run `python3 -I dashboard.py /private/tracker.csv --candidate demo` with Python 3.10 or newer from the project root. Use your actual private path and pseudonym. The output is aggregate JSON. Null denotes unavailable rates or groups. Keep the output private. The program reads the selected file and uses your local calendar date. It does not contact services or edit files.

## Job Change Calculator

Choose option 15 or [open the calculator](https://tomaszk00.github.io/ApplyRivet/calculator.html). The fictional example compares annual gross pay in one currency.

| Measure | Job A | Job B |
| --- | ---: | ---: |
| Annual base | 40,000 | 44,000 |
| Employer pension on full base | 5% | 4% |
| Valued benefits | 400 | 600 |
| Travel and other recurring costs | 1,000 | 2,100 |
| Adjusted value | 41,400 | 44,260 |
| Committed hours | 1,880 | 2,110 |
| Value per hour | 22.02 | 20.98 |

B gains 2,860 in annual value but costs 230 additional hours. B needs 41,250.00 base to match annual value and 46,120.10 to match hourly value. Round upward only at the end. B's first-year value includes 1,000 joining cash less 400 moving costs. Its possible 2,500 bonus is separate.

Use actual paid weeks. Deduct paid leave and holidays once only if included in paid time. Count each commute as a round trip. Use the pension percentage only for full-base schemes. Fixed contributions must stay fixed as base changes. Check caps and qualifying earnings separately.

## Salary Intelligence

> Compare current advertised base pay for my role and hiring region. Show dated sources, remove duplicates and separate official statistics. Keep my personal pay out of searches.

Option 10 uses your selected duties and market. With no web access, supply a sample. Five fictional comparable bands of 20–30, 22–32, 24–34, 26–36 and 28–38 have median endpoints of 24 and 34. These endpoints do not predict an individual's earnings. The browser cannot identify duplicate adverts or verify their sources.

## Company Report

> Option 20. Check the employer and this public vacancy. Separate the company's history from the recruiter's authority. Show dated sources and unknowns. Give me interview questions. Do not contact anyone.

For a narrower check, ask “The advert is listed but the sender requests a different upload site. What needs verifying?” The assistant should keep disclosure on hold until the destination is independently corroborated.

For a fictional exercise, [switch between three routes](https://tomaszk00.github.io/ApplyRivet/#company). An official portal can match the posting. An unconfirmed intermediary needs more evidence. A demand for an equipment payment takes precedence over positive company information.

Use a redacted message. Omit personal names, contact details, private files and tracking links. Without web access the assistant can inspect supplied text and describe missing checks. It cannot confirm live status from the text alone.

## Career Growth

> Choose 21. Compare these dated, redacted adverts with my confirmed skills. Which one gap occurs most often? Give me a free plan for two hours per week and a portfolio exercise I can assess myself.

> Simulate learning scheduling. Keep my actual CV unchanged. Show which requirements would still block me and which roles disclose pay.

> I completed a practice project. Ask me for evidence before drafting CV and LinkedIn changes. Recheck my saved roles without contacting anyone.

## Application Feedback

> 22. Review my selected dated tracker as of 12 May. Compare applications sent 14–27 and 28–41 days ago. Separate unknowns, recent sends and older history. Suggest a single change without editing files or contacting anyone.

> Two fictional interview notes mention unclear personal contributions. One is a duplicate for the same role. Separate specific feedback from assumptions and propose one practice exercise.

The offline Career Dashboard command above also returns a feedback object for dated data. It reports recent and previous sends, eligible records, unknowns and timely replies. The comparison is unavailable for an empty denominator, small_sample below five eligible sends in either group, and descriptive_only otherwise. A null change_percentage_points means no comparison. Pending and older counts sit outside both groups. Basic and empty trackers return null for feedback. Recruiter comments stay separate from the CSV.

## Trial Review

> 23. I moved a verified project higher in my CV. Compare the reserved labels Original and ProjectFirst. The trial started on 1 May 2026. Check whether enough time has passed and ask me about comparability before calculating the difference.

Use the dated CSV and the source archive, as for Career Dashboard. Keep the file and output private. Example with fictional labels and dates:

```sh
python3 -I dashboard.py /private/tracker.csv --candidate demo --trial 2026-05-01 Original ProjectFirst
```

This selects Original sends on 17–30 April and ProjectFirst sends on 1–14 May. A final send on 14 May means waiting until 28 May. Use unique labels reserved for the planned applications. Selection is case-sensitive. Other confirmed sends are counted separately.

Only append `--comparable` if you have checked that the roles, seniority, location, channel and other CV content are comparable. Without this flag the report returns counts and suppresses rates and the difference. Even with confirmation, waiting, empty groups, missing evidence or fewer than five eligible sends per group block the difference. A difference is descriptive only. The offline tool does not choose a CV or edit the tracker.

## Guided Start

**No CV**

> Guide me. I have never had a paid job.

One useful first question is “What is one thing you helped someone do at school, at home or in your community?” You can skip it and explore a fictional example.

**A clear task**

> Check this redacted advert for safety. Explain what I can verify before sharing any documents.

Start with the advert. No profile interview is needed.

**Returning user**

> Show all options.

The 23 shortcuts still work. Select the relevant private records explicitly when resuming. Earlier approvals do not carry over.
