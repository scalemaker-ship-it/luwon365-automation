---
name: luwon-monthly-keywords
description: "루원 월간 키워드 채우기(블로그 시트 월 탭 D~H열): 검색량/발행량/노출 확인 수단과 시트 일괄 입력 방법"
metadata:
  node_type: memory
  type: project
  originSessionId: bc7639de-8eda-4af6-ba99-19f344d689e8
  modified: 2026-10-29T06:57:25.718Z
---

"루원 이번달 키워드 채워줘" = 구글시트 1S0jO9K1vndFDnIKfB90po5kJpkxoaV9J8W2iSviyZh8 의 해당 월 탭, NO.1~19 준최(블로그) / NO.20~30 홈페이지 행의 D 키워드, E 세부키워드, F pc, G 모바일, H 총합(수식 아님, 직접 입력). NO.n = 시트 n+3행. 탭 gid 목록은 `/htmlview` HTML 에서 `name: "11월", pageUrl: ...gid=` 로 뽑힌다(11월 927443569, 10월 209659452, 9월 2109012526).

수단(2026-10-29 확인):
- 검색량 = 네이버 검색광고 API, 키는 `brandconnect/.env` 의 NAVER_AD_*(동작함). 시트 검색량은 **메인 키워드** 기준.
- 발행량 = brandconnect 의 NAVER_CLIENT_ID 는 401(만료). 대신 `section.blog.naver.com/ajax/SearchList.naver?...&startDate=&endDate=` 의 totalCount(최근 30일, 1000 상한).
- 순위 = m.search.naver.com 비로그인 스크랩(통합 where=m / 블로그탭 ssc=tab.m_blog.all / 웹문서탭 ssc=tab.m_web.all). 사람이 적은 시트 순위와 1~2칸 차이 날 수 있음. 홈페이지는 웹문서탭 ru1.kr 순위로 판단.
- 시트 입력 = 편집 탭에서 `range=D9` 로 이동 후 JS 로 `ClipboardEvent('paste', {clipboardData: DataTransfer(TSV)})` 를 document.activeElement 에 dispatch 하면 D~H 25행이 한 번에 들어간다. 끝나면 CSV(`&t=타임스탬프`) 재수출로 검증.

기준: 검색량 대비 30일 발행량 비율, 블로그 SERP 에 우리 블로그망(시트 발행URL 블로그 ID들)이 이미 뜨는지, 웹문서탭 ru1.kr 1페이지면 홈페이지 행, 지난달 상위였다가 10위 밖이면 재발행 행. [[luwon-weekly-report]]

월별 확정 리스트는 `265lu/keywords/YYYY-MM.md`(+ `.csv`)에 저장한다. 다음 달 작업 때 "지난달/지지난달 상위였다가 떨어진 키워드"는 이 파일과 시트 발행URL로 순위를 다시 확인한다. 다이어트 키워드는 노출이 안 돼서 넣지 않는다(2026-10-29 사용자 지시). 시트 1~5번 행은 사용자 몫이라 키워드, 발행일까지 절대 건드리지 않는다.
