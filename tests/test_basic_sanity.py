from pytidyhtml5 import (
    AttrSortStrategy,
    LineEnding,
    OptionId,
    get_language,
    set_language,
    tidy_document,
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
        set_language(old_lang)
