# Daily check

Run this when asked to "run the daily check". It refreshes the research in `data.js`. It never touches anything saved in the browser.

## What the search is for

- A first-year, full-time MBA student graduating in May 2028, looking for a Summer 2027 internship.
- Main list (`track: 'target'`): M&A or capital markets execution, principal investing, private credit or infrastructure underwriting, transaction due diligence.
- Consideration (`track: 'other'`): valuation, restructuring, portfolio operations, corporate development, equity research, financial-services consulting.
- Leave out: sales, trading, audit, compliance, back office, undergraduate roles, and roles needing a 2027 graduation.
- Location: US first, then London and the Gulf. Other places only for a strong fit.
- Record each employer's stated visa sponsorship policy on the ELIGIBILITY line. If the posting is silent, say it is silent.

**This repo is public.** Never write the owner's name, school, resume details, contacts, visa status or application progress into any file.

## Priority order

1. Re-verify every live role with a deadline inside 21 days. Being wrong here costs an application.
2. Check every role marked `notposted`. Is it live yet?
3. Check every `estimated` role whose date has passed. It needs a real answer: closed, or still open with a new estimate.
4. Sweep about a seventh of `BOARDS` in `data.js`, picking up where the last run stopped, so the full list is covered weekly. Start with the companies whose `access` text says the board has not been read.

Sweep the whole board, not only the roles already listed. Jobs get reposted under new IDs, and one job can split into several.

## Rules

- Never invent a deadline, link or requisition number. An honest blank beats a confident guess.
- Fetch every link before writing it in, and read the page: some sites return a "not found" page with a success code.
- Read the job description. Title alone is not enough.
- Use the employer's applicant tracking system, not its careers-site mirror or an aggregator.
- Statuses:
  - `confirmed`: the employer states this close date in its own posting.
  - `estimated`: rolling or undated. The date is a projection, and DEADLINE FLAG says how it was made. A date set by a job board, including a university careers page, is an estimate.
  - `notposted`: expected this cycle, not live yet. Say what that expectation rests on.
  - `closed`: the window has passed.
- "Could not read" is not "closed". A blocked or rate-limited page leaves the row as it was, with its old VERIFIED date.
- Only move the VERIFIED date when the posting itself was read today.
- Never change a role's `id` and never delete a role. Saved progress is attached to the id. Mark it `closed` instead.
- A reposted job keeps its `id` and gets the new link.

## Reading the boards

- **Workday:** `POST https://<tenant>.myworkdayjobs.com/wday/cxs/<org>/<site>/jobs` with `{"appliedFacets":{},"limit":20,"offset":0,"searchText":"summer associate"}`, then `GET` the same base plus `externalPath`. `jobPostingInfo.endDate` is the published deadline. Page with `offset` until `total` is reached. Workday limits requests across all companies together: send one every 5 seconds or slower, never in parallel, and treat a 429 as "not checked".
- **Greenhouse:** `https://boards-api.greenhouse.io/v1/boards/<slug>/jobs`, and `/jobs/<id>` for the text. Known slugs: `lincolninternational`, `williamblair`, `financialtechnologypartners`, `stepstone`, `alixpartners`, `warburgpincusllc`, `generalatlantic`, `audaxgroup`, `adamsstreetpartners`, `nextgengrowthpartners`, `liontree`. Deadlines are often only in the description text.
- **More Greenhouse slugs:** `robinhood`, `artisanpartners`, `momentumcompany3`, `stage` (KKR), `roarkcapitalgroup`, `tpgcareers`, `summitpartnerslp`, `pantheonpublic`, `gcmgrosvenor`, `lexingtonpartners`, `digitalbridge`, `westmonroe4`.
- **Other job sites that read cleanly:** Coller `https://collercapital-1660725598.teamtailor.com/jobs`, BII `https://isw.changeworknow.co.uk/bii/vms/i/careers/search/new`, Partners Group `https://www.partnersgroup.com/en/careers/open-positions/partners-group` (jobs are in `window.pgJobsData`), Nomura `https://nomuracampus.tal.net`, Ashby boards `equal-ventures` and `overviewenergy`.
- **Workday campus boards to read first:** PJT `pjtpartners` wd1 `Students`, Guggenheim `guggenheim` wd1 `Guggenheim_Careers_Campus`. Full text is still unread for PJT Strategic Advisory New York and Guggenheim New York Generalist.
- **Watch closely:** Actis and Roark for MBA summer adverts, and BII for further MBA internships.
- **Lever:** `https://api.lever.co/v0/postings/<slug>?mode=json`. Known slug: `dadavidson`.
- **Yale SOM careers page:** `https://cdo.som.yale.edu/?s=<words>&post_type=jobs`. Good for leads. Its "Expires on" date belongs to the listing, not the employer.
- Some sites block automated reading (Goldman Sachs, for example). Do not try to get around that. Report them as needing a manual look.

## Finish

1. Update `RESEARCHED` in `data.js`, and the `access` text for each board that was swept.
2. Run `python release.py`. Every change to `index.html` or `data.js` needs this, or the page may not show it.
3. Open the page with `?sandbox=1` and confirm that it loads. Never test without `?sandbox=1`.
4. Commit and push.

## Report

In this order:

1. What changed today, soonest deadline first.
2. Anything newly found.
3. A count of roles re-verified with no change. Not a list.
4. What could not be checked, and why.

If nothing changed, say so in two sentences. A quiet day is a fine result and should not be padded.
