# Verification: Purpose Healing Center, 2026-12-16

Stage 8 of `audit-site`. A person checks each candidate by hand before it reaches the memo. Status: **confirmed**, **adjusted**, **dismissed**, or **open** (not yet checked).

| Root cause | How to check by hand | False positive ruled out | Status |
|---|---|---|---|
| **A. One search, many pages, wrong landing page** | Search `site:purposehealingcenter.com alcohol detox phoenix` and note which page Google picks; open the Business Profile and follow its website link | The site may not target detox at all (reviewer's question). Checked: 3 Phoenix detox pages and the profile name say it does | **Open:** reviewer questioned whether detox is a target; the `site:` check decides |
| **B. Hidden keyword stuffing from automation** | View source of `/medical-detox/`, find `otto-nlp-module`, confirm `style="display:none"` and the keyword list | Accordion or tab content is allowed hidden text. This is a `<p>` with a comma-separated keyword list, not UI | **Confirmed** (reviewer, 2026-12-16) |
| **C. Payment and license facts missing on detox pages** | Read `/phoenix-detox/` and `/medical-detox/` top to bottom for AHCCCS, carriers, license numbers | Menu and footer repeat AHCCCS on every page (caught in run 1). Content only | **Confirmed** (reviewer, 2026-12-16; matches the manual screenshots) |
| **D. Call button hidden on the Maps landing page (phone)** | Open `/locations-arizona-phoenix/` on a phone; look at the first screen; close the chat bubble | Cookie banners and widgets can load late or differ on real phones. Check on a real device | **Open** (screenshot shows it; real-device check pending) |
| **E. Missing from AI answers** | Repeat the prompt 3× in ChatGPT, Gemini, Claude, Perplexity, AI Mode; search FindTreatment.gov and Psychology Today for Purpose | One run is not a pattern; ChatGPT refuses for everyone, so it's not evidence against Purpose | **Confirmed as a problem** (reviewer, 2026-12-16); 3-run repeats and directory checks still open |
| F. Form asks for date of birth and member ID | Open the insurance form on a detox page; try to submit with only name and phone | The form may be a secondary path (most people call). It's friction for those not ready to call | **Open** (reviewer unsure) → runner-up |
| Mobile speed | Run PageSpeed Insights with a free key | Lab scores alone overstate slowness | **Not checked** |

## What the tools got wrong in this run, and how it was caught

1. **Counted AHCCCS on pages that don't mention it.** The insurance mega-menu repeats it everywhere. Caught by comparing the report with full-page screenshots. Fixed: facts read from page content only.
2. **Read a hidden keyword list as content.** Caught while tracing fix 1. Fixed: hidden blocks removed and reported, which surfaced root cause B.
3. **Found no forms where the screenshots show one.** The form loads by script. Fixed: `capture.mjs` reads the page as rendered.
4. **Saw no call button on the first phone screen.** The screenshot shows a call bar, covered by the chat bubble. Fixed: fixed-element and overlap check, and a person reads every phone screenshot.
5. **AI research claims not used unverified.** Gemini Deep Research figures (e.g. Places API terms, market statistics) are kept out until checked against primary sources.
