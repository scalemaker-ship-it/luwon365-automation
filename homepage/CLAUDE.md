@AGENTS.md

## 칼럼 이미지 규칙 (2026-10-29 사용자 지시)

- 칼럼(`content/columns/*.md`) 사진은 구글 드라이브 루원 폴더 https://drive.google.com/drive/folders/1G-1viT4mNIfPxrpqiyhRIOHdlQWv0lnx 의 실사진을 쓴다.
  - 실사진 폴더: `블로그용사진`(DSC, 소니 원본) 안의 `촬영본_26년10월`(최신, 약 270장) / `루원365사진_폰카`, 그리고 `보정본`(A9_, 보정 완료)
  - `블로그 배너 이미지`, `블로그 심의 이미지`, `화경_블로그 이미지` 는 그래픽/타 업체 자료라 썸네일로 쓰지 않는다.
- **썸네일(`thumbnail`, `*-00.jpg`)은 무조건 실제 사진.** AI 생성 이미지 금지.
- 본문 이미지(`images`) 중 인포그래픽, 예시/설명 이미지는 AI(codex-image `gen.sh`) 생성 가능. 단 실사진으로 대체 가능한 자리(진료실, 치료 장면, 원장, 내부)는 실사진 우선.
- 같은 사진을 여러 칼럼 썸네일에 반복하지 않는다. 사용 기록은 `content/photo_sources.txt` 에 `업로드파일명 <- 드라이브폴더/원본파일명` 한 줄씩 남긴다.

## 검색 등록 상태와 IndexNow (2026-10-29)

- 구글 서치콘솔: `https://ru1.kr/` URL 접두어 속성, HTML 태그 인증 완료(`config/site.ts` googleVerification), sitemap 제출.
- 네이버 서치어드바이저: 소유확인 완료, sitemap 제출. RSS(`/rss.xml`) 제출은 아직(세션 만료로 중단).
- 빙 웹마스터: 미등록. 등록 후 `config/site.ts` bingVerification 에 값을 넣는다.
- IndexNow: 키 파일 `public/112438629c4b455189097dc3a5194dd7.txt`. 배포 후 또는 예약 칼럼이 공개된 뒤 `node scripts/indexnow.mjs` (인자 없으면 sitemap 전체, URL 을 주면 그 URL만) 를 돌려 네이버, 빙에 갱신을 알린다.
- 사이트 문구, 메타 제목에 `—`, `·` 를 쓰지 않는다. 제목 템플릿은 `%s | 루원365한의원` (키워드 반복은 네이버 어뷰징 경고 대상).

## 조회수 (2026-12-07)

- 버셀 웹 애널리틱스 연결: `app/layout.tsx` 의 `<Analytics />`, 프로젝트 설정 켬(`vercel project web-analytics enable lu365`). 12/7 이전 데이터는 없다.
- 칼럼별 조회수: `node scripts/views.mjs 30d` (조회수, 고유 방문자, 주소). 대시보드 https://vercel.com/scalemaker123-3965s-projects/lu365/analytics
- 거래처 시트 "루원365한의원 블로그 발행" 12월 탭 O열에 홈페이지 조회수를 적는다.
