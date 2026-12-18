"""Gộp mọi module trong thư mục modules/ vào EnglishEZ.html thành module có sẵn (mặc định).

Chạy:  python3 tools/embed_builtin.py

- modules/*.mmc  -> thẻ <script id="builtin-mods">  (từ vựng)
- modules/*.mmg  -> thẻ <script id="builtin-gram">  (ngữ pháp)
- modules/*.mme  -> thẻ <script id="builtin-exams"> (đề ôn thi dạng bài kiểm tra, tab Bài học → Đề thi)
Module cùng id đã có sẵn thì được thay bằng bản mới; các module gốc khác giữ nguyên.
Id giữ đúng như khi nhập file (mmc:<id>, mmg:<id>) nên tiến độ học cũ của bé vẫn còn.
Thứ tự: theo tên file (unit-1-3, unit-4, unit-5, ...), xếp sau các module gốc của app.
Sau khi chạy nhớ tăng số phiên bản CACHE trong sw.js.
"""
import glob, json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
HTML = os.path.join(ROOT, "EnglishEZ.html")


def s(v):
    return "" if v is None else str(v).strip()


def safe_img(v):
    v = s(v)
    return v if re.match(r"^(data:image/|https?://)", v, re.I) else ""


def name_of(raw):
    n = raw.get("name")
    if isinstance(n, str):
        n = {"vi": n, "en": n}
    return {"vi": s(n.get("vi") or n.get("en")), "en": s(n.get("en") or n.get("vi"))}


def norm_vocab(raw):
    """Giống normModule() trong app."""
    assert raw.get("format") == "mmc" and raw.get("id")
    units = []
    for ui, u in enumerate(raw["units"]):
        words, seen = [], set()
        for x in u.get("words", []):
            w, vi = s(x.get("word", x.get("w"))), s(x.get("meaning", x.get("vi")))
            if not w or not vi or w.lower() in seen:
                continue
            seen.add(w.lower())
            o = {"w": w, "vi": vi, "ipa": s(x.get("ipa")), "pos": s(x.get("pos")),
                 "ex": s(x.get("example", x.get("ex"))), "exVi": s(x.get("example_vi", x.get("exVi"))),
                 "icon": s(x.get("icon")) or "🖼️"}
            img = safe_img(x.get("image", x.get("img")))
            if img:
                o["img"] = img
            words.append(o)
        if words:
            units.append({"title": s(u.get("title")) or f"Unit {ui + 1}",
                          "img": safe_img(u.get("image", u.get("img"))), "icon": s(u.get("icon")), "words": words})
    return {"id": "mmc:" + s(raw["id"]), "name": name_of(raw), "icon": s(raw.get("icon")) or "📦", "units": units}


def norm_grammar(raw):
    """Giống normGrammar() trong app."""
    assert raw.get("format") == "mmg" and raw.get("id")
    units = []
    for ui, u in enumerate(raw["units"]):
        src = u.get("questions") or u.get("exercises") or []
        qs = []
        for x in src:
            q = s(x.get("question", x.get("q")))
            opts = []
            for o in (x.get("options") or x.get("choices") or []):
                o = s(o)
                if o and o not in opts:
                    opts.append(o)
            a = x.get("answer", x.get("ans"))
            ans = s(opts[a]) if isinstance(a, int) and a < len(opts) else s(a)
            if q and len(opts) >= 2 and ans in opts:
                qs.append({"q": q, "opts": opts, "ans": ans,
                           "ex": s(x.get("explain", x.get("explanation", x.get("ex")))),
                           "nt": s(x.get("note", x.get("nt")))})
        if qs:
            units.append({"title": s(u.get("title")) or f"Unit {ui + 1}", "note": s(u.get("note", u.get("theory"))),
                          "img": safe_img(u.get("image", u.get("img"))), "icon": s(u.get("icon")),
                          "group": s(u.get("group")), "questions": qs})
    return {"id": "mmg:" + s(raw["id"]), "name": name_of(raw), "icon": s(raw.get("icon")) or "✍️",
            "kind": "mmg", "units": units}


def norm_exam(raw):
    """Đề ôn thi: kiểm tra cấu trúc rồi giữ nguyên (app đọc trực tiếp)."""
    assert raw.get("format") == "mme" and raw.get("id")
    for s_ in raw["sections"]:
        assert s_["type"] in ("mc", "write", "err"), s_["type"]
        for g in s_["groups"]:
            for it in g["items"]:
                if s_["type"] == "mc":
                    assert len(it["opts"]) >= 2 and 0 <= it["a"] < len(it["opts"]), it
                elif s_["type"] == "err":
                    assert len(re.findall(r"\{[^}]+\}", it["q"])) == 4 and 0 <= it["a"] < 4, it
                else:
                    assert it["ans"], it
    return {k: raw[k] for k in ("id", "name", "sub", "icon", "sections") if k in raw}


def replace_block(html, tag_id, new_mods):
    pat = re.compile(r'(<script type="application/json" id="%s">)(.*?)(</script>)' % tag_id, re.S)
    m = pat.search(html)
    if not m:   # thẻ chưa có: thêm ngay trước thẻ động từ bất quy tắc
        i = html.index('<script type="application/json" id="builtin-verbs">')
        html = html[:i] + '<script type="application/json" id="%s">[]</script>\n' % tag_id + html[i:]
        m = pat.search(html)
    cur = json.loads(m.group(2))
    ids = {x["id"] for x in new_mods}
    cur = [x for x in cur if x["id"] not in ids] + new_mods
    txt = json.dumps(cur, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    print(f"{tag_id}: {len(cur)} module ->", ", ".join(x["id"] for x in cur))
    return html[:m.start(2)] + txt + html[m.end(2):]


def main():
    files = sorted(glob.glob(os.path.join(ROOT, "modules", "*.mm[cg]")))
    exams = [norm_exam(json.load(open(f, encoding="utf-8-sig")))
             for f in sorted(glob.glob(os.path.join(ROOT, "modules", "*.mme")))]
    vocab, gram = [], []
    for f in files:
        raw = json.load(open(f, encoding="utf-8-sig"))
        (vocab if f.endswith(".mmc") else gram).append(norm_vocab(raw) if f.endswith(".mmc") else norm_grammar(raw))
    html = open(HTML, encoding="utf-8").read()
    html = replace_block(html, "builtin-mods", vocab)
    html = replace_block(html, "builtin-gram", gram)
    html = replace_block(html, "builtin-exams", exams)
    open(HTML, "w", encoding="utf-8").write(html)


if __name__ == "__main__":
    main()
