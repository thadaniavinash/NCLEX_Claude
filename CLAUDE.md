# CLAUDE.md

Context for working on **NCLEX_Claude**: an experimental copy of the NCLEX NGN Case Study Studio
(nursing exam practice: unfolding case studies and stand-alone questions for NURS 1017 / NURS 1021).
The original app lives in `thadaniavinash/NCLEX` with its own Supabase database. **Never modify the
original repo or write to its database** (one exception, asked for by the user on 2 Jan 2027: "Old: " in front of its name in `index.html`). This repo was copied from the original at commit `a922452`.
Work is committed and pushed directly to `main` here; GitHub Pages serves `main`.

## Hard rules

- **Original database is read-only.** `https://taprukpiubqsckahocaz.supabase.co` may only be read
  (`tools/supabase.js compare-original`). This copy's database is `https://wgnrcopjkylviiyllsgz.supabase.co`.
- **Never lose question data.** Before overwriting the database, run `compare-original`/`download` to see
  what changed. Use `add` for new items, not `upload`. Don't reintroduce anything that can save a partial
  or fallback bank (see the save safeguards below).
- **The readers are baccalaureate (BScN) nursing students preparing for the NCLEX-RN (user directive, 27 Dec 2026).** Every rationale, figure, table,
  caption, note and piece of feedback is written at that level: professional medical and nursing terminology (see "Learning aids in the rationales"), and
  **specific clinical examples instead of general statements** (primary prevention = immunization, helmet use; secondary = Pap smear, mammography, colonoscopy;
  tertiary = medication administration, nursing and medical interventions). A table or diagram that explains a concept gives named examples of each category
  and then shows how the concept applies to the client in the case.
- **Sources (user directive, 31 Dec 2026).** Rationales support the learning, understanding and remediation of BScN students. Check content against current
  best-practice nursing guidelines (Canadian first: Diabetes Canada, Hypertension Canada, CCS, Canadian TB Standards, Choosing Wisely Canada, Canadian Blood Services)
  and reputable medical-surgical textbooks (OpenStax *Medical-Surgical Nursing*; Lewis's *Medical-Surgical Nursing in Canada*, which the tools cannot open: ask the
  user when it matters). **Pathophysiology is verified against the Merck Manual Professional Edition or Medscape.**
- **Medical content must be accurate** and nursing-focused (NCSBN clinical judgment model). Flag anything
  that needs clinician review.
- **Don't put secrets or the user's email in the repo** (public repo). The Supabase publishable keys in the
  code are meant to be public; the secret key lives only in the GitHub secret `SUPABASE_SECRET_KEY`.
- Before each push: run the checks below, and stamp versions with `python3 tools/bump_version.py` after
  changing any `.js`, `.css` or `cases-data.js`.

## Layout

- `index.html` + `style.css`: single-page app. `#app-shell` (top bar + sidebar, bottom tabs on phones) holds
  the student area (Home, Practise = session builder, My progress, results) and the studio area (Overview,
  Question bank); the exam player, the editor and the sign-in page fill the window. Routing: `switchView` / `SHELL_VIEWS`
  in `main.js`.
- `js/` (plain scripts sharing one global scope, loaded in this order; `main.js` last):
  `platform.js` (what students can see, codes; shared with the other sites, see "Platform"), `state.js` (constants, state, IndexedDB), `utils.js` (toast, escapeHTML, nurses' notes formatting,
  shuffleArray), `data.js` (sanitizing, format migrations, load, readiness rule, saving),
  `auth.js` (Supabase Auth admin sign-in), `dashboard.js` (authoring tables, admin login UI),
  `session-builder.js`, `rich-text.js` (text box extras), `figure-kit.js` + `figure-editor.js` (text of the figures in rationales), `table-tools.js` (table toolbar, templates,
  cell hints), `lab-ranges.js` (MCC reference ranges for lab tables; each entry's `labref` is the test's address in LabRef), `notes-editor.js`, `cloze-editor.js`, `chart-continuity.js` (chart carry-forward rule),
  `editor-preview.js`, `highlight-editor.js` (highlight passage authoring), `editor-header.js` (editor top bar), `editor.js`, `player.js`, `scoring.js`, `exam-timer.js`, `report-problem.js`, `results.js`,
  `progress.js` (My progress, browser-only results), `attempts.js` (unfinished sessions saved in the browser,
  link sessions), `short-codes.js` (item codes such as `C-7KD4M`), `share-link.js` (studio "Share with
  students" dialog; lazy-loads `js/vendor/qrcode.js`, MIT), `account.js` (top-bar account menu, sign-in page,
  password reset), `home.js` (students' Home page), `overview.js` (studio Overview), `calculator.js`,
  `router.js` (addresses per page, browser Back/Forward), `main.js` (initApp, routing).
- LabRef links (Nov 2026): in Practice mode (not exam conditions) the player adds a small "LabRef" link to each
  lab-table row whose test is in `LAB_REFERENCE_RANGES` (`addLabRefLinks` in `player.js`, matched with
  `findLabReferenceLoose`; serum-or-arterial bicarbonate is never linked). It opens LabRef, the lab values
  companion in the `anatomy-physiology-virtual-labs` repo (`lab-values/?test=<labref>`), in a new tab. Links
  are added on screen only; stored chart content is unchanged.
- `cases-data.js`: backup of the question bank (`window.NCLEX_CASES`, `window.NCLEX_STANDALONE`), loaded
  when the database can't be reached. Read/write it losslessly with `tools/bank.py` (Python) or
  `tools/supabase.js` (Node). Keep it in sync via the workflow's `download` action.
- `drafts/`: case studies being written (the DMD case's generator `build_unit3_case4.py` lives here).
  `node drafts/build_casebook_pdf.js "NURS 1017" 3 [--standalone] [out.pdf]` writes a reference PDF of a
  unit (chart, question, answer key, rationale per screen) for the user only; `*_Case_Studies.pdf` is
  git-ignored, never commit it (user decision, Nov 2026: answer keys must not be in the public repo).
  `node drafts/build_figures_pdf.js out.pdf`: every figure, table and photograph of the case-study rationales, numbered, for the user's offline review
  (run `download` first; never commit the PDF).
- `supabase/setup.sql` (table), `supabase/002_admin_logins.sql` (version column + trigger, `nclex_admins`,
  `is_nclex_admin()`, admin-only update policy).
- `server.js` + `*.bat`: optional local Windows server (`/api/save` writes `cases-data.js`).
- `.github/workflows/supabase.yml`: runs `tools/supabase.js` from GitHub Actions (daily at 06:17 UTC:
  `download`, committing `cases-data.js` and `backup/items/{cases,standalone}/<id>.json` when anything
  changed, which also keeps the free project awake; manual: ping, check, compare-original, download, add,
  patch, upload). Items removed from the database move to `backup/deleted/` (never deleted).
  In the studio: "Download all (JSON)" on the Question bank page and "Download JSON" in each row's ⋯ menu
  save copies on the author's computer (`downloadAllQuestionsJSON` / `downloadItemJSON` in dashboard.js).
  `patch <file>` changes only the listed fields (`[{row, id, path, before, after}]`, e.g.
  `drafts/content_patch.json` from `drafts/build_content_fixes.py`); it refuses the whole patch if any field
  no longer holds its `before` value. Use it (not `upload`) to fix published items from the tools.
  `remove <file>` deletes the listed items (`[{row, id, title}]`, e.g. `drafts/bank_remove_oct14.json`); it
  refuses everything if an item is missing or its title differs; the next `download` keeps their last
  version in `backup/deleted/`. Moving an item between rows = `add` the new item, then `remove` the old one.

## Data format (one item = case study or stand-alone question)

`{ id, title, course, unit, topic, disorder, description, isStandalone?, draft?, updatedAt?, screens: [...] }`.
`updatedAt` (ISO time) is stamped when the editor saves a changed item, and by Duplicate / Hide / Show.
`draft: true` hides a finished item from students (set by the dashboard's Duplicate and "Hide from students").
IDs: `case_<13 digits>` / `standalone_<13 digits>`; NURS 1017 cases use `case_17823<unit>000<n>`
(for example Unit 3 Case 4 = `case_1782370000004`). `topic` and `disorder` currently equal `unit`; units are listed in
`CURRICULUM_COURSES` (`js/state.js`). Questions that belong to no unit are sorted by the eight NCLEX-RN Client Needs categories (user request,
27 Dec 2026; names of NCSBN's 2026 test plan): course `Others` (shown as "NCLEX topics"), unit = the category (`NCLEX_TOPICS` in `js/state.js`; all unit
lists come from `unitOptionsHTML`); unit `Others` = not sorted yet. The 56 questions: `drafts/build_nclex_topics.py`. Case studies have 6 screens following the clinical judgment steps
(recognize cues, analyze cues, prioritize hypotheses, generate solutions, take action, evaluate outcomes).

Each screen: `{ step, leftContent: { intro, tabs: [{ id, title, content(HTML) }] }, question }`.
Nurses' notes rows: `<p class="nurse-note-row"><span class="nurse-note-time">1400:</span><span class="nurse-note-text">...</span></p>`
(labels: `HHMM`, `HHMM (qualifier)`, dates/days such as `09/14 0800`, `Day 3 0800`, `POD 2`; see
`NOTE_LABEL_SOURCE` in `js/utils.js`). Tables use the inline-styled `nclex-editor-table` markup
seen in existing cases. Rationale (`explanation`) is HTML; use `<br>`, not `\n`.

Question types (`question.type`) and their answer keys:
- `select_all`, `trend`, `multiple_choice`, `select_n` (`limit`): `options: [{ text, correct }]`
- `matrix_mc` (`matrix.rows[].correctIndex`), `matrix_mr` (`rows[].correctIndices`); `matrix.columns`,
  `matrix.firstColumnHeader`
- `dropdown_cloze`, `dyad`, `triad`: `cloze: { text: "... [[drop0]] ...", dropdowns: [{ placeholder, options: [{ text, correct }] }] }`
  (the legacy `dropdown_cloze: {sentences, dropdowns}` shape is converted on load; don't author it)
- `highlight`, `highlight_2`: `highlightTabs: [{ id, title, content }]` with `{phrase|correct}` / `{phrase}` markup
- `bowtie`: `bowtieActions` (2 correct), `bowtieConditions` (1), `bowtieParams` (2)
- `ordered_response`: `orderedOptions` in the correct order (the player shuffles)
Content conventions: on every case screen after the first whose chart gained a tab or new entries, the
question preamble says so ("The nurse has reviewed the Nurses' Notes from 1130 and the Diagnostic Results.");
the player has no New/Updated markers. Answer order is random (user decision, 14 Oct 2026): options and drop-down
choices are put in a random order, so a correct answer may come first, but correct answers must not sit in a
pattern (all at the top, always in the same place). There is no "never first" rule any more (the editors' Shuffle
order is a plain random shuffle and nothing warns about option 1). If a rationale refers to option numbers, write
"(Option N)" to match; don't number rationale points in a way that looks like option numbers.
The player shows options and drop-down choices in their stored order (it shuffles only ordered-response steps).
Don't use the word "cues" in questions or rationales (user decision, 14 Oct 2026: not NCLEX wording). A screen 1
multiple-response question asking which findings point to a condition reads "The nurse reviews the client's
history and assessment. Which of the following findings would be consistent with <condition>? Select all that
apply." (16 case studies changed with `drafts/build_cue_wording.py` → `drafts/cue_wording_patch.json`; the Unit 1
Stand-alone 3 bow-tie preamble with `drafts/cue_wording_standalone_patch.json`). "Infant cues" in a nurses' note
(NURS 1017 Unit 3 Case Study 3) is clinical wording in the chart and was kept.
Charting style (user decision, 25 Nov 2026; NCLEX preparation): no names anywhere (intro, chart, stems, options,
rationales): "the client" (the mother in a maternal-newborn case), "the newborn", family by role; avoid he/she for the
client. Nurses' Notes are short, timed entries in complete, professional sentences ("The client reports...", "The client
states, “...”", "The provider was notified."), no telegraphic fragments or abbreviations such as H/O, VS, RA. A long
admission entry is split into a Health History tab (reason for visit, history, medications, social/family) and a
Physical Assessment tab (findings by body system), as headed paragraphs `<p><b>Heading:</b> sentences</p>`
(`sec()`/`Chart2.doc()` in `drafts/nurs1021_common.py`); a highlight question can use both as passage tabs.
Applied to all 11 NURS 1021 Unit 1 case studies (`drafts/build_unit1_charting_fixes.py` →
`drafts/unit1_charting_patch.json`); the rest of the bank is to be done later, unit by unit.
Rationales with figures (pilot, October 2026: NURS 1017 Unit 5 Case Studies 6–8, `drafts/build_integ_rationales.py`
→ `drafts/integ_rationales_patch.json`; the user decides after review whether to extend it to other cases):
structured HTML (answer, why, why not, "Beyond the chapter" note) with `<figure>` blocks whose images live in
`files/rationale/` (served by Pages; the item stores only the relative path, opened full size on click).
Diagrams are original SVGs (600 px wide, Arial, white background); photographs come from Wikimedia Commons
under CC BY / CC BY-SA or public domain, resized to ≤800 px JPEG, credited in the caption (author, Commons link,
licence; credits in the generator and `drafts/integ_photos.json`). The figure markup is written as the browser
serializes it, so the editor's open-and-save keeps it (check.js). Commons rate-limits this container: query
one file at a time with pauses and a User-Agent that names the project.

## Writing new case studies (draft → review → publish)

New content is developed in its own session, separate from UI/UX work. That session only touches
`drafts/` (and publishes through the workflow); it does not edit `js/`, `style.css` or `index.html`.
Both sessions push to `main`, so pull (rebase) before pushing.

1. **Draft** in `drafts/`: one generator script per case (`build_<unit>_<case>.py`, modelled on
   `drafts/build_unit3_case4.py`) that writes `drafts/<id>_<Title>.json`. Match the structure and style of
   the existing NURS 1017 cases in the same unit (6 screens, tabs that unfold over time, HTML tables,
   `<br>` rationales; option, matrix-row and drop-down labels are shown as plain text, so write “ ” ₂ × ⁹ as
   characters, never HTML tags or entities there). Pick the next free ID in the unit's range (check `cases-data.js` and `drafts/`).
   Base the content on the resources the user provides; don't duplicate topics that already exist.
2. **Review**: render every screen in the real player (load the JSON into the app with Playwright,
   Supabase blocked), confirm each screen scores full marks with its answer key and passes the readiness
   rule (`itemProblems` returns nothing), and give the user a PDF walkthrough (question + answered
   screenshots per screen) and a Markdown answer key with full rationales. Flag anything that needs
   clinician review. Iterate on the draft until the user approves it. **Drafts are not visible to students.**
   University of Maryland faculty case studies (`drafts/build_umd_cs*.py`, "University of Maryland - CSn",
   course/unit Others) are converted from the Word files on the UMSON NextGen NCLEX library page, with the
   acknowledgment in each screen's `question.footnote`; they were added to the database with `draft: true`
   (hidden from students) at the user's request to put them in the app, and the user publishes them with
   "Show to students" after review.
   All 21 medical-surgical files are converted (CS1 Asthma is in NURS 1021 Unit 3; CS2–CS21 case studies have
   IDs `case_17907768000NN`, their stand-alone trends/bow-ties `standalone_1790776801NN1` (hidden; in the units of their case studies since 27 Dec 2026),
   except CS2 `case_1790769567553` and CS2 Trend `standalone_1790776800001`). On 14 Oct 2026 every "Others"
   case study was relabelled to a course and unit (`drafts/build_others_relabel.py` → workflow `patch`; no
   case study is in Others now). Later that day (user request, `drafts/build_bank_fixes_oct14.py` → workflow
   `patch`, `remove`, `add`): CS3–CS21's open review notes were resolved as far as possible (chart values,
   orders, keys and rationales), all Maryland case studies were made available, and each carries an
   `authorReview` note listing what was changed for the user to double-check; "New Case Study" and "NCSBN Case
   Study 2" (duplicates of NURS 1021 Unit 3 Case Study 1 and Unit 6 Case Study 2) were deleted; the Unit 7
   stroke bow-tie became stand-alone `standalone_1783070000010` (the older copy "Neurological Disorders
   (Bowtie)", `standalone_1781726101855`, is still in Others); "Case Study 2" became "NURS 1017 Unit 11 Case
   Study 1" and "Case Study 1" (cardio) "NURS 1021 Unit 2 Case Study 1" (flagged for review); every option
   list or drop-down whose correct answer came first was put in a random order (rationale "(Option N)"
   renumbered). The Maryland stand-alone trends/bow-ties were not changed (still hidden, in Others).
   Shared helpers: `drafts/umd_common.py` (SI labs with the author's ranges converted, plain-text option
   labels; its "correct answer never first" rule predates the random-order decision).
   Each generator's review notes go to `drafts/umd_review/CS<nn>.json`; `node drafts/build_umd_review_pdf.js`
   writes the user's to-do list with an answer key per item (`drafts/UMD_Case_Studies_Review_Tasks.pdf`).
3. **Publish** only after the user approves: trigger the Supabase workflow with `action: add`,
   `file: drafts/<file>.json` (needs the `SUPABASE_SECRET_KEY` secret once the admin lock-down SQL has run),
   check the job log, then trigger `action: download` so the workflow commits the refreshed
   `cases-data.js` backup; pull it. Never edit `cases-data.js` by hand for new content, and never use
   `upload` to publish (it replaces the whole bank).
4. To change an already-published case, edit it in the authoring studio (signed in as admin), or ask the
   user before replacing it through the tools.

## Saving and sign-in (how it works)

- Load: database (`select=*`) → if unreachable or empty, fall back to `cases-data.js` and set
  `isDatabaseUnavailable` (saving refused). `?cases=`/`?standalone=` links filter the bank and set
  `isBankFiltered` (saving refused). Content is sanitized on load (`sanitizeItemContent`).
- Save (`saveBankToStorage` in `data.js`): needs a signed-in admin (`getAdminAccessToken`). PATCH with
  `version=eq.<loaded version>` and `Prefer: return=representation`; on conflict, fetch latest, merge this
  page's changes (`mergeBankChanges`), retry. Works without the version column too.
- Readiness (`isReadyForStudents`, `itemProblems` in `data.js`): items with missing stems, incomplete
  answer keys or `draft: true` are hidden from the student portal (session builder); the dashboard
  shows them in its Status column with the reasons. **Links still open them** (user decision, October 2026:
  the author shares single items with a class before the bank goes live): `?case=<id>` / `?standalone=<id>`,
  `&mode=test` (or `exam`) for exam conditions, open any item in the bank (`startLinkSession`).
- `canEditBank()` (`data.js`): the dashboard only offers Create/Edit/Duplicate/Delete to a signed-in admin
  (or on localhost) with the full, database-loaded bank; otherwise it shows a read-only notice.
  `renderSaveStatus()` (`dashboard.js`) shows the real save state in the dashboard and editor headers.

## Checks (serve the repo first: `python3 -m http.server 8765`)

- `node tools/check.js`: every question renders, its answer key scores full marks, the editor's
  open-and-save changes nothing, no case screen drops chart content. Expected: 0 failures, 3 known incomplete items. (Since the September
  2026 content sync it also reports 2 stand-alone items whose chart tab the editor changes on save.)
- `node tools/check-access.js`: Student access, codes, what each site shows (see "Platform").
- `node tools/check-review.js`: To review page, comparisons, which version is kept as "before".
- `node tools/check-sets.js`: question sets (S- codes, the set's page, sessions, results by learning outcome, the studio page).
- `node tools/check-warnings.js`: content warnings (rules, studio pages), and the list for the current bank.
- `node tools/check-student.js`: exam timer (simulated time), highlight feedback and reasons, Report a problem, the Share dialog's time limit.
- `node tools/check-accessibility.js`: every page and dialog outside the exam player with axe-core (`npm install axe-core`, or `AXE=<axe.min.js>`), plus keyboard use:
  nothing mouse-only, visible focus, dialogs, keyboard-only journeys. Second address as in check-access.js; `ONLY=Editor` runs a part. About 1 minute.
- `node tools/check-figures.js`: figure text editor, tables in rationales, and that the studio draws flow charts exactly as figkit does.
- `node tools/check-saving.js`: sign-in and saving against a simulated Supabase (13 checks).
- "Lower Extremity Fracture" (`case_1790621568594`, screen 4 has no correct option) is in `KNOWN_INCOMPLETE` in check.js.
- Playwright is preinstalled (global npm); Chromium at `/opt/pw-browsers`. Block `*.supabase.co` in
  tests so nothing is written.
- In earlier sessions this container could not reach `*.supabase.co` (proxy) or github.io; reach the
  database through the GitHub Actions workflow (trigger via the GitHub MCP tools, read job logs).

## Accuracy review (25 Dec 2026, user request)

Every case study, stand-alone question and EHR scenario was read against medical-surgical references and the CNO RN
competencies. Obvious errors were fixed with `drafts/accuracy_review_patch.json` (workflow `patch`; 97 items, each with an
`authorReview` note listing its changes) and in the EHR generators (11 scenarios, `version` raised, `authorReview` extended).
The user then approved all the suggestions on the nuanced points except finishing "Lower Extremity Fracture" (kept for now):
`drafts/accuracy_review_patch2.json` (39 items: changed keys and charts, the DKA case NURS 1017 Unit 11 Case Study 1
rewritten in our own words, client and family names removed from the 23 cases that still had them, "Adapted from" on edited
NCSBN/Maryland items), `drafts/accuracy_review_remove.json` (3 duplicate stand-alones deleted), and the studio copy of the
pneumonia scenario replaced with the built-in version (new workflow action `ehr-replace <file>`: refuses unless the copy is
already in `backup/ehr/`). Fragment-style notes and he/she in the older cases are being rewritten unit by unit: NURS 1017 is done (Units 1 to 7 and its seven Maryland cases; Units 8 and 10 have no items; "Lower Extremity Fracture" is left alone)
(`drafts/build_1017_unit<n>_charting_fixes.py` → `drafts/1017_unit<n>_charting_patch.json`; shared steps in `drafts/charting_fixes.py`, start the next unit from the Unit 7 script; check every new note against the old one before publishing); diagnostic and pathology reports keep their report style; the Maryland cases: `drafts/build_1017_maryland_charting_fixes.py`; the five older NURS 1021 cases (Unit 2 Case Study 1, Unit 3 Case Study 1, Unit 6 Case Studies 1 to 3): `drafts/build_1021_own_charting_fixes.py`; the Maryland cases in NURS 1021: `drafts/build_1021_maryland_charting_fixes.py` (every case study is now done except "Lower Extremity Fracture"); the 17 hidden Maryland stand-alones: `drafts/build_maryland_standalone_charting_fixes.py`. The rewrite is complete. Then `drafts/build_maryland_followup_fixes.py` (user approved): CS20 bow-tie keys decompression instead of a STAT chest X-ray, CS15 bow-tie has normal oxygenation, CS2 shows weight and BMI. The 17 stand-alones then got the course and unit of their case studies (27 Dec 2026, `drafts/build_maryland_standalone_units.py`), still hidden. Rules when
writing: a note never mentions a time later than its own; urine totals match the hourly output; one red cell unit raises Hb
by about 10 g/L; conventional units (mg/dL, mEq/L) are converted to SI; °C and °F pairs match; the rationale agrees with the key.

## Learning aids in the rationales (Dec 2026, user request)

Every case study (except "Lower Extremity Fracture") has drawings, flow charts, tables, timelines, charts or memory aids added to its rationales.
**Only add: no existing word of a rationale is removed.** One script per unit, `drafts/rationales/u<course>_<unit>.py` → `drafts/rationales_<course>_unit<n>_patch.json` + SVGs in `files/rationale/`.
- **The author edits the wording of every figure and table (user request, 27 Dec 2026), so the bank is the source, not the unit scripts.** Never overwrite
  a rationale from a script without comparing it with the live version first; `--revise` no longer applies to items with tables.
  - Tables, comparisons, mnemonics and prevention levels are **HTML tables** (`rationale-table`, `rationale-table-title`, `-note`, `rationale-caption`; colours
    inline in the cells), edited in the rationale box with the table bar. Never draw a table as a picture: `table()`, `compare()`, `mnemonic()` in figkit
    return HTML. The 149 pictures were converted with `drafts/build_editable_tables.py` → `drafts/editable_tables_patch.json`.
  - Drawings and flow charts: "Edit figure text" (`js/figure-editor.js`). Flow charts and timelines carry their text in the SVG (`<metadata id="figure-text">`)
    and are laid out again by `js/figure-kit.js`, a port of `flow()`/`timeline()`: change both together. Other drawings: each label is a field, wrapped again
    in its place. An edited picture is stored in the rationale (`data:image/svg+xml`), with the first file in `data-original` ("Restore the original").
  - The rationale's Table button has its own ready-made tables (`RATIONALE_TABLE_TEMPLATES`). Students: a click on a figure opens it larger (`#figure-viewer`).
- **Professional terminology everywhere (user decision, 27 Dec 2026: the readers are BScN nursing students).** Figure titles, labels, captions, alt text,
  rationales, charts, questions, answer choices and EHR scenarios use medical and nursing terms, never everyday words: dyspnea, edema, erythema, ecchymosis,
  epistaxis, pruritus, urticaria, red blood cells (or erythrocytes), thrombus, "Clinical manifestations of bone marrow failure" (not "When the bone marrow stops").
  An unusual term gets a short explanation in brackets the first time: "micrographia (small handwriting)". Everyday words stay only in quoted speech and in advice
  addressed to the client ("Report bleeding gums"). Joints are "swollen" (as in "swollen joint count"). The rules are in `drafts/terminology.py`: the EHR generators
  apply them when they write a scenario (`professional()`), `drafts/build_terminology_fixes.py` applied them to the bank (`drafts/terminology_patch.json`).
- Named clinical examples in tables and current-practice corrections (31 Dec 2026): `drafts/build_table_examples.py` → `drafts/table_examples_patch.json`. It edits the live
  tables in place (add to a cell, add a row, list item or note); use it as the model for the next change to tables.
- **Stand-alone questions (user approved the style 31 Dec 2026): ONE pathophysiology hook per question** (mnemonic, word link, drawing, pattern picture, ordered words), no lists of
  nursing interventions, then a green line `<p class="rationale-strategy"><b>Exam strategy:</b> …</p>` that shows how to use the hook on that question type. The aim is to help the student pass
  the NGN NCLEX. Helpers `drafts/rationales/sakit.py` (`aid(id, figure or table, alt, caption, strategy)`, `finish()`), new drawings `files/rationale/sa-*.svg`. NURS 1017 Units 1 to 5 (52 questions):
  `sa1017_1to5.py` → `drafts/standalone_aids_1017_patch.json`.
  **Then teaching figures as well (user request, 31 Dec 2026):** flow charts, diagrams and illustrations wherever they help remediation, "realistic and professional and not cartoon like".
  Realistic drawings use `drafts/rationales/realkit.py` (`Real`: tissue light and texture from SVG filters, `organ`, `tube`, `rbc`, `label`, `key`); files `files/rationale/real-*.svg`, flow charts
  `sa-f-*.svg`. No drawn people. `sakit.extra(id, figures)` / `finish_extra()` puts figures before the Exam strategy line of a question that already has its aid (`sa1017_1to5_figures.py`).
  **All 182 stand-alones are done**: `sa1017_6to11.py`, `sa1021.py`, `sa_topics.py` (`aid(..., more=[table names or (svg, alt, caption)])` adds teaching figures with the memory aid) → `drafts/standalone_aids_{1017_6to11,1021,topics}_patch.json`;
  drawings in `real_a.py` to `real_e.py` (`python3 real_b.py <function>` redraws one). Isolation precautions and their duration follow PHAC, Routine Practices and Additional Precautions, Part C, Table 5. CD4⁺ counts are written × 10⁹/L.
- **Blended feedback (user request, 1 Jan 2027): every case study of NURS 1017 and 1021 (not "Lower Extremity Fracture") is done.** The author's reviewed version (made with another model) supplied painted
  illustrations and clinical points; our tables, pathways and memory aids stayed. `drafts/rationales/blend.py` `run(name, A, PICS, POINT, TIP, fixes=)` swaps or adds figures, adds `<b>Clinical point:</b>` paragraphs
  and one **Exam strategy** line on **every** screen (new case studies too); scripts `blend_<course>_<unit>.py`, patches `drafts/blend_<name>_patch.json`. It refuses to remove a word except through `fixes`.
  Illustrations `files/rationale/il-*.svg` = a painted JPEG inside our SVG with editable labels and leader lines (`illus_figs.py`, `illus1017_6.py`; the source pictures are not in the repo).
  Stand-alones (1 Jan 2027): 31 questions have one where it fits (`blend_standalone.py`); versions ending in `-2` (`illus_sa.py`) have no interventions or medications, for the question sets: use those in new SATA sets.
- **Attribution under every feedback panel (user's wording):** `FEEDBACK_ATTRIBUTION` in js/state.js; `PHOTO_CREDIT_NOTE` is added when the rationale has a credited photograph. Checked by check-student.js.
- A database write can end in a 500 "statement timeout" (the whole row is saved at once): nothing is written; run the same `patch` again.
- `python3 u<course>_<unit>.py --revise` rewrites a unit's figures and captions in place; `figcheck.py` reports labels that leave their box, overlap or run off the drawing.
- `figkit.py`: `flow`, `table`, `compare`, `mnemonic`, `timeline`, `chart`, the `Svg` class, and `add(case, screen, *parts)` (refuses an addition that is already there) / `done(name)`;
  `bodykit.py`: labelled body map (`bodymap`); `posekit.py`: people, faces, Punnett squares; `brainkit.py`: brain and head sections. Reuse a figure by its name before drawing a new one.
- Style (user decision): original drawings only, never cartoon-like and no 3D-model look: clean dark outlines, flat colour, labels with leader lines; short plain sentences, SI units, Canadian spelling.
- New case studies: add learning aids the same way. Look at every new SVG before publishing (text overflow, crossing lines), then checks → commit and push → workflow `patch` → `download`.
- A figure fits a phone but its text is small there; tapping it opens it larger. Tables are real text on a phone and scroll sideways when too wide.

## User decisions so far

- Keep `files/ECG1.jpg`. The incomplete items (two empty "New Case Study", empty "New Stand-alone
  Question", Case Study 1 (cardio), and a third "New Case Study") were deleted from the database between
  02:45 and 16:52 UTC on 29 Sep 2026, presumably by the author in the studio (to be confirmed); their last
  versions are kept in `backup/deleted/`. Bowtie-Stroke without correct parameters is still hidden.
- Select-all options were shuffled and rationales relabeled "(Option N)" at the user's request.
- The DMD case (NURS 1017 Unit 3 Case Study 4) is in the bank; its medical content still merits
  clinician review.
- NURS 1017 Unit 6 Case Study 1 (rheumatoid arthritis, `case_1782400000001`; Unit 6+ IDs continue the
  scheme as `case_17824<unit-6>000000<n>`), written 14 Oct 2026 for the user's Unit 6 review class
  (`drafts/build_unit6_case1_ra.py`; screen 2 = matrix multiple response RA vs OA vs osteomyelitis), added
  with an `authorReview` note; the user reviews it before using it with students.
- NURS 1017 Unit 6 Case Studies 2–7 (`case_1782400000002`–`007`, user request 14 Oct 2026 to fill the Unit 6
  gaps; nursing-focused, NCSBN model, **no treatment decisions** in the questions): 2 femur fracture +
  shoulder dislocation/subluxation, fat embolism, 5 stages of bone healing (ordered response), delayed union;
  3 osteomyelitis (diabetic foot, PICC); 4 osteoporosis + vertebral compression fracture; 5 myasthenia gravis
  (crisis); 6 osteoarthritis (acetaminophen overuse, falls, care after knee arthroplasty); 7 fibromyalgia
  (central sensitization, suicide-risk screening, 9-8-8). Generators `drafts/build_unit6_case<n>_*.py` share
  `drafts/unit6_common.py` (Chart class: tabs only grow; seeded random answer order). Review copies:
  `drafts/NURS_1017_Unit_6_Case_Studies_2-7_Review.pdf`, answer key `drafts/NURS_1017_Unit_6_Answer_Key.md`
  (`drafts/build_unit6_answer_key.py`, cases 1–7). Each carries an `authorReview` note.
  Case Studies 8 (gout: gout vs septic arthritis, urate crystals, allopurinol/diet teaching) and 9 (ankylosing
  spondylitis vs RA vs SLE, enthesitis/ankylosis, posture/exercise teaching, uveitis) followed the same day
  (`build_unit6_case8_gout.py`, `build_unit6_case9_ankylosing_spondylitis.py`, review copy
  `drafts/NURS_1017_Unit_6_Case_Studies_8-9_Review.pdf`). Every Unit 6 outcome now has a case study.
- NURS 1017 Unit 3 Case Studies 5–7 (`case_1782370000005`–`007`, Nov 2026): the user's own drafts (Turner syndrome;
  sickle cell disease + AD/AR/XLR inheritance; teratogens isotretinoin/rubella/valproic acid + multifactorial NTDs),
  revised by Claude and published 24 Nov 2026 (visible, with an `authorReview` note). At the user's request the
  generator, draft JSON and review PDF were then deleted; the database and `cases-data.js` are the only copies.
- NURS 1021 build-up (user teaches NURS 1021 from Jan 2027; goal 10 case studies per unit, batchwise, accuracy over
  speed; nursing-focused, clinical judgment model, varied question types fitted to what is assessed, at least one
  question on clinical manifestations; validate against med-surg textbooks, Merck Manual Professional, Medscape).
  Unit 1 plan (outcomes: hemostasis/coagulation tests, hemophilia A/B, DIC, aplastic anemia, anemia of CKD,
  B12/folate, iron deficiency, thalassemia, sickle cell, hemolytic disease of the newborn): Case Studies 2 hemophilia,
  3 DIC, 4 iron deficiency, 5 aplastic anemia, 6 anemia of CKD, 7 B12/folate, 8 thalassemia major (cardiac iron
  overload, chelation), 9 adult sickle cell (VOC, priapism, acute chest syndrome, PCA oversedation), 10 Rh hemolytic
  disease of the newborn (24-25 Nov 2026; `drafts/build_1021_unit1_case<n>_*.py`, shared `drafts/nurs1021_common.py`,
  ids `case_17860<unit><n:07d>`, written with `draft: true` + `authorReview`). All nine added to the database hidden
  from students on 25 Nov 2026 at the user's request; the user reviews them in the studio and uses "Show to students".
  Unit 1 now has 11 case studies (with the 2 DVT cases). Review PDF: `build_casebook_pdf.js --from` (scratchpad only).
- UI/UX work was deliberately deferred until the code fixes were done; it is the next phase.
- No student logins for now (no permission to store student data). Students get the GitHub Pages link;
  their progress is kept only in their own browser (`localStorage` `nclex_progress_v1`, see `js/progress.js`),
  with export/import to a file. Nothing about students is sent anywhere. Accounts may come later: the stored
  rows are shaped to map onto a results table.
- The authoring studio is for the user only, for the foreseeable future (others may author in a few years).
- The interface is built from scratch on the app's own design system (a purchased admin template, Inspinia,
  was considered and declined).
- Show the user mock-ups and screenshots in light mode only (their preferred theme); dark mode is still
  checked, just not sent.

## Platform: landing page, student access, one studio (Dec 2026)

User request: switch each app on or off on a landing page, a second page with only a code box, individual links for every
lab, and one authoring site for everything. Plan and mock-ups approved by the user (canvas Mo2VWGeeUL7ULmpFLoFcTx).
- **Three repositories, one platform**: `thadaniavinash.github.io` (the students' front door: `/` landing page, `/open/`
  code-only page, `/studio/` forwards to `../NCLEX_Claude/?studio`; its own wording of each app in `index.html`),
  this one (NCLEX prep, EHR, studio, database) and `anatomy-physiology-virtual-labs` (labs, LabRef; its old home page
  forwards to the landing page). The original NCLEX and 3D_Muscle_Labelling sites are not linked. Push to `main` in each.
- `js/platform.js` is loaded by all three (the others as `/NCLEX_Claude/js/platform.js`): settings, rules, codes, what a
  typed code or link opens (`resolve`). **Change it with care: the other sites use the live file at once.**
- Settings: table `site_settings`, key `platform` (`supabase/005_site_settings.sql`; the user runs it): `apps` (order + on),
  `labs` (hidden, title, description per lab id), `ehrHidden` (built-in scenario files not listed). Off = hidden, not
  locked: codes and links always work. Database unreachable: students see only the code box. Nothing saved yet: the
  landing page shows Virtual labs and Lab values, and no start page closes (`appsChosen`). An app switched off closes its
  own start page (Practise, `ehr/`, `labs/`, `lab-values/`) and leaves the other sites' menus. The "NCLEX prep" switch
  replaced the old `STUDENT_PORTAL_OPEN` constant (`studentPortalOpen` in js/state.js is set from it at start-up).
- Studio pages (`js/student-access.js`): `./?studio&page=access` (switches, order: the first app on opens first, preview,
  addresses with Copy/QR), `page=labs` (show/hide, edit title and description, share), `page=values` (share the list or one
  test). The EHR scenarios list has a Shown switch for every scenario, built-in files included, and Share. Changes save at
  once (`saveAccessChange`: newest settings + one change, `rev` check).
- One Share dialog (`js/share-link.js`): code, link, QR. New links go through the front door
  (`thadaniavinash.github.io/?code=C-7KD4M&mode=test`); older links (`?case=`, `?standalone=`, `ehr/?case=`, `?test=`) still work.
- Codes: `C-` `Q-` `S-` (js/short-codes.js; `S-` = question set), `L-` labs, `E-` EHR scenarios, `V-` lab values (id `lab-values` = the whole list),
  all hashed from ids, nothing stored. EHR class codes (6 characters) never start with C, Q, S, E or V.
- Labs: `labs/labs.json` in the labs repository is the one list (landing page, labs page, studio). A new lab = its folder +
  an entry there + a picture in `labs/images/`.
- **One site (user request, 1 Jan 2027).** One name on every page, **"Virtual Experiential Learning for Nurses"** (`Platform.NAME`), with the app under it: NCLEX prep,
  Simulated EHR, Virtual labs, Lab values, Authoring studio. "Clinical Judgment Lab", "A&P Virtual Labs" and "LabRef" are no longer shown (stored keys, file formats and the
  walkthrough video keep the old name). The logo leads to the landing page (inside an open EHR chart: to the scenarios). `js/site-bar.js` (also loaded by the other two repositories) draws the
  **Apps** menu (students: apps switched on, no menu when there is nothing to choose; author: all, marked "Off for students") and the author's **Back to studio** (to the studio page of that app).
  Studio pages have **View as student** (`viewAsStudent`). The exam player and an open chart have no Apps menu. The labs and Lab values start pages open for the author even when switched off.
- **One sign-in for all tabs** (`Platform.author`, js/platform.js; js/auth.js uses it): tokens stay in each tab's sessionStorage and pass between open tabs over a BroadcastChannel,
  **never localStorage** (classroom computers): closing all tabs signs out. localStorage holds only the marker `cjl_author_here`. Renewal is one tab at a time (`navigator.locks`); signing out reaches every tab.
  So a student link opened in the author's browser is a preview; to see exactly what a student gets, use a private window.
- **Studio Overview and menu (step 2, 1 Jan 2027).** The Overview starts with an Apps panel (`renderAppsPanel` in js/overview.js): a card per app with its On/Off switch (the same setting as Student access),
  Open, Share (`shareApp`: the app's public address and QR, with a note when it is off) and Manage (its studio page). The menu is grouped: Overview; Content (Question bank, To review, EHR scenarios, Virtual labs,
  Lab values); Classroom (Question sets, EHR submissions = `ehr/?review=1`); Students (Student access). A new studio page goes in one of these groups (`.app-nav-group` in index.html); phones show one row without headings.
- The button that gives students a code, link and QR code reads **"Share with Students"** everywhere in the studio (user decision, 1 Jan 2027), never just "Share": it gives no editing access.
- **Short addresses (step 3, 2 Jan 2027):** `thadaniavinash.github.io/nclex/`, `/ehr/`, `/labs/`, `/lab-values/` (`Platform.SHORT`; folders in the front door repository that forward to the app and keep `?code=`, `?class=`, `?test=`).
  The studio gives these to students (Student access, Share with Students). `404.html` there forwards other capitals (`/EHR/`). `/NCLEX/` in capitals is still the old site: always write `/nclex/` in small letters.
- **Old sites (step 4, 2 Jan 2027):** the user asked to hide them or put "Old" in their names. `/NCLEX/` and `/3D_Muscle_Labelling/` now show "Old: " before their names (title and heading only; nothing else touched).
  Renaming the repositories (to `NCLEX_Old`, `3D_Muscle_Labelling_Old`) can only be done by the user in GitHub's settings; once done, `404.html` of the front door sends the old addresses to `/nclex/` (links keep `?case=`) and to the chapter 11 lab.
- The four-step plan for one site is complete.
- **NCLEX® (user decision, 2 Jan 2027):** the registered symbol goes on app names, headings, labels and the **first** NCLEX or NCLEX-RN of each text (question, source credit, description, rationale), as in "NCLEX® prep",
  "NCLEX®-style", "NCLEX-RN®"; not on later mentions in the same text, addresses or code. NCSBN's notice (`data-trademark`) is at the foot of every student page except the exam player. The bank: `drafts/build_registered_mark.py`
  (run it again after adding items that name the NCLEX). The site is free and always will be (user).
- Design decision (user): one app at a time behind large tabs, NCLEX prep first; labs listed by chapter with small pictures
  and no description on the landing page; each app described as a whole.
- Checks: `node tools/check-access.js` (CI). With a second address (a folder with the published layout: the front door's
  files plus links to the two other repositories) it also checks the landing page, code-only page, labs and LabRef.

## Question sets (31 Dec 2026, user request)

One code opens a whole set of stand-alone questions, for practising together in class (instead of 25 codes).
- User's plan: a set of about 25 select-all-that-apply (SATA) questions for each NURS 1021 unit, from the unit's learning outcomes (Unit 2 about 35).
  **Content rules (user):** pathophysiology only: etiology, risk factors, primary and secondary prevention, brief pathogenesis and, for most questions,
  (hallmark) clinical manifestations. **No nursing interventions, no pharmacology.** NCLEX style; stems start with "The nurse" where possible, otherwise "The student nurse is studying...".
- Generators `drafts/sata/unit<n>.py` with `satakit.py` → `drafts/sata/<set id>.json` (a list; the workflow's `add` accepts it). Items are `draft: true` + `authorReview`.
  **Laboratory values (user decision, 31 Dec 2026; NCSBN's FAQ: every numeric value comes with its reference range, exhibits are tabs):** three or more results go in a
  Laboratory Results tab (`labs()`), one or two in the question with "(reference range: ...)"; ranges from `js/lab-ranges.js`, sex stated when the range depends on it. No "Exhibit" button.
  Rationale: brief pathophysiology, a reason per option "(Option N)", one hook, exam strategy, Merck link. `node drafts/sata/build_key_pdf.js <set.json> <out.pdf>` = answer key for the user (never commit it).
  Unit 1 is published (hidden, `S-HHZRD`); Unit 2 (37 questions, `S-UJEUA`, `drafts/sata/unit2.py`) is published (hidden). Unit 3 (30 questions, `S-GWXUT`, `drafts/sata/unit3.py`, drawings `unit3_figs.py`) is published (hidden, 1 Jan 2027). Unit 4 (30 questions, `S-DR285`, `drafts/sata/unit4.py`, drawings `unit4_figs.py`) is published (hidden, 1 Jan 2027). Unit 5 (30 questions, `S-CEQAY`, `drafts/sata/unit5.py`, drawings `unit5_figs.py`) is published (hidden, 1 Jan 2027). Unit 6 (37 questions, `S-XTMMD`, `drafts/sata/unit6.py`, drawings `unit6_figs.py`) is published (hidden, 1 Jan 2027). Unit 7 (34 questions, `S-J52PY`, `drafts/sata/unit7.py`, drawings `unit7_figs.py`) is published (hidden, 1 Jan 2027). Unit 8 (38 questions, `S-YWH3A`, `drafts/sata/unit8.py`, drawings `unit8_figs.py`) is published (hidden, 1 Jan 2027). Unit 9 (38 questions, `S-5G7PS`, `drafts/sata/unit9.py`, drawings `unit9_figs.py`) is published (hidden, 1 Jan 2027).
  **Rhythm strips (Unit 2):** drawn by `drafts/sata/ecgkit.py` and `unit2_strips.py` to scale (lead II, 6 seconds, 25 mm/s): `ecg-strip-<n>.svg` is the question's picture (`q(..., image=...)` → `question.questionImage`; neutral
  file name, no diagnosis) and `ecg-strip-<n>-marked.svg` the same strip with labels, for the rationale. `trend(times, rows)` = a Laboratory Results tab with a column per time. Drawings of the bank that mention treatment are copied without those lines (`reuse()` in `unit2_figs.py`).
- `js/question-sets.js`: a set is not stored; each question carries `set: { id, order, outcome }`. Code `S-` + hash of the set id. The code opens the set's page (view `set`, `?code=S-...`): outcomes to
  tick, Practice or Exam. Attempts `set:<id>:<mode>`; results show a score by learning outcome. Studio: `./?studio&page=sets` (Share, Preview, order, "Show in Practise" = draft off/on for the whole set, used after the class). Hidden sets still open with their code. A duplicate of a question leaves the set.

## Front door (November 2026; user chose direction B "Study desk" + A's sign-in page)

- **Name** (until Jan 2027; now see "One site" under Platform): "Clinical Judgment Lab", tagline "NCLEX-RN® case study practice" (`APP_NAME`, `APP_TAGLINE`,
  `TRADEMARK_NOTICE` in js/state.js; text marked `data-app-name`/`data-app-tagline`/`data-trademark` is
  filled from them). NCLEX is NCSBN's registered mark: never in the name, only descriptively, with the
  notice (Home footer, sign-in page). The exam player was not renamed.
- **Top bar**: light, brand left, account button right (Guest · "Progress saved on this device"; Author +
  email when signed in). Its menu holds My progress / Student site / Authoring studio, the theme switch and
  Sign out. Students no longer see the bank status; the studio keeps its save status.
- **Home** (`#home-view`, default page; js/home.js): Continue (unfinished sessions from `attempts.js`,
  `resumableAttempts`/`resumeSavedAttempt`), "Open a case study or question" (code or link, Practice / Exam
  conditions), Start practising (One case study, 10 stand-alone, Build a session; disabled with a note while
  the portal is closed), "On this device" (sessions, average, score by clinical judgment step, Export).
  The old closed card (`#closed-view`) is gone: while the NCLEX prep switch is off, Practise shows "Opens
  later" and `switchView('student')` lands on Home. Results and the paused page have a Home button.
- **Short codes** (js/short-codes.js): `C-` (case study) or `Q-` (stand-alone) + 5 characters hashed from the
  id (alphabet without 0 1 I L O), so codes never change and nothing is stored. Typing is forgiving (case,
  hyphen, spaces); several codes open one session (how a set of stand-alone questions is shared); `?code=`
  works in links. Links stay as the backup. The studio's Share dialog shows the code. `tools/check.js` fails
  if two items share a code.
- **Sign-in page** (`#signin-view`, js/account.js): full page, navy side panel + form; show password;
  "Forgot password?" (Supabase `recover` email back to `?author=1`, `#type=recovery` → "Choose a new
  password" → `PUT /auth/v1/user`). `?author=1` signed out shows it (not on localhost); `?signin=1` opens
  it. The old "Admin Login" modal is removed.
- **Addresses and Back** (js/router.js, Nov 2026 user request): practice site `./` (Home), `./?page=progress`,
  `./?page=practise`; studio `./?studio` (Overview; `?author=1` / `?studio=1` still work and become `?studio`),
  `./?studio&page=bank`; `studio/index.html` forwards the short bookmark `…/NCLEX_Claude/studio/` to `../?studio`.
  The address bar follows the page (reload stays put); player, editor, results and paused get history entries,
  so Back leaves them (the player saves the attempt, the editor saves first); entries carry `{view, prev}` so a
  button back to the page underneath steps back instead of pushing. Start-up views are not recorded until
  `startRouting()`. Links between the sites: studio top bar "Practice site" (and sidebar foot, account menu);
  on the practice site the author gets "Back to studio".
- **Author preview** (user request: the author's own trying-out must not be stored): while signed in (or on
  localhost), `isAuthorPreview()` is true and `studentStorage()` (js/progress.js) puts progress and unfinished
  sessions in sessionStorage, cleared with the tab, instead of localStorage; Home, My progress and Practise
  show a "Preview as a student" note; the account button reads "Author · preview". Opening the site in a tab
  where the author is not signed in behaves like a student's browser (nothing is sent anywhere either way).
- **Student accounts (later)**: user decision, the easiest for students: sign in with an emailed one-time code
  (Supabase email OTP, the same email also carries a link), no passwords; Guest stays available; the first
  sign-in offers to add this browser's results to the account. Same account button and sign-in page.

## Simulated EHR (`ehr/`, started Dec 2026)

User request: a SimChart-style simulated EHR for classroom clinical judgment practice, a separate site in this repo
(`…/NCLEX_Claude/ehr/`). Mock-up of all screens: claude.ai artifact XahB9L5yLcEnwLMNKXpUNS. User decisions: student
work stays in the browser, with a submission file (Stage 6); both shift-clock modes, chosen per run with a toggle:
**class-paced** (the instructor moves everyone) and **self-paced** (each student moves on).
Plan, 8 stages: 1 chart viewer + shift clock + basic instructor page (done, Dec 2026); 2 student charting (vital
signs, assessments, I&O, glucose, lines, risk scores, notes; autosave; backup file; done, Dec 2026); 3 orders + MAR in action
(acknowledge, give/hold with checks, SBAR/telephone orders, actions that unlock time points; done, Dec 2026); 4 care plans (nursing
and interprofessional), teaching, handoff (done, Dec 2026); 5 clinical judgment checkpoints with the NCLEX question engine (done, Dec 2026); 6 answer
key, scoring, end-of-shift checklist, submission PDF with embedded data, instructor review of submitted files (done, Dec 2026);
7 scenario authoring inside the existing studio (user decision, Dec 2026: an "EHR scenarios" section beside the Question bank, same sign-in; scenarios stored apart from the bank; done, Dec 2026); 8 polish (projector, accessibility, phones, CI, more scenarios; started Dec 2026: compact client banner on phones with a Details toggle, folded draft note on the instructor page, CI workflow `checks.yml`; more scenarios: the user chose blood disorders first, see below).
- Student charting (Stage 2, `ehr/js/charting.js`, loaded after clock.js): the student is a **nursing student working
  with the client's primary nurse** (confirmed by the user, Dec 2026: it explains the scenario's
  "Primary nurse" entries between time points). Scenario entries with `task: "<time point id>"` are the answer key for
  what the student charts at that time point: `chartScenario()` (a copy of the scenario) leaves them out and adds the
  student's entries (`mine: true`, signed "You"), and every page draws from it, so flags, totals and the Summary use the
  student's charting. The bedside findings give every value the tasks need. Forms (dialogs, `openChartForm(type)`):
  vitals (MAP worked out, O₂ device + flow), assessment (8 body systems, finding chips + details), nursing note
  (narrative or focus/DAR), intake/output, glucose, IV site check, respiratory, Morse, Braden (live totals and bands).
  Time defaults to the chart time; allowed from shift start to the chart time; an entry for an earlier time point is a
  "late entry". Summary "Chart at HHMM" task list (done when charted at that time point or for a time inside it);
  "Go to" warns about open tasks. Edits keep the earlier version (`history`); "Mark as entered in error" takes an entry
  out of the chart. Storage: `work.entries` in the same `cjl_ehr_v1` record (`[{id, type, day, time, tp, late, error,
  savedAt, editedAt, data, history}]`), saved on every save; unsaved forms are drafts (`work.drafts`) restored on
  reopening. Assignment page: "Your charting" list, Download a backup (JSON, `app: clinical-judgment-lab-ehr`) and
  Restore; Start over erases the charting.
- Orders and MAR in action (Stage 3, `ehr/js/meds.js`, loaded after charting.js; done Dec 2026):
  - Give or hold (`openMarDialog`) for scheduled and PRN rows: three rights checks, the assessment the row asks
    for, dose, injection site, hold reason + provider notified. Alerts that need a written override reason:
    order on hold, allergy, hold parameter, no dose due / outside the 60-minute window (`MAR_WINDOW_MIN`), PRN
    too soon, 24-hour maximum, PRN reason that the findings do not support, no glucose in the last hour,
    insulin dose that differs from the scale. Saved as `type: 'mar'` entries; the MAR shows them as
    administrations. Scenario admins with `task` are the answer key (hidden like other keys); one marked
    `optional` is hidden but not listed as a task.
  - MAR row fields: `assess` (`bp`, `t`, `pain`, `glucose`), `hold: {sbpBelow}`, `scale: [[from, to, units]]`,
    `prnReasons`, `site: 'subcut'`, `showLab` (lab shown in the dialog), `doseUnit`.
  - Orders: orders written after shift start and changes On hold / Changed / Discontinued must be
    acknowledged (`type: 'ack'` entries, keys `orderId` or `orderId@minutes`; "Acknowledge all"; a task).
  - SBAR (`type: 'sbar'`, a nursing note with `kind: 'sbar'`): saving it opens the provider's answer
    (`scenario.sbarResponse: {provider, says, orders}`); every telephone order must be read back, which
    acknowledges it (`readBack: true`).
  - Unlocks: a time point with `requires: ['sbar']` cannot be reached in self-paced mode until the call is made
    (`unmetRequirements`); class-paced mode is not blocked.
- Care plans, teaching, handoff (Stage 4, `ehr/js/careplan.js`, after meds.js; done Dec 2026): pages Care plan (tabs
  Nursing care plan / Interprofessional), Teaching, Handoff. New entry kinds, registered through `FORM_EXT` in
  charting.js (`{section, form, read, fill, add, summary, update}`; the scenario list named by `section` holds the
  answer key like the others): `careplan` (problem, priority, related to / risk factors, evidence, measurable goal,
  3–6 interventions each with a rationale; scenario `carePlans` with `id`), `cp-eval` (goal met / partly met / not met,
  evidence, continue / revise / resolved; `carePlanEvaluations`, `plan` = plan id; "Evaluate" opens `cp-eval:<id>`),
  `ipcp` (discipline, problem, shared goal, plan, how communicated; `interprofessional`), `teaching` (learners,
  readiness, methods, content, response, teach-back; `teaching`), `handoff` (`handoffs`; format from the scenario's
  `handoffFormat`: `ISBAR` (default; user decision, Dec 2026: best for novice students, same structure as the SBAR call)
  or `I-PASS`; each report stores its `format`, so older reports still display after a switch; the read-back /
  synthesis by the receiver is required; Stage 7 authoring is to offer the switch so students meet both).
- Clinical judgment checkpoints (Stage 5, `ehr/js/checkpoints.js` + `js/embed-checkpoint.js` in the practice site; done
  Dec 2026): scenario `checkpoints: [{id, tp, title, intro, questions: [{step 0–5, question}]}]` (questions in the bank's
  format) and `checkpointMode` `practice` (default: Submit shows the score, answer markers and rationale; after
  finishing, the answers stay open for review) or `exam` (exam conditions, no score shown, locked once finished). The
  real player runs in `../index.html?embed=checkpoint` inside a panel docked beside the chart (`#ehr-checkpoint`, outside
  `#app`; full screen under 1000 px with "Show the chart" / "Back to the checkpoint"), so students look things up in the
  chart while answering. Messages: EHR → frame `{cjlCheckpoint, item, mode, review, saved}`; frame → EHR
  `{cjlCheckpointReady}`, `{cjlCheckpointState, state, done}` after every click (answers survive closing),
  `{cjlCheckpointClose}`; the frame replaces `loadResultsView` to report the finish instead of showing results, and
  nothing is recorded in My progress. Stored in `work.checkpoints[id]` (`answers, submitted, scores, done, doneAt, tp`),
  in the backup file. A checkpoint is a task of its time point, shown as a card on the Summary, and in self-paced mode
  the chart cannot leave that time point until it is finished (`unmetRequirements`). Pneumonia scenario: cj1 0800
  (select all, findings that need follow-up), cj2 1100 (drop-down cloze sepsis + first action), cj3 1130 (matrix,
  next hour of care), cj4 1845 (matrix, evaluate outcomes). `tools/check-ehr.js` scores every checkpoint question
  with its answer key in the real player.
- Answer key, scoring, submission, review (Stage 6; `ehr/js/scoring.js`, `pdf.js`, `submit.js`, `review.js`; done Dec 2026):
  - Scoring (`scoreShift`, `scoreTask`): each task of each time point reached is compared with its key entries
    (`keyEntriesFor`); the student's entry is the one whose chart time falls in that time point's window (`windowOf`;
    `e.tp` later = late entry), for a MAR task the entry for the same dose (`data.for` = key `for`). Points per task:
    1 for charting it on time (½ late, `LATE_CREDIT`) + 1 per matching check (`SCORE_CHECKS`: vital values, assessment
    and IV-site chips, risk items, I&O, glucose, MAR status/time/dose/assessment/site/no override, care-plan problem and
    priority, evaluated plan, discipline, teaching topic/learners/teach-back, handoff format); checks with `ok: null` are
    shown only. Category = mean of task percentages: Assessment and charting, Medications and orders, Communication and
    care planning, Checkpoints, Written work (instructor rating Met 2 / Partly 1 / Not met 0 for note, sbar, careplan,
    cp-eval, ipcp, teaching, handoff); Overall = mean of categories with a score. `taskDone` now uses the same window
    rule (a late entry no longer also counts for the time point it was written at) and MAR tasks carry `slot`.
  - Key entries' `scoring`: `expect`/`avoid` (per system, or a flat list for IV sites; "A|B" = either; an avoid chip
    marked costs a point), `accept`, `acceptRegex`, `priority`, `acceptStatus` (lisinopril 0900 accepts Given or Held),
    `learners`, `methods`. Written in the generator (`SCORING` in `drafts/build_ehr_pneumonia.py`).
  - Finish the shift (`#/finish`): checklist per time point with "Chart a late entry" (form opens with that time),
    orders to acknowledge, unsaved forms; name (+ optional number, section) and "own work" → downloads
    `EHR-<scenario>-<name>-<stamp>.pdf` (own PDF writer, Helvetica/WinAnsi, no library; `PdfDoc`), with the data
    attached as `ehr-submission.json` (`kind: 'submission'`, `check` = FNV hash of the data, detects casual edits
    only; the key is public anyway). `work.student`/`work.submissions` are saved and in the backup; "Restore from a
    backup" also takes the PDF. A change after the file was made asks for a new file.
  - Debrief (`#/debrief`, after the first file, unless scenario `debrief: 'never'`): scores and every task with the
    checks (mismatches first, matching ones folded) and the student's entry beside the key. Exam-mode checkpoints
    (`checkpointMode: 'exam'`) show no answers or scores to the student (PDF and debrief).
  - Review (`ehr/?review=1`, linked from the instructor page and the landing for authors/localhost): drop PDFs or
    backup JSON; each is scored with `withSubmission` (temporarily swaps clock/work); class table, per-student detail
    with ratings and comments, notes for changed files, older scenario version, chart not at the end, alerts overridden;
    "Download results (CSV)". Ratings stay in the instructor's browser (`cjl_ehr_review_v1`, keyed by file); nothing
    is uploaded. Stage 7 authoring should offer `debrief` and the scoring details.
  - `tools/ehr-perfect-student.js` charts the answer key in the page; `check-ehr.js` checks that it scores 100%. Form suggestions: `carePlanProblems`, `teachingTopics`. The pneumonia scenario (version 4)
  gained tp5 1845 "End of shift" (afternoon vital signs, repeat lactate, oxygen weaned, supper glucose, ceftriaxone
  due 1830, team entries, a teaching need at 1500, handoff).
- Scenario authoring (Stage 7, done Dec 2026; `js/ehr-studio.js` list + database, `js/ehr-scenario-editor.js` editor, in the
  practice site's studio): pages `ehr` (`./?studio&page=ehr`, sidebar "EHR scenarios") and `ehredit` (`&edit=<id>`).
  Storage: table `ehr_scenarios` (`supabase/004_ehr_scenarios.sql`: id, data jsonb, published, rev; readable by all, admin
  writes; rev + 1 per update, saves send `rev=eq.<loaded>`, a conflict offers "Save mine anyway" / "Load theirs"). The EHR
  (`loadScenario` in ehr/js/main.js) reads the table first, then the files listed in `ehr/scenarios/index.json` (a studio
  row with a file's id replaces the file; "Edit" on a built-in file saves a studio copy with that id, shown to students);
  `published` only controls the EHR start page (hidden ones still open from links and class codes). Editor tabs:
  Settings (title, id until first save, course, summary, brief, shift, version, handoff ISBAR/I-PASS, checkpoint mode,
  debrief `after-submit`/`never`, form suggestions, `authorReview`), Client, Time points (+ requires SBAR, provider's SBAR
  answer), Chart (every section; forms built from each entry: strings, numbers, line lists, [heading, text] pairs, nested
  lists such as MAR `admin`; "Edit as JSON"), Answer key (per time point; scoring: assessment/IV-site chips cycle
  expect → avoid → none, either-or "A|B", care-plan problems + priorities, disciplines, teaching topic/regex/learners/
  methods, MAR accepted decisions, Optional), Checkpoints (copy a question from the bank: case screen step N → CJ step
  N−1; or paste JSON; `screenProblem` shows incomplete keys), Check (errors block saving, warnings), JSON (apply whole).
  Unsaved edits are kept in localStorage `cjl_ehr_studio_drafts_v1` (restore/discard on reopening); Preview puts the
  editor's scenario in localStorage `cjl_ehr_studio_preview` and opens `ehr/?case=<id>&preview=1`. A save that changes the
  time points raises `version` (students' saved work belongs to one version). Delete takes two clicks and downloads a
  copy first. The finding/discipline/teaching lists are copied from the EHR's forms; `tools/check-ehr-studio.js` fails if
  they differ. The workflow's `download` also writes `backup/ehr/<id>.json` (deleted ones to `backup/deleted/ehr/`).
  Checks: `node tools/check-ehr-studio.js` (simulated Supabase; expected: all pass).
- Files (Stage 6 adds `scoring.js`, `pdf.js`, `submit.js` after checkpoints.js and `review.js` after instructor.js): `ehr/index.html`, `ehr/ehr.css` (tokens copied from style.css lines 11–192; `tools/check-ehr.js` fails if they
  differ), `ehr/js/` loaded in order `config.js` (constants, helpers, theme), `../js/auth.js` (shared admin sign-in),
  `chart.js` (time model, banner, vital flags, order status, MAR state, I&O, labs, "new since"), `clock.js`
  (progress storage, time points, unlock codes, class session REST), `charting.js` (student charting), `meds.js` (MAR, orders, SBAR), `views.js` (top bar, banner, menu, pages:
  Assignment, Worklist, Chart review (tabs Summary, Orders, Results `data`, Provider notes `provider`, Admission history
  `history`), At the bedside, Vital signs and assessments `vitals` (also assessments, glucose, respiratory, risk scores),
  Intake and output `tracking`, Lines and drains `lines`, Nursing notes `nursing`, MAR), `instructor.js` (`?case=<id>&run=1`: mode choice, link + QR, class clock, projector view,
  unlock code, auto-advance timer), `main.js`. Pages are `#/<section>`.
- Addresses: `ehr/` landing (join a class, scenarios); `?case=<id>` self-paced; `?class=<CODE>` (with or without
  `case`) class-paced; `?case=<id>&run=1` instructor page (admin or localhost).
- Scenario JSON (`ehr/scenarios/<id>.json`, listed in `EHR_SCENARIOS` in config.js), written by a generator in
  `drafts/` (`build_ehr_pneumonia.py`). Every entry has `{day, time:"HHMM"}` and is shown once the chart time reaches it,
  so the chart only grows. `timePoints` are the stops of the clock. Entries with `role:'student'` are the primary
  nurse's charting (shown in Stage 1; from Stage 2 they become the answer key the student's own charting is
  compared with). Orders carry `changes` (On hold, Changed, Discontinued, Completed, Resulted); MAR rows are
  `once`/`continuous`/`scheduled`/`prn`, and due times, "not before" and 24-hour totals are worked out from them.
- Class clock: table `ehr_class_sessions` (`supabase/003_ehr_class_sessions.sql`; the user must run it): code,
  scenario_id, time_point. Students poll it every 8 s and never move back. No student data is sent. Offline: the
  instructor page shows a 4-character unlock code per time point (hash of class code, scenario, time point), which
  students type with "Enter code".
- Progress: localStorage `cjl_ehr_v1` (`self:<id>` / `class:<code>:<id>`; reset when the scenario's `version`
  changes); sessionStorage while an author is signed in (preview, like the practice site).
- First scenario: `pneumonia-day-shift` (NURS 1021, community-acquired pneumonia → early sepsis, day 2 0800–1400,
  `draft: true` + `authorReview`): needs clinician review (values, orders, correction-insulin scale, timeline).
- Checks: `node tools/check-ehr.js` (expected: 0 failures).
- Menu (user decision, Dec 2026, mock-up artifact Tyha9zXb6xK3FQnCyLVrZH, layout B): vendor-neutral EHR terms, no look or
  wording taken from one product (Epic, Meditech Expanse and Oracle Health are all used by graduates' hospitals); grouped by
  the shift (`NAV_GROUPS` in views.js): Start (Assignment, Worklist), Review the chart (Chart review, At the bedside),
  Document care, Plan and communicate (Care plan, Patient education, Call the provider (SBAR), Hand-off report), End of
  shift (Submit my shift, Debrief). Section ids (page addresses) never change. Worklist (`#/worklist`): tasks due now,
  tasks still open from earlier time points ("Chart a late entry"), done; the Summary's card is "Worklist · due at HHMM".
  Summary cards (`summaryVitalsCard`: first, previous and latest vital signs with ↑↓; `summaryLabsCard`: latest and previous
  value per test, flagged and new first, 8 shown; "Due and new"; "Problems this admission" from `patient.diagnosis` split on
  ";"; I&O). "+ Document" (`documentMenu()`, top of the menu; every charting form, newborn/transfusion only when the scenario
  has them). Menu foot: "Learning tips" switch (`PAGE_TIPS`, one RN-focused tip per page under the page head; localStorage
  `cjl_ehr_tips`, default on) and "Same idea, other systems" (`#/systems`, `OTHER_SYSTEMS`: our page names beside the usual
  Epic / MEDITECH Expanse / Oracle Health terms, with the caveat that names vary by hospital build). The studio's section
  labels match (Patient education, Hand-off reports, Lines and drains). The walkthrough video was re-recorded with this
  layout (Dec 2026, 20:07; chapter "Worklist, Document menu and learning tips").
- Walkthrough video (Dec 2026, user request): `ehr/tutorial/` (player page: Pause, speeds 0.5×–2×, chapters; `walkthrough.mp4`, about
  30 MB, 20 min, the sickle cell scenario charted by clicking and typing, narrated with an offline Kokoro voice), linked from the
  EHR start page ("New here? Watch how it works"). Every re-recording adds another 30 MB to git history: replace it only when needed.
- Blood disorders scenarios (Stage 8, user request Dec 2026: hemophilia, DIC, aplastic anemia, anemia of CKD,
  megaloblastic, iron deficiency, thalassemia, sickle cell, hemolytic disease of the newborn; each a separate scenario,
  the anemias set against each other as differential diagnoses). Plan: `drafts/ehr_blood_disorders_plan.md` (a different
  client and story from each NURS 1021 Unit 1 case study; EHR additions: blood transfusion record, newborn charting).
  Generators `drafts/build_ehr_<topic>.py` share `drafts/ehr_common.py` (`finish()` tags the answer-key tasks and
  scoring, checks the wording rules, writes `ehr/scenarios/<id>.json` and adds it to `index.json`). Done: 1
  `hemophilia-iliopsoas-bleed` (severe hemophilia A, expanding iliopsoas bleed with femoral nerve compression; draft,
  `authorReview`); 2a–2d, four DIC scenarios (user request): `dic-sepsis-cholangitis` (sepsis from cholangitis; platelets,
  cryoprecipitate, plasma, ERCP), `dic-placental-abruption` (postpartum hemorrhage after a cesarean for abruption; massive
  hemorrhage protocol), `dic-postop-bowel-surgery` (postoperative day 2 after a Hartmann procedure; heparin held; DIC vs
  HIT), `dic-hemolytic-transfusion-reaction` (wrong blood in tube → ABO reaction → DIC; the student records the
  reaction); 3 `aplastic-anemia-transfusion` (febrile non-hemolytic reaction, nosebleed with platelets 9); 4
  `ckd-anemia-taco` (hemodialysis, TACO on a non-dialysis day, TACO vs TRALI); 5 `thalassemia-transfusion-day` (allergic reaction with hives, restarted on order; deferoxamine pump teaching); 6 `iron-deficiency-gi-bleed` (naproxen ulcer, rebleed with a near-faint, care after endoscopy, IV iron); 7 `megaloblastic-anemia-alcohol` (folate and B12, B12 given with folic acid, Wernicke encephalopathy, thiamine before glucose); 8 `sickle-cell-aplastic-crisis` (parvovirus B19, droplet precautions, pregnant visitor, red cells); 9 `hdn-abo-phototherapy` (ABO hemolytic disease of the newborn: rising bilirubin, intensive phototherapy, IVIG, feeding). Newborn charting (`ehr/js/newborn.js`, a `FORM_EXT` kind `newborn`, scenario list `newbornCare`, card on Patient tracking, scored under Assessment and charting: weight in grams, feeding, wet diapers and stools, jaundice head to toe, findings, phototherapy checks; key `scoring.expect|avoid` by Feeding/Findings/Phototherapy); a patient with `newborn: true` (and `ageText`) gets newborn vital sign flags, no BP or pain in the vitals form, grams in the banner and no Morse/Braden buttons. Disciplines gained Lactation consultant, teaching learners Parent (same lists in the studio). All nine blood disorders scenarios are written (12 with the four DIC ones). Each anemia scenario has a matrix
  checkpoint setting its results against other anemias. Key times must fall inside their time point's window (a student cannot chart after the chart time).
  The assessment form gained blood disorder findings, a Musculoskeletal system, "Incision or wound" and "Postpartum"
  systems (same lists in the studio). Blood transfusion record (`ehr/js/transfusion.js`, a `FORM_EXT` kind
  `transfusion`, scenario list `transfusions`, card under the MAR, scored with the medications: product, vital signs
  before and at 15 minutes, bedside checks, reaction, signs and actions; key `scoring.checks|signs|actions` narrow the
  chips that count, `avoidSigns`/`avoidActions` cost a point). I&O output routes "Blood loss (weighed)" and "Dialysis (fluid removed)"; cardiovascular findings for neck veins and the
  fistula thrill and bruit. `tools/check-ehr.js` now runs every scenario in `index.json`: pages at each time point, every checkpoint
  question with its key, and the answer key scoring 100%.
- RN focus (user reminder, Dec 2026: every scenario is a learning tool for a **novice RN student**, written from the RN's
  perspective). Rubric used to review all 13 scenarios (NCSBN clinical judgment model; Canadian entry-level RN competencies):
  questions test what the nurse recognizes, analyzes, prioritizes and does within RN scope (assessment, safety, escalation
  with SBAR, giving and questioning orders, delegation, teaching, evaluation); no choosing medical treatments or doses (the
  nurse anticipates, gives as ordered, or questions an order); a medical differential is asked only when the nursing care
  differs, and its rationale says how (`Nursing focus:`). Anemia scenarios open with `anemia_checkpoint()`
  (`drafts/ehr_common.py`, `ANEMIA_TYPES`): clients described by bedside findings plus a few key results, rows shuffled.
  Delegation questions (what to assign to an unregulated care provider, UCP) are in pneumonia, iron deficiency, aplastic
  anemia, DIC sepsis and megaloblastic (sitter). Each revised scenario's `version` went up and its `authorReview` says what
  changed.
- Pathophysiology questions (user directive, Dec 2026: the platform's main thrust is passing the NCLEX in a more realistic,
  engaging setting, and pathophysiology is one of its focuses; nurses do not diagnose, but they must know which clinical
  manifestations go with which disease or condition). **Every scenario includes both kinds, now and in future scenarios:**
  1. a **matrix multiple-response** question (as on the NCLEX prep site): clinical manifestations (findings, results, risk
     factors) × 3–4 related diseases/conditions, each row may have more than one answer (`matrix_mr`, `correctIndices`),
     rationale explaining the pathophysiology behind each column; in the first checkpoint, or in the checkpoint of the
     change when the conditions compared develop during the shift;
  2. a **health-teaching** question: the client or family asks a question ("Why did this happen?", "Will my children have
     it?") and the nurse answers with the etiology, risk factors or pathogenesis (select all that apply; step 4), in the
     end-of-shift checkpoint, using the client's own risk factors from the chart.
  Both live in `drafts/ehr_patho.py` (`PATHO`, keyed by scenario id), appended by `finish()` in `ehr_common.py` (and by
  `build_ehr_pneumonia.py`, which writes its own file). A new scenario adds its two entries there.

## Pending setup (user's side; check the README "Administrators" section)

Until these are done, anyone with the public key can still write the database:
1. Create the admin user (Supabase Authentication → Users, auto-confirm).
2. Disable public email sign-ups.
3. Run `supabase/002_admin_logins.sql` with the admin email filled in.
4. Add the `SUPABASE_SECRET_KEY` repository secret (needed by the workflow's add/upload after step 3).
6. Run `supabase/003_ehr_class_sessions.sql` (simulated EHR class clock; after step 3).
7. Run `supabase/004_ehr_scenarios.sql` (EHR scenarios written in the studio; after step 3).
8. Run `supabase/005_site_settings.sql` (the switches in Student access; after step 3).
5. Done (25 Nov 2026, user): Supabase Authentication → URL Configuration, Redirect URLs
   `https://thadaniavinash.github.io/NCLEX_Claude/**` (for "Forgot password?", which returns to `?studio`).
The old hard-coded admin password is still in git history; the user was told to change it if reused.

## Remaining code work (from the latest review)

1. Done (Dec 2026): exam conditions have a time limit (see "Exam timer, highlight feedback, Report a problem").
2. Student results are kept only in each student's browser (My progress); saving them centrally needs
   student accounts + a results table (not permitted yet).
3. Finish or remove the 5 hidden items (content decisions).
4. Whole bank saved per row (over 1 MB); one row per item would shrink saves and merges.
5. Images are embedded as base64 in the data; move to Supabase Storage.
6. Browser-storage copy (IndexedDB/localStorage) is written on save but not read when the database works.
7. Editor relies on the deprecated `document.execCommand`.
8. `alert()` used for errors in editor/player; replace with in-page messages.
9. Data fields: `disorder` duplicates `unit`; `availability` unused; "Others" items use old naming.
10. CSS: unused classes removed and colours/type moved to tokens (design-system pass); 126 `!important`
    remain, mostly overriding inline styles from content and JS, so they go away only once those inline
    styles become classes. The editor is still written dark-first (see "Design system").
11. Done (Dec 2026): accessibility outside the exam player (see "Accessibility"). Drag-and-drop questions stay mouse-only by user decision.
12. Done (Dec 2026): `.github/workflows/checks.yml` runs, side by side, check-ehr, check-ehr-studio, check-access, check-review, check-warnings, check-saving, check-student, check-accessibility and check.js
    on every push to main (not for backup/, drafts/ or Markdown-only changes) and on pull requests.
13. Done (Dec 2026): both workflows use checkout/setup-node v5 on Node 24.

## UI/UX work

Done (quick fixes): real save status; read-only dashboard when signed out/offline; results page light and
score-aware; honest counts (hidden items); session builder start button says what is missing, empty pools
disabled, manual picks (step 4) can start a session; dashboard Status column + filter, sortable columns,
"⋯" menu (copy link, Duplicate as draft, hide/show, delete); editor step list with clinical judgment step,
question type and readiness; matrix editor fields wrap; labels on icon-only buttons.
Done (player): after Submit every answer says "your answer: correct/incorrect" or "correct answer (not
selected)" (options, matrix cells, drop-downs with the right choice, highlight, bowtie and ordered-response
answer keys); the result explains the scoring rule with the +/- arithmetic (`scoringExplanation` in
`scoring.js`); in-page notices replace the player's alerts; phones get a Chart | Question switch (opens on Chart) and
left-aligned notes. **No "New"/"Updated" tab labels or highlighted new entries (user decision: the real
NCLEX has none).** What changed since the previous screen is stated in the question preamble instead,
e.g. "The nurse has reviewed the Nurses' Notes from 1130 and 1200 and the Diagnostic Results from 1215.".
Done (design system): tokens, light/dark theme for everything except the exam player, type scale, 44px
touch targets, focus ring, small-screen headers (see "Design system" below).
Done (authoring): Nurses' Notes tabs are edited as timed entries (`js/notes-editor.js`: label field +
note text; Tab/Enter/Shift+Enter/Alt+↑↓; labels may be times or dates such as "Day 3 0800", "09/14 0800",
"POD 2"; free-text mode still available, where a time followed by Tab becomes an entry); drop-down/dyad/
triad questions are edited as one sentence with drop-down chips, choice cards, paste-many, shuffle and a
live student/answer-key preview (`js/cloze-editor.js`). New blanks have no correct choice preselected and
Shuffle order puts the choices in a random order (no warning about the first choice). Keyboard answering for drag-and-drop questions
was deliberately not added (user decision: the real exam is answered with a mouse).
Done (authoring comfort): text boxes grow, can be resized and expanded (Esc closes); shortcuts Ctrl+B/I/U,
Ctrl+. superscript, Ctrl+, subscript, Ctrl+Shift+7/8 lists; paste keeps bold/italic/underline/sub/sup/
lists/tables and drops fonts, colours, images and Word markup (`js/rich-text.js`, all formatting goes
through `richCommand()` so `execCommand` can be replaced in one place); table size picker; a new case
starts with the six clinical judgment screens (`NEW_CASE_TEMPLATE`); live preview beside the editor in
the real player (iframe `index.html?preview=1`, "With answers" fills the key; checklist of blockers and
conventions; `js/editor-preview.js`); unsaved-changes marker + leave warning; `updatedAt` stamped on save
and shown as a sortable "Edited" column; question-type filter in the studio.
Done (app frame): one frame for everything except player/editor (top bar with status, theme and sign-in;
sidebar with Practise / My progress for students, Overview / Question bank for the studio, and a small
"Student portal" link at the studio sidebar's foot). Students have no link to the studio (user decision):
it opens only with `?author=1` (or `?studio=1`); `Start-NCLEX-Studio.bat` opens `localhost:3000/?author=1`.
My progress: tiles, score by clinical judgment step (case screens) and by unit, "To revisit" (items whose
latest attempt lost points, "Practise again"), recent sessions, export/import/delete. Sessions record once
when results show (`recordSessionProgress`); items launched from the studio or the editor preview carry
`source: 'studio'` and are not recorded, and their exits return to the question bank (`leaveSession`).
Session screens carry `caseId`/`itemScreen` or `itemId` (`startCompiledSession` in `session-builder.js`).
Studio Overview: counts, needs attention, recently edited, coverage by unit (all curriculum units), stand-alone
question types. `?author=1` opens Overview.
Done (tables, `js/table-tools.js`): while the cursor is in a table cell, a "Row: Above / Below / Delete |
Column: Left / Right / Delete | Delete table" bar appears under that text box's formatting toolbar (acts on
the current cell's row/column; hovering outlines the target; Delete table asks for a second click; replaced
the hidden ▼ cell menu). Tab/Shift+Tab move between cells, Tab in the last cell adds a row, Enter is a line
break inside a cell. Cells never show placeholder text (students used to see "Header 1" in empty cells);
template cells carry a `placeholder` hint drawn over the cell only in the editor, only while it is empty
and has the cursor. Ready-made tables (`TABLE_TEMPLATES`: Vital signs = blank | setting/time header, rows
T, P, RR, BP, Pulse Oximetry Reading (SpO2); Laboratory results = "Laboratory Test and Reference Range" |
time, 4 empty rows) are in the Table picker and in the "Add Tab" menu (Blank / Nurses' Notes / Vital Signs /
Laboratory Results).
Done (player): a `highlight` question (not `highlight_2`) shows the question and its passage in the left
panel with the right panel blank, as on the NCLEX (`.highlight-left` on `.player-center-split`); phones show
it in one column. The only question number is in the player header ("Question 8 of 13"; Test Mode shows
"Question 8" with no total, since the NCLEX's length varies); the panel keeps just "Not complete"/"Complete".
"Case Study Screen N of 6" counts within the screen's own case (`caseScreenLabel`), also in mixed sessions.
No "The following 6 questions refer to ..." banner (removed: the real exam has none).
Done (authoring, September 2026):
- **Chart carry-forward is enforced (user rule: tabs and information are never subtracted).**
  `js/chart-continuity.js`: a tab added on a screen is added (same id) to every later screen; saving a tab
  carries new entries, edits and title changes to later screens (block diff of top-level entries, matched
  by text; an edit pairs only with an entry of the same kind/time label); entries inherited from the
  previous screen that the author deletes are put back with a notice; a tab can only be deleted on the
  screen where it first appears (then from all later screens, two-click confirm). Opening and saving
  without edits changes nothing. The 21 older cases that dropped tabs or entries (mostly screens showing
  only new notes) were restored at the user's request with `drafts/build_chart_restore.js` →
  `drafts/chart_restore_patch.json` (workflow `patch`; `restoreChartContinuity` keeps an earlier table
  whose values a later screen no longer shows above the later one). There is no gap warning in the
  editor any more (user decision); `tools/check.js` fails if a case screen drops chart content.
- Highlight questions (`js/highlight-editor.js`): phrases are marked by selecting text (or clicking a
  table cell) and choosing Correct answer / Distractor / Unmark; they show as `mark.hl-mark` and are
  stored as `{phrase|correct}` / `{phrase}` on save (unchanged passages keep their stored HTML). Live
  count and warnings (none correct, all correct, stray braces, limit below correct count; also in the
  preview checklist). `highlight` is edited in the left column; `highlight_2` can copy a chart tab into
  the passage. Nurses' Notes show as timed rows. "Students may select": same as correct (default for new
  questions), no limit, or a number (`maxCorrectSelections`). No alert()/confirm() there.
- "Draft from chart changes" writes the preamble ("The nurse has reviewed the Nurses' Notes from 1130
  and the Vital Signs.") from what the chart gained since the previous screen (`draftPreambleFromChart`).
- Select-all/multiple-choice options: "Shuffle order" (a random order; "(Option N)"/"Option N" in the rationale
  are renumbered). No warning when option 1 is correct (user decision: answers are randomly distributed).
- Note to the author (October 2026): `item.authorReview = { note, flaggedAt }` marks content changed by the
  tools that the user has not reviewed yet. The studio shows a "Review" tag in the Question bank (Status
  column; Status filter "Needs my review") and a "Needs your review" chip in the editor top bar whose
  popover lists the note and has "Mark as reviewed" (removes it; save to keep). Students never see it
  (`authorReviewNote` in data.js; not used by the player). Like all content, it is in the public data.
- Bowtie option fields grow to show long text.
- Review tools (Dec 2026, user request): studio page **To review** (`./?studio&page=review`, `js/review.js`; count in the menu,
  notice on Overview) lists every item with an `authorReview` note: filters by kind and unit, "See changes", Edit, "Mark as
  reviewed" for one or for all ticked items, Undo. Marking removes the note only (`updatedAt` is not touched, so students'
  unfinished sessions survive) and first takes in what was saved elsewhere (`refreshBankRow`); items changed meanwhile keep
  their note. `js/compare.js` shows Before | Now per screen with the changed words marked; a chart change repeated on later
  screens is shown once. The "before" version is `backup/before/<id>.json`: the last version without a note, or the first
  version of an item added with one (`tools/review-baseline.js`, written by the workflow's `download`, so run `download` after
  every `patch`; new notes should keep the old note's text in front of theirs unless the item was reviewed). The Review tag in the Question bank and the editor's review
  popover ("See what changed") use the same comparison.
- **SI units only, in both apps (user decision, 25 Dec 2026).** No °F anywhere (not even in brackets), no conventional laboratory units,
  no imperial lengths. Only weight and height may add pounds or feet/inches, in brackets after the SI value: "70 kg (154 lb)",
  "175 cm (5 ft 9 in)". Laboratory units follow the lab app (`js/lab-ranges.js`): hematocrit in L/L, serum osmolality mmol/kg, RF kIU/L, BNP pg/mL.
  This replaces every earlier "°F may stay beside °C" note, NCSBN and Maryland items included. The bank was converted with
  `drafts/build_si_units.js` → `drafts/si_units_patch.json` (70 items); the older generators in `drafts/` still hold the old wording.
- Content warnings (Dec 2026, user request; `js/content-checks.js`): "Things to check" for slips the readiness rule does not cover:
  anything but SI units (see the rule above), kg/lb and cm/in pairs that do not match (rounding allowed),
  a timed note that mentions a later time (planned times are fine), and questions nearly the same as one in another item (three-word
  runs, template wording ignored, from 40% alike). Shown as a chip in the editor (unsaved edits count), a "Check (n)" tag and Status
  filter in the Question bank, and a card on Overview; the EHR editor's Check tab lists units and conversions. They never hide an item. "Not a
  problem" stores the warning's key in `item.checksOk`. `node tools/check-warnings.js` tests the rules and lists what the bank has now:
  run it after writing content.
- Studio copies of built-in EHR scenarios carry `builtInVersion` (the file version they came from). When the file's `version` is higher,
  the EHR scenarios page says the copy is out of date: See the differences, Use the built-in version (old copy downloaded
  first), Keep my copy (`ehrOutdatedCopy` in `js/ehr-studio.js`). So always raise a scenario's `version` when its file changes.
- Answer options (select all, multiple choice, select N, trend) and ordered-response steps are text boxes that
  grow to show the whole text (October 2026). Enter goes to the next option/step or adds one after the last;
  Backspace in an empty one removes it; line breaks become spaces (they are shown as plain text). An option's
  image fields sit behind its "Image" button (open when it has an image). Ordered steps also have ↑ ↓ buttons
  and Alt+↑/↓ to move them (`renderOptionsBaseConfigurator`, `renderOrderedResponseConfigurator`).
- Editing a screen's introduction also updates the later screens that still had the same wording (compared as
  text), with a note; later screens with their own introduction keep it (`carryIntroForward` in editor.js).
- Timed entries for every chart tab without a table or list (not only Nurses' Notes): a new blank tab
  opens as time + note entries; each entry can have an optional bold title on its own line above the
  time and note ("T+"), stored as a `<p><b>Title</b></p>` paragraph just before the entry (the form older
  cases already used; `titleParagraphText` in `js/notes-editor.js`; the old `<b>Title</b><br>` inside
  the note is still read; the × at the right of the title box removes the title). In free-text tabs (tables) T+ adds a bold title line above the table or
  paragraph with the cursor (`insertFreeTextTitle`). Deleting a timed entry, a table row or a column
  takes a second click ("Delete?"), like Delete table (user request, 30 Sep 2026: an entry deleted on
  the screen where it first appears is also removed from later screens and cannot be brought back in the
  studio; the 1000 entry of NURS 1021 Unit 3 Case Study 1 was restored from the 29 Sep backup with
  `drafts/build_restore_1021_u3c1_notes.py` → workflow `patch`).
  Tabs with tables/lists stay in free text (19 of 214 distinct text tabs in September 2026). The Table
  button also works in a timed-entries tab (blank table or ready-made Vital signs / Laboratory results):
  the tab switches to free text with every entry kept and the table goes after the entry with the
  cursor (`tableInsertTarget`); new empty tables carry forward like any entry.
- Tab-filling helpers: every formatting toolbar also has Italic, Underline, a clinical symbols menu
  (Ω▾: ° ≤ ≥ ± × ↑ ↓ µ ² % …; the separate °/≥/≤ buttons were removed, October 2026), one Lists menu
  (≡▾: bullet / numbered, `openListMenu`), Clear formatting and Undo/Redo (`enhanceToolbar` in `js/rich-text.js`, added to
  toolbars created later too) and stays in view while scrolling (sticky). Pasting several "0800 text"
  lines into a timed entry makes one entry each (`handleNoteRowsPaste`). An entry whose time is earlier
  than the one above gets a gentle warning (with the "Day 2" hint), and the next time box suggests
  "after 1400" (`updateNoteTimeHints`). The table bar has "+ Reading": a new time column after the last
  reading, before a trailing Reference/Normal range column (`tableAddReading`). In a lab table, typing a
  test name in the first column and leaving the cell fills "<b>Name</b><br>range" from
  `LAB_REFERENCE_RANGES` (`js/lab-ranges.js`: 127 tests from the Medical Council of Canada "Normal lab
  values" page, SI values exactly as MCC prints them, read September 2026 and cross-checked in two
  independent passes; the author's typed name is kept in bold; review table in
  `drafts/lab_reference_ranges.md`; reviewed and approved by the user as final). User decision: SI
  units only (Canada); MCC's few non-SI values (blood gases mm Hg, BNP pg/mL, …) kept as MCC prints them. mcc.ca blocks plain
  downloads from this container (Cloudflare/nginx 403); the WebFetch tool reaches it.
  Vital Signs values (October 2026, user decision): type only the number; leaving the cell (Tab, click, or
  leaving the text box) adds the unit, and a faint unit shows after the text while typing (editor only):
  T "38.2° C" (user's format; Celsius values 25–45 only), P "112 beats/min", RR "24 breaths/min", BP
  "142/88 mm Hg", SpO2 "94%". Recognized by the row label (or column header): T/Temp, P/HR/Pulse, RR/Resp,
  BP, SpO2/Pulse oximetry. Only a cell holding just the number changes; Ctrl+Z undoes it
  (`VITAL_UNITS`, `addVitalUnit`, `showVitalUnitHint` in `js/table-tools.js`; existing tables untouched).
  Lab values work the same way (October 2026, user request): in a lab table (first header cell names
  laboratory/lab test/reference range, or a later header cell is a Reference/Normal range column), a cell
  holding just a number gets the unit of the reference range in its row when the author leaves it
  ("5.7" → "5.7 mmol/L"; "%", "/mm³" without a space; "28" → "28 × 10⁹/L"), with the same faint hint while
  typing and Ctrl+Z to undo. The range is read from the row's Reference range column, otherwise from the
  lines under the test name in the first cell (`labUnitForCell`, `unitFromRange`, `cellTextForUnits`
  turns `10<sup>9</sup>` into 10⁹). Ranges without a unit (pH, INR, specific gravity) or without a number
  ("Negative") add nothing; vital-sign rows keep their vital units.
  The whole bank was brought to the same format (1 Oct 2026, `drafts/build_vitals_units.py` →
  `drafts/vitals_units_patch.json`, workflow `patch`): every temperature in any field is written "38.2° C"
  (NCLEX style), and vital-sign rows of chart tables carry beats/min, breaths/min, mm Hg and %
  ("bpm" and "mmHg" replaced). The same script also writes units in running text everywhere (notes,
  rationales, stems, options, passages): "mm Hg", "bpm"/"N/min" → beats/min or breaths/min by the label
  before it, and labelled values without a unit get one ("P 92, RR 22, BP 152/86" → "P 92 beats/min,
  RR 22 breaths/min, BP 152/86 mm Hg"; a bare "P" only in a list with RR or BP). Write new content in
  that format.
  In timed entries, Enter in a note starts a new paragraph (a blank line, `<br><br>`), Shift+Enter a new
  line, Ctrl+Enter (or + Add entry) the next entry. Chart tabs can be moved left/right with the ‹ ›
  arrows on the active tab, only on the screen where the tab first appears; later screens take the same
  order for the tabs they share (`moveActiveTab` in editor.js, `applyTabOrderToLaterScreens` in
  chart-continuity.js). The symbols menu offers "° C" (and the plain °).
  **No markers for new entries (user decision): on the NCLEX nothing new is highlighted; the nurse reads
  the whole chart.**
- More room for chart text: narrower screen list (152px); a drag handle between the chart and question
  panes (`initEditorPaneDivider`, 30–75%, remembered per browser in `localStorage.nclex_editor_split`,
  double-click resets, arrow keys move it); less nested padding; timed entries are time (as wide as its
  label) | note | ×, with the entry tools in the tab's toolbar ("T+" title, ↑ ↓ move; `noteToolbarAction`,
  acting on the entry with the cursor). A new case's default tabs share their ids across the six screens
  and its Vital Signs tab starts as the ready-made table.
- Vital Signs tables leave the first header cell empty (user decision: the tab name says it). The
  template does; the 142 existing tables with "Parameter" / "Vital Sign" / "Time" / "Parameter /
  Assessment" there were cleared with `drafts/build_vitals_header.py` → `drafts/vitals_header_patch.json`.
Done (editor top bar, `js/editor-header.js`, September 2026): breadcrumb whose "Question bank" link goes
back (saving first; no separate back arrow), borderless title, chips for Course and Unit (the real
`<select>` sits invisibly over each chip), Description (a dialog; `#case-desc-input` is now a hidden
input) and Ready for students (`itemProblems` on `buildPreviewItem()`, so unsaved edits count; its
popover jumps to a screen or clears the draft flag). Right: quiet "Saved · 3 min ago" status (colour
only for unsaved/failed/offline), ⋯ menu (Download this case (JSON), Copy student link, theme,
Keyboard shortcuts), then Preview | Save | Launch as one group. Save is greyed while there is nothing
new (it still works); Ctrl+S saves.
Done (class links, October 2026; user is not going live yet and gives students one case study link at a
time): the studio's **Share** button (Question bank row, ⋯ menu, the ID badge, and the editor's ⋯ menu "Share
with students…") opens a dialog with two links, Practice (default, feedback after each question) and Exam
(`&mode=test`), Copy buttons and a QR code ("Larger for the projector"). Links always use
`STUDENT_SITE_URL` (js/state.js) unless the studio itself runs on github.io, so copying on localhost works.
The dialog says whether the item is hidden from the portal and warns about unfinished items and unsaved
editor changes. Students' sessions are saved in their browser as they answer (`js/attempts.js`,
`localStorage.nclex_attempts_v1`, item ids + answers only, dropped when an item's `updatedAt`/screen count
changes): reopening a link asks "Continue where you left off?" (player-styled `#resume-modal`, separate for
practice and exam), Quit in a link session goes to `#paused-view` (Continue / Start over), results of a
link session have no "Back to Practise" (Try again, My progress, Review). Practise-page sessions show a
"Continue your … session" banner (`#portal-resume`). Quit while reviewing answers returns to the results.
Sessions launched from the studio or the preview are never saved or recorded.
**The student portal is closed to students** (user decision, October 2026, until the bank is large enough):
set by the NCLEX prep switch in Student access since Dec 2026 (see "Platform"). Students who open the site's address (or the Practise menu,
`?mode=test`, an unknown link) get `#closed-view` ("The practice site is not open yet"; My progress if they
have results); shared links work as usual. The author sees the portal when signed in (or on localhost),
with a "Preview" note; the studio's "Student portal" link refuses while signed out. This is a soft gate:
the content itself is public (cases-data.js, readable database). Switch NCLEX prep on to go live.
Chart tabs that do not fit on one row go on to a second one (`fitChartTabs` in player.js; phones scroll); `check-student.js` checks every case.
The full student flow (two pathways, plan + mock-up at the student-flow artifact) is deferred until the bank
is larger (user decision).
Suggested next: the guided student flow (C), inside the Practise page of the frame, once the bank is larger; the student view of
highlight questions (clearer marking and feedback; mock-up discussed, deferred by the user).

### Exam timer, highlight feedback, Report a problem (Dec 2026, user approved the mock-ups; artifact 9f1eab5d-f103-4317-ae5e-737e158c95fc)

- **Exam timer** (`js/exam-timer.js`): every session under exam conditions (link, code, Practise, Try again) first asks for a time: 2 minutes per
  question, time and a half, or none. The Exam link can set it: `&time=12` (minutes), `&time=0` (none), nothing = the student
  chooses; the front door, `Platform.resolve` and pasted links pass it on; set in the Share dialog. Clock beside the question number (can be hidden; shown again with
  5 minutes left, 1 minute for limits under 10 minutes, 30 s under 3). It runs only while the player is on screen; quitting, closing the page or
  sleep stops it; the time left is saved with the attempt (`timer`). Time up: "See my results" (the answer on screen counts) or
  "Finish without the clock" (results tag those questions "After time"). No clock in practice, in the EHR checkpoints or when reviewing.
- **Highlight feedback**: while answering, a count and Clear; after Submit, numbered marks (✓ correct, ✕ incorrect, ○ missed) in the passage and the same
  numbers in a list grouped missed / incorrect / correct, each with its reason. For `highlight` the feedback fills the blank right panel
  (`placeFeedbackCard`); `highlight_2` keeps it below. Reasons: `question.highlightReasons: [{phrase, reason}]`, matched by the phrase's text
  (`highlightReasonFor`), edited under "Reasons shown after Submit" in the highlight editor; optional (without them only the rationale shows). **Write them for
  every new highlight question.** All existing ones were drafted from the rationales (`drafts/build_highlight_reasons.py`; not
  "Lower Extremity Fracture"), which also gave Unit 1 Stand-alone 6 and NURS 1021 Unit 6 Case Study 2 screen 6 their wrong choices.
- **Report a problem** (`js/report-problem.js`, user chose option A): link under the feedback of every question, never during an exam; the student copies a
  message ("C-HVMJS, screen 6: ...") and sends it to the instructor. Nothing is sent or stored by the site.

- **Bow-tie tiles** grow with their text (`.bowtie-home-slot`, `.bowtie-drag-item`, `.bowtie-target-pair` in style.css; never a fixed height). An
  invisible copy of the text (`.bowtie-slot-spacer`) keeps a slot its size while its tile is in the diagram. `check-student.js` measures every bow-tie in the bank.

### Accessibility (Dec 2026; everything except the exam player)

- `js/a11y.js` (loaded by the practice site and the EHR): the focus survives a redraw after a keyboard click, Tab stays inside `[aria-modal="true"]` pop-ups,
  opening a page moves the focus to its heading, `A11y.menuKeys(menu)`, `A11y.actAsButton(el)`, `A11y.rememberFocus()` for dialogs, `A11y.scrollBoxes()`.
  Page names in the browser tab: `VIEW_TITLES` in main.js (add one for a new page). "Skip to the page" / "Skip to the chart" is the first Tab stop.
- New work: real `<button>`s; a label on every field and icon button that contains the visible words; text at least 4.5:1 (never `--brand-sky` or
  `--text-faint` for words); a new page or dialog gets a line in `SCENES` in `tools/check-accessibility.js`.
- The player keeps its old colours through `.theme-locked-light` (own `--text-subtle` and `--focus-ring`), so token changes do not reach it.

### Design system (how to style new work)

- Tokens are at the top of `style.css`: surfaces (`--surface-page`, `--surface`, `--surface-muted`,
  `--surface-sunken`, `--surface-strong`, `--surface-selected`), text (`--text`, `--text-secondary`,
  `--text-muted`, `--text-subtle`, `--text-faint`, `--brand-text`), borders (`--border`, `--border-subtle`,
  `--border-strong`), status (`--success|warning|danger` + `-bg`, `-bg-subtle`, `-border`, `-text`), brand
  (`--brand`, `--brand-hover`, `--brand-bar`, `--text-on-brand`), type (`--fs-2xs` 10px … `--fs-5xl` 40px),
  spacing (`--space-1` 4px … `--space-8` 32px), `--focus-ring`, `--touch-target`. Use them instead of hex
  values, including in inline styles written by JS, so dark mode works.
- Theme: `html[data-theme="light"|"dark"]`, set before first paint by the script in `index.html` (stored
  choice `localStorage.nclex_color_theme`, otherwise the device setting) and switched by `toggleTheme()` /
  any `[data-theme-toggle]` button (portal, studio and editor headers).
- **The player has no themes (user decision).** It imitates the Pearson VUE NCLEX screen, which has one
  fixed colour scheme for all candidates (a colour-changing toggle exists only as an approved disability
  accommodation). `#player-view`, `#test-submit-modal` and `#skip-question-modal` carry
  `.theme-locked-light`, which re-declares the light token values, and the player keeps its original
  literal colours and sizes. Never add a theme toggle or dark styles to the player; check that its
  screenshots are identical with the app in light and in dark.
- The editor (and the login modal, "specific items" list) is still dark-first: base rules use the dark
  `--*-dash` palette and `html:not([data-theme="dark"]) #editor-view ...` rules give the light look.
- Question content keeps its inline colours (white cells, slate text); the `DARK THEME: DETAILS TOKENS
  CANNOT REACH` block maps them in dark mode on the results page (the player always shows them as authored).
- Visual checks: screenshot the states in both themes (desktop 1440 and phone 390) and compare with the
  previous version; `pointer: coarse` rules make controls 44px on touch screens.

### Ideas list

1. Simplify the Session Builder into a guided flow (mode, topics, count, start) with quick-start and resume.
2. Mobile-friendly player: chart and question as tabs/drawer instead of stacked.
3. Clearer feedback: per-option ✓/✗ against the student's choice.
4. Structured rationales ("why correct/incorrect" per option, collapsible).
5. Done (Dec 2026): exam timer. Per-question timing is not built.
6. Student progress dashboard (by unit and clinical judgment step, retry missed questions).
7. Results page broken down by clinical judgment step, with review of wrong answers.
8. Better chart readability (timestamped notes, trend highlighting, new-tab markers as the case unfolds).
9. Calculator and navigator as docked panels with keyboard shortcuts.
10. Authoring preview side by side with live validation.
11. Authoring templates and "duplicate case".
12. Consistent design system (tokens, spacing, type, dark mode, touch targets).
13. Accessibility (keyboard, screen readers, focus, colour-blind-safe states, text resize).
14. Inline messages instead of alerts/toasts for important information.
15. Instructor tools (assign sets, share links, class results).
16. Studio search/filter by topic, type, status, last edited; bulk actions.
17. Faster loading (skeletons, lazy images, offline/backup banner).
