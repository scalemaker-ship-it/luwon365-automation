"""루원365한의원 원장 소개 포스터 (1080x1920 세로 사이니지) — HTML → headless Chrome PNG."""
import subprocess, pathlib, html

D = pathlib.Path(__file__).parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
# 컷아웃 원본 픽셀 기준 눈 좌표: (두 눈 중심 x, 눈 높이 y, 두 눈 사이 거리, 이미지 폭)
EYES = {"yu": (722, 468, 224, 1493), "park": (745, 451, 241, 1354), "oh": (492, 241, 122, 914)}
EYE_GAP, EYE_X, EYE_Y = 110, 785, 495  # 포스터에서 세 장 모두 같은 눈 위치·크기


def photo_style(key):
    mx, my, gap, w = EYES[key]
    k = EYE_GAP / gap
    return f"left:{EYE_X - mx * k:.0f}px;top:{EYE_Y - my * k:.0f}px;width:{w * k:.0f}px"


DAYS = ["월", "화", "수", "목", "금", "토", "일"]

# 표 기호: 1 = 진료, 0 = 휴진/없음, 문자열 = 비고 텍스트
DOCTORS = [
    dict(
        key="yu", name="유시헌", pos="진료원장", photo="yu_cut.png", scale=1.0,
        careers=[
            "現) 루원365한의원 진료원장",
            "대전대학교 한의과대학 졸업",
            "일산 자생한방병원 일반수련의 수료",
            "前) 남양주경희한방병원 진료원장",
            "추나의학 아카데미 정규과정 수료",
        ],
        careers2=["척추신경추나의학회 회원", "대한스포츠한의학회 회원", "대한한방비만학회 회원"],
        off="수·일요일", night="월·목요일", extra=None,
        field="다이어트 · 추나치료",
        table={  # 오전, 오후, 야간
            "월": [0, 1, 1], "화": [1, 1, 0], "수": [0, 0, 0], "목": [1, 1, 1],
            "금": [1, 1, 0], "토": [1, 1, 0], "일": [0, 0, 0],
        },
    ),
    dict(
        key="park", name="박수민", pos="진료원장", photo="park_cut.png", scale=1.0,
        careers=[
            "現) 루원365한의원 진료원장",
            "前) 반석한의원 진료원장",
            "前) 아카데미한의원 진료원장",
            "前) 미올한의원 진료원장",
            "前) 백록담한의원 진료원장",
            "前) 광덕안정한의원 진료원장",
        ],
        careers2=["총통의학회 정회원", "총통의학회 임상강사"],
        off="목·일요일", night="화·금요일", extra="수요일 오후 5시까지 진료",
        field="한약치료 · 다이어트",
        table={
            "월": [1, 1, 0], "화": [1, 1, 1], "수": [1, "~17시", 0], "목": [0, 0, 0],
            "금": [1, 1, 1], "토": [1, 1, 0], "일": [0, 0, 0],
        },
    ),
    dict(
        key="oh", name="오용환", pos="진료원장", photo="oh_cut.png", scale=1.2,
        careers=[
            "現) 루원365한의원 진료원장",
            "경희대학교 한의과대학 졸업",
            "2026 K-MEDI 포럼 2회 강연자",
            "<span class='sub'>“한의사가 꼭 알아야 할 실손보험”</span>",
            "제1회 약침캠프 수료",
            "대한한의사협회 추나교육 이수",
        ],
        careers2=[],
        off="화·금·토요일", night="수요일", extra="월·수·목·일요일 진료",
        field="추나치료 · 약침치료",
        table={
            "월": [1, 1, 0], "화": [0, 0, 0], "수": [1, 1, 1], "목": [1, 1, 0],
            "금": [0, 0, 0], "토": [0, 0, 0], "일": [1, 1, 0],
        },
    ),
]

CSS = """
@font-face{font-family:P;src:url('file://C:/Users/com/Library/Fonts/Pretendard-Light.otf');font-weight:300}
@font-face{font-family:P;src:url('file://C:/Users/com/Library/Fonts/Pretendard-Regular.otf');font-weight:400}
@font-face{font-family:P;src:url('file://C:/Users/com/Library/Fonts/Pretendard-Medium.otf');font-weight:500}
@font-face{font-family:P;src:url('file://C:/Users/com/Library/Fonts/Pretendard-SemiBold.otf');font-weight:600}
@font-face{font-family:P;src:url('file://C:/Users/com/Library/Fonts/Pretendard-Bold.otf');font-weight:700}
@font-face{font-family:P;src:url('file://C:/Users/com/Library/Fonts/Pretendard-ExtraBold.otf');font-weight:800}
:root{--ink:#2a1c14;--brown:#4a3326;--mid:#8a6446;--gold:#b08a5e;--sand:#e9dfd2;--cream:#f7f2ec}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--cream);font-family:P;color:var(--ink)}
.page{position:relative;width:1080px;height:1920px}
.panel{position:absolute;right:0;top:0;width:560px;height:1330px;background:linear-gradient(180deg,#ece2d6 0%,#dccbb8 100%)}
.arch{position:absolute;right:60px;top:250px;width:470px;height:1080px;border-radius:235px 235px 0 0;background:linear-gradient(180deg,#d9c6b0 0%,#c9b197 100%)}
.logo{position:absolute;left:70px;top:76px;height:46px}
.photo{position:absolute;display:block;height:auto}
.copy{position:absolute;left:70px;top:230px;width:480px}
.kicker{font-size:28px;font-weight:500;color:var(--mid);letter-spacing:.04em}
.kline{display:inline-block;width:46px;height:2px;background:var(--gold);vertical-align:middle;margin-right:14px}
.name{font-size:132px;font-weight:800;letter-spacing:-.02em;line-height:1.05;margin-top:22px;color:var(--brown)}
.name small{font-size:44px;font-weight:600;margin-left:12px;color:var(--mid);letter-spacing:0}
.rule{width:80px;height:4px;background:var(--gold);margin:44px 0 40px}
ul{list-style:none}
li{font-size:28px;font-weight:500;line-height:1.3;margin-bottom:17px;color:#3b2a20;padding-left:22px;position:relative;white-space:nowrap}
li:before{content:'';position:absolute;left:0;top:15px;width:7px;height:7px;border-radius:50%;background:var(--gold)}
li.cont{margin-top:-10px}
li.cont:before{display:none}
.sub{font-size:24px;color:var(--mid);font-weight:500}
ul.two{margin-top:34px}
ul.two li{font-size:25px;color:var(--mid)}
.bottom{position:absolute;left:0;bottom:0;width:1080px;height:590px;background:var(--brown);color:#f3e9dd;padding:56px 70px 0}
.field{display:flex;align-items:center;justify-content:space-between}
.field b{font-size:58px;font-weight:700;color:#e2c49a;letter-spacing:-.01em}
.field img{height:58px;opacity:.95;filter:brightness(0) invert(.88) sepia(.3)}
.sum{margin-top:26px;font-size:33px;font-weight:500;color:#e9dccb;display:flex;gap:34px;flex-wrap:wrap}
.sum em{font-style:normal;font-weight:700;color:#fff}
.sum .t{font-size:26px;color:#bfa78c;margin-left:6px}
table{width:100%;margin-top:36px;border-collapse:collapse;table-layout:fixed}
th,td{text-align:center;height:76px;font-size:29px;border-bottom:1px solid rgba(233,220,203,.18)}
thead th{font-weight:600;color:#e2c49a;font-size:30px;height:64px;border-bottom:1.5px solid rgba(226,196,154,.6)}
th.h{width:150px;text-align:left;font-weight:600;color:#e9dccb}
td .dot{display:inline-block;width:24px;height:24px;border-radius:50%;background:#e2c49a}
td .no{color:rgba(233,220,203,.28);font-size:22px}
td .tx{font-size:25px;color:#e2c49a;font-weight:600}
td.off{background:rgba(0,0,0,.12)}
.note{margin-top:22px;font-size:24px;color:#b49b80;line-height:1.5}
"""


def cell(v, off):
    if v == 1:
        return "<span class='dot'></span>"
    if v == 0:
        return "<span class='no'>—</span>"
    return f"<span class='tx'>{html.escape(v)}</span>"


def page(d):
    lis = []
    for c in d["careers"]:
        cls = " class='cont'" if c.startswith("<span") else ""
        lis.append(f"<li{cls}>{c}</li>")
    two = "".join(f"<li>{c}</li>" for c in d["careers2"])
    sums = [f"<span><em>{d['off']}</em><span class='t'>휴진</span></span>"]
    if d["night"]:
        sums.append(f"<span><em>{d['night']}</em><span class='t'>야간진료</span></span>")
    if d["extra"]:
        sums.append(f"<span><em>{d['extra']}</em></span>")
    head = "".join(f"<th>{x}</th>" for x in DAYS)
    rows = ""
    for i, lab in enumerate(["오전", "오후", "야간"]):
        tds = ""
        for day in DAYS:
            off = all(v == 0 for v in d["table"][day])
            tds += f"<td{' class=off' if off else ''}>{cell(d['table'][day][i], off)}</td>"
        rows += f"<tr><th class='h'>{lab}</th>{tds}</tr>"
    return f"""<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='page'>
<div class='panel'></div><div class='arch'></div>
<img class='logo' src='logo.png'>
<img class='photo' style='{photo_style(d["key"])}' src='{d['photo']}'>
<div class='copy'>
  <div class='kicker'><span class='kline'></span>{d['pos']}</div>
  <div class='name'>{d['name']}<small>원장</small></div>
  <div class='rule'></div>
  <ul>{''.join(lis)}</ul>
  {'<ul class=two>'+two+'</ul>' if two else ''}
</div>
<div class='bottom'>
  <div class='field'><b>{d['field']}</b><img src='logo_mark.png'></div>
  <div class='sum'>{''.join(sums)}</div>
  <table><thead><tr><th class='h'>진료시간</th>{head}</tr></thead><tbody>{rows}</tbody></table>
  <div class='note'>평일 오전 9:30 ~ 오후 9:00 · 토·일·공휴일 오전 9:00 ~ 오후 4:00</div>
</div>
</div></body></html>"""


if __name__ == "__main__":
    out = D / "out"
    out.mkdir(exist_ok=True)
    for d in DOCTORS:
        f = D / f"{d['key']}.html"
        f.write_text(page(d), encoding="utf-8")
        png = out / f"루원365_{d['name']}_원장.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--allow-file-access-from-files", "--force-device-scale-factor=1",
                        "--window-size=1080,1920", "--virtual-time-budget=3000",
                        f"--screenshot={png}", f.as_uri()], check=True, capture_output=True)
        print(png)
