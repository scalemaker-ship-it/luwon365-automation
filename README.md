# 루원365한의원 자동화 파일

루원365한의원 마케팅 업무(블로그 심의글, 홈페이지 칼럼, 주간보고)에 쓰는 파일 전체. 업무 절차는 노션 「루원365한의원ㅣ인수인계서」가 기준이고, 이 레포는 그 절차를 실행하는 파일이다.

인수인계서: https://app.notion.com/p/42c829543f14815eb71fc022d4bd007b

**홈페이지 칼럼을 쓰는 분은 [docs/칼럼_작성_가이드.md](docs/칼럼_작성_가이드.md) 부터 읽는다.**

## 받는 방법

```
git clone https://github.com/scalemaker-ship-it/luwon365-automation.git
```

비공개 레포라 대표에게 GitHub 아이디를 보내 초대를 받아야 열린다. 초대 없이 받으려면 대표에게 zip 을 요청한다.

## 폴더 구성

| 폴더 | 내용 | 설명서 |
|---|---|---|
| `blog/` | 블로그 원고 자동화. 원고 JSON 을 검사하고 납품 폴더와 zip 을 만든다 | `blog/prd.md` |
| `homepage/` | ru1.kr 홈페이지 소스 (Next.js). 칼럼은 `content/columns/`, 이미지는 `public/uploads/` | `docs/칼럼_작성_가이드.md`, `homepage/CLAUDE.md` |
| `keywords/` | 월별 확정 키워드 목록 | 파일 안 「선정 기준」 |
| `weekly_report/` | 주간보고 메시지 6주치, 리포트 이미지 양식(`out/`), 자동 작성 프롬프트(`auto/PROMPT.md`) | `auto/PROMPT.md` |
| `원장소개_사이니지/` | 원장 소개 사이니지 이미지와 제작 스크립트 | `build.py` |
| `internal-system/` | 원내 시스템 화면 시안 | `index.html` |
| `docs/작업노트/` | 그동안 작업하며 쌓은 절차, 함정, 결정사항 메모 5개 | 아래 표 |

### docs/작업노트

| 파일 | 내용 |
|---|---|
| `luwon-weekly-report.md` | 주간보고 절차, 데이터 출처, 순위 조회 방법, 시트 입력 방법 |
| `luwon-monthly-keywords.md` | 월간 키워드 시트 채우는 방법 (검색량, 발행량, 순위) |
| `luwon-blog-manuscripts.md` | 블로그 원고 자동화 결정사항 |
| `luwon-column-photos.md` | 칼럼 사진 규칙, 드라이브 사진 받는 방법 |
| `luwon365-homepage-state.md` | 홈페이지 구조, 배포, 환경변수, 검색 등록 상태 |

## 처음 세팅

1. Python 3, Node.js, Git 설치
2. 홈페이지: `cd homepage && npm install`, 로컬 확인 `npm run dev`
3. 홈페이지 환경변수: `homepage/.env.example` 을 `.env.local` 로 복사하고 값은 대표에게 받는다 (`COLUMN_PASSWORD`, `COLUMN_SECRET`, `BLOB_READ_WRITE_TOKEN`)
4. 배포: Vercel 팀 초대를 받은 뒤 `homepage/` 에서 `vercel link` 로 `lu365` 프로젝트에 연결, `vercel deploy --prod`
5. 블로그 자동화: `blog/tools/check.py`, `blog/tools/build.py`. 사진 캐시(`blog/cache/drive/`)는 레포에 없고 처음 빌드할 때 드라이브에서 다시 받는다
6. Claude Code 를 쓰면 이 폴더에서 열면 된다. 루트 `CLAUDE.md` 가 작업 기준을 불러온다

## 이 레포에 없는 것 (일부러 뺌)

| 뺀 것 | 이유 | 구하는 방법 |
|---|---|---|
| `homepage/.env.local` | 비밀번호, 토큰 | 대표에게 직접 받기 |
| `homepage/.vercel/` | 개인 연결 정보 | `vercel link` 로 새로 만들기 |
| `node_modules/`, `.next/` | 설치하면 생김 | `npm install` |
| `blog/cache/drive/`, `blog/cache/thumbs/` | 드라이브 사진 캐시 | 빌드 시 자동 다운로드 |
| `weekly_report/auto/logs/` | 실행 로그 | 필요 없음 |
| 검색광고 API 키 | 다른 프로젝트(brandconnect)의 키를 같이 씀 | 대표에게 직접 받기 |

## 알아둘 것

- `homepage/` 는 2026-12-09 에 작업 PC 최신본(12월 정리본 칼럼 4편, 조회수 스크립트 포함)으로 맞췄다. 나머지 폴더는 2026-12-05 시점 작업 PC 폴더의 사본이다. 그 뒤 작업 PC 에서 바뀐 내용은 자동으로 올라오지 않는다.
- `homepage/` 는 원래 별도 레포 `thestudy9193-oss/lu365` 로 관리했지만 11월 칼럼 11편은 그쪽에 커밋되지 않았다. 최신 상태는 이 레포의 `homepage/` 다.
- ru1.kr 은 git push 로 배포되지 않는다. `vercel deploy --prod` 로만 반영된다.
- `weekly_report/auto/run.sh` 는 맥(launchd) 기준 스크립트이고 안의 경로가 옛 작업 PC 경로다. 윈도우에서는 그대로 돌지 않는다. `PROMPT.md` 내용을 Claude Code 에 직접 주면 같은 작업이 된다.
- `원장소개_사이니지/build.py` 는 Pretendard 폰트 경로가 작업 PC 기준이다. 폰트 설치 후 경로를 고쳐야 한다.
- `blog/prd.md` 의 건수(심의 10 + 브랜드 5)는 옛 기준이다. 2026년 12월 계약은 심의글 5건이다.
