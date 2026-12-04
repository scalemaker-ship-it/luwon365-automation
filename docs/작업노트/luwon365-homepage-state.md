---
name: luwon365-homepage-state
description: 루원365한의원(LUWON, l 표기) 홈페이지 2페이지 구조·비밀번호·Blob 저장소·지도/폰트/로고 결정사항
metadata: 
  node_type: memory
  type: project
  originSessionId: bdba8a0e-6005-4b44-874f-b62707f2f57e
  modified: 2026-09-04T08:19:27.414Z
---

2026-09-04 기준 루원365한의원 홈페이지는 **홈(/) + 건강이야기(/columns)** 2페이지 구조로 재구축됨.
정보 출처는 www.ru1.kr(전부 이미지라 전사 필요), 레이아웃 참고는 kakkai.co.kr(가까이한의원).

- 칼럼 글쓰기 비밀번호는 `.env.local`의 `COLUMN_PASSWORD`(현재 (대표에게 직접 받기) — 브랜드 영문 표기는 ruwon 아니고 **luwon**), 쿠키 서명은 `COLUMN_SECRET`. 배포 시 환경변수로 넣어야 함.
- **배포: Vercel 프로젝트 `lu365`(팀 scalemaker123-3965s-projects), 프로덕션 URL https://lu365-teal.vercel.app** (lu365.vercel.app 은 다른 옛 프로젝트). 배포 명령 `vercel --prod --yes --scope scalemaker123-3965s-projects`.
- 글·썸네일 저장은 `BLOB_READ_WRITE_TOKEN` 있으면 Vercel Blob(store **luwon365-columns** (구 ruwon365-columns 는 프로젝트에서 분리했으나 비어있지 않아 삭제 실패, 대시보드에서 수동 삭제 필요), 경로 columns/*.md, uploads/*), 없으면 로컬 파일(content/). 시드 5편은 Blob에 올려둠. 로컬 .env.local에도 Blob 토큰이 있어 dev도 Blob을 씀.
- 헤더 영상 `public/hero-video.mp4`, `public/lobby-video.mp4`는 힉스필드 seedance_2_5(omni_reference, start_image)로 생성. HEVC로 나오므로 ffmpeg로 H.264 재인코딩 필수.
- 의료진 **4명**: 최경준(대표원장)·박수민·유시헌·**오용환**. 사진은 `public/doctor-{choi,park,yu,oh}.jpg` — choi/park/yu 는 ru1.kr `/introduce` 의 section-02.jpg 에서 크롭·업스케일한 것(원본 해상도 낮음), oh 는 사용자가 준 doctor-oh.jpg. 4:5(900x1125)로 통일.
- **SEO 타깃 키워드 = 교통사고한의원**. 타이틀 "루원365한의원 - 교통사고한의원, 1~3인 입원실 | 인천 서구 가정동", 히어로 H1도 "인천 교통사고한의원 / 1~3인 입원실 운영". 구조화 데이터는 `lib/jsonld.ts`(MedicalClinic+LocalBusiness, FAQPage, WebSite, Breadcrumb, MedicalWebPage). FAQ 섹션 = `components/home/FaqSection.tsx`, 원문은 `config/site.ts` 의 `faq`.
- 공유 썸네일 = `public/og-image.jpg`(1200x630) + `og-square.jpg`(1000x1000), 사용자가 준 의료진 4인 이미지 기반.
- **미완료: 네이버 서치어드바이저/구글 서치콘솔 소유확인 코드 미등록** — `config/site.ts` 의 `seo.naverVerification`/`googleVerification` 에 값만 넣으면 메타태그가 자동 출력됨. 사이트 등록·색인 요청은 사람이 해야 함.
- 모바일: 하단 고정 액션바(QuickMenu 의 sm:hidden 영역, 높이 약 58px)를 쓰므로 `body { padding-bottom: 70px }`, 히어로 수치바도 `bottom-[70px]`. FadeIn 은 모바일에서 x 이동 없음(가로 스크롤 방지), html/body `overflow-x:hidden`.
- 폰트: 제목·숫자는 **부크크 명조**(`https://cdn.jsdelivr.net/gh/projectnoonnu/noonfonts_2302@1.0/BookkMyungjo-{Lt,Bd}.woff2`), 본문은 Pretendard.
- 로고는 사용자가 준 PNG를 배경투명 처리해 `public/logo-dark.png`(밝은 배경용)·`logo-light.png`(어두운 배경용)로 저장, 헤더·푸터에서 사용.
- 오시는 길 지도는 **구글 지도 임베드**. place_id `ChIJUQuPVLd_ezURpp2lTvVONAI`(CID 0x357b7fb7548f0b51:0x2344ef54ea59da6 에서 계산·검증), 좌표 37.5262646/126.6713114. 키 없는 `maps/embed?pb=` 방식은 `!4v` 타임스탬프를 요청 시점에 생성해야 하고 **반복 호출 시 구글이 빈 화면으로 throttle** 한다. `NEXT_PUBLIC_GOOGLE_MAPS_KEY` 를 넣으면 Embed API v1/place 로 자동 전환되게 해둠 — 안정성 필요하면 키 발급이 정답. (구글 `output=embed` 는 X-Frame-Options 로 차단, OSM export/embed 는 WebGL 필요해서 둘 다 못 씀.)
- 네이버 플레이스(hospital/1264346896)에 원장 4명 이름은 없음. "4명의 한의사 365일 진료"만 확인. 주소는 가정역 **6번 출구(기존 4번) 401m**, 주차는 본원+건너편 에이스타워.

- Vercel env: COLUMN_PASSWORD(대표에게 직접 받기), COLUMN_SECRET(랜덤), BLOB_READ_WRITE_TOKEN. GitHub 원격 thestudy9193-oss/lu365 는 Vercel과 미연결, 커밋도 아직 안 됨.

**Why:** 다음 세션에서 배포·수정 요청이 올 때 비밀번호 위치·FS 저장 제약·영상 재생성 절차를 다시 조사하지 않기 위해.
**How to apply:** 배포 이야기가 나오면 FS 저장 제약을 먼저 알리고, 영상 재생성 시 H.264 변환을 잊지 말 것.
