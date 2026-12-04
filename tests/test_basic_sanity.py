import pytest

from pytidyhtml5 import (
    AttrSortStrategy,
    LineEnding,
    OptionId,
    get_language,
    set_language,
    tidy_document,
    tidy_fragment,
)


def test_basic_sanity():
    old_lang = get_language()
    set_language("de")
    try:
        options = {
            OptionId.alt_text: "",
            OptionId.doctype: "html5",
            OptionId.drop_empty_elems: False,
            OptionId.drop_empty_paras: False,
            OptionId.fix_backslash: False,
            OptionId.force_output: True,
            OptionId.hide_comments: True,
            OptionId.html_out: True,
            OptionId.indent_attributes: False,
            OptionId.indent_cdata: False,
            OptionId.indent_content: False,
            OptionId.indent_spaces: 0,
            OptionId.join_classes: True,
            OptionId.join_styles: True,
            OptionId.mark: False,
            OptionId.merge_divs: False,
            OptionId.merge_emphasis: False,
            OptionId.merge_spans: False,
            OptionId.meta_charset: True,
            OptionId.newline: LineEnding.crlf,
            OptionId.num_entities: True,
            OptionId.quote_ampersand: True,
            OptionId.quote_marks: True,
            OptionId.quote_nbsp: True,
            OptionId.sort_attributes: AttrSortStrategy.alpha,
        }

        expected = (
            "<!DOCTYPE html>\r\n"
            "<html>\r\n"
            "<head>\r\n"
            '<meta charset="utf-8">\r\n'
            "<title></title>\r\n"
            "</head>\r\n"
            "<body>\r\n"
            "Hall&#246;chen\r\n"
            "</body>\r\n"
            "</html>\r\n",
            "Zeile 1 Spalte 1 - Warnung: fehlende <!DOCTYPE> Deklaration\n"
            "Zeile 1 Spalte 1 - Warnung: Klartext ist im Element <head> nicht erlaubt\n"
            "Zeile 1 Spalte 1 - Info: <head> bereits vermerkt\n"
            "Zeile 1 Spalte 1 - Warnung: füge implizites <body> ein\n"
            "Zeile 1 Spalte 1 - Warnung: füge fehlendes 'title' Element ein\n"
            "Zeile 1 Spalte 10 - Info: Fehlendes <meta charset=...> wurde in <head> hinzugefügt\n",
        )

        assert tidy_document("Hallöchen", options=options) == expected
    finally:
        if old_lang is not None:
            set_language(old_lang)


def test_tidy_fragment_does_not_add_document_elements():
    fragment = tidy_fragment(
        "<p>Hello</p>",
        encoding="unicode",
        quiet=True,
    )

    assert isinstance(fragment, str)
    assert fragment.startswith("<p>Hello</p>")
    assert "<html>" not in fragment
    assert "<body>" not in fragment


def test_tidy_document_accepts_utf8_bytes():
    result = tidy_document(
        "Hallöchen".encode("utf-8"),
        input_encoding="utf8",
        encoding="utf8",
        quiet=True,
    )

    assert isinstance(result, bytes)
    assert "Hallöchen".encode("utf-8") in result


def test_tidy_document_rejects_input_encoding_for_string():
    with pytest.raises(ValueError, match="Unused parameter input_encoding"):
        tidy_document(
            "<p>Hello</p>",
            input_encoding="utf8",
            quiet=True,
        )
