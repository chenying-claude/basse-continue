"""Generate both Basse continue themes (nuit + jour). Edit a palette, rerun."""
import json
from pathlib import Path

NUIT = dict(
    type="dark", name="Basse continue",
    bg="#1C1A1B", bg2="#171516", bg3="#232022", line="#2A2528",
    fg="#E8DFDA", fg2="#CFC4C0", dim="#958780", faint="#6E6366", faint2="#8C8083",
    kw="#FFC0CB", str="#9DB4E0", fn="#E8906A", num="#D4A5C0", type_="#DCC9A8",
    op="#D9707F", param="#E8C8CF", green="#9FC2A4", err="#FF8A9A", warn="#E8B06A",
    accent="#FFC0CB", accent_ink="#1C1A1B", button="#C4566A", button_hover="#D9707F",
    sel="#4A3640", sel2="#3A2E33", hover="#2A2427", find="#7A3B4F", find2="#5A303F80",
    whitespace="#3A3235", indent_active="#4A3F43", debug="#800020",
    ansi=dict(black="#2A2528", red="#D9707F", green="#9FC2A4", yellow="#DCC9A8", blue="#9DB4E0",
              magenta="#D4A5C0", cyan="#9CC9C9", white="#E8DFDA",
              bblack="#6E6366", bred="#FF8A9A", bgreen="#B5D6B9", byellow="#EBDDBF", bblue="#B9CBEC",
              bmagenta="#FFC0CB", bcyan="#B8DCDC", bwhite="#FFFFFF"),
)

JOUR = dict(
    type="light", name="Basse continue · Jour",
    bg="#FBF7F4", bg2="#F3EDE9", bg3="#F7F1ED", line="#E6DCD6",
    fg="#2A2326", fg2="#4A3F43", dim="#776A64", faint="#A89A94", faint2="#857873",
    kw="#A3245A", str="#1F48B8", fn="#A34A1C", num="#7A3E8A", type_="#7A5A12",
    op="#B03A55", param="#6E3A4E", green="#2F6B3F", err="#B3261E", warn="#8A5A00",
    accent="#C4566A", accent_ink="#FFFFFF", button="#A3245A", button_hover="#B03A55",
    sel="#F2CCD6", sel2="#F5DDE3", hover="#EFE6E1", find="#F0B8C6", find2="#F6D7DF",
    whitespace="#DDD2CC", indent_active="#CBBDB6", debug="#800020",
    ansi=dict(black="#2A2326", red="#B03A55", green="#2F6B3F", yellow="#7A5A12", blue="#1F48B8",
              magenta="#7A3E8A", cyan="#1E6B6B", white="#E6DCD6",
              bblack="#776A64", bred="#A3245A", bgreen="#3C8050", byellow="#8A6A1A", bblue="#002FA7",
              bmagenta="#C4566A", bcyan="#2A7F7F", bwhite="#FBF7F4"),
)


def colors(p):
    a = p["ansi"]
    return {
        "editor.background": p["bg"], "editor.foreground": p["fg"],
        "editorLineNumber.foreground": p["faint"], "editorLineNumber.activeForeground": p["accent"],
        "editorCursor.foreground": p["accent"],
        "editor.selectionBackground": p["sel"], "editor.inactiveSelectionBackground": p["sel2"],
        "editor.lineHighlightBackground": p["bg3"], "editor.lineHighlightBorder": "#00000000",
        "editor.findMatchBackground": p["find"], "editor.findMatchHighlightBackground": p["find2"],
        "editor.wordHighlightBackground": p["sel2"],
        "editorBracketMatch.background": p["sel2"], "editorBracketMatch.border": p["op"],
        "editorIndentGuide.background1": p["line"], "editorIndentGuide.activeBackground1": p["indent_active"],
        "editorWhitespace.foreground": p["whitespace"],
        "editorGutter.addedBackground": p["green"], "editorGutter.modifiedBackground": p["str"],
        "editorGutter.deletedBackground": p["op"],
        "editorError.foreground": p["err"], "editorWarning.foreground": p["warn"], "editorInfo.foreground": p["str"],
        "activityBar.background": p["bg2"], "activityBar.foreground": p["accent"],
        "activityBar.inactiveForeground": p["faint2"], "activityBar.activeBorder": p["accent"],
        "activityBarBadge.background": p["accent"], "activityBarBadge.foreground": p["accent_ink"],
        "sideBar.background": p["bg2"], "sideBar.foreground": p["fg2"], "sideBarTitle.foreground": p["dim"],
        "sideBarSectionHeader.background": p["bg2"], "sideBarSectionHeader.foreground": p["fg2"],
        "list.activeSelectionBackground": p["sel2"], "list.activeSelectionForeground": p["fg"],
        "list.hoverBackground": p["hover"], "list.inactiveSelectionBackground": p["hover"],
        "list.highlightForeground": p["kw"], "list.focusOutline": "#00000000",
        "titleBar.activeBackground": p["bg2"], "titleBar.activeForeground": p["fg2"],
        "titleBar.inactiveBackground": p["bg2"],
        "tab.activeBackground": p["bg"], "tab.activeForeground": p["fg"], "tab.inactiveBackground": p["bg2"],
        "tab.inactiveForeground": p["faint2"], "tab.activeBorderTop": p["accent"], "tab.border": p["bg2"],
        "editorGroupHeader.tabsBackground": p["bg2"],
        "statusBar.background": p["bg2"], "statusBar.foreground": p["dim"],
        "statusBar.debuggingBackground": p["debug"], "statusBar.noFolderBackground": p["bg2"],
        "statusBarItem.remoteBackground": p["sel2"], "statusBarItem.remoteForeground": p["kw"],
        "panel.background": p["bg2"], "panel.border": p["line"],
        "panelTitle.activeForeground": p["fg"], "panelTitle.activeBorder": p["accent"],
        "terminal.background": p["bg2"], "terminal.foreground": p["fg"], "terminalCursor.foreground": p["accent"],
        **{f"terminal.ansi{k}": a[v] for k, v in [
            ("Black", "black"), ("Red", "red"), ("Green", "green"), ("Yellow", "yellow"), ("Blue", "blue"),
            ("Magenta", "magenta"), ("Cyan", "cyan"), ("White", "white"),
            ("BrightBlack", "bblack"), ("BrightRed", "bred"), ("BrightGreen", "bgreen"),
            ("BrightYellow", "byellow"), ("BrightBlue", "bblue"), ("BrightMagenta", "bmagenta"),
            ("BrightCyan", "bcyan"), ("BrightWhite", "bwhite")]},
        "input.background": p["bg3"], "input.border": p["line"], "input.foreground": p["fg"],
        "input.placeholderForeground": p["faint2"], "focusBorder": p["button"],
        "button.background": p["button"], "button.foreground": "#FFFFFF", "button.hoverBackground": p["button_hover"],
        "badge.background": p["accent"], "badge.foreground": p["accent_ink"],
        "scrollbarSlider.background": p["line"] + "99", "scrollbarSlider.hoverBackground": p["indent_active"] + "99",
        "scrollbarSlider.activeBackground": p["indent_active"] + "CC",
        "widget.shadow": "#00000033", "editorWidget.background": p["bg3"], "editorWidget.border": p["line"],
        "editorSuggestWidget.background": p["bg3"], "editorSuggestWidget.selectedBackground": p["sel2"],
        "editorSuggestWidget.highlightForeground": p["kw"],
        "editorHoverWidget.background": p["bg3"], "editorHoverWidget.border": p["line"],
        "peekView.border": p["accent"], "peekViewEditor.background": p["bg2"], "peekViewResult.background": p["bg2"],
        "minimap.background": p["bg"], "breadcrumb.foreground": p["faint2"], "breadcrumb.focusForeground": p["fg"],
        "gitDecoration.modifiedResourceForeground": p["str"], "gitDecoration.untrackedResourceForeground": p["green"],
        "gitDecoration.deletedResourceForeground": p["op"], "gitDecoration.ignoredResourceForeground": p["faint"],
        "textLink.foreground": p["kw"], "textLink.activeForeground": p["op"],
        "textPreformat.foreground": p["type_"], "textBlockQuote.background": p["bg3"],
    }


def t(scope, color, style=None):
    s = {"foreground": color}
    if style:
        s["fontStyle"] = style
    return {"scope": scope, "settings": s}


def tokens(p):
    return [
        t(["comment", "punctuation.definition.comment"], p["dim"], "italic"),
        t(["keyword", "storage.type", "storage.modifier", "keyword.control"], p["kw"]),
        t(["keyword.operator", "punctuation.separator", "punctuation.accessor", "punctuation.terminator"], p["op"]),
        t(["string", "string.quoted", "punctuation.definition.string"], p["str"]),
        t(["constant.character.escape", "string.regexp"], p["num"]),
        t(["constant.numeric", "constant.language", "constant.other", "support.constant"], p["num"]),
        t(["entity.name.function", "support.function", "variable.function"], p["fn"]),
        t(["entity.name.type", "entity.name.class", "support.type", "support.class",
           "entity.other.inherited-class"], p["type_"]),
        t(["variable", "variable.other", "meta.definition.variable"], p["fg"]),
        t(["variable.parameter"], p["param"], "italic"),
        t(["variable.language", "variable.language.this", "variable.language.self"], p["kw"], "italic"),
        t(["entity.name.tag", "punctuation.definition.tag"], p["kw"]),
        t(["entity.other.attribute-name"], p["fn"], "italic"),
        t(["support.type.property-name", "meta.object-literal.key"], p["type_"]),
        t(["entity.name.decorator", "meta.decorator", "punctuation.decorator"], p["fn"]),
        t(["markup.heading", "entity.name.section"], p["kw"], "bold"),
        t(["markup.bold"], p["fg"], "bold"),
        t(["markup.italic"], p["fg"], "italic"),
        t(["markup.inline.raw", "markup.fenced_code"], p["type_"]),
        t(["markup.underline.link", "string.other.link"], p["str"], "underline"),
        t(["markup.quote"], p["dim"], "italic"),
        t(["markup.inserted"], p["green"]), t(["markup.deleted"], p["op"]), t(["markup.changed"], p["str"]),
        t(["invalid"], p["err"]),
    ]


def theme(p):
    return {
        "name": p["name"], "type": p["type"], "semanticHighlighting": True,
        "colors": colors(p), "tokenColors": tokens(p),
        "semanticTokenColors": {
            "parameter": {"foreground": p["param"], "italic": True},
            "selfParameter": {"foreground": p["kw"], "italic": True},
            "function": p["fn"], "method": p["fn"], "class": p["type_"], "type": p["type_"],
            "enumMember": p["num"], "property": p["fg"],
        },
    }


out_dir = Path(__file__).resolve().parent.parent / "themes"
out_dir.mkdir(exist_ok=True)
for fname, pal in [("basse-continue.json", NUIT), ("basse-continue-jour.json", JOUR)]:
    (out_dir / fname).write_text(json.dumps(theme(pal), ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote", fname)
