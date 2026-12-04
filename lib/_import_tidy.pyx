cdef extern from 'tidy.h' nogil:
    ctypedef struct TidyAllocator

    ctypedef void *__allocator_alloc(TidyAllocator *self, size_t nBytes) noexcept
    ctypedef void *__allocator_realloc(TidyAllocator *self, void *block, size_t nBytes) noexcept
    ctypedef void __allocator_free(TidyAllocator *self, void *block) noexcept
    ctypedef void __allocator_panic(TidyAllocator *self, ctmbstr msg) noexcept

    ctypedef struct TidyAllocatorVtbl:
        __allocator_alloc alloc
        __allocator_realloc realloc
        __allocator_free free
        __allocator_panic panic

    ctypedef struct TidyAllocator:
        const TidyAllocatorVtbl *vtbl

    ctypedef int TidyGetByteFunc(void *sourceData) noexcept
    ctypedef void TidyUngetByteFunc(void *sourceData, byte bt) noexcept
    ctypedef Bool TidyEOFFunc(void *sourceData) noexcept

    ctypedef void TidyPutByteFunc(void *sinkData, byte bt) noexcept

    ctypedef struct TidyInputSource:
        void *sourceData
        TidyGetByteFunc getByte
        TidyUngetByteFunc ungetByte
        TidyEOFFunc eof

    ctypedef struct TidyOutputSink:
        void *sinkData
        TidyPutByteFunc putByte

    enum:
        EndOfStream

    ctypedef struct __TidyDoc
    ctypedef struct __TidyOption
    ctypedef struct __TidyNode
    ctypedef struct __TidyAttr
    ctypedef struct __TidyMessage
    ctypedef struct __TidyMessageArgument

    ctypedef __TidyDoc *TidyDoc
    ctypedef __TidyOption *TidyOption
    ctypedef __TidyNode *TidyNode
    ctypedef __TidyAttr *TidyAttr
    ctypedef __TidyMessage *TidyMessage
    ctypedef __TidyMessageArgument *TidyMessageArgument

    ctmbstr tidyReleaseDate() noexcept
    ctmbstr tidyLibraryVersion() noexcept
    ctmbstr tidyPlatform() noexcept

    Bool tidySetLanguage(ctmbstr languageCode) noexcept
    ctmbstr tidyGetLanguage() noexcept

    ctypedef Bool TidyMessageCallback(TidyMessage tmessage) noexcept

    # Document

    ctypedef struct TidyBuffer

    TidyNode tidyGetRoot(TidyDoc tdoc) noexcept
    TidyNode tidyGetHtml(TidyDoc tdoc) noexcept
    TidyNode tidyGetHead(TidyDoc tdoc) noexcept
    TidyNode tidyGetBody(TidyDoc tdoc) noexcept
    TidyDoc tidyCreateWithAllocator(TidyAllocator *allocator) noexcept
    void tidyRelease(TidyDoc tdoc)
    int tidyStatus(TidyDoc tdoc)
    int tidyDetectedHtmlVersion(TidyDoc tdoc) noexcept
    Bool tidyDetectedXhtml(TidyDoc tdoc) noexcept
    Bool tidyDetectedGenericXml(TidyDoc tdoc) noexcept
    uint tidyErrorCount(TidyDoc tdoc)
    uint tidyWarningCount(TidyDoc tdoc) noexcept
    int tidyCleanAndRepair(TidyDoc tdoc) noexcept
    int tidyRunDiagnostics(TidyDoc tdoc) noexcept
    int tidyReportDoctype(TidyDoc tdoc) noexcept
    void tidySetAppData(TidyDoc tdoc, void *appData) noexcept
    void *tidyGetAppData(TidyDoc tdoc) noexcept
    void tidyErrorSummary(TidyDoc tdoc) noexcept
    void tidyGeneralInfo(TidyDoc tdoc) noexcept
    TidyIterator tidyOptGetPriorityAttrList(TidyDoc tdoc) noexcept
    ctmbstr tidyOptGetNextPriorityAttr(TidyDoc tdoc, TidyIterator *iter) noexcept
    TidyIterator tidyOptGetMutedMessageList(TidyDoc tdoc) noexcept
    ctmbstr tidyOptGetNextMutedMessage(TidyDoc tdoc, TidyIterator* iter) noexcept
    int tidySaveBuffer(TidyDoc tdoc, TidyBuffer *buf) noexcept
    int tidyOptSaveFile(TidyDoc tdoc, ctmbstr cfgfil) noexcept
    int tidySaveSink(TidyDoc tdoc, TidyOutputSink *sink) noexcept
    int tidySetErrorBuffer(TidyDoc tdoc,  TidyBuffer *errbuf) noexcept
    int tidySetErrorSink(TidyDoc tdoc, TidyOutputSink *sink) noexcept
    int tidyParseSource(TidyDoc tdoc, TidyInputSource *source) noexcept
    int tidySaveFile(TidyDoc tdoc, ctmbstr filename) noexcept
    int tidySaveStdout(TidyDoc tdoc)
    int tidySetInCharEncoding(TidyDoc tdoc, ctmbstr encnam) noexcept
    Bool tidySetMessageCallback(TidyDoc tdoc, TidyMessageCallback filtCallback) noexcept
    int tidyLoadConfig(TidyDoc tdoc, ctmbstr configFile) noexcept
    int tidyLoadConfigEnc(TidyDoc tdoc, ctmbstr configFile, ctmbstr charenc) noexcept
    int tidySetOutCharEncoding(TidyDoc tdoc, ctmbstr encnam) noexcept
    int tidyParseString(TidyDoc tdoc, ctmbstr content) noexcept
    int tidyParseBuffer(TidyDoc tdoc, TidyBuffer *buf) noexcept
    int tidyParseFile(TidyDoc tdoc, ctmbstr filename) noexcept
    int tidyOptSaveSink(TidyDoc tdoc, TidyOutputSink *sink) noexcept

    # Node

    TidyNode tidyGetParent(TidyNode tnod) noexcept
    TidyNode tidyGetChild(TidyNode tnod) noexcept
    TidyNode tidyGetNext(TidyNode tnod) noexcept
    TidyNode tidyGetPrev(TidyNode tnod) noexcept
    TidyNode tidyDiscardElement(TidyDoc tdoc, TidyNode tnod) noexcept
    TidyNodeType tidyNodeGetType(TidyNode tnod) noexcept
    ctmbstr tidyNodeGetName(TidyNode tnod) noexcept
    Bool tidyNodeIsText(TidyNode tnod) noexcept
    TidyTagId tidyNodeGetId(TidyNode tnod) noexcept
    uint tidyNodeLine(TidyNode tnod) noexcept
    uint tidyNodeColumn(TidyNode tnod) noexcept
    TidyAttr tidyAttrGetById(TidyNode tnod, TidyAttrId attId) noexcept

    # Attribute

    TidyAttr tidyAttrFirst(TidyNode tnod) noexcept
    TidyAttr tidyAttrNext(TidyAttr tattr) noexcept
    ctmbstr tidyAttrName(TidyAttr tattr) noexcept
    ctmbstr tidyAttrValue(TidyAttr tattr) noexcept
    void tidyAttrDiscard(TidyDoc itdoc, TidyNode tnod, TidyAttr tattr) noexcept
    TidyAttrId tidyAttrGetId(TidyAttr tattr) noexcept
    Bool tidyAttrIsEvent(TidyAttr tattr) noexcept

    # Options

    TidyOptionId tidyOptGetId(TidyOption opt) noexcept
    TidyOptionId tidyOptGetIdForName(ctmbstr optnam) noexcept
    TidyIterator tidyGetOptionList(TidyDoc tdoc) noexcept
    TidyOption tidyGetNextOption(TidyDoc tdoc, TidyIterator *pos) noexcept
    TidyOption tidyGetOption(TidyDoc tdoc, TidyOptionId optId) noexcept
    TidyOption tidyGetOptionByName(TidyDoc tdoc, ctmbstr optnam) noexcept
    ctmbstr tidyOptGetName(TidyOption opt) noexcept
    TidyOptionType tidyOptGetType(TidyOption opt) noexcept
    Bool tidyOptionIsList(TidyOption opt) noexcept
    Bool tidyOptIsReadOnly(TidyOption opt) noexcept
    TidyConfigCategory tidyOptGetCategory(TidyOption opt) noexcept
    ctmbstr tidyOptGetDefault(TidyOption opt) noexcept
    ulong tidyOptGetDefaultInt(TidyOption opt) noexcept
    Bool tidyOptGetDefaultBool(TidyOption opt) noexcept
    TidyIterator tidyOptGetPickList(TidyOption opt) noexcept
    ctmbstr tidyOptGetNextPick(TidyOption opt, TidyIterator *pos) noexcept
    TidyIterator tidyOptGetDocLinksList(TidyDoc tdoc, TidyOption opt) noexcept
    TidyOption tidyOptGetNextDocLinks(TidyDoc tdoc, TidyIterator *pos) noexcept

    # Option Value Functions

    ctmbstr tidyOptGetValue(TidyDoc tdoc, TidyOptionId optId) noexcept
    Bool tidyOptSetValue(TidyDoc tdoc, TidyOptionId optId, ctmbstr val) noexcept
    Bool tidyOptParseValue(TidyDoc tdoc, ctmbstr optnam, ctmbstr val) noexcept
    ulong tidyOptGetInt(TidyDoc tdoc, TidyOptionId optId) noexcept
    Bool tidyOptSetInt(TidyDoc tdoc, TidyOptionId optId, ulong val) noexcept
    Bool tidyOptGetBool(TidyDoc tdoc, TidyOptionId optId) noexcept
    Bool tidyOptSetBool(TidyDoc tdoc, TidyOptionId optId, Bool val) noexcept
    Bool tidyOptResetToDefault(TidyDoc tdoc, TidyOptionId opt) noexcept
    Bool tidyOptResetAllToDefault(TidyDoc tdoc) noexcept
    Bool tidyOptSnapshot(TidyDoc tdoc) noexcept
    Bool tidyOptResetToSnapshot(TidyDoc tdoc) noexcept
    Bool tidyOptDiffThanDefault(TidyDoc tdoc) noexcept
    Bool tidyOptDiffThanSnapshot(TidyDoc tdoc) noexcept
    Bool tidyOptCopyConfig(TidyDoc tdocTo, TidyDoc tdocFrom) noexcept
    ctmbstr tidyOptGetEncName(TidyDoc tdoc, TidyOptionId optId) noexcept
    ctmbstr tidyOptGetCurrPick(TidyDoc tdoc, TidyOptionId optId) noexcept
    TidyIterator tidyOptGetDeclTagList(TidyDoc tdoc) noexcept
    ctmbstr tidyOptGetNextDeclTag(TidyDoc tdoc, TidyOptionId optId, TidyIterator *iter) noexcept
    TidyIterator tidyOptGetPriorityAttrList(TidyDoc tdoc) noexcept
    ctmbstr tidyOptGetNextPriorityAttr(TidyDoc tdoc, TidyIterator *iter) noexcept
    TidyIterator tidyOptGetMutedMessageList(TidyDoc tdoc) noexcept
    ctmbstr tidyOptGetNextMutedMessage(TidyDoc tdoc, TidyIterator *iter) noexcept
    ctmbstr tidyOptGetDoc(TidyDoc tdoc, TidyOption opt) noexcept
    TidyIterator tidyOptGetDocLinksList(TidyDoc tdoc, TidyOption opt) noexcept
    TidyOption tidyOptGetNextDocLinks(TidyDoc tdoc, TidyIterator *pos) noexcept

    # Message

    TidyDoc tidyGetMessageDoc(TidyMessage tmessage) noexcept
    uint tidyGetMessageCode(TidyMessage tmessage) noexcept
    ctmbstr tidyGetMessageKey(TidyMessage tmessage) noexcept
    int tidyGetMessageLine(TidyMessage tmessage) noexcept
    int tidyGetMessageColumn(TidyMessage tmessage) noexcept
    TidyReportLevel tidyGetMessageLevel(TidyMessage tmessage) noexcept
    Bool tidyGetMessageIsMuted(TidyMessage tmessage) noexcept
    ctmbstr tidyGetMessageFormatDefault(TidyMessage tmessage) noexcept
    ctmbstr tidyGetMessageFormat(TidyMessage tmessage) noexcept
    ctmbstr tidyGetMessageDefault(TidyMessage tmessage) noexcept
    ctmbstr tidyGetMessage(TidyMessage tmessage) noexcept
    ctmbstr tidyGetMessagePosDefault(TidyMessage tmessage) noexcept
    ctmbstr tidyGetMessagePos(TidyMessage tmessage) noexcept
    ctmbstr tidyGetMessagePrefixDefault(TidyMessage tmessage) noexcept
    ctmbstr tidyGetMessagePrefix(TidyMessage tmessage) noexcept
    ctmbstr tidyGetMessageOutputDefault(TidyMessage tmessage) noexcept
    ctmbstr tidyGetMessageOutput(TidyMessage tmessage) noexcept
    TidyIterator tidyGetMessageArguments(TidyMessage tmessage) noexcept
    TidyMessageArgument tidyGetNextMessageArgument(TidyMessage tmessage, TidyIterator *iter) noexcept
    TidyFormatParameterType tidyGetArgType(TidyMessage tmessage, TidyMessageArgument *arg) noexcept
    ctmbstr tidyGetArgFormat(TidyMessage tmessage, TidyMessageArgument *arg) noexcept
    ctmbstr tidyGetArgValueString(TidyMessage tmessage, TidyMessageArgument *arg) noexcept
    uint tidyGetArgValueUInt(TidyMessage tmessage, TidyMessageArgument *arg) noexcept
    int tidyGetArgValueInt(TidyMessage tmessage, TidyMessageArgument *arg) noexcept
    double tidyGetArgValueDouble(TidyMessage tmessage, TidyMessageArgument *arg) noexcept

    # Input source

    uint tidyGetByte(TidyInputSource *source) noexcept
    void tidyUngetByte(TidyInputSource *source, uint byteValue) noexcept
    Bool tidyIsEOF(TidyInputSource *source) noexcept


cdef extern from 'tidybuffio.h' nogil:
    ctypedef struct TidyBuffer:
        TidyAllocator *allocator
        byte *bp
        uint size
        uint allocated
        uint next

    void tidyBufInitWithAllocator(TidyBuffer *buf, TidyAllocator *allocator) noexcept
    void tidyBufCheckAlloc(TidyBuffer *buf, uint allocSize, uint chunkSize) noexcept

    void tidyBufFree(TidyBuffer *buf) noexcept
    void tidyBufAppend(TidyBuffer *buf, void *vp, uint size) noexcept
    void tidyBufPutByte(TidyBuffer *buf, byte bv) noexcept
    int tidyBufPopByte(TidyBuffer *buf) noexcept
    int tidyBufGetByte(TidyBuffer *buf) noexcept
    Bool tidyBufEndOfInput(TidyBuffer *buf) noexcept
    void tidyBufUngetByte(TidyBuffer *buf, byte bv) noexcept
    void tidyInitOutputBuffer(TidyOutputSink *outp, TidyBuffer *buf) noexcept
    void tidyBufAttach(TidyBuffer *buf, byte *bp, uint size) noexcept
    void tidyBufDetach(TidyBuffer *buf) noexcept
