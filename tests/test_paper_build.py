"""The PDF of the manuscript and the files it is built from (scripts/build_paper.py, paper/build.json).

None of these tests needs pandoc or tectonic: they compare the SHA-256 that the last build recorded with the files as
they are now, so CI fails when the Markdown, the .bib, the header, the filter, the build script or a figure changed
after the PDF was built. They also check the length of the abstract and what stops the build of the PDF to upload.
"""

import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

from cayll import writeup

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("build_paper", ROOT / "scripts" / "build_paper.py")
assert _spec and _spec.loader
build_paper = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build_paper)


def test_the_pdf_was_built_from_the_current_inputs():
    if not build_paper.RECORD.exists():
        pytest.skip("paper/build.json does not exist yet: the PDF has not been built")
    problems = build_paper.stale()
    assert problems == [], f"the PDF is out of date ({problems}); run: {build_paper.COMMAND}"


def test_the_record_names_the_tools_of_the_build():
    if not build_paper.RECORD.exists():
        pytest.skip("paper/build.json does not exist yet: the PDF has not been built")
    tools = json.loads(build_paper.RECORD.read_text())["tools"]
    assert tools["pandoc"] and tools["tectonic"]


def test_no_email_address_is_in_the_files_of_the_manuscript():
    files = [build_paper.MANUSCRIPT, build_paper.BIB, writeup.DOCUMENTS["paper"].template]
    assert build_paper.emails(*files) == []


def test_the_figures_are_found_as_the_filter_finds_them():
    text = (
        "![Completeness](../figures/fig1_completeness.png)\n\n"
        "![Shares [ICD-10]](figures/fig2_ill_defined.png){#fig:ill}\n\n"
        "![Again](../figures/fig1_completeness.png) and `![code](figures/none.png)`"
    )
    assert build_paper.figures(text) == [
        ROOT / "figures" / "fig1_completeness.png",
        ROOT / "figures" / "fig2_ill_defined.png",
    ]


def test_an_email_address_is_found_and_a_citation_is_not():
    text = "Write to someone@example.org, see [@aimyshev2025; @oecd2018, p. 12]."
    assert build_paper.EMAIL.findall(text) == ["someone@example.org"]


def _fake_paper(tmp_path, monkeypatch):
    """A repository with one figure and a PDF recorded as built from the files as they are."""
    paper, figures, scripts = tmp_path / "paper", tmp_path / "figures", tmp_path / "scripts"
    paper.mkdir()
    figures.mkdir()
    scripts.mkdir()
    places = {"ROOT": tmp_path, "PAPER": paper, "MANUSCRIPT": paper / "manuscript.md", "BIB": paper / "references.bib",
              "HEADER": paper / "header.tex", "FILTER": paper / "filter.lua", "PDF": paper / "manuscript.pdf",
              "RECORD": paper / "build.json", "SCRIPT": scripts / "build_paper.py"}  # fmt: skip
    for key, value in places.items():
        monkeypatch.setattr(build_paper, key, value)
    (paper / "manuscript.md").write_text("Text.\n\n![A figure](../figures/fig1.png)\n")
    (paper / "header.tex").write_text("% header\n")
    (paper / "filter.lua").write_text("-- filter\n")
    (scripts / "build_paper.py").write_text("PANDOC_OPTIONS = ['--fontsize=11pt']\n")
    (paper / "manuscript.pdf").write_bytes(b"%PDF")
    (figures / "fig1.png").write_bytes(b"png")
    record = {
        "inputs": build_paper.inputs(),
        "output": {"paper/manuscript.pdf": hashlib.sha256(b"%PDF").hexdigest()},
        "tools": {"pandoc": "3.9", "tectonic": "0.17.0"},
    }
    (paper / "build.json").write_text(json.dumps(record))
    return tmp_path


def test_a_record_of_the_current_files_is_not_stale(tmp_path, monkeypatch):
    _fake_paper(tmp_path, monkeypatch)
    assert build_paper.stale() == []


def test_a_changed_figure_a_new_bib_and_a_replaced_pdf_make_the_record_stale(tmp_path, monkeypatch):
    root = _fake_paper(tmp_path, monkeypatch)
    (root / "figures" / "fig1.png").write_bytes(b"another png")
    (root / "paper" / "references.bib").write_text("@book{key2025, title = {T}}\n")
    (root / "paper" / "manuscript.pdf").write_bytes(b"%PDF edited by hand")
    assert build_paper.stale() == [
        "paper/references.bib: a new input since the PDF was built",
        "figures/fig1.png: changed since the PDF was built",
        "paper/manuscript.pdf: differs from the PDF that the build recorded",
    ]


def test_a_changed_option_of_the_build_makes_the_record_stale(tmp_path, monkeypatch):
    root = _fake_paper(tmp_path, monkeypatch)
    (root / "scripts" / "build_paper.py").write_text("PANDOC_OPTIONS = ['--fontsize=12pt']\n")
    assert build_paper.stale() == ["scripts/build_paper.py: changed since the PDF was built"]


def test_the_build_script_itself_is_an_input_of_the_pdf():
    if not build_paper.RECORD.exists():
        pytest.skip("paper/build.json does not exist yet: the PDF has not been built")
    assert "scripts/build_paper.py" in json.loads(build_paper.RECORD.read_text())["inputs"]


def test_the_abstract_of_the_manuscript_is_short_enough():
    words = build_paper.abstract_words(build_paper.MANUSCRIPT.read_text())
    assert 100 < words <= build_paper.ABSTRACT_WORDS


def test_notes_for_the_author_and_a_long_abstract_stop_the_final_build():
    text = (
        "# Abstract\n\n**Background.** Short.\n\n**Keywords:** none\n\n"
        "## Funding\n\n[To be completed by the author before submission.]\n\n"
        "Data are at the tag [the tag is fixed at submission].\n"
    )
    assert build_paper.abstract_words(text) == 2
    problems = build_paper.final_problems(text)
    assert len(problems) == 2 and all(p.startswith("a note for the author") for p in problems)
    long = text.replace("Short.", "word " * build_paper.ABSTRACT_WORDS)
    assert any("the abstract has" in p for p in build_paper.final_problems(long))


def test_the_draft_has_notes_for_the_author_that_the_final_build_would_refuse():
    # The notes are filled in at submission, and the PDF to upload is then built with --final, which records the mode
    # "final" in build.json; from then on the manuscript holds no notes and this test no longer applies.
    if not build_paper.RECORD.exists() or json.loads(build_paper.RECORD.read_text())["mode"] != "draft":
        pytest.skip("the last build of the PDF was not a draft")
    assert build_paper.final_problems(build_paper.MANUSCRIPT.read_text())


def test_the_bundle_of_tectonic_is_read_from_its_cache(tmp_path, monkeypatch):
    hashes = tmp_path / "bundles" / "hashes"
    hashes.mkdir(parents=True)
    (hashes / "https,58,,47,,47,relay.example.net,47,bundle_v1.tar").write_text("abc123\n")
    (hashes / "https,58,,47,,47,relay.example.net,47,bundle_v1.lock").write_text("1797835539\n")
    monkeypatch.setenv("TECTONIC_CACHE_DIR", str(tmp_path))
    assert build_paper.tectonic_bundle() == {"https://relay.example.net/bundle_v1.tar": "abc123"}
    monkeypatch.delenv("TECTONIC_CACHE_DIR")
    assert build_paper.tectonic_bundle() == {}


def test_a_figure_taken_out_of_the_text_makes_the_record_stale(tmp_path, monkeypatch):
    root = _fake_paper(tmp_path, monkeypatch)
    (root / "paper" / "manuscript.md").write_text("Text.\n")
    assert build_paper.stale() == [
        "figures/fig1.png: no longer an input",
        "paper/manuscript.md: changed since the PDF was built",
    ]


def test_the_manuscript_is_a_document_of_its_own_in_english():
    assert writeup.DOCUMENTS["paper"].lang == "en"
    assert writeup.DOCUMENTS["paper"].output == ROOT / "paper" / "manuscript.md"
    assert {d.lang for d in writeup.DOCUMENTS.values()} == {"en", "ru"} and "en" not in writeup.DOCUMENTS


def test_a_claim_of_the_manuscript_can_take_the_test_of_a_claim_of_the_write_up():
    english, _russian, test, where = writeup.CLAIMS[0]
    found_test, found_where = writeup.as_in_writeup(english)
    assert found_test is test and found_where.startswith(where)


def test_the_last_section_of_the_manuscript_is_checked_for_typed_numbers():
    text = "## Sources and licences of the data\n\nUnder CC BY-NC-SA 3.0 IGO, from 42 files.\n\n## Sources\n\n7 more.\n"
    assert writeup.typed_numbers(text) == ["42"]


def test_citations_web_addresses_and_labels_of_the_manuscript_are_allowed_typed_forms():
    text = (
        "As in [@aimyshev2025, p. 12; @who-ghe-2024] and @oecd2018, see <https://doi.org/10.1787/9789264289062-en>.\n"
        "![Completeness](../figures/fig1_completeness.png){#fig:completeness}\n"
        "Of the deaths, 42 were ill-defined."
    )
    assert writeup.typed_numbers(text) == ["42"]
