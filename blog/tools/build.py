#!/usr/bin/env python3
"""원고 JSON → 납품 폴더(원고.docx + 순번 이미지) + zip.

사용:
  python3 tools/build.py drafts/2026-12/가정동교통사고한의원_심의.json
  python3 tools/build.py drafts/2026-12/루원시티한의원_브랜드.json [--no-card]   # 카드뉴스 생성 생략(자리만)

출력: out/<YYYY-MM>/<키워드>(심의|브랜드)/ 와 같은 이름의 .zip
규칙 단일 출처: prd.md
"""
import json, re, sys, random, subprocess, shutil, zipfile, datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
import numpy as np
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Mm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

sys.path.insert(0, str(Path(__file__).parent))
from check import check  # noqa: E402

Image.MAX_IMAGE_PIXELS = None
ROOT = Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "config.json").read_text())
CACHE = ROOT / "cache" / "drive"
CACHE.mkdir(parents=True, exist_ok=True)
USED = ROOT / "used_photos.tsv"
GEN_SH = Path.home() / ".claude/skills/codex-image/scripts/gen.sh"
FONT_THUMB = str(Path.home() / "Library/Fonts/Paperlogy-9Black.ttf")
FONT_DOC = "맑은 고딕"


# ---------------------------------------------------------------- 드라이브
def drive_file(fid, name, photo=False):
    """공개 링크 다운로드(캐시). photo=True 면 HEIC 도 JPG 로 받기 위해 썸네일 엔드포인트(w2000)."""
    ext = ".jpg" if photo else Path(name).suffix
    p = CACHE / f"{fid}{ext}"
    if p.exists() and p.stat().st_size > 1000:
        return p
    url = (f"https://drive.google.com/thumbnail?id={fid}&sz=w2000" if photo
           else f"https://drive.google.com/uc?export=download&id={fid}")
    subprocess.run(["curl", "-sL", "-o", str(p), url], check=True)
    Image.open(p).verify()
    return p


# ---------------------------------------------------------------- 사진 풀
def load_pool():
    rows = [l.rstrip("\n").split("\t") for l in (ROOT / "photo_pool.tsv").read_text().splitlines()[1:]]
    return [dict(tag=r[0], folder=r[1], title=r[2], id=r[3]) for r in rows]


def used_counts():
    c = {}
    if USED.exists():
        for l in USED.read_text().splitlines():
            parts = l.split("\t")
            if len(parts) >= 4:
                c[parts[3]] = c.get(parts[3], 0) + 1
    return c


def pick_photo(tag, kw, taken):
    """태그 안에서 가장 덜 쓴 사진. 같은 글 안 중복 금지. 동률은 키워드 시드로 섞음."""
    pool = [p for p in load_pool() if p["tag"] == tag and p["id"] not in taken]
    if not pool:
        raise SystemExit(f"사진 풀에 '{tag}' 태그 사진이 없음(또는 다 씀)")
    uc = used_counts()
    rnd = random.Random(kw + tag)
    rnd.shuffle(pool)
    pool.sort(key=lambda p: uc.get(p["id"], 0))
    return pool[0]


def log_used(kw, kind, photos):
    with USED.open("a") as f:
        for p in photos:
            f.write(f"{datetime.date.today()}\t{kw}\t{kind}\t{p['id']}\t{p['folder']}/{p['title']}\n")


# ---------------------------------------------------------------- 이미지 가공
def save_jpg(im, path, max_w=1600):
    im = im.convert("RGB")
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    im.save(path, "JPEG", quality=90)


def thumbnail(photo_path, lines, out):
    """1080x1080 실사진 + 키워드(노랑 그라데이션, 남색 테두리). 예시: 부평교통사고한의원 (17)_썸네일.jpg"""
    im = Image.open(photo_path).convert("RGB")
    s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2)).resize((1080, 1080), Image.LANCZOS)
    size = 150
    while True:
        font = ImageFont.truetype(FONT_THUMB, size)
        if max(font.getbbox(t)[2] for t in lines) <= 960 or size < 70:
            break
        size -= 6
    lh = int(size * 1.12)
    y0 = 1080 - 70 - lh * len(lines)
    # 테두리
    stroke = ImageDraw.Draw(im)
    for i, t in enumerate(lines):
        stroke.text((60, y0 + i * lh), t, font=font, fill="#1b2a4e", stroke_width=14, stroke_fill="#1b2a4e")
    # 그라데이션 글자
    mask = Image.new("L", im.size, 0)
    md = ImageDraw.Draw(mask)
    for i, t in enumerate(lines):
        md.text((60, y0 + i * lh), t, font=font, fill=255)
    grad = Image.new("RGB", im.size)
    gd = ImageDraw.Draw(grad)
    for y in range(1080):
        k = ((y - y0) % lh) / lh
        r, g, b = 255, int(236 - 40 * k), int(120 - 90 * k)
        gd.line([(0, y), (1080, y)], fill=(r, g, max(b, 0)))
    im.paste(grad, (0, 0), mask)
    im.save(out, "JPEG", quality=92)


def split_simui(src, end_y, n, seed):
    """통이미지를 여백 줄에서 n 조각으로 자른다. 글마다 시드로 자르는 위치를 조금씩 바꾼다."""
    im = Image.open(src).convert("RGB")
    im = im.crop((0, 0, im.width, end_y))
    a = np.asarray(im.convert("L")).astype(int)
    blank = a.min(axis=1) > 235
    cuts, s = [], None
    for y, b in enumerate(blank):
        if b and s is None:
            s = y
        if not b and s is not None:
            if y - s >= 20:
                cuts.append((s + y) // 2)
            s = None
    rnd = random.Random(seed)
    jitter = rnd.uniform(-0.25, 0.25)
    H = im.height
    chosen = []
    for i in range(1, n):
        target = H * (i + jitter / n * 2) / n
        cand = min((c for c in cuts if c not in chosen), key=lambda c: abs(c - target))
        chosen.append(cand)
    bounds = [0] + sorted(set(chosen)) + [H]
    pieces = [im.crop((0, bounds[i], im.width, bounds[i + 1])) for i in range(len(bounds) - 1)]
    return [p for p in pieces if p.height > 150]


def card_news(text_title, lines, out, ref=None):
    """GPT 카드뉴스 1장(gen.sh, 가장 싼 설정). 글자는 프롬프트로 고정, 결과는 사람이 확인."""
    body = ", ".join(f"{i}번째 줄 \"{t}\"" for i, t in enumerate(lines, 1)) + " (각 줄은 한 줄로, 합치거나 나누지 말 것)"
    prompt = (
        "한국 한의원 네이버 블로그용 정사각형 카드뉴스 1장. 따뜻한 브라운과 베이지 톤, 깔끔한 플랫 디자인, 단순한 아이콘 1~2개. "
        f"상단 큰 제목 글자: \"{text_title}\". "
        f"아래에 짧은 항목 글자 {len(lines)}줄, 각 줄 앞에 작은 체크 아이콘: {body}. "
        "적힌 한글 글자만 정확히 그대로 쓰고 다른 글자, 영어, 숫자, 로고, 워터마크를 추가하지 말 것. "
        "가운뎃점(·)과 긴 대시(—) 금지. 사람 얼굴, 침, 주사기, 피 묘사 금지."
    )
    cmd = ["bash", str(GEN_SH), "--prompt", prompt, "--out", str(out), "--width", "1024", "--height", "1024"]
    if ref:
        cmd += ["--ref", str(ref)]
    r = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, text=True)
    if r.returncode != 0 or not Path(out).exists():
        raise SystemExit(f"카드뉴스 생성 실패: {r.stderr[-500:]}")
    return Path(out)


def placeholder_card(text_title, lines, out):
    im = Image.new("RGB", (1024, 1024), "#f3ebe1")
    d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(FONT_THUMB, 60)
    f2 = ImageFont.truetype(FONT_THUMB, 40)
    d.text((80, 120), "[카드뉴스 자리]", font=f2, fill="#a0522d")
    d.text((80, 220), text_title, font=f1, fill="#4a3426")
    for i, t in enumerate(lines):
        d.text((80, 360 + i * 80), "✓ " + t, font=f2, fill="#4a3426")
    im.save(out)
    return Path(out)


# ---------------------------------------------------------------- docx
def _font(run, size=None, bold=False, color=None):
    run.font.name = FONT_DOC
    run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT_DOC)
    if size:
        run.font.size = Pt(size)
    run.font.bold = bold
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


def para(doc, text="", size=None, bold=False, color=None, center=False):
    p = doc.add_paragraph()
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if text:
        _font(p.add_run(text), size, bold, color)
    return p


def pic(doc, path, width_in=4.4):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path), width=Inches(width_in))


def new_doc():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.left_margin = sec.right_margin = Mm(19)
    return doc


def text_blocks(d):
    """본문 블록(이미지 제외)을 순서대로 (종류, 글) 로."""
    out = []
    for b in d["body"]:
        if "h" in b:
            out.append(("h", b["h"]))
        elif "p" in b:
            out.append(("p", b["p"]))
        elif "img" in b:
            out.append(("img", b["img"]))
    return out


# ---------------------------------------------------------------- 빌드
def build_simui(d, outdir):
    kw = d["keyword"]
    src = drive_file(CFG["simui_source"]["id"], CFG["simui_source"]["name"])
    pieces = split_simui(src, CFG["simui_source"]["content_end_y"], d.get("segments", 12), kw)
    files = []
    for i, im in enumerate(pieces, 1):
        f = outdir / f"{kw} ({i}).jpg"
        save_jpg(im, f, max_w=1206)
        files.append(f)
    n = len(files)
    banners = []
    for j, b in enumerate(CFG["simui_banners"], n + 1):
        f = outdir / f"{kw} ({j}).jpg"
        shutil.copy(drive_file(b["id"], b["name"]), f)
        banners.append(f)
    slides = []
    for s in CFG["simui_slides"]:
        f = outdir / s["name"]
        shutil.copy(drive_file(s["id"], s["name"]), f)
        slides.append(f)
    ph = pick_photo(d.get("thumb_tag", "치료실"), kw, set())
    tnum = n + len(banners) + 1
    thumbnail(drive_file(ph["id"], ph["title"], photo=True), d["thumb_lines"], outdir / f"{kw} ({tnum})_썸네일.jpg")
    log_used(kw, "심의", [ph])

    doc = new_doc()
    para(doc, d["title"], 16, True, center=True)
    para(doc)
    para(doc, CFG["simui_number"], center=True)
    para(doc)
    for f in files:
        pic(doc, f)
    para(doc)
    for j in range(n + 1, n + len(banners) + 1):
        para(doc, f"({kw} {j})", center=True)
    para(doc, "(슬라이드B 1-4)", center=True)
    para(doc, CFG["map_text"], center=True)
    para(doc)
    para(doc)
    # 숨김 텍스트(흰색): 제목 + 챗봇 원고 + FAQ + 해시태그
    W = "FFFFFF"
    para(doc, d["title"], 10, True, W)
    for kind, t in text_blocks(d):
        if kind == "h":
            para(doc, t, 9, True, W)
        elif kind == "p":
            para(doc, t, 9, False, W)
    if d.get("faq"):
        para(doc, d.get("faq_title", "자주 묻는 질문 3가지"), 9, True, W)
        for q, a in d["faq"]:
            para(doc, q, 9, True, W)
            para(doc, a, 9, False, W)
    para(doc, " ".join("#" + t for t in d["tags"]), 9, False, W)
    doc.save(outdir / "원고.docx")
    return n, tnum


def build_brand(d, outdir, make_cards=True):
    kw = d["keyword"]
    taken, used, n = set(), [], 0
    doc = new_doc()
    para(doc, d["title"], 16, True, center=True)
    para(doc)

    def add_img(path):
        nonlocal n
        n += 1
        f = outdir / f"{kw} ({n}).jpg"
        save_jpg(Image.open(path), f)
        pic(doc, f)
        return f

    # 1번 = 드라이브 실사진 + 키워드 글씨(노션: 1번 사진에 키워드 텍스트)
    ph = pick_photo(d.get("thumb_tag", "데스크"), kw, taken)
    taken.add(ph["id"]); used.append(ph)
    tmp = outdir / "_thumb.jpg"
    thumbnail(drive_file(ph["id"], ph["title"], photo=True), d["thumb_lines"], tmp)
    add_img(tmp); tmp.unlink()

    cards = 0
    for kind, v in text_blocks(d):
        if kind == "h":
            para(doc)
            para(doc, v, 13, True)
        elif kind == "p":
            para(doc, v, 11)
        elif kind == "img":
            if "photo" in v:
                ph = pick_photo(v["photo"], kw, taken)
                taken.add(ph["id"]); used.append(ph)
                add_img(drive_file(ph["id"], ph["title"], photo=True))
            elif "card" in v:
                cards += 1
                c = v["card"]
                tmp = outdir / f"_card{cards}.png"
                if make_cards:
                    card_news(c["title"], c["lines"], tmp)
                else:
                    placeholder_card(c["title"], c["lines"], tmp)
                add_img(tmp); tmp.unlink()
    if d.get("faq"):
        para(doc)
        para(doc, d.get("faq_title", "자주 묻는 질문 3가지"), 13, True)
        for q, a in d["faq"]:
            para(doc, q, 11, True)
            para(doc, a, 11)
    para(doc)
    para(doc, CFG["map_text"], center=True)
    para(doc)
    para(doc, " ".join("#" + t for t in d["tags"]), 10, False, "888888")
    doc.save(outdir / "원고.docx")
    log_used(kw, "브랜드", used)
    return n


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    make_cards = "--no-card" not in sys.argv
    d = json.loads(Path(args[0]).read_text())
    res, chars = check(d)
    fails = [f"{name} {val}" for ok, name, val in res if not ok]
    if fails and "--force" not in sys.argv:
        print("규칙 검사 실패, 빌드 중단(--force 로 무시):")
        for f in fails:
            print(" -", f)
        sys.exit(1)
    # 같은 글 재빌드: 이전 사진 사용 기록을 지워 같은 사진이 다시 뽑히게 한다
    if USED.exists():
        keep = [l for l in USED.read_text().splitlines()
                if not (l.split("\t")[1:3] == [d["keyword"], d["type"]])]
        USED.write_text("".join(l + "\n" for l in keep))
    month = d["date"][:7]
    outdir = ROOT / "out" / month / f"{d['keyword']}({d['type']})"
    if outdir.exists():
        shutil.rmtree(outdir)
    outdir.mkdir(parents=True)
    if d["type"] == "심의":
        n, tnum = build_simui(d, outdir)
        info = f"심의원고 분할 {n}장 + 배너 3장 + 썸네일({tnum}) + 슬라이드B 4장"
    else:
        n = build_brand(d, outdir, make_cards)
        info = f"이미지 {n}장(1번 = 키워드 썸네일)"
    z = outdir.with_suffix(".zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(outdir.iterdir()):
            zf.write(f, f"{outdir.name}/{f.name}")
    print(f"완료: {outdir}\n{info}, 공백 제외 {chars}자\nzip: {z}")


if __name__ == "__main__":
    main()
