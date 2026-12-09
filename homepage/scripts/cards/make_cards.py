"""정리본 칼럼 카드뉴스 생성기 (1080x1080, 5장: 표지 1 + 내용 4)

사용: homepage 폴더에서  python scripts/cards/make_cards.py [슬러그 ...]
  - 슬러그를 안 주면 POSTS 전체를 다시 만든다
  - 결과: public/uploads/<슬러그>-01.jpg ~ -05.jpg
  - 배경 사진: scripts/cards/bg/<접두어><번호>.jpg (루원 드라이브 실사진, 카드 순서대로 1~5)
필요: 크롬(Chrome) 설치, pip install pillow. 폰트는 인터넷의 Pretendard 를 불러온다.
새 칼럼 추가: 아래 POSTS 에 항목을 더하고 PFX 에 배경 접두어를 정한 뒤 bg 사진 5장을 넣는다.
"""
import subprocess, pathlib, shutil, sys, os

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE / "_tmp"
OUT = HERE.parent.parent / "public" / "uploads"
ROOT.mkdir(exist_ok=True)

def find_chrome():
    for c in [os.environ.get("CHROME", ""),
              r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome") or "", shutil.which("chromium") or ""]:
        if c and pathlib.Path(c).exists():
            return c
    sys.exit("크롬을 찾지 못했습니다. CHROME 환경변수에 chrome.exe 경로를 넣어 주세요.")
CHROME = find_chrome()

CSS = f"""
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css');
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1080px;overflow:hidden}}
body{{font-family:Pretendard,sans-serif;word-break:keep-all}}
.cv,.cd{{background-size:cover;background-position:center}}
.cv::before,.cd::before{{content:"";position:absolute;inset:0;z-index:0}}
.cv::before{{background:linear-gradient(180deg,rgba(24,16,11,.55) 0%,rgba(24,16,11,.72) 55%,rgba(24,16,11,.9) 100%)}}
.cd::before{{background:linear-gradient(180deg,rgba(24,16,11,.78) 0%,rgba(24,16,11,.6) 45%,rgba(24,16,11,.82) 100%)}}
.cv>*,.cd>*{{position:relative;z-index:1}}
.cv{{width:1080px;height:1080px;background-color:#2A1C14;color:#FAF6F1;padding:96px 90px;position:relative}}
.cv .lab{{display:inline-block;border:2px solid #C8A882;color:#C8A882;font-size:30px;font-weight:700;padding:10px 24px;border-radius:40px}}
.cv h1{{font-size:88px;line-height:1.22;font-weight:800;margin-top:70px;letter-spacing:-2px;text-shadow:0 4px 24px rgba(0,0,0,.35)}}
.cv h1 em{{font-style:normal;color:#C8A882}}
.cv p{{font-size:36px;line-height:1.55;color:rgba(250,246,241,.88);margin-top:44px;font-weight:400}}
.cv .ft{{position:absolute !important;left:90px;right:90px;bottom:80px;display:flex;justify-content:space-between;font-size:28px;color:#C8A882;font-weight:600;border-top:1px solid rgba(200,168,130,.4);padding-top:28px}}
.cd{{width:1080px;height:1080px;background-color:#2A1C14;color:#2A1C14;padding:80px 84px;position:relative}}
.cd .top{{display:flex;align-items:center;gap:22px}}
.cd .no{{width:78px;height:78px;border-radius:20px;background:#0f766e;color:#fff;font-size:40px;font-weight:800;display:flex;align-items:center;justify-content:center}}
.cd .tg{{font-size:30px;color:#E3C9A6;font-weight:700}}
.cd h2{{font-size:64px;line-height:1.25;font-weight:800;margin-top:44px;letter-spacing:-1.5px;color:#fff;text-shadow:0 4px 20px rgba(0,0,0,.35)}}
.cd ul{{list-style:none;margin-top:46px}}
.cd li{{background:rgba(255,255,255,.95);border:none;box-shadow:0 8px 24px rgba(0,0,0,.18);border-radius:22px;padding:20px 30px;margin-bottom:16px;font-size:34px;line-height:1.42;font-weight:600;display:flex;gap:20px;align-items:flex-start}}
.cd li b{{color:#0f766e;font-weight:800;flex:none}}
.cd li.x b{{color:#C0392B}}
.cd li small{{display:block;font-size:28px;color:#8A7566;font-weight:400;margin-top:6px}}
.cd .note{{position:absolute !important;left:84px;right:84px;bottom:110px;font-size:27px;color:rgba(250,246,241,.9);line-height:1.5}}
.cd .ft{{position:absolute !important;left:84px;right:84px;bottom:56px;display:flex;justify-content:space-between;font-size:25px;color:#E3C9A6;font-weight:600}}
"""

def cover(label, title, sub):
    return f"""<div class="cv" style="__BG__"><span class="lab">{label}</span><h1>{title}</h1><p>{sub}</p>
<div class="ft"><span>루원365한의원 정리본</span><span>ru1.kr</span></div></div>"""

def card(no, tag, title, items, note=""):
    lis = ""
    for it in items:
        mark, text, *small = it
        cls = ' class="x"' if mark == "✕" else ""
        sm = f"<small>{small[0]}</small>" if small else ""
        lis += f"<li{cls}><b>{mark}</b><div>{text}{sm}</div></li>"
    nt = f'<div class="note">{note}</div>' if note else ""
    return f"""<div class="cd" style="__BG__"><div class="top"><div class="no">{no}</div><div class="tg">{tag}</div></div>
<h2>{title}</h2><ul>{lis}</ul>{nt}<div class="ft"><span>루원365한의원</span><span>ru1.kr</span></div></div>"""

POSTS = {
"dec09-round-shoulder": [
  cover("댓글 '라운드숄더' 정리본", "라운드숄더<br><em>일상에서 하는</em><br>해결법", "체크 3가지, 하지 말 자세, 하루 5분 동작, 생활 습관까지 한 번에 정리했습니다."),
  card(1, "내 어깨 체크", "라운드숄더<br>셀프 체크 3가지", [
    ("✓", "벽에 서면 뒤통수, 어깨가 벽에 안 닿는다"),
    ("✓", "편하게 서면 손등이 앞을 본다"),
    ("✓", "옆모습에서 어깨가 귀보다 앞에 있다")], "2개 이상이면 어깨가 안으로 말린 상태일 가능성이 큽니다."),
  card(2, "하지 마세요", "어깨 펴려다<br>더 아픈 자세", [
    ("✕", "가슴을 억지로 내밀기", "허리가 꺾이고 목이 앞으로 빠집니다"),
    ("✕", "날개뼈를 세게 모으고 버티기", "등 근육만 지치고 금방 다시 말립니다"),
    ("✕", "아플 때까지 세게 스트레칭", "근육이 오히려 더 굳을 수 있습니다")]),
  card(3, "하루 5분", "말린 어깨는<br>돌려서 폅니다", [
    ("1", "바깥 돌리기 10번", "팔꿈치 옆구리에 붙이고 엄지 세워 바깥으로"),
    ("2", "문틀 가슴 늘리기 20초", "팔꿈치를 문틀에 걸고 몸을 살짝 앞으로"),
    ("3", "턱 당기기 5초 X 10번", "벽에 등 대고 시선은 정면")], "통증이나 저림이 생기면 바로 멈추세요."),
  card(4, "생활 습관", "다시 말리지 않게<br>바꿀 것 4가지", [
    ("✓", "모니터 윗선을 눈높이에"),
    ("✓", "스마트폰은 눈높이로 들고 보기"),
    ("✓", "가방은 양쪽 어깨로 번갈아"),
    ("✓", "50분마다 일어나 어깨 돌리기")]),
],
"dec14-diet-ramen": [
  cover("댓글 '라면' 정리본", "다이어트 중<br><em>피해야 할 라면</em><br>고르는 기준", "제품 이름보다 종류와 영양성분표로 고르는 법, 먹을 때 줄이는 법을 정리했습니다."),
  card(1, "피해야 할 종류", "열량이 높은 편인<br>라면 종류", [
    ("1", "짜장 라면", "기름 스프에 비벼 먹어 남기는 양이 없습니다"),
    ("2", "볶음, 불닭류", "맵고 짠 소스와 기름이 함께 들어갑니다"),
    ("3", "비빔면", "국물이 없어도 단 소스와 기름이 많습니다"),
    ("4", "큰 사발, 왕컵", "한 개 양 자체가 1.5배 안팎입니다")]),
  card(2, "영양성분표 보는 법", "봉지 뒷면에서<br>이것만 보세요", [
    ("✓", "총 내용량과 '1개 기준'인지", "작은 컵 기준으로 적힌 제품도 있습니다"),
    ("✓", "열량(kcal)", "같은 종류끼리 비교해 낮은 쪽"),
    ("✓", "나트륨(mg)", "국물까지 먹으면 거의 다 먹는 셈입니다")], "제품마다 차이가 있어 같은 종류끼리 비교하세요."),
  card(3, "먹는다면", "같은 라면도<br>덜 부담되게", [
    ("✓", "스프는 절반만"),
    ("✓", "국물은 남기기"),
    ("✓", "면은 한 번 데쳐 물 버리기"),
    ("✓", "양배추, 숙주, 계란으로 양 채우기")]),
  card(4, "언제 먹나", "시간과 횟수도<br>함께 정하세요", [
    ("✕", "늦은 밤, 자기 직전", "붓기와 다음 날 식욕이 함께 올라갑니다"),
    ("✓", "점심으로, 주 1회 이내"),
    ("✓", "먹은 날은 다음 끼니 짜지 않게")]),
],
"dec16-accident-checklist": [
  cover("댓글 '사고' 정리본", "교통사고 후<br><em>해야 할 일</em><br>체크리스트", "사고 당일부터 일주일까지, 안 아파도 챙겨야 할 순서를 정리했습니다."),
  card(1, "사고 당일", "현장과 당일에<br>챙길 것", [
    ("✓", "안전한 곳으로 이동, 비상등 켜기"),
    ("✓", "차량 위치, 파손 부위 사진 남기기"),
    ("✓", "상대 차량 번호, 연락처, 보험사 확인"),
    ("✓", "보험사에 사고 접수, 접수번호 메모")]),
  card(2, "안 아파도", "사고 직후엔<br>통증을 잘 못 느낍니다", [
    ("✓", "몸이 긴장해 통증이 늦게 오는 경우가 많습니다"),
    ("✓", "하루 이틀 뒤 목, 허리, 두통이 시작될 수 있습니다"),
    ("✓", "안 아파도 가까운 날에 먼저 진료받기")]),
  card(3, "일주일 동안", "몸 상태를<br>날짜별로 적어 두세요", [
    ("✓", "아픈 부위, 시작된 날", "목, 어깨, 허리, 두통, 어지럼"),
    ("✓", "잠, 일상에서 불편한 점"),
    ("✓", "며칠은 무거운 것 들기, 격한 운동 피하기")]),
  card(4, "바로 진료", "이럴 땐 미루지 말고<br>바로 병원으로", [
    ("✕", "팔, 다리 저림이나 힘 빠짐"),
    ("✕", "심해지는 두통, 구토"),
    ("✕", "의식이 흐려지거나 말이 어눌함")], "위 증상은 응급실 진료가 먼저입니다."),
],
"dec21-morning-routine": [
  cover("댓글 '체크리스트' 정리본", "아침에 덜 피곤한<br><em>기상 순서</em><br>체크리스트", "눈 뜨고 5분, 순서와 이유를 정리했습니다. 침대 옆에 저장해 두세요."),
  card(1, "왜 순서가 중요할까", "벌떡 일어나면<br>핑 도는 이유", [
    ("✓", "누워 있던 몸을 갑자기 세우면 피가 아래로 쏠립니다"),
    ("✓", "머리로 가는 피가 잠깐 부족해 어지러울 수 있습니다"),
    ("✓", "밤새 굳은 허리에 갑자기 힘이 실립니다")]),
  card(2, "기상 순서 1, 2", "누운 채로<br>먼저 깨우기", [
    ("1", "발목 까딱 20번", "다리에 몰린 피를 위로 보냅니다"),
    ("2", "옆으로 돌아 팔로 밀며 앉기", "굳은 허리에 힘이 확 실리지 않게")]),
  card(3, "기상 순서 3, 4", "앉은 다음에<br>천천히", [
    ("3", "물 한 잔", "자는 동안 빠진 수분 채우기"),
    ("4", "이불은 맨 나중에", "일어나자마자 허리 숙이면 삐끗하기 쉽습니다")]),
  card(4, "더 해 보기", "아침 루틴<br>추가 체크리스트", [
    ("✓", "커튼 열고 햇빛 보기"),
    ("✓", "목, 어깨 천천히 돌리기 5번"),
    ("✓", "화장실 갈 때 벽, 손잡이 잡고 걷기"),
    ("✓", "어지럼이 자주 반복되면 진료받기")]),
],
}

PFX = {"dec09-round-shoulder":"rs","dec14-diet-ramen":"ra","dec16-accident-checklist":"ac","dec21-morning-routine":"mo"}
only = set(sys.argv[1:])
for slug, cards in POSTS.items():
    if only and slug not in only:
        continue
    for i, body in enumerate(cards, 1):
        body = body.replace("__BG__", f"background-image:url('{(HERE/'bg'/f'{PFX[slug]}{i}.jpg').as_uri()}')")
        h = ROOT / f"{slug}-{i:02d}.html"
        h.write_text(f"<!DOCTYPE html><html lang='ko'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>", encoding="utf-8")
        png = ROOT / f"{slug}-{i:02d}.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--window-size=1080,1080", "--virtual-time-budget=5000", f"--screenshot={png}", h.as_uri()], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        from PIL import Image
        Image.open(png).convert("RGB").save(OUT / f"{slug}-{i:02d}.jpg", quality=88)
        print(OUT / f"{slug}-{i:02d}.jpg")
