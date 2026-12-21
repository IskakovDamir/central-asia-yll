# Submitting the manuscript to medRxiv

This note is for Damir. It says what medRxiv asks for when a manuscript is submitted, what is ready in this folder, what only Damir can do, which risks are still open, and in which order medRxiv and any Zenodo DOI should come. The plan is to submit in January 2027, after a human expert has read the manuscript. Nothing has been submitted.

medRxiv is a free preprint server for the health sciences, run by the non-profit openRxiv. It posts complete manuscripts that have not been peer reviewed, after a screening that usually takes two to four days, and gives each one a DOI. A posted preprint stays online for good: it can be revised or marked as withdrawn, and it cannot be removed. That is why the expert reading comes first.

The rules below were read again on 2026-12-21 from medRxiv's submission guide (https://www.medrxiv.org/submit-a-manuscript), its FAQ (https://www.medrxiv.org/about/FAQ), its About page, its post on screening (https://connect.medrxiv.org/news/2022/06/13/screening_procedures) and openRxiv's pages on accountability (https://openrxiv.org/trust-signals-and-accountability/, 29 May 2026) and on AI (https://openrxiv.org/approach-to-ai/, 20 October 2026), and compared with a note on publishing rules made on 20 December 2026. They are paraphrased here. Nothing in this note is legal advice.

## What changed since 20 December 2026

None of the rules that matter for this manuscript changed. The submission guide, the FAQ and openRxiv's AI page say what the note of 20 December recorded, and openRxiv has published no newer policy post. A few points were noticed on this reading for the first time:

- The FAQ asks authors to avoid causal language unless a causal method justifies it, and says papers with such language may be declined. The manuscript is descriptive and should keep its wording that way.
- Only one subject category can be chosen.
- medRxiv's volunteer screeners ask whether a submission is health research with methods and data, and a submission that does not look clinical can be escalated for discussion.
- Funding is entered in its own field with an identifier of the funding organisation, and it can be added after posting.
- Preprint pages seen on this reading appeared to show the corresponding author's email address next to the words "For correspondence". No copy of such a page was saved, so this should be checked on a current preprint before the address is chosen; if it holds, the address entered as corresponding will be public on medRxiv, whatever the PDF says.
- openRxiv's roadmap of 5 November 2026 plans a new submission portal for mid-2027, so a January submission goes through the current system.
- New preprints carry DOIs that start with 10.64898 (seen in medRxiv's own API), while the guide's examples still show 10.1101.

## What medRxiv asks at submission

The forms after the login page were not opened, so the order and the exact questions of the forms are not known. The list follows the guide and the FAQ.

| What medRxiv asks | What to give | Where it stands |
| --- | --- | --- |
| An account at https://submit.medrxiv.org, with an email address or an ORCID login | Created by Damir | Damir only |
| A single PDF with the text, tables and figures; LaTeX must be turned into PDF first | `manuscript.pdf`, built for upload by `uv run --with pypandoc_binary==1.17 python scripts/build_paper.py --final`, which leaves out the draft notice and the date of the draft, refuses to build while a bracketed note for the author is left in the text or the abstract has more than 300 words, and records the mode in `build.json` | Ready once the text is final |
| Title, author names, affiliations and the abstract on the title page | Title page of `manuscript.pdf` | Affiliation open (see the risks below); the final build leaves out "Draft for submission to medRxiv", since medRxiv stamps every PDF as not peer reviewed |
| Article type | A research article with new data: the YLL tables are computed in this study | Ready |
| One subject category | See "Subject category" below | Damir chooses |
| Consent of all authors | Damir is the only author | Damir confirms in the form |
| A licence for reuse: CC BY, CC BY-NC, CC BY-ND, CC BY-NC-ND, CC0, or no reuse without permission | See "Licence" below | Damir chooses |
| Funding, with an explicit statement of whether any third party paid for or provided services for any part of the work | Declarations, "Funding" | Damir confirms the text |
| Competing interests, including any payment or service from a third party in the past 36 months that could be seen to influence the work | Declarations, "Competing interests" | Damir confirms the text |
| A declaration that ethical guidelines were followed and any approvals obtained; a statement of ethical oversight is needed for human data unless the data are already openly available | Declarations, "Ethics" | Ready |
| Clinical trial registration | Not applicable | Ready |
| A statement on the availability of all data, with links | Declarations, "Data availability" | Ready once the repository tag is fixed |
| Use of generative AI described in the manuscript; AI cannot be an author | Declarations, "Use of AI" | The first paragraph is the README's statement; the second says that Claude Code drafted the manuscript, found and checked the references the write-up did not cite, and that separate Claude agents reviewed the draft. Damir completes the bracketed note (which sections he rewrote, and that he read every reference), and the sentence on the human expert changes after the expert has read it |
| Supplementary files, optional | The GATHER checklist (`REPORTING_CHECKLIST.md`, as a PDF) if wanted, since medRxiv asks for no checklist and journals often do; the tables are better linked than uploaded | Optional |

**Subject category.** Epidemiology, with Public and Global Health as the alternative. medRxiv says its categories are for sorting feeds and form no formal ontology, so either is acceptable. A scan of medRxiv's API on 2026-12-21, whose output was kept only in a scratch folder of the drafting session and was not saved in the repository, counted 5,578 new preprints posted from 1 September to 20 December 2026 and 11 whose titles use terms such as cause of death, cause-specific mortality, death registration, burden of disease or years of life lost: 7 were in Epidemiology, among them a study of the completeness of death recording, 1 in Public and Global Health and 3 in clinical categories. The sample is small, the counts cannot be checked from a saved file, and the choice is Damir's.

**Licence.** The text is Damir's, and the figures and tables are derived from data under other terms: WHO's Mortality Database may not be used for commercial purposes, the tables and figure derived from GBD carry IHME's line "Used with permission. All rights reserved." under a non-commercial agreement, and WHO/Europe's database is under CC BY-NC-SA 3.0 IGO, the licence to which its data gateway points (the data set's own page names none). medRxiv offers no share-alike licence, so neither choice below meets share-alike for adapted material, and Figure 4 and Table 8 keep WHO/Europe's terms whatever licence the preprint carries. CC BY-NC-ND 4.0 keeps every reuse non-commercial and unaltered, and is the cautious choice. CC BY-NC allows adaptations and still excludes commercial use. CC BY and CC0 would allow commercial reuse of figures drawn from WHO and IHME data and should be avoided.

**Correspondence.** The PDF sends readers to the repository's issue tracker (https://github.com/IskakovDamir/central-asia-yll/issues) and gives no email address, and no file of this repository holds one. The medRxiv account still needs an address, and medRxiv shows the corresponding author's address on the preprint page, so Damir should choose an address he is willing to have public.

## The declarations

The Declarations section of the manuscript holds these statements: ethics, consent, the analysis plan and its dated amendments, data availability, code availability, funding, competing interests, the use of AI (in the words of the README's section "How AI was used"), author contributions in CRediT terms, the reporting guideline, and the acknowledgements and source lines that the data terms require (WHO's credit and disclaimer, IHME's line under every table or figure derived from GBD, and no implied endorsement by WHO, the UN or IHME). medRxiv's form asks for several of them again, and the same text can be pasted.

## What is ready in this folder

- `manuscript.template.md` is the text with a placeholder for every result, and `manuscript.md` is the rendered text. `scripts/render_writeup.py` fills the placeholders from `data/derived/` and fails if a number or a counted claim disagrees with the tables.
- `references.bib` holds the references, each with a DOI or a link.
- `manuscript.pdf` is the file to upload. `scripts/build_paper.py` builds it with pandoc and tectonic, and `build.json` records the hash of every input and of the PDF, so that `scripts/build_paper.py --check` fails if the PDF is older than its text.
- `REPORTING_CHECKLIST.md` maps every item of the GATHER guideline to the section that meets it, and says which items are not met and why.
- This file.

## What only Damir can do

1. Create the medRxiv account. An ORCID iD is optional and free. openRxiv shows ORCID iDs on preprints and says every author must be a verifiable person, and it also says that an ORCID iD is not yet a verification of identity.
2. Choose the email address for the account and for correspondence, knowing that medRxiv shows it on the preprint page.
3. Decide the affiliation (see the risks below).
4. Confirm the funding and competing interests statements. Two things only Damir knows: who paid for the AI tools and any computing used for the work (if anyone other than Damir provided them free or paid for them, that is a service from a third party and belongs in the funding statement), and whether any paid work in the past 36 months could be seen as related to the work (for example work on AI agent tools or on health data).
5. Confirm the CRediT roles in the Declarations.
6. Find a human expert who reads the manuscript, and decide with them whether and how they are thanked. Name them only with their consent, and describe what they did as a reading of the draft. Then change every sentence that says no human expert has reviewed the work, at the same time, so that the texts stay true together. On 2026-12-21 they are in `paper/manuscript.template.md` (sections "Analyses added after the results", "Limitations" and "Use of AI"), `paper/README.md`, `paper/REPORTING_CHECKLIST.md` (the last section), `README.md` (the paragraph under the first heading and "How AI was used") and `writeup/WRITEUP.template.md` (the first paragraph and "Limitations"), from which `WRITEUP.md` and `paper/manuscript.md` are rendered. `grep -rn -i "human expert" --include=*.md .` lists them; the sentence in amendment 8 of `ANALYSIS_PLAN.md` is a dated record and stays. The second paragraph of "Use of AI" in the manuscript says only that separate Claude agents reviewed the draft on 21 December 2026; a sentence on when the expert read it is added there once the reading has happened.
7. Read the whole manuscript, and above all the Discussion and the conclusions, rewrite what does not say what Damir thinks, and open every reference. openRxiv says it may decline work with many fabricated references or with discussion and conclusions that are entirely AI-generated, and the AI statement says that Claude Code drafted the text, so the human part of the interpretation has to be real. Then fill in the bracketed note in "Use of AI". Every reference was checked by an AI agent against its DOI record or page, and the content cited from each was checked against its abstract or full text, with two exceptions that need Damir's own reading: Anderson and Silver (1986) and Velkoff and Miller (1995) have no abstract online, and they are cited for what Guillot and colleagues (2013) report of them. The year of the GBD 2023 Results reference (2024) follows `docs/gbd-request.md` and should be compared with the citation file in IHME's export. The references added after the AI reviews of 2026-12-21 (Anderson and Silver, Velkoff and Miller, Guillot and colleagues in PLoS ONE, Becker and Urzhumova, O'Brien, Karlinsky and Kobak, Karlinsky, the UN's methodology report, WHO's guidelines on coding COVID-19 and WHO's documentation of the Mortality Database) are the ones least read so far.
8. Choose the subject category and the licence.
9. Tag the commit of the repository that the manuscript describes (for example `v1.0-medrxiv`), push the tag, and put that tag in the data availability statement, so that readers find the exact tables and code. The manuscript sends readers to `WRITEUP.md`, so before the tag the write-up should no longer contradict it. On 2026-12-21 `writeup/WRITEUP.template.md`, `writeup/SUMMARY.ru.template.md` and the write-up's caveats in `table_results()` of `src/cayll/writeup.py` still say that the gap to the Region widened in Kyrgyzstan and Uzbekistan, describe Kyrgyzstan's registration as "below the completeness rule and falling", read Uzbekistan's deaths under I11 as deaths that would earlier have been certified as ischaemic heart disease, and cite the NCHS for the note that excludes B34.2 from U07.1, where the manuscript has since changed or dropped each of these.
10. Submit, and answer medRxiv's screeners if they write.

## Open risks

### Affiliation

openRxiv wrote on 29 May 2026 that it requires authors to give an affiliation, so that there is an organisation responsible for ethical oversight to which it can refer allegations of misconduct, and its AI page of 20 October 2026 says every author must be a verifiable person affiliated with an organisation. The submission guide asks only for affiliations on the title page, and the FAQ says nothing more. In practice, a scan of medRxiv's API on 20 December 2026 found that 2 of the 2,986 new preprints posted from 21 October to 20 December 2026 had a corresponding author listed as "Independent Researcher", both posted after the October page and both with co-authors, and none of the 55 single-author preprints in that period was by an independent researcher.

The honest options are an organisation Damir really belongs to, if the work fits his role there and the organisation agrees to be named, or "Independent researcher, Almaty, Kazakhstan" with the risk that screening declines it. A co-author must have contributed to the work, so adding one only to gain an affiliation is ruled out. If medRxiv declines, openRxiv says authors can appeal, and a journal submission remains possible, since nothing will have been posted.

### Simple analyses of public data

The FAQ says that simple automated or computational analyses of public data, database searches and formulaic analyses are generally not sufficient, and that studies limited to presenting public data with straightforward correlations or extrapolations are generally not sufficient either. This study is built on public data, so the manuscript has to read as a research paper with a question, full methods and results.

Part of what it reports on Kazakhstan has been published before. The OECD described both of Kazakhstan's steps in 2018, and Aimyshev and colleagues described the rise of G93 for 2014-2022 in 2025. What this study adds is a pre-specified analysis plan with dated amendments, five countries compared from 1991 to each country's latest year in the data WHO holds, the rules for completeness and two benchmarks of missing deaths, the comparison with GBD 2023 by cause, the ages at which Kazakhstan's counts move in the two steps, Uzbekistan's deaths under B34.2, three sensitivity analyses fixed in advance, and a repository from which every table can be rebuilt from the source files. The Introduction and the Abstract should lead with these, and with what the registers can and cannot show. The FAQ also says that a complete re-analysis of published data may be appropriate, which supports this reading, and medRxiv decides case by case.

### Text already online

`WRITEUP.md` has been public on GitHub since December 2026, and much of the manuscript follows it. medRxiv's screening includes an automated check for material that has already appeared online, and it does not post manuscripts that are already on another preprint server or in a journal. GitHub is neither, so the rule should not apply. This is an inference. The Data availability statement says that the repository holds an earlier write-up of the same analysis, and Damir can say the same to medRxiv's staff if the form has a field for remarks.

### Ethics

The data are aggregate and openly available, which is the case in which medRxiv needs no statement of ethical oversight. One detail could be questioned: IHME's GBD Results Tool needs a free account and acceptance of IHME's agreement, and the FAQ lists controlled-access datasets among the cases that need ethical oversight. GBD's estimates are modelled aggregates that any registered user can download, which is a different thing from a controlled-access dataset of individuals, and Damir can explain this if screeners ask.

### Holidays

medRxiv says screening takes longer over weekends and holidays, and that no posting date can be requested. A submission after the first days of January avoids the holiday period.

## Order of medRxiv and Zenodo

medRxiv comes first. Zenodo also hosts preprints, and an archive of this repository made by Zenodo's GitHub integration would contain `WRITEUP.md` and this folder with the manuscript, so a Zenodo record made before the submission could count as the same text posted elsewhere. This is an inference from the rule on other preprint servers, and it is enough reason to wait.

1. Until medRxiv has posted the preprint, do not switch on the Zenodo integration for this repository and do not publish a GitHub release (a tag without a release is fine).
2. When the preprint is online, add its DOI to the README and to `CITATION.cff`.
3. Then switch on the Zenodo integration and publish a release. The Zenodo record covers the code and the derived data, and it should name the medRxiv DOI as a related work. Zenodo reads `CITATION.cff` for its metadata, and a `.zenodo.json` file, if one were added, would replace it entirely.
4. Post the manuscript on no other preprint server, arXiv included.

After posting, medRxiv's Author Area offers a direct transfer to partner journals. The list on the submission guide includes BMJ Global Health, BMJ Open, BMJ Public Health, Frontiers in Public Health, the Journal of Epidemiology & Community Health and PLOS Global Public Health.
