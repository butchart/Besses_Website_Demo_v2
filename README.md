# Besses website V2

## Preview
Open `site/index.html` in a browser after extracting the entire ZIP. No installation is needed for viewing. The original website is not modified. To rebuild after content changes, run `python3 build.py` from this folder. The generator uses only Python's standard library (no dependencies). To serve locally: `python3 -m http.server 8000 --directory site`.

## Photographs
Copy the band's original images into `images/` (logo.png, band-group.jpg, test.png are the original referenced filenames). Run the build again. No photographs were supplied with the HTML uploads; typographic placeholders are intentional. Use only consented genuine photographs and archival images with permission. The generated site folder is output, not the source of truth.

## Publish on GitHub Pages
Create a band-owned repository, upload this project including the hidden .github directory, and select GitHub Actions under Settings > Pages. Run Publish website. The workflow builds on main pushes and daily to move expired events. Configure a custom domain under Pages and follow GitHub's DNS instructions. Free public repository hosting is the target; never commit private information, tokens or unpublished sensitive records. Enable HTTPS. Keep a separate backup of original photos.

## Enable the editor (not yet connected)
Decap CMS configuration is in admin/config.yml (JSON is valid YAML). Replace YOUR-ORG/YOUR-REPO and the OAuth proxy base URL with the actual repository and a compatible GitHub OAuth proxy. Set up the OAuth application and proxy following https://decapcms.org/docs/github-backend/ and grant individual editors repository access. A proxy is required for GitHub authentication; free hosting may be available but has not been configured or verified. Never put the OAuth secret in this repository. The editor is at /admin/ on the published site. Test with a non-admin editor before handover. Standard GitHub backend permissions are repository-wide, not history-only. Hidden members are excluded from generated pages but remain visible in public source and history; do not store private data there.

For local CMS testing, from the project root run `npx decap-server` in one terminal and `python3 -m http.server 8000` in another. Open http://localhost:8000/admin/ (local backend, not a production login). Rebuild after saving and view http://localhost:8000/site/. Local CMS requires Node/npm and internet for the CMS script. Authentication and editor save flow have not been tested here.

## Editing guide
- Band members: add a record, choose section and position, upload a photo, enter biography. Change status to Former to move it to the archive. Hidden removes it from public pages. Add a committee role to show on the committee page. Use Other for non-playing members.
- History: add title, year, optional month/day, optional display date such as c. 1900 or 1900–1905, category, article text, photos with captions and credits, and sources. Entries sort by year/month/day. Blank month/day sorts before known dates in that year. Use paragraphs separated by blank lines. Text is plain text, not rich formatting.
- Events: add dates, venues, times and optional details links. The next three appear on the homepage; past dates move to the archive on the next build.
- Vacancies: add/remove records once; both pages update.
- Social posts: optionally add a link and caption to feature a public post. The Facebook Page plugin loads only after a visitor clicks the button. Instagram currently links to the official profile; automatic Instagram and custom Facebook API feeds are not connected. They require Meta account eligibility, permissions and credentials. Do not scrape or expose tokens. No paid widget is installed.
- Settings: edit contact details and official social links. Tony Rogers is corrected throughout.

## Before launch
Confirm vacancies, member permissions, contact details and committee roles. Add the real photographs. Configure CMS authentication, test publishing, verify Facebook embed availability and mobile layouts on real devices. For a fully automatic Instagram feed, configure an eligible professional account and Meta API access first. No domain has been purchased or deployment performed.
