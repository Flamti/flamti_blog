"""HTML из буфера обмена (Notion, Google Docs, браузер) → Markdown для поста.

Только стандартная библиотека. Поддерживается: заголовки, абзацы, жирный/курсив/зачёркнутый
(теги и inline-стили), код в строке и блоки кода, ссылки, списки (вложенные, нумерованные,
чек-листы), цитаты, линии, таблицы. Картинки из текста убираются и возвращаются списком адресов,
чтобы приложение скачало и сжало их как обычно.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from html.parser import HTMLParser

VOID = {"br", "hr", "img", "input", "meta", "link", "wbr", "col", "area", "base", "source"}
SKIP = {"script", "style", "head", "title", "template", "noscript", "svg", "button"}
BLOCK = {"p", "div", "section", "article", "header", "footer", "main", "body", "html", "figure",
         "figcaption", "details", "summary", "aside", "nav", "address", "dl", "dt", "dd", "center",
         "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "li", "blockquote", "pre", "hr", "table"}
# Признаки того, что в HTML есть форматирование; без них вставляем как обычный текст
FORMAT_TAGS = {"b", "strong", "i", "em", "s", "del", "strike", "code", "pre", "a", "h1", "h2", "h3",
               "h4", "h5", "h6", "ul", "ol", "blockquote", "table", "img", "hr", "mark"}


@dataclass
class Node:
    tag: str
    attrs: dict = field(default_factory=dict)
    children: list = field(default_factory=list)
    parent: "Node | None" = None


class _Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("root")
        self.cur = self.root
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if self.skip or tag in SKIP:
            if tag not in VOID:
                self.skip += 1
            return
        n = Node(tag, {k: (v or "") for k, v in attrs}, [], self.cur)
        self.cur.children.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        if not self.skip and tag not in SKIP:
            self.cur.children.append(Node(tag, {k: (v or "") for k, v in attrs}, [], self.cur))

    def handle_endtag(self, tag):
        if self.skip:
            if tag not in VOID:
                self.skip -= 1
            return
        n = self.cur
        while n is not self.root and n.tag != tag:  # незакрытые теги закрываем вместе с родителем
            n = n.parent
        if n is not self.root:
            self.cur = n.parent

    def handle_data(self, data):
        if not self.skip:
            self.cur.children.append(data)


def _style(n: Node) -> str:
    return n.attrs.get("style", "").lower().replace(" ", "")


def _is_bold(n: Node) -> bool:
    st = _style(n)
    if re.search(r"font-weight:(normal|400|300|lighter)", st):
        return False  # Google Docs оборачивает весь текст в <b style="font-weight:normal">
    return n.tag in ("b", "strong") or bool(re.search(r"font-weight:(bold|bolder|[6-9]00)", st))


def _is_italic(n: Node) -> bool:
    return n.tag in ("i", "em") or "font-style:italic" in _style(n)


def _is_strike(n: Node) -> bool:
    return n.tag in ("s", "del", "strike") or "line-through" in _style(n)


def _wrap(text: str, mark: str) -> str:
    """**жирный** без пробелов внутри маркеров: ' слово ' → ' **слово** '."""
    m = re.match(r"^(\s*)(.*?)(\s*)$", text, re.S)
    lead, core, trail = m.groups()
    return f"{lead}{mark}{core}{mark}{trail}" if core else text


def _text_of(n, pre=False) -> str:
    if isinstance(n, str):
        return n
    if n.tag == "br":
        return "\n"
    return "".join(_text_of(c, pre) for c in n.children)


def _md_url(url: str) -> str:
    url = url.strip().replace(" ", "%20").replace("(", "%28").replace(")", "%29")
    return url


def _code_span(text: str) -> str:
    text = text.replace("\n", " ")
    ticks = "`"
    while ticks in text:
        ticks += "`"
    pad = " " if text.startswith("`") or text.endswith("`") else ""
    return f"{ticks}{pad}{text}{pad}{ticks}"


class _Converter:
    def __init__(self):
        self.images: list[str] = []

    # ------------------------------------------------------------ строчное

    def inline(self, nodes, ctx=frozenset()) -> str:
        out = []
        for n in nodes:
            if isinstance(n, str):
                t = re.sub(r"[ \t\r\n\f]+", " ", n.replace("\xa0", " "))
                out.append(t.replace("*", r"\*"))
                continue
            tag = n.tag
            if tag == "br":
                out.append("  \n")
            elif tag == "img":
                src = n.attrs.get("src", "")
                if src.startswith(("http://", "https://")) and src not in self.images:
                    self.images.append(src)
            elif tag == "input" and n.attrs.get("type") == "checkbox":
                continue
            elif tag == "code" and "code" not in ctx:
                out.append(_code_span(_text_of(n)))
            elif tag == "a" and "a" not in ctx:
                href = n.attrs.get("href", "").strip()
                inner = self.inline(n.children, ctx | {"a"}).strip()
                if not href or href.startswith(("javascript:", "#")):
                    out.append(inner)
                elif not inner or inner == href:
                    out.append(href)
                else:
                    out.append(f"[{inner}]({_md_url(href)})")
            else:
                inner = self.inline(n.children, ctx | self._marks(n))
                if _is_strike(n) and "~~" not in ctx:
                    inner = _wrap(inner, "~~")
                if _is_italic(n) and "*" not in ctx:
                    inner = _wrap(inner, "*")
                if _is_bold(n) and "**" not in ctx:
                    inner = _wrap(inner, "**")
                if tag in BLOCK and inner.strip():  # блок внутри строчного элемента — отдельной строкой
                    inner = "\n" + inner.strip() + "\n"
                out.append(inner)
        return "".join(out)

    @staticmethod
    def _marks(n: Node) -> set:
        s = set()
        if _is_bold(n):
            s.add("**")
        if _is_italic(n):
            s.add("*")
        if _is_strike(n):
            s.add("~~")
        return s

    # ------------------------------------------------------------ блочное

    def blocks(self, nodes, ctx=frozenset()) -> list[str]:
        out, buf = [], []

        def flush():
            text = self.inline(buf, ctx)
            lines = [ln.strip() for ln in text.split("\n")]
            # пустая строка внутри — граница абзацев, одиночный перевод — жёсткий перенос (<br>)
            for para in re.split(r"\n{2,}", "\n".join(lines).strip()):
                if para.strip():
                    out.append(para.replace("\n", "  \n"))
            buf.clear()

        for n in nodes:
            if isinstance(n, Node) and n.tag in BLOCK:
                flush()
                out.extend(self.block(n, ctx))
            elif isinstance(n, Node) and _has_block(n):
                # строчный элемент с блоками внутри (Google Docs: <b><p>…</p><ul>…</ul></b>)
                flush()
                out.extend(self.blocks(n.children, ctx | self._marks(n)))
            else:
                buf.append(n)
        flush()
        return out

    def block(self, n: Node, ctx) -> list[str]:
        tag = n.tag
        cctx = ctx | self._marks(n)
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            # Заголовок поста — это title, поэтому h1 из Notion становится разделом (##)
            level = min(6, int(tag[1]) + 1)
            text = re.sub(r"\s+", " ", self.inline(n.children, ctx | {"**"})).strip()
            return [f"{'#' * level} {text}"] if text else []
        if tag == "hr":
            return ["---"]
        if tag == "pre":
            code = _text_of(n, True).replace("\xa0", " ").strip("\n")
            lang = ""
            for c in [n] + [c for c in n.children if isinstance(c, Node)]:
                m = re.search(r"(?:language|lang)-([\w+#-]+)", c.attrs.get("class", ""))
                if m:
                    lang = m.group(1)
                    break
            fence = "```"
            while fence in code:
                fence += "`"
            return [f"{fence}{lang}\n{code}\n{fence}"]
        if tag == "blockquote":
            inner = "\n\n".join(self.blocks(n.children, cctx))
            return ["\n".join(("> " + ln) if ln else ">" for ln in inner.split("\n"))] if inner else []
        if tag in ("ul", "ol"):
            return [self.list_(n, ctx)]
        if tag == "table":
            return [self.table(n, ctx)]
        if tag == "li":  # li без ul/ol
            return [self.list_(Node("ul", {}, [n]), ctx)]
        return self.blocks(n.children, cctx)

    def list_(self, n: Node, ctx) -> str:
        ordered = n.tag == "ol"
        try:
            num = int(n.attrs.get("start", "1"))
        except ValueError:
            num = 1
        items = []
        for li in n.children:
            if isinstance(li, str):
                if li.strip():
                    li = Node("li", {}, [li])
                else:
                    continue
            if li.tag in ("ul", "ol"):  # вложенный список прямо в ul (бывает в Google Docs)
                sub = self.list_(li, ctx)
                if items:
                    items[-1] += "\n" + "\n".join("  " + ln if ln else ln for ln in sub.split("\n"))
                else:
                    items.append(sub)
                continue
            marker = f"{num}. " if ordered else "- "
            num += 1
            check = self._checkbox(li)
            parts = self.blocks(li.children, ctx)
            body = "\n".join(parts) if parts else ""
            if check is not None:
                body = ("[x] " if check else "[ ] ") + body
            pad = " " * len(marker)
            lines = body.split("\n")
            items.append(marker + lines[0] + "".join("\n" + (pad + ln if ln else "") for ln in lines[1:]))
        return "\n".join(items)

    @staticmethod
    def _checkbox(li: Node):
        """True/False для пункта чек-листа, None — обычный пункт."""
        stack = [li]
        while stack:
            n = stack.pop()
            if n is not li and n.tag in ("ul", "ol"):
                continue
            if n.tag == "input" and n.attrs.get("type") == "checkbox":
                return "checked" in n.attrs
            cls = n.attrs.get("class", "")
            if "checkbox-on" in cls:
                return True
            if "checkbox-off" in cls:
                return False
            if n.attrs.get("aria-checked") in ("true", "false") and n.attrs.get("role") == "checkbox":
                return n.attrs["aria-checked"] == "true"
            stack.extend(c for c in n.children if isinstance(c, Node))
        return None

    def table(self, n: Node, ctx) -> str:
        rows = []
        stack = [n]
        while stack:  # tr в любом из thead/tbody/tfoot, по порядку
            cur = stack.pop(0)
            for c in cur.children:
                if isinstance(c, Node):
                    if c.tag == "tr":
                        rows.append(c)
                    elif c.tag in ("thead", "tbody", "tfoot"):
                        stack.append(c)
        table = []
        for tr in rows:
            cells = [c for c in tr.children if isinstance(c, Node) and c.tag in ("td", "th")]
            table.append([re.sub(r"\s+", " ", " ".join(self.blocks(c.children, ctx))).replace("|", r"\|").strip()
                          for c in cells])
        if not table:
            return ""
        width = max(len(r) for r in table)
        table = [r + [""] * (width - len(r)) for r in table]
        lines = ["| " + " | ".join(table[0]) + " |", "|" + "---|" * width]
        lines += ["| " + " | ".join(r) + " |" for r in table[1:]]
        return "\n".join(lines)


def _has_block(n: Node) -> bool:
    return any(isinstance(c, Node) and (c.tag in BLOCK or _has_block(c)) for c in n.children)


def _has_formatting(n: Node) -> bool:
    for c in n.children:
        if isinstance(c, Node):
            if c.tag in FORMAT_TAGS and not (c.tag in ("b", "strong") and not _is_bold(c)):
                return True
            st = _style(c)
            if re.search(r"font-weight:(bold|bolder|[6-9]00)|font-style:italic|line-through", st):
                return True
            if _has_formatting(c):
                return True
    return False


def html_to_markdown(html: str) -> tuple[str, list[str]] | None:
    """Возвращает (markdown, адреса картинок) или None, если форматирования нет — тогда лучше
    вставить обычный текст из буфера (так сохраняются отступы кода из редакторов и т. п.)."""
    m = re.search(r"<!--StartFragment-->(.*)<!--EndFragment-->", html, re.S)
    if m:  # Chromium/Electron кладут вокруг фрагмента лишнюю обёртку
        html = m.group(1)
    b = _Builder()
    b.feed(html)
    b.close()
    if not _has_formatting(b.root):
        return None
    conv = _Converter()
    md = "\n\n".join(x for x in conv.blocks(b.root.children) if x.strip())
    md = re.sub(r"\n{3,}", "\n\n", md).strip("\n")
    return md, conv.images
