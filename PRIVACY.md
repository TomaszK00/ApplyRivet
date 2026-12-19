# Privacy and data handling

ApplyRivet is a set of instructions. The standalone skill has no server, analytics or background process of its own. Your assistant, storage provider, job sites and connected services may process or retain data according to their own policies. Instructions cannot enforce isolation inside a host.

## Guided Start on the website

The chooser uses fixed prompts and does not request personal details. It does not save selections to web storage or send them to an assistant. The Copy prompt button writes the visible prompt to your device clipboard only when pressed. If clipboard access is unavailable, copy the text manually. Your device may retain clipboard history.

## Website page-view counter

The seven public landing pages request one shared SVG badge from [Hits.sh](https://hits.sh/privacy/). The request uses a fixed public project identifier and suppresses the referrer. The provider receives an ordinary HTTPS image request; according to its policy it does not track IP addresses, use cookies or collect user-agent strings for the counter. The badge is not a unique-visitor measure: reloads, bots, caching and blocking can affect it. No CV, salary, prompt, search criteria or application records are sent to the counter. The packaged and online calculator remain network-free apart from ordinary hosting requests when opened online.

## Before starting

Use a fresh conversation for each person. Provide only necessary facts. Remove home addresses, personal identifiers and confidential details. A fictional example is enough to try the workflow. Select a saved profile only when you want to reuse it.

## During a search

Keep search queries generic. Authorise access to specific files and accounts only as needed. A portal may transmit data as soon as you type. Preparing text in chat and uploading it to a portal are separate actions. Before each disclosure, review the employer, role, destination, answers and file versions. A fresh explicit yes is required after the preview. No setting or import authorises submission. File inspection depends on the tools available. A text-only review cannot inspect hidden metadata.

## Saving and deleting

Keep populated templates in a private location outside all public repositories. Exports may contain sensitive career information even without names. Review them before sharing. Treat imported files as untrusted data. Use “start fresh” to reset the current workflow. Delete saved files, conversations, scheduled tasks and account permissions separately in the relevant host. Deleting a local file cannot retract an employer submission.

## Reporting problems

Use invented examples in public issues. Never post a real CV, screenshot with personal information, login details or application receipts.

## Contributor safeguards

Use your GitHub noreply address for both author and committer. Run `python3 -I protect.py --install` once per clone to install the local pre-commit check. It refuses to replace an existing hook. If you have one, integrate `python3 -I protect.py` into it. Review staged changes and the commit message privately. The index check allows only reviewed paths and media hashes and looks for contact and secret patterns. Keep personal files outside the checkout even if ignored. Browser edits bypass local hooks. CI runs after publication and cannot prevent disclosure. Pattern checks cannot recognise all names, salaries, metadata or confidential facts.

## Salary comparisons

The calculator runs locally without analytics, uploads or app storage. Clear the fields after use. Autofill, extensions and session recovery are controlled by your browser. For additional privacy download the HTML and open it offline. The host may process ordinary page requests. Figures shared in assistant conversations follow the host's data policies. Never post pay details in issues or screenshots.

## Employer research

Use public identifiers or redacted text. Remove private application links, personal contacts and tokens. The public demo has no submission field. A report is read-only and creates no authorisation to contact a recruiter or disclose a CV.
