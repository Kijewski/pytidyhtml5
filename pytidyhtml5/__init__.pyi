from enum import IntEnum
from os import PathLike
from pathlib import Path
from types import TracebackType
from typing import (
    Any,
    Callable,
    Dict,
    IO,
    Iterable,
    Iterator,
    Mapping,
    Optional,
    Tuple,
    Type,
    Union,
)

__version__: str
BUILDING_DOC: bool

__all__ = [
    "Document",
    "Node",
    "Attr",
    "Option",
    "Message",
    "MessageArg",
    "OptionId",
    "ConfigCategory",
    "OptionType",
    "TriState",
    "UseCustomTagsState",
    "LineEnding",
    "EncodingOptions",
    "DoctypeModes",
    "DupAttrModes",
    "AttrSortStrategy",
    "Uppercase",
    "NodeType",
    "TagId",
    "AttrId",
    "ReportLevel",
    "FormatParameterType",
    "Strings",
    "ParseOutcome",
    "InputSource",
    "FiledescriptorSource",
    "BufferType",
    "Buffer",
    "StringBuffer",
    "CallbackSinkArgFormat",
    "OutputSink",
    "CallbackSink",
    "FiledescriptorSink",
    "VoidSink",
    "tidy_document",
    "tidy_fragment",
    "DocumentEncoding",
    "lib_info",
    "set_language",
    "get_language",
]

class OptionId(IntEnum):
    accessibility_check_level: OptionId
    alt_text: OptionId
    anchor_as_name: OptionId
    ascii_chars: OptionId
    block_tags: OptionId
    body_only: OptionId
    break_before_br: OptionId
    css_prefix: OptionId
    char_encoding: OptionId
    coerce_end_tags: OptionId
    custom_tags: OptionId
    decorate_inferred_ul: OptionId
    doctype: OptionId
    doctype_mode: OptionId
    drop_empty_elems: OptionId
    drop_empty_paras: OptionId
    drop_prop_attrs: OptionId
    duplicate_attrs: OptionId
    emacs: OptionId
    emacs_file: OptionId
    empty_tags: OptionId
    enclose_block_text: OptionId
    enclose_body_text: OptionId
    err_file: OptionId
    escape_cdata: OptionId
    escape_scripts: OptionId
    fix_backslash: OptionId
    fix_comments: OptionId
    fix_uri: OptionId
    force_output: OptionId
    g_doc_clean: OptionId
    hide_comments: OptionId
    html_out: OptionId
    in_char_encoding: OptionId
    indent_attributes: OptionId
    indent_cdata: OptionId
    indent_content: OptionId
    indent_spaces: OptionId
    inline_tags: OptionId
    join_classes: OptionId
    join_styles: OptionId
    keep_file_times: OptionId
    keep_tabs: OptionId
    literal_attribs: OptionId
    logical_emphasis: OptionId
    lower_literals: OptionId
    make_bare: OptionId
    make_clean: OptionId
    mark: OptionId
    merge_divs: OptionId
    merge_emphasis: OptionId
    merge_spans: OptionId
    meta_charset: OptionId
    mute_reports: OptionId
    mute_show: OptionId
    ncr: OptionId
    newline: OptionId
    num_entities: OptionId
    omit_optional_tags: OptionId
    out_char_encoding: OptionId
    out_file: OptionId
    output_bom: OptionId
    p_print_tabs: OptionId
    pre_tags: OptionId
    preserve_entities: OptionId
    priority_attributes: OptionId
    punct_wrap: OptionId
    quiet: OptionId
    quote_ampersand: OptionId
    quote_marks: OptionId
    quote_nbsp: OptionId
    replace_color: OptionId
    show_errors: OptionId
    show_filename: OptionId
    show_info: OptionId
    show_markup: OptionId
    show_meta_change: OptionId
    show_warnings: OptionId
    skip_nested: OptionId
    sort_attributes: OptionId
    strict_tags_attr: OptionId
    style_tags: OptionId
    tab_size: OptionId
    unknown_option: OptionId
    upper_case_attrs: OptionId
    upper_case_tags: OptionId
    use_custom_tags: OptionId
    vert_space: OptionId
    warn_prop_attrs: OptionId
    word2000: OptionId
    wrap_asp: OptionId
    wrap_att_vals: OptionId
    wrap_jste: OptionId
    wrap_len: OptionId
    wrap_php: OptionId
    wrap_scriptlets: OptionId
    wrap_section: OptionId
    write_back: OptionId
    xhtml_out: OptionId
    xml_decl: OptionId
    xml_out: OptionId
    xml_p_is: OptionId
    xml_space: OptionId
    xml_tags: OptionId

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[OptionId]: ...

class ConfigCategory(IntEnum):
    diagnostics: ConfigCategory
    display: ConfigCategory
    document_io: ConfigCategory
    encoding: ConfigCategory
    file_io: ConfigCategory
    internal_category: ConfigCategory
    markup_cleanup: ConfigCategory
    markup_entities: ConfigCategory
    markup_repair: ConfigCategory
    markup_teach: ConfigCategory
    markup_x_form: ConfigCategory
    pretty_print: ConfigCategory
    unknown_category: ConfigCategory

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[ConfigCategory]: ...

class OptionType(IntEnum):
    boolean: OptionType
    integer: OptionType
    string: OptionType

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[OptionType]: ...

class TriState(IntEnum):
    auto: TriState
    no: TriState
    yes: TriState

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[TriState]: ...

class UseCustomTagsState(IntEnum):
    blocklevel: UseCustomTagsState
    empty: UseCustomTagsState
    inline: UseCustomTagsState
    no: UseCustomTagsState
    pre: UseCustomTagsState

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[UseCustomTagsState]: ...

class LineEnding(IntEnum):
    cr: LineEnding
    crlf: LineEnding
    lf: LineEnding

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[LineEnding]: ...

class EncodingOptions(IntEnum):
    ascii: EncodingOptions
    big5: EncodingOptions
    ibm858: EncodingOptions
    iso2022: EncodingOptions
    latin0: EncodingOptions
    latin1: EncodingOptions
    mac: EncodingOptions
    raw: EncodingOptions
    shiftjis: EncodingOptions
    utf16: EncodingOptions
    utf16be: EncodingOptions
    utf16le: EncodingOptions
    utf8: EncodingOptions
    win1252: EncodingOptions

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[EncodingOptions]: ...

class DoctypeModes(IntEnum):
    auto: DoctypeModes
    html5: DoctypeModes
    loose: DoctypeModes
    omit: DoctypeModes
    strict: DoctypeModes
    user: DoctypeModes

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[DoctypeModes]: ...

class DupAttrModes(IntEnum):
    keep_first: DupAttrModes
    keep_last: DupAttrModes

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[DupAttrModes]: ...

class AttrSortStrategy(IntEnum):
    alpha: AttrSortStrategy
    none: AttrSortStrategy

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[AttrSortStrategy]: ...

class Uppercase(IntEnum):
    no: Uppercase
    preserve: Uppercase
    yes: Uppercase

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[Uppercase]: ...

class NodeType(IntEnum):
    asp: NodeType
    cdata: NodeType
    comment: NodeType
    doc_type: NodeType
    end: NodeType
    jste: NodeType
    php: NodeType
    proc_ins: NodeType
    root: NodeType
    section: NodeType
    start: NodeType
    start_end: NodeType
    text: NodeType
    xml_decl: NodeType

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[NodeType]: ...

class TagId(IntEnum):
    a: TagId
    abbr: TagId
    acronym: TagId
    address: TagId
    align: TagId
    applet: TagId
    area: TagId
    article: TagId
    aside: TagId
    audio: TagId
    b: TagId
    base: TagId
    basefont: TagId
    bdi: TagId
    bdo: TagId
    bgsound: TagId
    big: TagId
    blink: TagId
    blockquote: TagId
    body: TagId
    br: TagId
    button: TagId
    canvas: TagId
    caption: TagId
    center: TagId
    cite: TagId
    code: TagId
    col: TagId
    colgroup: TagId
    command: TagId
    comment: TagId
    data: TagId
    datalist: TagId
    dd: TagId
    del_: TagId
    details: TagId
    dfn: TagId
    dialog: TagId
    dir: TagId
    div: TagId
    dl: TagId
    dt: TagId
    em: TagId
    embed: TagId
    fieldset: TagId
    figcaption: TagId
    figure: TagId
    font: TagId
    footer: TagId
    form: TagId
    frame: TagId
    frameset: TagId
    h1: TagId
    h2: TagId
    h3: TagId
    h4: TagId
    h5: TagId
    h6: TagId
    head: TagId
    header: TagId
    hgroup: TagId
    hr: TagId
    html: TagId
    i: TagId
    iframe: TagId
    ilayer: TagId
    img: TagId
    input: TagId
    ins: TagId
    isindex: TagId
    kbd: TagId
    keygen: TagId
    label: TagId
    layer: TagId
    legend: TagId
    li: TagId
    link: TagId
    listing: TagId
    main: TagId
    map: TagId
    mark: TagId
    marquee: TagId
    mathml: TagId
    menu: TagId
    menuitem: TagId
    meta: TagId
    meter: TagId
    multicol: TagId
    nav: TagId
    nextid: TagId
    nobr: TagId
    noembed: TagId
    noframes: TagId
    nolayer: TagId
    nosave: TagId
    noscript: TagId
    object: TagId
    ol: TagId
    optgroup: TagId
    option: TagId
    output: TagId
    p: TagId
    param: TagId
    picture: TagId
    plaintext: TagId
    pre: TagId
    progress: TagId
    q: TagId
    rb: TagId
    rbc: TagId
    rp: TagId
    rt: TagId
    rtc: TagId
    ruby: TagId
    s: TagId
    samp: TagId
    script: TagId
    section: TagId
    select: TagId
    server: TagId
    servlet: TagId
    slot: TagId
    small: TagId
    source: TagId
    spacer: TagId
    span: TagId
    strike: TagId
    strong: TagId
    style: TagId
    sub: TagId
    summary: TagId
    sup: TagId
    svg: TagId
    table: TagId
    tbody: TagId
    td: TagId
    template: TagId
    textarea: TagId
    tfoot: TagId
    th: TagId
    thead: TagId
    time: TagId
    title: TagId
    tr: TagId
    track: TagId
    tt: TagId
    u: TagId
    ul: TagId
    unknown: TagId
    var: TagId
    video: TagId
    wbr: TagId
    xmp: TagId

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[TagId]: ...

class AttrId(IntEnum):
    abbr: AttrId
    about: AttrId
    accept: AttrId
    accept_charset: AttrId
    accesskey: AttrId
    action: AttrId
    add_date: AttrId
    align: AttrId
    alink: AttrId
    allowfullscreen: AttrId
    alt: AttrId
    archive: AttrId
    aria_activedescendant: AttrId
    aria_atomic: AttrId
    aria_autocomplete: AttrId
    aria_busy: AttrId
    aria_checked: AttrId
    aria_controls: AttrId
    aria_describedby: AttrId
    aria_disabled: AttrId
    aria_dropeffect: AttrId
    aria_expanded: AttrId
    aria_flowto: AttrId
    aria_grabbed: AttrId
    aria_haspopup: AttrId
    aria_hidden: AttrId
    aria_invalid: AttrId
    aria_label: AttrId
    aria_labelledby: AttrId
    aria_level: AttrId
    aria_live: AttrId
    aria_multiline: AttrId
    aria_multiselectable: AttrId
    aria_orientation: AttrId
    aria_owns: AttrId
    aria_posinset: AttrId
    aria_pressed: AttrId
    aria_readonly: AttrId
    aria_relevant: AttrId
    aria_required: AttrId
    aria_selected: AttrId
    aria_setsize: AttrId
    aria_sort: AttrId
    aria_valuemax: AttrId
    aria_valuemin: AttrId
    aria_valuenow: AttrId
    aria_valuetext: AttrId
    as_: AttrId
    async_: AttrId
    autocomplete: AttrId
    autofocus: AttrId
    autoplay: AttrId
    axis: AttrId
    background: AttrId
    baseprofile: AttrId
    bgcolor: AttrId
    bgproperties: AttrId
    border: AttrId
    bordercolor: AttrId
    bottommargin: AttrId
    cellpadding: AttrId
    cellspacing: AttrId
    challenge: AttrId
    char: AttrId
    charoff: AttrId
    charset: AttrId
    checked: AttrId
    cite: AttrId
    class_: AttrId
    classid: AttrId
    clear: AttrId
    code: AttrId
    codebase: AttrId
    codetype: AttrId
    color: AttrId
    colorinterpolation: AttrId
    colorrendering: AttrId
    cols: AttrId
    colspan: AttrId
    compact: AttrId
    content: AttrId
    contenteditable: AttrId
    contentscripttype: AttrId
    contentstyletype: AttrId
    contextmenu: AttrId
    controls: AttrId
    coords: AttrId
    crossorigin: AttrId
    data: AttrId
    datafld: AttrId
    dataformatas: AttrId
    datapagesize: AttrId
    datasrc: AttrId
    datatype: AttrId
    datetime: AttrId
    declare: AttrId
    default: AttrId
    defer: AttrId
    dir: AttrId
    dirname: AttrId
    disabled: AttrId
    display: AttrId
    download: AttrId
    draggable: AttrId
    dropzone: AttrId
    encoding: AttrId
    enctype: AttrId
    event: AttrId
    face: AttrId
    fill: AttrId
    fillopacity: AttrId
    fillrule: AttrId
    for_: AttrId
    form: AttrId
    formaction: AttrId
    formenctype: AttrId
    formmethod: AttrId
    formnovalidate: AttrId
    formtarget: AttrId
    frame: AttrId
    frameborder: AttrId
    framespacing: AttrId
    gridx: AttrId
    gridy: AttrId
    headers: AttrId
    height: AttrId
    hidden: AttrId
    high: AttrId
    href: AttrId
    hreflang: AttrId
    hspace: AttrId
    http_equiv: AttrId
    icon: AttrId
    id: AttrId
    inlist: AttrId
    integrity: AttrId
    is_: AttrId
    ismap: AttrId
    itemid: AttrId
    itemprop: AttrId
    itemref: AttrId
    itemscope: AttrId
    itemtype: AttrId
    keytype: AttrId
    kind: AttrId
    label: AttrId
    lang: AttrId
    language: AttrId
    last_modified: AttrId
    last_visit: AttrId
    leftmargin: AttrId
    link: AttrId
    list: AttrId
    loading: AttrId
    longdesc: AttrId
    loop: AttrId
    low: AttrId
    lowsrc: AttrId
    manifest: AttrId
    marginheight: AttrId
    marginwidth: AttrId
    max: AttrId
    maxlength: AttrId
    media: AttrId
    mediagroup: AttrId
    method: AttrId
    methods: AttrId
    min: AttrId
    multiple: AttrId
    muted: AttrId
    n: AttrId
    name: Any
    nohref: AttrId
    noresize: AttrId
    noshade: AttrId
    novalidate: AttrId
    nowrap: AttrId
    object: AttrId
    opacity: AttrId
    open: AttrId
    optimum: AttrId
    on_abort: AttrId
    on_afterprint: AttrId
    on_afterupdate: AttrId
    on_beforeprint: AttrId
    on_beforeunload: AttrId
    on_beforeupdate: AttrId
    on_blur: AttrId
    on_canplay: AttrId
    on_canplaythrough: AttrId
    on_change: AttrId
    on_click: AttrId
    on_contextmenu: AttrId
    on_cuechange: AttrId
    on_dataavailable: AttrId
    on_datasetchanged: AttrId
    on_datasetcomplete: AttrId
    on_dblclick: AttrId
    on_drag: AttrId
    on_dragend: AttrId
    on_dragenter: AttrId
    on_dragleave: AttrId
    on_dragover: AttrId
    on_dragstart: AttrId
    on_drop: AttrId
    on_durationchange: AttrId
    on_emptied: AttrId
    on_ended: AttrId
    on_error: AttrId
    on_errorupdate: AttrId
    on_focus: AttrId
    on_hashchange: AttrId
    on_input: AttrId
    on_invalid: AttrId
    on_keydown: AttrId
    on_keypress: AttrId
    on_keyup: AttrId
    on_load: AttrId
    on_loadeddata: AttrId
    on_loadedmetadata: AttrId
    on_loadstart: AttrId
    on_message: AttrId
    on_mousedown: AttrId
    on_mousemove: AttrId
    on_mouseout: AttrId
    on_mouseover: AttrId
    on_mouseup: AttrId
    on_mousewheel: AttrId
    on_offline: AttrId
    on_online: AttrId
    on_pagehide: AttrId
    on_pageshow: AttrId
    on_pause: AttrId
    on_play: AttrId
    on_playing: AttrId
    on_popstate: AttrId
    on_progress: AttrId
    on_ratechange: AttrId
    on_readystatechange: AttrId
    on_redo: AttrId
    on_reset: AttrId
    on_resize: AttrId
    on_rowenter: AttrId
    on_rowexit: AttrId
    on_scroll: AttrId
    on_seeked: AttrId
    on_seeking: AttrId
    on_select: AttrId
    on_show: AttrId
    on_stalled: AttrId
    on_storage: AttrId
    on_submit: AttrId
    on_suspend: AttrId
    on_timeupdate: AttrId
    on_undo: AttrId
    on_unload: AttrId
    on_volumechange: AttrId
    on_waiting: AttrId
    pattern: AttrId
    placeholder: AttrId
    playsinline: AttrId
    poster: AttrId
    prefix: AttrId
    preload: AttrId
    preserveaspectratio: AttrId
    profile: AttrId
    prompt: AttrId
    property: AttrId
    pubdate: AttrId
    radiogroup: AttrId
    rbspan: AttrId
    readonly: AttrId
    rel: AttrId
    required: AttrId
    resource: AttrId
    rev: AttrId
    reversed: AttrId
    rightmargin: AttrId
    role: AttrId
    rows: AttrId
    rowspan: AttrId
    rules: AttrId
    sandbox: AttrId
    scheme: AttrId
    scope: AttrId
    scoped: AttrId
    scrolling: AttrId
    sdaform: AttrId
    sdapref: AttrId
    sdasuff: AttrId
    seamless: AttrId
    selected: AttrId
    shape: AttrId
    showgrid: AttrId
    showgridx: AttrId
    showgridy: AttrId
    size: AttrId
    sizes: AttrId
    slot: AttrId
    span: AttrId
    spellcheck: AttrId
    src: AttrId
    srcdoc: AttrId
    srclang: AttrId
    srcset: AttrId
    standby: AttrId
    start: AttrId
    step: AttrId
    stroke: AttrId
    strokedasharray: AttrId
    strokedashoffset: AttrId
    strokelinecap: AttrId
    strokelinejoin: AttrId
    strokemiterlimit: AttrId
    strokeopacity: AttrId
    strokewidth: AttrId
    style: AttrId
    summary: AttrId
    tabindex: AttrId
    target: AttrId
    text: AttrId
    title: AttrId
    topmargin: AttrId
    translate: AttrId
    type: AttrId
    typeof: AttrId
    unknown: AttrId
    urn: AttrId
    usemap: AttrId
    valign: AttrId
    value: Any
    valuetype: AttrId
    version: AttrId
    viewbox: AttrId
    vlink: AttrId
    vocab: AttrId
    vspace: AttrId
    width: AttrId
    wrap: AttrId
    x: AttrId
    xmlns: AttrId
    xmlnsxlink: AttrId
    xml_lang: AttrId
    xml_space: AttrId
    y: AttrId
    zoomandpan: AttrId

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[AttrId]: ...

class ReportLevel(IntEnum):
    access: ReportLevel
    bad_document: ReportLevel
    config: ReportLevel
    dialogue_doc: ReportLevel
    dialogue_footnote: ReportLevel
    dialogue_info: ReportLevel
    dialogue_summary: ReportLevel
    error: ReportLevel
    fatal: ReportLevel
    info: ReportLevel
    warning: ReportLevel

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[ReportLevel]: ...

class FormatParameterType(IntEnum):
    double: FormatParameterType
    int: FormatParameterType
    string: FormatParameterType
    uint: FormatParameterType
    unknown: FormatParameterType

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[FormatParameterType]: ...

class Strings(IntEnum):
    added_missing_charset: Strings
    anchor_duplicated: Strings
    anchor_not_unique: Strings
    apos_undefined: Strings
    applet_missing_alt: Strings
    area_missing_alt: Strings
    ascii_requires_description: Strings
    associate_labels_explicitly: Strings
    associate_labels_explicitly_for: Strings
    associate_labels_explicitly_id: Strings
    attribute_is_not_allowed: Strings
    attribute_value_replaced: Strings
    attr_value_not_lcase: Strings
    audio_missing_text_aiff: Strings
    audio_missing_text_au: Strings
    audio_missing_text_ra: Strings
    audio_missing_text_rm: Strings
    audio_missing_text_snd: Strings
    audio_missing_text_wav: Strings
    backslash_in_uri: Strings
    bad_attribute_value: Strings
    bad_attribute_value_replaced: Strings
    bad_cdata_content: Strings
    bad_summary_html5: Strings
    bad_surrogate_lead: Strings
    bad_surrogate_pair: Strings
    bad_surrogate_tail: Strings
    blank_title_element: Strings
    cant_be_nested: Strings
    coerce_to_endtag: Strings
    color_contrast_active_link: Strings
    color_contrast_link: Strings
    color_contrast_text: Strings
    color_contrast_visited_link: Strings
    content_after_body: Strings
    custom_tag_detected: Strings
    data_table_missing_headers: Strings
    data_table_missing_headers_column: Strings
    data_table_missing_headers_row: Strings
    data_table_require_markup_column_headers: Strings
    data_table_require_markup_row_headers: Strings
    discarding_unexpected: Strings
    doctype_after_tags: Strings
    doctype_missing: Strings
    duplicate_frameset: Strings
    element_not_empty: Strings
    element_vers_mismatch_error: Strings
    element_vers_mismatch_warn: Strings
    encoding_mismatch: Strings
    ensure_programmatic_objects_accessible_applet: Strings
    ensure_programmatic_objects_accessible_embed: Strings
    ensure_programmatic_objects_accessible_object: Strings
    ensure_programmatic_objects_accessible_script: Strings
    escaped_illegal_uri: Strings
    file_cant_open: Strings
    file_cant_open_cfg: Strings
    file_not_file: Strings
    fixed_backslash: Strings
    fn_line_column_string: Strings
    footnote_trim_empty_element: Strings
    found_style_in_body: Strings
    frame_missing_longdesc: Strings
    frame_missing_noframes: Strings
    frame_missing_title: Strings
    frame_src_invalid: Strings
    frame_title_invalid_null: Strings
    frame_title_invalid_spaces: Strings
    headers_improperly_nested: Strings
    header_used_format_text: Strings
    id_name_mismatch: Strings
    illegal_nesting: Strings
    illegal_uri_codepoint: Strings
    illegal_uri_reference: Strings
    image_map_server_side_requires_conversion: Strings
    img_alt_suspicious_filename: Strings
    img_alt_suspicious_file_size: Strings
    img_alt_suspicious_placeholder: Strings
    img_alt_suspicious_too_long: Strings
    img_button_missing_alt: Strings
    img_map_client_missing_text_links: Strings
    img_map_server_requires_text_links: Strings
    img_missing_alt: Strings
    img_missing_dlink: Strings
    img_missing_longdesc: Strings
    img_missing_longdesc_dlink: Strings
    information_not_conveyed_applet: Strings
    information_not_conveyed_image: Strings
    information_not_conveyed_input: Strings
    information_not_conveyed_object: Strings
    information_not_conveyed_script: Strings
    inserting_auto_attribute: Strings
    inserting_tag: Strings
    invalid_attribute: Strings
    invalid_ncr: Strings
    invalid_sgml_chars: Strings
    invalid_utf16: Strings
    invalid_utf8: Strings
    invalid_xml_id: Strings
    joining_attribute: Strings
    language_invalid: Strings
    language_not_identified: Strings
    layout_tables_linearize_properly: Strings
    layout_table_invalid_markup: Strings
    line_column_string: Strings
    link_text_missing: Strings
    link_text_not_meaningful: Strings
    link_text_not_meaningful_click_here: Strings
    link_text_too_long: Strings
    list_usage_invalid_li: Strings
    list_usage_invalid_ol: Strings
    list_usage_invalid_ul: Strings
    malformed_comment: Strings
    malformed_comment_dropping: Strings
    malformed_comment_eos: Strings
    malformed_comment_warn: Strings
    malformed_doctype: Strings
    metadata_missing: Strings
    metadata_missing_redirect_autorefresh: Strings
    mismatched_attribute_error: Strings
    mismatched_attribute_warn: Strings
    missing_attribute: Strings
    missing_attr_value: Strings
    missing_doctype: Strings
    missing_endtag_before: Strings
    missing_endtag_for: Strings
    missing_endtag_optional: Strings
    missing_imagemap: Strings
    missing_quotemark: Strings
    missing_quotemark_open: Strings
    missing_semicolon: Strings
    missing_semicolon_ncr: Strings
    missing_starttag: Strings
    missing_title_element: Strings
    moved_style_to_head: Strings
    multimedia_requires_text: Strings
    nested_emphasis: Strings
    nested_quotation: Strings
    newline_in_uri: Strings
    new_windows_require_warning_blank: Strings
    new_windows_require_warning_new: Strings
    noframes_content: Strings
    noframes_invalid_content: Strings
    noframes_invalid_link: Strings
    noframes_invalid_no_value: Strings
    non_matching_endtag: Strings
    object_missing_alt: Strings
    obsolete_element: Strings
    option_removed: Strings
    option_removed_applied: Strings
    option_removed_unapplied: Strings
    potential_header_bold: Strings
    potential_header_italics: Strings
    potential_header_underline: Strings
    previous_location: Strings
    programmatic_objects_require_testing_applet: Strings
    programmatic_objects_require_testing_embed: Strings
    programmatic_objects_require_testing_object: Strings
    programmatic_objects_require_testing_script: Strings
    proprietary_attribute: Strings
    proprietary_attr_value: Strings
    proprietary_element: Strings
    removed_html5: Strings
    remove_auto_redirect: Strings
    remove_auto_refresh: Strings
    remove_blink_marquee: Strings
    remove_flicker_animated_gif: Strings
    remove_flicker_applet: Strings
    remove_flicker_embed: Strings
    remove_flicker_object: Strings
    remove_flicker_script: Strings
    repeated_attribute: Strings
    replace_deprecated_html_applet: Strings
    replace_deprecated_html_basefont: Strings
    replace_deprecated_html_center: Strings
    replace_deprecated_html_dir: Strings
    replace_deprecated_html_font: Strings
    replace_deprecated_html_isindex: Strings
    replace_deprecated_html_menu: Strings
    replace_deprecated_html_s: Strings
    replace_deprecated_html_strike: Strings
    replace_deprecated_html_u: Strings
    replacing_element: Strings
    replacing_unex_element: Strings
    report_message_first: Strings
    report_message_last: Strings
    script_missing_noscript: Strings
    script_not_keyboard_accessible_on_click: Strings
    script_not_keyboard_accessible_on_mouse_down: Strings
    script_not_keyboard_accessible_on_mouse_move: Strings
    script_not_keyboard_accessible_on_mouse_out: Strings
    script_not_keyboard_accessible_on_mouse_over: Strings
    script_not_keyboard_accessible_on_mouse_up: Strings
    skipover_ascii_art: Strings
    space_preceding_xmldecl: Strings
    string_argument_bad: Strings
    string_content_looks: Strings
    string_discarding: Strings
    string_doctype_given: Strings
    string_error_count: Strings
    string_error_count_error: Strings
    string_error_count_warning: Strings
    string_hello_access: Strings
    string_html_proprietary: Strings
    string_missing_malformed: Strings
    string_muting_type: Strings
    string_needs_intervention: Strings
    string_not_all_shown: Strings
    string_no_errors: Strings
    string_no_sysid: Strings
    string_plain_text: Strings
    string_replacing: Strings
    string_specified: Strings
    string_unknown_option: Strings
    string_xml_declaration: Strings
    stylesheets_require_testing_link: Strings
    stylesheets_require_testing_style_attr: Strings
    stylesheets_require_testing_style_element: Strings
    style_sheet_control_presentation: Strings
    suspected_missing_quote: Strings
    table_may_require_header_abbr: Strings
    table_may_require_header_abbr_null: Strings
    table_may_require_header_abbr_spaces: Strings
    table_missing_caption: Strings
    table_missing_summary: Strings
    table_summary_invalid_null: Strings
    table_summary_invalid_placeholder: Strings
    table_summary_invalid_spaces: Strings
    tag_not_allowed_in: Strings
    tc_label_col: Strings
    tc_label_file: Strings
    tc_label_lang: Strings
    tc_label_levl: Strings
    tc_label_opt: Strings
    tc_main_error_load_config: Strings
    tc_opt_access: Strings
    tc_opt_ascii: Strings
    tc_opt_ashtml: Strings
    tc_opt_asxml: Strings
    tc_opt_bare: Strings
    tc_opt_big5: Strings
    tc_opt_clean: Strings
    tc_opt_config: Strings
    tc_opt_errors: Strings
    tc_opt_exp_cfg: Strings
    tc_opt_exp_def: Strings
    tc_opt_file: Strings
    tc_opt_gdoc: Strings
    tc_opt_help: Strings
    tc_opt_helpcfg: Strings
    tc_opt_helpenv: Strings
    tc_opt_helpopt: Strings
    tc_opt_ibm858: Strings
    tc_opt_indent: Strings
    tc_opt_iso2022: Strings
    tc_opt_language: Strings
    tc_opt_latin0: Strings
    tc_opt_latin1: Strings
    tc_opt_mac: Strings
    tc_opt_modify: Strings
    tc_opt_numeric: Strings
    tc_opt_omit: Strings
    tc_opt_output: Strings
    tc_opt_quiet: Strings
    tc_opt_raw: Strings
    tc_opt_shiftjis: Strings
    tc_opt_showcfg: Strings
    tc_opt_upper: Strings
    tc_opt_utf16: Strings
    tc_opt_utf16_be: Strings
    tc_opt_utf16_le: Strings
    tc_opt_utf8: Strings
    tc_opt_version: Strings
    tc_opt_win1252: Strings
    tc_opt_wrap: Strings
    tc_opt_xml: Strings
    tc_opt_xmlcfg: Strings
    tc_opt_xmlerrs: Strings
    tc_opt_xmlhelp: Strings
    tc_opt_xmlopts: Strings
    tc_opt_xmlstrg: Strings
    tc_string_char_encoding: Strings
    tc_string_conf_header: Strings
    tc_string_conf_name: Strings
    tc_string_conf_note: Strings
    tc_string_conf_type: Strings
    tc_string_conf_value: Strings
    tc_string_fatal_error: Strings
    tc_string_file_manip: Strings
    tc_string_lang_must_specify: Strings
    tc_string_lang_not_found: Strings
    tc_string_misc: Strings
    tc_string_must_specify: Strings
    tc_string_opt_not_documented: Strings
    tc_string_out_of_memory: Strings
    tc_string_process_directives: Strings
    tc_string_unknown_option: Strings
    tc_string_unknown_option_b: Strings
    tc_string_vers_a: Strings
    tc_string_vers_b: Strings
    tc_string_xml: Strings
    tc_txt_help_1: Strings
    tc_txt_help_2_a: Strings
    tc_txt_help_2_b: Strings
    tc_txt_help_3: Strings
    tc_txt_help_3_a: Strings
    tc_txt_help_config: Strings
    tc_txt_help_config_allw: Strings
    tc_txt_help_config_name: Strings
    tc_txt_help_config_type: Strings
    tc_txt_help_env_1: Strings
    tc_txt_help_env_1_a: Strings
    tc_txt_help_env_1_b: Strings
    tc_txt_help_env_1_c: Strings
    tc_txt_help_lang_1: Strings
    tc_txt_help_lang_2: Strings
    tc_txt_help_lang_3: Strings
    text_access_advice1: Strings
    text_access_advice2: Strings
    text_bad_form: Strings
    text_bad_main: Strings
    text_equivalents_require_updating_applet: Strings
    text_equivalents_require_updating_object: Strings
    text_equivalents_require_updating_script: Strings
    text_general_info: Strings
    text_general_info_plea: Strings
    text_html_t_algorithm: Strings
    text_invalid_uri: Strings
    text_invalid_utf16: Strings
    text_invalid_utf8: Strings
    text_m_image_alt: Strings
    text_m_image_map: Strings
    text_m_link_alt: Strings
    text_m_summary: Strings
    text_sgml_chars: Strings
    text_using_body: Strings
    text_using_font: Strings
    text_using_frames: Strings
    text_using_layer: Strings
    text_using_nobr: Strings
    text_using_spacer: Strings
    text_vendor_chars: Strings
    text_windows_chars: Strings
    tidycustomblocklevel_string: Strings
    tidycustomempty_string: Strings
    tidycustominline_string: Strings
    tidycustomno_string: Strings
    tidycustompre_string: Strings
    tidystrings_first: Strings
    tidystrings_last: Strings
    too_many_elements: Strings
    too_many_elements_in: Strings
    trim_empty_element: Strings
    unescaped_ampersand: Strings
    unexpected_endtag: Strings
    unexpected_endtag_err: Strings
    unexpected_endtag_in: Strings
    unexpected_end_of_file: Strings
    unexpected_end_of_file_attr: Strings
    unexpected_equalsign: Strings
    unexpected_gt: Strings
    unexpected_quotemark: Strings
    unknown_element: Strings
    unknown_element_looks_custom: Strings
    unknown_entity: Strings
    using_br_inplace_of: Strings
    vendor_specific_chars: Strings
    white_in_uri: Strings
    xml_declaration_detected: Strings
    xml_id_syntax: Strings

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[Strings]: ...

class ParseOutcome(IntEnum):
    ok: ParseOutcome
    warnings: ParseOutcome
    errors: ParseOutcome

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[ParseOutcome]: ...

class BufferType(IntEnum):
    void: BufferType
    utf8: BufferType
    ascii: BufferType
    latin1: BufferType
    bytes: BufferType

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[BufferType]: ...

class CallbackSinkArgFormat(IntEnum):
    integer: CallbackSinkArgFormat
    bytes: CallbackSinkArgFormat
    latin1: CallbackSinkArgFormat

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[CallbackSinkArgFormat]: ...

class DocumentEncoding(IntEnum):
    ascii: DocumentEncoding
    ascii_bytes: DocumentEncoding
    unicode: DocumentEncoding
    utf8: DocumentEncoding

    @staticmethod
    def for_name(name: Union[str, int, None]) -> Optional[DocumentEncoding]: ...


_OptionKey = Union[OptionId, int, str]
_OptionValue = Union[str, bytes, int, bool, None]
_Status = Union[ParseOutcome, int]
_Path = Union[str, PathLike[str]]
_FileDescriptor = Union[int, IO[Any]]
_TidyOutput = Union[str, bytes, Path, int, Buffer, OutputSink]
_TidyResult = Union[_TidyOutput, Tuple[_TidyOutput, str]]


class Document:
    error_sink: Optional[Union[Buffer, OutputSink]]
    is_parsed: bool

    def __init__(self) -> None: ...
    def __bool__(self) -> bool: ...
    def __eq__(self, other: object) -> bool: ...
    def __ne__(self, other: object) -> bool: ...
    def __repr__(self) -> str: ...

    def get_root(self) -> Optional[Node]: ...
    def get_html(self) -> Optional[Node]: ...
    def get_head(self) -> Optional[Node]: ...
    def get_body(self) -> Optional[Node]: ...
    def get_status(self) -> Optional[int]: ...
    def get_detected_html_version(self) -> Optional[int]: ...
    def get_detected_xhtml(self) -> Optional[bool]: ...
    def get_detected_generic_xml(self) -> Optional[bool]: ...
    def get_error_count(self) -> Optional[int]: ...
    def get_warning_count(self) -> Optional[int]: ...
    def clean_and_repair(self) -> Optional[_Status]: ...
    def run_diagnostics(self) -> Optional[_Status]: ...
    def report_doctype(self) -> Optional[int]: ...

    def save_file(self, filename: _Path) -> Optional[bool]: ...
    def save_stdout(self) -> Optional[int]: ...
    def save_sink(self, arg: Union[Buffer, OutputSink]) -> Optional[_Status]: ...
    def save_fd(
        self, fd: _FileDescriptor, encoding: Optional[str] = ...
    ) -> Optional[_Status]: ...
    def save_bytes(
        self, arg: Union[BufferType, int, str] = ...
    ) -> Optional[Union[str, bytes]]: ...
    def save_buffer(
        self, arg: Optional[Union[BufferType, int, str]] = ...
    ) -> Optional[StringBuffer]: ...
    def save_options_file(self, path: _Path) -> Optional[int]: ...
    def save_options_sink(self, arg: Union[Buffer, OutputSink]) -> Optional[_Status]: ...

    def iter_options(self) -> Iterator[Option]: ...
    def get_option(self, name: _OptionKey) -> Optional[Option]: ...
    def get_option_value(self, name: _OptionKey) -> Optional[_OptionValue]: ...
    def get_option_default(self, name: _OptionKey) -> Optional[_OptionValue]: ...
    def set_option_value(
        self, name: _OptionKey, value: _OptionValue
    ) -> Optional[bool]: ...
    def reset_option(self, name: _OptionKey) -> Optional[bool]: ...
    def reset_options(self) -> Optional[bool]: ...
    def snapshot_options(self) -> Optional[bool]: ...
    def snapshot_reset(self) -> Optional[bool]: ...
    def options_diff_default(self) -> Optional[bool]: ...
    def options_diff_snapshot(self) -> Optional[bool]: ...
    def options_copy_to(self, other: "Document") -> Optional[bool]: ...
    def options_copy_from(self, other: "Document") -> Optional[bool]: ...
    def dump_error_summary(self) -> Optional[bool]: ...
    def dump_general_info(self) -> Optional[bool]: ...
    def iter_decl_tags(self, option: _OptionKey) -> Iterator[str]: ...
    def iter_prority_attr(self) -> Iterator[str]: ...
    def iter_mutex_messages(self) -> Iterator[str]: ...
    def set_error_sink(self, arg: Optional[Union[Buffer, OutputSink]]) -> Optional[int]: ...

    def parse_string(self, data: str) -> Optional[_Status]: ...
    def parse_input(self, source: "InputSource") -> Optional[_Status]: ...
    def parse_bytes(self, data: Any, encoding: Optional[str] = ...) -> Optional[_Status]: ...
    def parse_buffer(
        self, buf: Buffer, encoding: Optional[str] = ...
    ) -> Optional[_Status]: ...
    def parse_file(self, path: _Path, encoding: Optional[str] = ...) -> Optional[_Status]: ...
    def parse_fd(
        self, fd: _FileDescriptor, encoding: Optional[str] = ...
    ) -> Optional[_Status]: ...
    def set_output_encoding(self, encoding: str) -> Optional[bool]: ...
    def load_config_file(self, configfile: _Path, encoding: Optional[str] = ...) -> Optional[bool]: ...

    @property
    def root(self) -> Optional[Node]: ...
    @property
    def html(self) -> Optional[Node]: ...
    @property
    def head(self) -> Optional[Node]: ...
    @property
    def body(self) -> Optional[Node]: ...
    @property
    def status(self) -> Optional[int]: ...
    @property
    def detected_html_version(self) -> Optional[int]: ...
    @property
    def detected_xhtml(self) -> Optional[bool]: ...
    @property
    def detected_generic_xml(self) -> Optional[bool]: ...
    @property
    def error_count(self) -> Optional[int]: ...
    @property
    def warning_count(self) -> Optional[int]: ...
    @property
    def option(self) -> "_DocumentOptionsProxy": ...
    @property
    def message_callback(self) -> Optional[Callable[["Message"], Any]]: ...
    @message_callback.setter
    def message_callback(self, value: Optional[Callable[["Message"], Any]]) -> None: ...


class _DocumentOptionsProxy:
    def __bool__(self) -> bool: ...
    def __iter__(self) -> Iterator[Union[OptionId, int]]: ...
    def __getitem__(self, id: _OptionKey) -> Optional[_OptionValue]: ...
    def __setitem__(self, id: _OptionKey, value: _OptionValue) -> None: ...
    def __delitem__(self, id: _OptionKey) -> None: ...


class Node:
    @property
    def document(self) -> Optional[Document]: ...

    def __init__(self, document: Optional[Document] = ...) -> None: ...
    def __bool__(self) -> bool: ...
    def __eq__(self, other: object) -> bool: ...
    def __ne__(self, other: object) -> bool: ...
    def __repr__(self) -> str: ...
    def get_parent(self) -> Optional["Node"]: ...
    def get_child(self) -> Optional["Node"]: ...
    def get_next(self) -> Optional["Node"]: ...
    def get_prev(self) -> Optional["Node"]: ...
    def discard(self) -> Optional["Node"]: ...
    def get_attr_first(self) -> Optional[Attr]: ...
    def get_attr_by_id(self, name: Union[AttrId, int, str]) -> Optional[Attr]: ...
    def iter_children(self) -> Iterator["Node"]: ...
    def iter_attrs(self) -> Iterator[Attr]: ...
    def get_name(self) -> Optional[str]: ...
    def get_position(self) -> Optional[Tuple[int, int]]: ...
    def get_is_text(self) -> Optional[bool]: ...
    def get_tag_id(self) -> Optional[Union[TagId, int]]: ...
    def get_node_type(self) -> Optional[Union[NodeType, int]]: ...

    @property
    def parent(self) -> Optional["Node"]: ...
    @property
    def child(self) -> Optional["Node"]: ...
    @property
    def next(self) -> Optional["Node"]: ...
    @property
    def prev(self) -> Optional["Node"]: ...
    @property
    def attr_first(self) -> Optional[Attr]: ...
    @property
    def attr(self) -> "_NodeAttrProxy": ...
    @property
    def name(self) -> Optional[str]: ...
    @property
    def position(self) -> Optional[Tuple[int, int]]: ...
    @property
    def is_text(self) -> Optional[bool]: ...
    @property
    def id(self) -> Optional[Union[TagId, int]]: ...
    @property
    def type(self) -> Optional[Union[NodeType, int]]: ...


class _NodeAttrProxy:
    def __bool__(self) -> bool: ...
    def __iter__(self) -> Iterator[Union[AttrId, int]]: ...
    def __getitem__(self, id: Union[AttrId, int, str]) -> Optional[str]: ...
    def __delitem__(self, id: Union[AttrId, int, str]) -> None: ...


class Attr:
    @property
    def node(self) -> Optional[Node]: ...

    def __init__(self, node: Optional[Node] = ...) -> None: ...
    def __bool__(self) -> bool: ...
    def __eq__(self, other: object) -> bool: ...
    def __ne__(self, other: object) -> bool: ...
    def __repr__(self) -> str: ...
    def get_node(self) -> Optional[Node]: ...
    def get_next(self) -> Optional["Attr"]: ...
    def get_name(self) -> Optional[str]: ...
    def get_value(self) -> Optional[str]: ...
    def get_id(self) -> Optional[Union[AttrId, int]]: ...
    def get_is_event(self) -> Optional[bool]: ...
    def discard(self) -> Optional[bool]: ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[Optional[str]]: ...
    @property
    def name(self) -> Optional[str]: ...
    @property
    def value(self) -> Optional[str]: ...
    @property
    def id(self) -> Optional[Union[AttrId, int]]: ...
    @property
    def is_event(self) -> Optional[bool]: ...


class Option:
    @property
    def document(self) -> Optional[Document]: ...

    def __init__(self, document: Optional[Document] = ...) -> None: ...
    def __bool__(self) -> bool: ...
    def __eq__(self, other: object) -> bool: ...
    def __ne__(self, other: object) -> bool: ...
    def __repr__(self) -> str: ...
    def get_id(self) -> Optional[Union[OptionId, int]]: ...
    def get_name(self) -> Optional[str]: ...
    def get_type(self) -> Optional[Union[OptionType, int]]: ...
    def get_is_list(self) -> Optional[bool]: ...
    def get_is_readonly(self) -> Optional[bool]: ...
    def get_category(self) -> Optional[Union[ConfigCategory, int]]: ...
    def get_default(self) -> Optional[Union[str, int, bool]]: ...
    def get_value(self) -> Optional[Union[str, int, bool]]: ...
    def set_value(self, value: _OptionValue) -> Optional[bool]: ...
    def reset(self) -> Optional[bool]: ...
    def iter_picklist(self) -> Iterator[str]: ...
    def iter_linked_options(self) -> Iterator["Option"]: ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[Optional[Union[str, int, bool]]]: ...
    @property
    def id(self) -> Optional[Union[OptionId, int]]: ...
    @property
    def name(self) -> Optional[str]: ...
    @property
    def type(self) -> Optional[Union[OptionType, int]]: ...
    @property
    def is_list(self) -> Optional[bool]: ...
    @property
    def is_readonly(self) -> Optional[bool]: ...
    @property
    def category(self) -> Optional[Union[ConfigCategory, int]]: ...
    @property
    def default(self) -> Optional[Union[str, int, bool]]: ...
    @property
    def value(self) -> Optional[Union[str, int, bool]]: ...
    @value.setter
    def value(self, value: _OptionValue) -> None: ...


class Message:
    @property
    def document(self) -> Document: ...

    def __init__(self, document: Document) -> None: ...
    def __bool__(self) -> bool: ...
    def __eq__(self, other: object) -> bool: ...
    def __ne__(self, other: object) -> bool: ...
    def __repr__(self) -> str: ...
    def get_document(self) -> Document: ...
    def get_format_default(self) -> Optional[str]: ...
    def get_format(self) -> Optional[str]: ...
    def get_default(self) -> Optional[str]: ...
    def get_message(self) -> Optional[str]: ...
    def get_pos_default(self) -> Optional[str]: ...
    def get_pos(self) -> Optional[str]: ...
    def get_prefix_default(self) -> Optional[str]: ...
    def get_prefix(self) -> Optional[str]: ...
    def get_output_default(self) -> Optional[str]: ...
    def get_output(self) -> Optional[str]: ...
    def get_code(self) -> Optional[Union[Strings, int]]: ...
    def get_key(self) -> Optional[str]: ...
    def get_position(self) -> Optional[Tuple[int, int]]: ...
    def get_is_muted(self) -> Optional[bool]: ...
    def get_level(self) -> Optional[Union[ReportLevel, int]]: ...
    def iter_args(self) -> Iterator[MessageArg]: ...
    def iter_values(self) -> Iterator[Union[int, str, float]]: ...
    @property
    def default(self) -> Optional[str]: ...
    @property
    def message(self) -> Optional[str]: ...
    @property
    def format_default(self) -> Optional[str]: ...
    @property
    def format(self) -> Optional[str]: ...
    @property
    def pos_default(self) -> Optional[str]: ...
    @property
    def pos(self) -> Optional[str]: ...
    @property
    def prefix_default(self) -> Optional[str]: ...
    @property
    def prefix(self) -> Optional[str]: ...
    @property
    def output_default(self) -> Optional[str]: ...
    @property
    def output(self) -> Optional[str]: ...
    @property
    def code(self) -> Optional[Union[Strings, int]]: ...
    @property
    def key(self) -> Optional[str]: ...
    @property
    def position(self) -> Optional[Tuple[int, int]]: ...
    @property
    def is_muted(self) -> Optional[bool]: ...
    @property
    def level(self) -> Optional[Union[ReportLevel, int]]: ...


class MessageArg:
    @property
    def message(self) -> Message: ...

    def __init__(self, message: Message) -> None: ...
    def __bool__(self) -> bool: ...
    def __eq__(self, other: object) -> bool: ...
    def __ne__(self, other: object) -> bool: ...
    def __repr__(self) -> str: ...
    def get_message(self) -> Message: ...
    def get_type(self) -> Optional[Union[FormatParameterType, int]]: ...
    def get_cls(self) -> Optional[Type[Union[int, str, float]]]: ...
    def get_value(self) -> Optional[Union[int, str, float]]: ...
    def get_format(self) -> Optional[str]: ...
    @property
    def type(self) -> Optional[Union[FormatParameterType, int]]: ...
    @property
    def value(self) -> Optional[Union[int, str, float]]: ...
    @property
    def format(self) -> Optional[str]: ...


class InputSource:
    def __bool__(self) -> bool: ...
    def get_byte(self) -> Optional[int]: ...
    def unget_byte(self, value: int) -> Optional[bool]: ...
    def is_eof(self) -> Optional[bool]: ...


class FiledescriptorSource(InputSource):
    fd: int
    closefd: bool

    def __init__(
        self, fd: int = ..., *, closefd: bool = ..., buffering: int = ...
    ) -> None: ...
    def __bool__(self) -> bool: ...
    def close(self) -> int: ...
    def __enter__(self) -> "FiledescriptorSource": ...
    def __exit__(
        self,
        typ: Optional[Type[BaseException]],
        value: Optional[BaseException],
        traceback: Optional[TracebackType],
    ) -> None: ...


class Buffer:
    def __bool__(self) -> bool: ...


class StringBuffer(Buffer):
    @property
    def type(self) -> int: ...

    def __init__(self, type: Optional[Union[BufferType, int, str]]) -> None: ...
    def __bool__(self) -> bool: ...
    def __len__(self) -> int: ...
    def append(self, data: Any) -> None: ...
    def decode(self, encoding: str, errors: str = ...) -> str: ...
    def release(self) -> Optional[Union[str, bytes]]: ...


class OutputSink:
    def __bool__(self) -> bool: ...


class CallbackSink(OutputSink):
    callback: Any
    exception: Optional[BaseException]

    def __init__(
        self,
        callback: Optional[Callable[[Any], Any]] = ...,
        arg: Union[CallbackSinkArgFormat, int, str] = ...,
    ) -> None: ...
    def __bool__(self) -> bool: ...


class FiledescriptorSink(OutputSink):
    fd: int
    closefd: bool

    def __init__(
        self, fd: int = ..., *, closefd: bool = ..., buffering: int = ...
    ) -> None: ...
    def __bool__(self) -> bool: ...
    def __enter__(self) -> "FiledescriptorSink": ...
    def __exit__(
        self,
        typ: Optional[Type[BaseException]],
        value: Optional[BaseException],
        traceback: Optional[TracebackType],
    ) -> None: ...
    def close(self) -> int: ...
    def flush(self) -> None: ...


class VoidSink(OutputSink):
    def __bool__(self) -> bool: ...
    def release(self) -> None: ...


def tidy_document(
    input: Any,
    *,
    options: Optional[
        Union[
            Mapping[Any, _OptionValue],
            Iterable[Tuple[Any, _OptionValue]],
            Document,
        ]
    ] = ...,
    output: Optional[Union[str, Path, int, OutputSink, Buffer]] = ...,
    encoding: Union[DocumentEncoding, int, str] = ...,
    output_bom: bool = ...,
    quiet: bool = ...,
    force_output: bool = ...,
    message_callback: Optional[Callable[[Message], Any]] = ...,
    input_encoding: Optional[str] = ...,
    body_only: bool = ...,
) -> _TidyResult: ...


def tidy_fragment(
    input: Any,
    *,
    options: Optional[
        Union[
            Mapping[Any, _OptionValue],
            Iterable[Tuple[Any, _OptionValue]],
            Document,
        ]
    ] = ...,
    output: Optional[Union[str, Path, int, OutputSink, Buffer]] = ...,
    encoding: Union[DocumentEncoding, int, str] = ...,
    output_bom: bool = ...,
    quiet: bool = ...,
    force_output: bool = ...,
    message_callback: Optional[Callable[[Message], Any]] = ...,
    input_encoding: Optional[str] = ...,
    body_only: bool = ...,
) -> _TidyResult: ...


def lib_info() -> Dict[str, str]: ...
def set_language(code: str) -> None: ...
def get_language() -> Optional[str]: ...
