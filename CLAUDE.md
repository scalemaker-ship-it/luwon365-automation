# CLAUDE.md (루원365한의원)

모든 답변은 한글로 한다. 확인한 사실과 추정을 구분한다. 문장부호 엠대시와 가운뎃점은 쓰지 않는다.

## 이 폴더

루원365한의원(인천 서구 가정동, ru1.kr) 마케팅 작업 폴더. 업무 기준은 노션 인수인계서 https://app.notion.com/p/42c829543f14815eb71fc022d4bd007b

2026년 12월 계약: 블로그 심의글 5건, 홈페이지 칼럼 5건, 숏폼 6건, 주간보고(매주 월요일 오전), 월간보고.

## 요청별 진입점

| 요청 | 읽을 것 | 하는 일 |
|---|---|---|
| "루원 블로그 원고/심의글 써줘" | `blog/prd.md`, `docs/작업노트/luwon-blog-manuscripts.md` | 원고 JSON(`blog/drafts/YYYY-MM/`) 작성, `tools/check.py`, `tools/build.py`, `blog/out/YYYY-MM/키워드(심의)/` + zip. 발행은 화경 카톡방에 사람이 요청 |
| "이번달 키워드 채워줘" | `docs/작업노트/luwon-monthly-keywords.md` | 구글시트 1S0jO9K1vndFDnIKfB90po5kJpkxoaV9J8W2iSviyZh8 해당 월 탭 D~H열, 확정본은 `keywords/YYYY-MM.md` |
| "칼럼 써줘 / 예약해줘" | `homepage/CLAUDE.md`, `docs/작업노트/luwon-column-photos.md`, `luwon365-homepage-state.md` | `homepage/content/columns/*.md` + `public/uploads/` 이미지, `publishAt` 예약, `vercel deploy --prod`, `node scripts/indexnow.mjs` |
| "주간보고 작성해줘" | `docs/작업노트/luwon-weekly-report.md`, `weekly_report/auto/PROMPT.md` | 노션 주간보고서에 주차 토글 추가, `weekly_report/보고_메시지_N월N주차.txt`, 리포트 이미지(`weekly_report/out/` 양식) |
| "월간보고" | 인수인계서 5번 | 노션 월간보고서에 7개 항목으로 작성 |

## 규칙

- 블로그는 심의글만. 직접 발행하지 않고 폴더(zip)로 납품한다.
- 칼럼 썸네일은 반드시 실사진. 사용 기록은 `homepage/content/photo_sources.txt`.
- 순위는 통합검색, 블로그탭 두 가지만 쓴다. 웹문서탭은 쓰지 않는다. `where=m_blog` 는 통합검색이 아니다.
- 구글시트 CSV 는 `&t=타임스탬프` 를 붙여 받는다.
- 광고 CPC, 광고비 잔액은 자동 확인이 안 된다. 사람이 ads.naver.com 에서 확인한 값을 받는다. 없으면 "CPC 확인 필요"로 둔다.
- 금칙어: 완치, 근원, 근본, 전문, 부작용 없는, 재발 없는, 타기관 비방, 후기, 치료경험담, 유일, 최고, 최초.
- 병원 사실은 `blog/prd.md` 3번의 「쓸 수 있는 사실」 범위 안에서만 쓴다.
- 주간보고는 요청받았을 때만 작성한다.
- `docs/작업노트/` 의 경로 표기(`265lu/...`, `~/Desktop/kim/...`)는 옛 작업 PC 기준이다. 이 레포에서는 레포 루트 기준으로 읽는다.
