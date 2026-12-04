#!/usr/bin/env python3
"""원고 규칙 검사. 사용: python3 tools/check.py drafts/2026-12/xxx.json

규칙 출처: 노션 「루원365한의원ㅣ 블로그 작성 가이드」 (prd.md 에 옮겨 둠)
본문 = 제목 줄과 해시태그를 뺀 모든 문단, 소제목, FAQ.
"""
import json, re, sys, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "config.json").read_text())


def body_blocks(d):
    out = []
    for b in d["body"]:
        if "h" in b:
            out.append(b["h"])
        elif "p" in b:
            out.append(b["p"])
    for q, a in d.get("faq", []):
        out += [q, a]
    return out


def nospace(s):
    return re.sub(r"\s", "", s)


def count_caution(text, word):
    ex = CFG["caution_exempt_prefix"].get(word, [])
    n = 0
    for m in re.finditer(re.escape(word), text):
        prev = text[m.start() - 1] if m.start() > 0 else ""
        if prev in ex:
            continue
        n += 1
    return n


def check(d):
    R = CFG["rules"]
    kw = d["keyword"]
    title = d["title"]
    blocks = body_blocks(d)
    text = "\n".join(blocks)
    # 키워드 안에 든 글자(예: 한의원의 '의원')는 주의단어 셈에서 뺀다
    text_wo_kw = text.replace(kw, "□")
    res = []  # (ok, 항목, 값)

    res.append((title.startswith(kw), "제목 키워드 시작", title))
    res.append((len(title) <= R["title_max"], f"제목 {R['title_max']}자 이내", f"{len(title)}자"))
    res.append((not re.search(r"(라면|고)\s*$", title), "제목 끊김(~라면/~고) 없음", ""))

    n = nospace(text)
    lo, hi = R["chars_target"] - R["chars_tolerance"], R["chars_target"] + R["chars_tolerance"]
    res.append((lo <= len(n) <= hi, f"글자수 {lo}~{hi}(공백 제외)", f"{len(n)}자"))

    c = text.count(kw)
    res.append((c == R["keyword_body_count"], f"본문 키워드 {R['keyword_body_count']}회", f"{c}회"))
    res.append((kw in text[: R["first_window"]], f"첫 {R['first_window']}자 안 키워드", ""))
    res.append((kw in text[-R["last_window"]:], f"마지막 {R['last_window']}자 안 키워드", ""))

    # 키워드 분산: 본문을 3등분해 각 구간에 1회 이상
    pos = [m.start() for m in re.finditer(re.escape(kw), text)]
    thirds = [sum(1 for p in pos if len(text) * i / 3 <= p < len(text) * (i + 1) / 3) for i in range(3)]
    res.append((all(t > 0 for t in thirds), "키워드 분산(3구간)", str(thirds)))

    bad = [w for w in CFG["banned"] if w in title + "\n" + text]
    res.append((not bad, "금칙어 없음", ",".join(bad)))

    over = {}
    for w in CFG["caution"]:
        k = count_caution(text_wo_kw + "\n" + title.replace(kw, "□"), w)
        if k > R["caution_max"]:
            over[w] = k
    res.append((not over, f"주의단어 {R['caution_max']}회 이하", str(over) if over else ""))

    toks = re.findall(r"[가-힣A-Za-z0-9]{2,}", text_wo_kw)
    # 조사 떼고 셈 (형태소 분석기 없이 근사)
    stem = [re.sub(r"(은|는|이|가|을|를|에|의|로|으로|과|와|도|만|에서|까지|부터|입니다|합니다|습니다)$", "", t) for t in toks]
    cnt = collections.Counter(s for s in stem if len(s) >= 2)
    many = {k: v for k, v in cnt.items() if v > R["morpheme_max"]}
    res.append((not many, f"동일 형태소 {R['morpheme_max']}회 이하(근사)", str(many) if many else ""))

    long_s = [s for s in re.split(r"(?<=[.?!])\s+", text) if len(s) > 80]
    res.append((not long_s, "한 문장 80자 이하", f"{len(long_s)}개 초과" if long_s else ""))

    res.append((d.get("faq") and len(d["faq"]) >= 3, "FAQ 3개", ""))
    return res, len(n)


def main(path):
    d = json.loads(Path(path).read_text())
    res, n = check(d)
    fails = 0
    for ok, name, val in res:
        print(("통과 " if ok else "실패 ") + name + (f": {val}" if val else ""))
        fails += 0 if ok else 1
    print(f"\n결과: {len(res) - fails}/{len(res)} 통과")
    return fails


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1]) else 0)
