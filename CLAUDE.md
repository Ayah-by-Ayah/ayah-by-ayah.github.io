# Ayah by Ayah — handbook for working on this project

Read this first in any new session. It is the memory of how the project works.
The owner and only editor is **Tanveer** (works in English, Bangla, Arabic, Urdu).

## 1. What exists and where

| Piece | Where | Notes |
|---|---|---|
| **Private platform** (the editor) | claude.ai artifact **https://claude.ai/artifact/Dvrgy2h2wVJpAWz9397aoo** | All writing and editing happens here. Private to Tanveer. |
| Its database (all content) | the artifact's database, read/written with the **ArtifactData** tool on that URL | Notes, lessons, word analyses, translation revisions, iʿrāb, categories. |
| **Public site** (read-only) | **https://ayah-by-ayah.github.io** — repo **Ayah-by-Ayah/ayah-by-ayah.github.io** (this repo) | GitHub Pages, free. Same app in "static mode", reading `data/content.json`. |
| App source | `tools/app.html` | One self-contained HTML/JS file. Published to the artifact as-is; wrapped into `index.html` for the public site by `tools/build_site.py`. |
| Data files (shared by both) | repo root | `quran.json` (Uthmani + Saheeh Intl), `indopak.json` + `indopak-font.woff2` (IndoPak script, default), `grammar/1..114.json` (Quranic Arabic Corpus morphology + quran.com glosses), `syntax/1..114.json` (NoorBayan treebank), `tr-bn.json` (Taisirul Quran), `tr-ur.json` (Maududi), `conc.json` (word-occurrence index). |
| Scripts | `tools/` | see section 6. |

To work on it in a new session: attach the repo (add_repo **Ayah-by-Ayah/ayah-by-ayah.github.io**, access "push"), clone it, and use the artifact URL above. Pushing works (the Claude GitHub App is installed on the Ayah-by-Ayah org).

## 2. Tanveer's standing rules

- **The public site is updated only when he says "publish" / "publish the latest".** Never publish on your own.
- **Before publishing, compare** the database export with the current `data/content.json`. If anything that was public is missing from the database, ask before publishing (he has deleted things on purpose before; ask, don't assume).
- **Q&A stays private** (decided 24 Oct 2026; he published it on 23 Oct and withdrew it the next morning). Keep it out of `data/content.json` and the public site until he says otherwise. He has said he may change his mind again.
- **Keep his wording.** When turning his document into a note, change only the layout. Never add, soften or rephrase content without saying so.
- **Articles speak in their own voice.** Never "the lecturer says / the speaker argues / the transcript…". If a source document is framed around a lecture, rewrite it as a direct article (and say you did).
- **Verify every Qur'an quotation** against `quran.json` (`tools/verify_quotes.py`) and the quran.ai tools; **every hadith** with the Hadith tools (and sunnah.com for the public reference number); tafsir quotes with `fetch_tafsir`. Report the check result. Don't state unverifiable claims as fact.
- **All Arabic writing (articles, titles, summaries, drafts) is fully voweled** (harakat on every word), not only Qur'an quotations. Tanveer asked for this on 2 Oct 2026; the in-app AI prompts require it.
- Qur'an Arabic: fully voweled; when several ayahs are shown together, each ends with its ayah-number sign (۝٥ or ﴿٥﴾). He finds Amiri hard to read; IndoPak is the default script.
- **Bangla translation = Taisirul Quran.** Urdu = Maududi (chosen by Claude; he may change it). English = Saheeh International (his base, which he revises ayah by ayah).
- Category names are **English only**; the category filter is always a dropdown.
- Every note needs a category. When he names one, map it to the id below.
- If he asks for "a suitable title", propose one that names the question the article answers; keep his document's own title in it where possible.
- Commit messages end with the attribution lines given in the session's system reminder.

## 3. Database layout (ArtifactData collections)

**notes/<id>** — one ayah each. Readable ids, e.g. `manna-and-salwa`, `between-the-backbone-and-the-ribs`.
```json
{"kind":"explanation","s":2,"a":61,"cat":"caltcom","src":"en",
 "title":{"en":"…","bn":"","ar":"","ur":""}, "summary":{…same 4 keys…}, "body":{…same 4 keys…},
 "tags":["…"], "ai":{"bn":true}, "createdAt":ms, "updatedAt":ms}
```
`also: [{s,from,to}]` (optional, on notes, words and qa) = extra ayahs the item is tagged with; it is listed under each of them, besides its main `s:a` (research and lessons already hold several ayahs in `ranges`; commentary is one-per-ayah and has no `also`). `src` = language he wrote in. `ai.<lang>: true` = AI-drafted, shown to readers as unreviewed until he presses "Mark as reviewed". Leave other languages empty; he drafts them with the in-editor AI button.

**lessons/<id>** — same text fields plus `ranges: [{s, from, to}]` (a group of ayahs). No category.

**words/<id>** — word analysis: `s, a, w` (word index in the ayah, 1-based), `word, root, lemma, pos`, plus the text fields. A **phrase** analysis (several adjacent words) also has `w2` (last word index) and `parts:[{word,root,lemma,pos}]`; its `word` is the words joined with spaces and root/lemma/pos are empty. The occurrence list works for phrases too: it finds places where the same lemmas (or roots) follow one another in the same order, from `conc.json`. Title may be empty (then the word itself is the heading in every language).

**translations/<id>** — his revised ayah translations. English: id `s-a`, `{s,a,text,note,updatedAt}`. Bangla/Urdu: id `s-a-bn` / `s-a-ur` with `lang`.

**irab/<s>-<group>** — `{s, ayahs:{<a>:{text:{en,bn,ar,ur}, ai, src, updatedAt}}}`, group = floor((a-1)/5).

**chunks/<kind>~<id>~<lang>~<r>~<i>** — extra pieces of a long write-up: `{kind(n|l|w), ref, lang, r, i, text}`. The note keeps piece 0 in `body.<lang>` and `more.<lang>={r,n}` (r = revision tag, n = number of pieces); the app stitches them on load (pieces ≤ 48,000 bytes). Always write chunk docs first, then the note, and delete stale chunks.

**vocab/<surah>** — per-surah vocabulary tables (shown at the bottom of the surah page, "Show tables"): `{s, ai, note, updatedAt, ism:[{sg,p1,p2,mean,ayahs}], fil:[{madi,mud,masdar,amr,mean,ayahs}]}`. Column order is reversed for Arabic reading (Singular rightmost, Ayah leftmost). `ai:true` = unreviewed draft (editor button "Mark as reviewed"); `note` explains which forms were AI-added. Only 97 (al-Qadr) exists so far; forms.json (Arramooz plurals) could generate others.

**qa/<id>** — private Q&A, one ayah each (editor only; **never exported to the public site** — `make_content.py` does not read it; keep it that way until he asks to publish Q&A): `{s, a, src, q:{en,bn,ar,ur}, ans:{en,bn,ar,ur}, ai:{lang:true}, final, fu:[follow-up texts], createdAt, updatedAt}` (like notes: `src` = language written in, other languages drafted by the in-app AI and flagged `ai` until he marks them reviewed; old docs with string `q`/`ans` are normalised on load). `ans.<lang>` is article markdown. Created in the app (ayah "Q&A" button or the Q&A tab); you may also write `qa` docs with ArtifactData when he asks you to research a question here (verify quotes/hadith/tafsir with the tools first, set `final:true` only if he says so).

**commentary/<s>-<a>** — one short commentary per ayah (public: shown under the ayah and in the Commentary tab once published; `make_content.py` exports it as `commentary`): `{s, a, src, text:{en,bn,ar,ur}, ai:{lang:true}, createdAt, updatedAt}`. `text.<lang>` is light article markdown (ayah references like 2:23 become links). Same `src`/`ai` rules as notes: other languages are drafted by the in-app AI and flagged until he marks them reviewed.

**research/<id>** — his private research-topic list (editor only, **never exported, never on the public site** — `make_content.py` must not read it and `loadStatic` never sets `S.research`; keep it that way, like `qa`): `{title, note, refs (as typed, e.g. "2:23, 10:38, 11:13-14"), ranges:[{s,from,to}], status: "open"|"doing"|"done", tags:[…], createdAt, updatedAt}`. `ranges` may be empty (topic not tied to an ayah). Plain text in whatever language he writes; not translated. Ids are `rs-<time><rand>`.

**keywords/<s>-<a>** — private **categories / search words** for one ayah (editor only, **never exported to the public site**; `make_content.py` must not read it and `loadStatic` never sets `S.kw`; same rule as `qa`, `research`, `ruku`; he may later ask to make them public): `{s, a, terms:[string], ai:[terms the AI suggested], updatedAt}`. Terms are free text in any language (English, Arabic, Bangla, Urdu). Added 28 Oct 2026, see §7.

**morph/<s>-<a>-<w>** — **public** per-word morphology write-up (w = 1-based word index in the ayah; added 13 Nov 2026): `{s,a,w,word,root,lemma,pos,src,text:{en,bn,ar,ur},ai:{lang:true},createdAt,updatedAt,fromQa?}`. `make_content.py` exports it as `morph`; `loadStatic` reads `d.morph`. Same `src`/`ai` rules as commentary (no in-app AI drafting yet; text is light article markdown).

**flags/<s>-<a>-<w>-<time>** — private error reports on a word's meaning/root/sarf (editor only, **never exported**): `{s,a,w,word,gloss,kinds:[…],note,status:"open"|"done",createdAt}`. Public readers cannot flag (the public site has no write access); an email/GitHub-issue link could be added if he wants it.

**qa_moved/<id>** — private archive: a full copy of each Q&A that was moved into Morphology (never exported).

**ruku/<s>** — private rukūʿ analysis of one surah (editor only; **never exported to the public site**, `make_content.py` must not read it; same rule as `qa` and `research`): `{s, src, ai:{lang:true}, surah:{title,thesis,structure,tafsirSurah,boundaries,disagreements,sources,limits} (each {en,bn,ar,ur}), items:[{n,from,to,title,theme,tafsir,link,indep,verdict (each {en,bn,ar,ur}), conf:"strong|plausible|speculative", bnd:"first|clean|reasonable|debatable"}], createdAt, updatedAt}`. Two layers per rukūʿ: tafsir (attributed, only to editions actually consulted via `fetch_tafsir`) and an **independent reading** (every claim tied to words/ayahs, confidence label, disagreements shown, no "new" claim unchecked; the `sources`/`limits` fields list tafsirs consulted and not consulted). Written in the Claude session (the in-app AI has no tafsir access) and loaded with ArtifactData; flagged `ai` until he presses "Mark as reviewed". Only 16 (an-Naḥl) and 17 (al-Isrāʾ) exist so far, English only. Shown in the **Ruku** tab (editor only; surah picker, ● = analysed; clickable contents list at the top jumps to each section and each rukūʿ, "↑ Contents" returns).

**settings/categories** — `{"list":[{"id","name":{"en"},"order"}]}`. Current ids:

| id | name |
|---|---|
| `csciobj` | Scientific Objections |
| `cscimir` | Scientific Miracles |
| `caltcom` | Alternative Commentary |
| `cconcept` | Concept |

Always read a document's `version` and pass `if_version` when changing an existing one.

## 4. Article format (body markdown)

`## Section`, `### Sub-section` (build the contents list) · `>> ` Qur'an/Arabic quotation line (Qur'an script, RTL) · `> ` quote · `- ` / `1. ` lists · `---` · `**bold**` `*italic*` `[text](url)` · footnotes `[^1]` + `[^1]: …` · references like 2:255 become links.
House style for a quoted ayah: the `>> ` Arabic line, blank line, then one italic translation line ending with the citation:
`*“…”* (Sūrat al-Baqarah 2:57 · trans. Sahih International)`.
Write-ups over ~900 characters (or with sections/footnotes) open as full article pages: `#n-<id>`, `#l-<id>`, `#w-<id>`.

## 5. Workflows

### A. "Add this document as a note at x:y, category …"
1. Copy the .docx to the scratchpad. `python3 tools/docx_to_note.py in.docx out.md` (prints TITLE and SUBTITLE).
2. Read the whole output. Remove production notes (fonts, "check before publication", transcript remarks) and any lecture framing; tell him what you removed.
3. `python3 tools/verify_quotes.py out.md`. Every Qur'an line must be OK (a stray tatweel or alif spelling is not a real difference; the script already ignores those). Check hadith/tafsir lines with the tools.
4. Build the note JSON (shape above; `src:"en"`, other languages empty, `ai:{}`), save with ArtifactData `set` on `notes/<readable-id>`.
5. Report: title, summary, category, tags, the verification result, anything you changed. If the article is mostly about a different ayah than the one he named, mention it (he usually wants the ayah the article is about).

### B. "Publish" / "publish the latest"
1. Export all collections (add `chunks` and `vocab`) (ArtifactData `list`, `query {"limit":1000}`, `out_dir` = scratchpad/export) — notes, lessons, words, translations, irab, settings, chunks.
2. Compare with the current `data/content.json` (see rule in section 2).
3. `python3 tools/make_content.py <export dir>` and, if `tools/app.html` changed, `python3 tools/build_site.py`.
4. Commit and push. Pages deploys in about 1–3 minutes.
5. Check it is live: WebFetch caches by URL, so fetch an odd path such as `https://ayah-by-ayah.github.io/data//content.json` and compare `exportedAt`. (curl from the shell to github.io is blocked by the proxy.)

### C. Changing the app
1. Edit `tools/app.html`.
2. Test locally: `python3 tools/build_site.py`, put a `data/content.json` next to it, serve the folder with a server that sends `charset=utf-8` (python's plain http.server does not, and the page then looks garbled), and drive it with Playwright (Chromium is preinstalled; `NODE_PATH=$(npm root -g)`). To test editor features, inject a fake `window.claude` with `addInitScript` (`use(n)` returning a stub db, `user.canEdit()`→true, and a `sample()` stub).
3. Publish to the artifact: Artifact tool, `file_path` = `tools/app.html`, `url` = the artifact URL. Other published files (data files) are kept; pass new or changed ones in `files`. Capabilities are carried forward (db with rule read:view / write:admin, user, sample, downloads, and since 19 Dec 2026 mcp: Google Sheets get_values/update_values/append_values for phone sync) — don't pass `capabilities`. The live artifact page is `tools/app.html` wrapped in a small `<!doctype html><head>…</head><body>` shell plus a `claude:search` meta; keep that wrapper when republishing (publish_files with `index.html`).
4. Commit `tools/app.html` (and the rebuilt `index.html` only when he asks to publish).

## 6. Tools

| Script | Does |
|---|---|
| `tools/build_site.py` | `tools/app.html` → `index.html` (public wrapper with meta tags). |
| `tools/make_content.py <export>` | DB export → `data/content.json`. |
| `tools/docx_to_note.py in.docx out.md` | Word article → article markdown. |
| `tools/verify_quotes.py file.md` | Checks every `>> ` Qur'an line against `quran.json`. |
| `tools/build_conc.py` | Rebuilds `conc.json` from `grammar/`. |
| `tools/build_forms.py <arramooz.sqlite> <dir>` + `tools/merge_forms.py <dir> <verb batches dir>` | Word-forms table `forms.json` (nouns: singular/plurals with ● occurs-in-Qur'an; verbs: māḍī/muḍāriʿ/amr/maṣdar). Sources in `tools/forms_src/`, licence note `NOTICE-forms.md` (Arramooz = GPL-3). Verb paradigms are AI-completed, unreviewed. |
| `tools/build_translations.py taisir.db urd.json` | Rebuilds `tr-bn.json`, `tr-ur.json` (sources listed in the script). |
| `tools/build_pages.py` | Validates `tools/pages15_src.txt` (610 pages of the 15-line IndoPak mushaf, from QUL mushaf layout 6) against `quran.json` (gap-free, 1:1 to 114:6) and rewrites the `PAGE15` block (between `/*PAGE15-START*/` and `/*PAGE15-END*/`) in `tools/app.html`. |
| `tools/build_offline.py <export dir> [out.html]` | DB export + data files + app → one offline html (workflow D). `tools/offline_shim.js` is its runtime. |

## 7. Features (so you know what already exists)

Surah reader (IndoPak/Madani, font size, full screen) · revised translation per ayah with "compare with original" · translation language switch (English / বাংলা Taisirul / اردو Maududi) separate from the write-up language switch · Notes (category required, dropdown filter, tags, search) · Lessons (ayah ranges) · Word analysis (pick a word; whole-Qur'an occurrence list by lemma or root with forms and Makki/Madani counts; "Analyse usage with AI"; "Ask something specific" box) · grammar panel (morphology, tap any word of an ayah in the surah reader → flash card (meaning, root, lemma, Forms: singular/plurals or māḍī/muḍāriʿ/amr/maṣdar from `forms.json`; close by tapping the word, Esc, or "Back to the ayah"; "Full grammar" opens the grammar panel), sentence structure from the treebank, automatic traditional iʿrāb, his own iʿrāb in four languages) · article pages with contents list and footnotes · Share (link + ready text) · one-click "Back to …" after following an ayah link · AI drafting of the other three languages (uses the chosen translation of every ayah the piece mentions; never invents a title when his is empty) · per-surah vocabulary tables (Ism / Fi'l, ayah-range filter, trial: 97) · rukūʿ markers in the surah reader (click a marker → list of all rukūʿ of the surah, tap to jump; 558 rukūʿ, data embedded in app.html as `RUKU`; Indo-Pak division; from quran-meta, with surahs 28 and 31 corrected to quran.ai metadata) · private Q&A (tab + "Q&A" button on every ayah in the editor: question, AI draft, follow-ups, four-language tabs with AI drafting of the other languages, edit, save as final; AI is the in-app one, no web/tafsir lookup; not on the public site) · short commentary per ayah (box under the ayah, "Add/Edit commentary" button in the editor with four-language tabs and AI drafting, Commentary tab with search; public once published) · private research topics (Research tab, editor only: add from any ayah with the "Research" button or in the tab, optional ayah list/ranges, status Open/In progress/Done, tags, search by text or ayah, grouped by ayah; never published) · backup download (includes commentary and research) · **Learn tab** (Ism / Fiʿl study tables for all 114 surahs, From/To ayah dropdowns, tables read right to left; data = generated `learn/<s>.json` files built by `tools/build_learn.py` from `tools/learn_src/` (inventory from grammar + forms.json, hand-written verb meanings `verb_meanings.json`, noun meanings `noun_fixes.txt`, rows for nouns missing from forms.json `missing_rows.txt`, rule-built ism fāʿil/mafʿūl `participles.py`); everything is an unreviewed draft; a `vocab/<s>` document in the database overrides the generated file, and "Mark as reviewed" saves a copy of the generated table into the database). · **Exercise tab** (fill-the-blank MCQs, translation of the missing word highlighted yellow, instant feedback, score at the end, blanks change each attempt; scores are not saved; data `exercise/<s>.json` built by `tools/build_exercise.py`; options are word references `s:a:i` so they show in the reader's chosen script; question flag `m:1` = ayah whose IndoPak tokens don't align with Madani, so the whole question is shown in Madani). **All 114 surahs**: surah 97 is hand-written (`tools/exercise_src/spec97.py`, 4 sets per ayah); **surah 2 is hand-curated** (`spec2_01..15.py`: blank word and English highlight chosen by hand for 285 ayahs, ayah 1 skipped; wrong options are hand-written only in places, otherwise auto-filled by `auto.auto_fill` with same-form Qur'an words, unreviewed); the rest are **auto-generated, unreviewed drafts** by `tools/exercise_src/auto.py` (up to 4 blanks per ayah, distractors = real Qur'an words with the same grammatical signature, different root/lemma/meaning, similar length). Known weaknesses: loose distractors, imprecise highlights, rare synonyms; ~214 very short ayahs have no questions. A hand spec `spec<s>.py` overrides the generator for that surah. **Since 2026-12-18 the Exercise tab is the Arabic Library set on a chosen ayah range** (word list, flashcards, meaning quiz, match, fill the blank, forms, spell, range test, write-it; module `X`/`xDraw` in app.html, progress in localStorage `aba.x.*`). The word list takes nouns and verbs from `learn/<s>.json` and every other word (particles, pronouns, names, missed nouns) from `grammar/<s>.json` (`xRest`). Fill the blank joins an ayah's questions into one question with up to 5 gaps for long ayahs (`xFillQs`, `xGapN`). **Unfamiliar words**: the reader marks a word from its word card ("Mark as unfamiliar") or with ☆ in the word list; kept per lemma on the device in localStorage `aba.umark` (not in the phone sync yet); highlighted in the reader; `xWeighted` puts marked words first (up to 6 in 10) and fill the blank asks their gaps first.

· **Categories (28 Oct 2026, private):** "Categories" button on every ayah in the editor (`openKW`/`drawKW`/`kwAct` in app.html): he types a category (e.g. Riba); **Suggest related search words (AI)** asks the in-app AI for synonyms, near-synonyms, the underlying concept and key subjects in English, Arabic, Bangla and Urdu (≤12 English, ≤6 each other language, `kwSuggest`/`kwParse`), shown as ticked chips he can untick before adding; terms the AI added are shown with a dashed outline; saved to `keywords/<s>-<a>` (empty list deletes the doc). The terms appear as chips under the ayah (editor only; tap = search that term). **Search** has a "Your categories" section (`kwMatch`: exact, prefix, substring on normalised text, so harakat and alef forms do not matter) and, with an empty search box, an index of all categories with counts (`kwIndexHTML`). Included in the backup download and the offline sync (`SYNC_COLS`). The AI call has no web or tafsir access: suggestions are search aids, not claims.
· **Morphology + Flags (13 Nov 2026):** "Morphology" button on every ayah (public) and on the word flash card; modal with word chips (● = written analysis), the automatic corpus analysis (segments, root, lemma, forms) and the written analysis (editor: 4-language tabs, Save/Delete, "Mark as reviewed"). "⚑ Flag" on the flash card and inside the Morphology modal (editor only) saves to `flags/`; "⚑ Flags (n)" button in the top bar lists/finishes/deletes them. "Move morphology Q&As to Morphology" button (editor, top bar) lists Q&As with no follow-ups that either have a picked word (`fit`) or whose question mentions morphology/ṣarf and names exactly one Arabic word of the ayah (matched by `mpWordFromQ`); ones it cannot match are shown as "not moved", then on confirm: archives to `qa_moved`, writes `morph/…` (the "To verify before saving" section is stripped, every language marked unreviewed), deletes the Q&A. Code: `mp*`/`flag*` functions before the Categories section in app.html.
· **Page numbers (24 Oct 2026, 15-line IndoPak, 610 pages)** in the surah reader: a dashed "Page N" divider before the first ayah of each page, a small "p. N" under every ayah number, the page range in the surah header ("pages 50–76"), the page in the sticky strip, a **Go to page** box (1–610) and a **Show page numbers** checkbox (browser setting `aba.pg`, on by default). Pages break only at ayah ends in this layout, so every ayah belongs to exactly one page (data `PAGE15` in app.html: `PAGE15[s] = [[first ayah on a page, page], …]`; helpers `pageOf`, `pageStartAt`, `pageFirstAyah`, `pageBand`). Not shown when "Only ayahs with marks" is on (dividers only). Source: https://qul.tarteel.ai/mushaf_layouts/6 (Qudratullah). · **Last-read bookmark** (icon under each ayah number; one bookmark, kept in the browser's localStorage `aba.bm`; "Continue reading" card on Surahs, "Last read" button in the surah toolbar) · **Move to…** (button in the note/lesson/word/Q&A/research/commentary editors: converts the item to another kind via `moveSource`/`mvDo`; keeps title/summary/body/tags/ayahs, first ayah = main, rest become `also`; a note needs a category, a word analysis a word, a Q&A takes title→question and text→answer, research keeps one language, commentary gets the title as a bold first line; warns when it changes public ↔ private; "Keep the original" copies instead) · **Also tag these ayahs** field in the note, word and Q&A editors · **Find other ayahs to tag (AI)** button under that field in the note and word editors (added 24 Oct 2026; `tagFind`/`tagPanel`/`tagAdd` in app.html): lists the ayahs the text already cites plus up to 15 AI suggestions (for a word analysis the AI also gets the lemma's occurrence list from `conc.json`), drops invalid refs and ones already tagged, shows each with its Arabic and translation and a one-line reason, and adds the ticked ones to the field; he still saves. Without AI it lists only the cited ayahs. Q&A editor not included yet. · **Q&A improvements (24 Oct 2026):** the Q&A editor has a **Write / Preview** switch on the answer (renders the article with its contents list, like the word/note editor; switches back to Write when the AI starts writing); the Q&A tab has an **Index** at the top (questions grouped by surah, each line jumps to its card; surah headings and every card have "↑ Index"; answers with 2+ headings get a collapsible "Contents of this answer"). · **Minimize / Close / Save at top and bottom** of the Q&A, commentary and note/word/lesson editors (`winBtns()` in app.html); confirmations and errors, which sit near the bottom, are scrolled into view when they appear (`modalWatch`).

Ideas discussed but **not built yet**: image upload in notes (planned: upload button, compressed images in the artifact's file storage, copied to the repo on publish, captions translated, images extracted from .docx).

## 8. Content snapshot (2 Oct 2026)

Notes: `did-god-take-a-promise-from-our-souls` (7:172, Alternative Commentary), `between-the-backbone-and-the-ribs` (86:7, Scientific Objections), `manna-and-salwa` (2:61, Alternative Commentary; includes Bukhārī 4478 / Muslim 2049d on truffles), `the-basmala-a-comprehensive-study-for-the-seeker` (1:1, Concept; the former 5-part Basmala series merged into one article, 4 languages, bn/ur/ar AI drafts unreviewed; the per-part "Part N of 5" navigation lines were removed), `itmam-al-hujjah-and-divine-punishment` (2:7, Concept; from his Urdu paper "اتمامِ حجت اور عذابِ الٰہی", English + Bangla + Urdu, bn/ur AI-drafted unreviewed; Urdu transcribed from his pages, to be compared with his original). **A single database document is limited to about 256 KB**, so long write-ups are stored in pieces (`chunks` collection, see §3) and appear as one article; never split an article into parts. Word analyses: 2:2 لِّلْمُتَّقِينَ, 86:6 مَّآءٍ, 86:6 دَافِقٍ (English only). (24 Oct 2026: the ذُرِّيَّة analysis at 3:38, `words/muu4fo7bbtgu0`, was rewritten short and conclusive in four languages, bn/ur/ar AI-drafted unreviewed; old version backed up in the Project as `claude/backup-old-dhurriyya-word.md`. Note `why-was-zakariyya-astonished` at 19:8, Concept, English only, also tagged 3:37–41, 19:2–11, 21:89–90.) No lessons, translation revisions or iʿrāb yet.

### D. Offline edition (built 11 Oct 2026)
One self-contained file, `ayah-by-ayah-offline.html` (~9 MB; not committed, rebuilt on request). It embeds the editor (`tools/app.html`), `tools/offline_shim.js` (local stand-in for `window.claude`: db, user, downloads; no AI offline), the Qur'an text, IndoPak font, Bangla/Urdu translations, grammar, treebank, conc and forms, and a **snapshot of the whole database** (including private qa and research). Edits live in the browser's IndexedDB; the page's "Offline · N unsynced changes" button downloads a **sync file** (`ayah-by-ayah-offline-sync` JSON: per document `path`, `op` set/delete, `doc`, `baseHash`, `baseUpdatedAt`).
- **Build:** export every collection with ArtifactData (`query {"limit":1000}`, `out_dir` = one folder; collections notes, words, chunks, lessons, translations, irab, vocab, qa, commentary, research, settings), then `python3 tools/build_offline.py <export dir> <out.html>`. Rebuild whenever he asks for a fresh offline file (after publishing, or after importing a sync file).
- **Sync back:** the artifact has an admin-only **Import offline changes** button (`syncPicked`/`syncApply` in app.html). It compares each document with the platform using a stable hash; unchanged online → applied, already identical → skipped, changed online too → conflict, skipped unless he ticks it (a backup of the platform version is downloaded first). Chunk docs are written before their notes. He then presses "clear this list" in the offline file, or just opens a freshly built file (unsynced edits are kept across builds).
- Can also apply a sync file by hand with ArtifactData if he sends it here (check the same conflict rule).
- Offline limits: Google fonts (IBM Plex, Scheherazade…) are not embedded, so non-Arabic UI text falls back to system fonts; IndoPak font is embedded.

## Phone sync (19 Dec 2026)
His phone app is the public site installed on Android. The **last-read bookmark** and **word flags** sync between the phone and the editor:
- Shared store: tab **"Ayah by Ayah sync"** of his Google Sheet **"Arabic Apps Flags"** (id `1ctAy9Vt9DZ9TVrvUQPvqd4APehvLuxo48ffDPTELAJU`; the Kashf/Library flag script only uses the first tab). One row per item: `id` (`bm:last` or `f:<flag id>`) | `kind` | `updatedAt` ms | `deleted` 1/0 | `data` JSON | `device`. Newest `updatedAt` wins per item; deletions are rows with `deleted=1`.
- Editor: syncs through his **Google Sheets connector** (artifact `mcp` capability) on open, after each change, every 2 min while open, and "⇅ Phone sync" → Sync now. First use asks him to Allow Google Sheets for the page. Code: "Phone sync" section in app.html (`SY`, `syncEditor`, `syncPhone`, `syncNow`, `drawSync`, `SYNC_SCRIPT`). Flags carry `updatedAt` now; editor deletes are remembered in localStorage `aba.flagtomb` until the sheet has them.
- Phone: talks to a Google **Apps Script web app** (code = `SYNC_SCRIPT`, shown with a Copy button in the editor's "⇅ Phone sync" window), whose /exec link he pastes once in "⇅ Sync" on the phone (localStorage `aba.sync.url`; the link is the only secret, so it is never in the site's code). Syncs on open, after changes, when back online/visible and every 5 min. "⚑ Flag" on word cards and the "⚑ Flags (n)" list appear on the public site only on a device with sync set up; phone flags live in localStorage `aba.flags`.
- The Apps Script must run as an account that can edit "Arabic Apps Flags" (tanveer.spenserv@gmail.com already can).
