# 2026-12-07 — "Submit homework" button on Courses

- Added a gold pill button below the course cards on `/courses/`, `/es/courses/` and `/ja/courses/`
  (Submit homework / Entregar tarea / 課題を提出), with a short "enrolled students only" note.
- Spam guard on the site: the Google Form URL is not in the HTML. The button carries the form ID
  base64-encoded in `data-k`; `static/js/homework-link.js` builds `https://forms.gle/<id>` only when
  a person presses, taps or focuses the button. The link is `rel="nofollow noopener"`.
- Styles: `assets/scss/custom.scss` §17 (`.homework-submit`, `.homework-btn`, `.homework-note`).
- To change the form: `printf %s <new-form-id> | base64` and replace `data-k` in all three
  `content/*/courses/_index.md` files.
- Real protection lives in the Google Form settings (verified email sign-in). "Limit to 1 response"
  stays off because students submit several assignments.

## Update — submission system improvements (same day)

- Each course card now has its own small "Submit homework" button. It opens the form with that
  course preselected (pre-filled link, `entry.178353037=<course>`). The full URL is base64 in
  `data-k`; `static/js/homework-link.js` accepts either a full `https://` URL or a forms.gle ID.
  The general button at the bottom stays for "Other".
- Google Form (edited directly): verified email collection + response receipts (Always);
  "Contact email" question removed; link check checkbox (section 2); PDF-only uploads with a file
  naming hint (section 3); "Type of AI use" checkboxes (section 4); 0–10 score with validation and
  an academic integrity checkbox (section 5).
- Responses are linked to the Google Sheet "Report Submission Form (Responses)", with Status /
  Grade / Feedback / Feedback sent columns and a bound Apps Script project "Homework feedback"
  (menu Grading > Send feedback). The owner authorizes it on first run.
- Course names in the per-course links must match the form's Course name options exactly. If an
  option is renamed in the form, re-encode `data-k` in the three `content/*/courses/_index.md`.
