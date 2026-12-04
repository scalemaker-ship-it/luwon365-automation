---
name: luwon-weekly-report
description: "루원365한의원 주간보고: 노션 「루원365한의원ㅣ주간보고서」에 월~일 주차 토글로 작성, 항목별 데이터 출처, CPC는 자동 확인 불가"
metadata:
  node_type: memory
  type: project
  originSessionId: 34de02bc-231d-4e7f-8e6d-733f339c2dd0
  modified: 2026-11-30T02:35:44.678Z
---

**265lu 폴더에서 "주간보고 작성해줘" = 루원365한의원 주간보고**(2026-10-26 확인). 노션 「루원365한의원ㅣ주간보고서」 https://app.notion.com/p/349829543f1480598148ffe8f5b2efca 에 `<toggle><b>N월 N주차</b>` 를 직전 주 토글 바로 아래 추가(notion-update-page update_content, 앵커 = 직전 토글 마지막 항목 텍스트 + `</li>\n</ol>\n\n<p />\n</toggle>`). 양식은 직전 주 토글 복제(번호 목록, 링크 굵게, 건수 백틱). **주차 = 월~일**, 월요일에 작성(10월 4주차 = 10.19~10.25, 2026-10-26 작성).

데이터 출처:
- 블로그 = 구글시트 1S0jO9K1vndFDnIKfB90po5kJpkxoaV9J8W2iSviyZh8, 월별 탭(10월 gid=209659452, 매달 바뀜), `export?format=csv&gid=&t=<timestamp>` 로 받아짐. **캐시버스터 없이 받으면 며칠 지난 스냅샷이 올 수 있다**(2026-10-26 에 17행짜리 옛 데이터가 와서 블로그 0건으로 오보 → 실제 3건). 홈페이지 칼럼도 같은 탭에 「홈페이지」 행으로 들어 있다(NO.20~). 발행일 열로 주차 셈, 상위노출 열 = 순위. 신규 0건이면 기존 글 순위를 m.search.naver.com(ssc=tab.m_blog.all 블로그탭. 통합검색은 아래 주의 참고)에서 post id 대조로 조회해 "기존 글 노출 유지"로 쓴다.
- 홈페이지 칼럼 = `265lu/homepage/content/columns/*.md` 의 `publishAt`(3일 간격 예약 발행, 10월부터 월 10건). 노출은 통합검색 순위만 쓴다(웹문서탭 쓰지 말 것).
- 플레이스 광고/파워링크 CPC = 네이버 검색광고(ads.naver.com) 로그인 필요, **자동 확인 불가** → "CPC 확인 필요"로 두고 사용자에게 알림.
- 카페 바이럴 = 노션 하위 페이지 「4.카페/당근/지식인 바이럴」 월 토글 이미지만 있음(DS 카페 시트 17kz0m… 는 오산DS용, 루원 아님).
- 리트의원 주간보고(`rit/weekly_report`, 토~금)와는 별개 체계. [[ds-weekly-report]] 와 양식이 같다.

**시트 상위노출(L열) 기입 방법(2026-10-26 검증)**: chrome-mcp 로 `…/edit?gid=<gid>&range=L10` 으로 `chrome_navigate`(tabId 지정) → 2초 대기 → `chrome_keyboard selector="#waffle-rich-text-editor"` 로 텍스트 → `Enter`(커밋 후 한 칸 아래로 이동) → 같은 selector 로 `Delete` 하면 그 칸 비움. 좌표 클릭은 창 높이가 바뀌면 한 행 밀려 들어가고, ArrowDown 은 안 먹힘. 이름 상자(#t-name-box)는 숨겨져 있어 못 쓴다. 표기 형식 `통합검색 N위 / 블로그탭 N위`, 칼럼은 `웹문서탭 N위`(ru1.kr 홈 기준), 10위 밖은 비워 둠. 끝나면 CSV 재수출로 검증.

**Handlus 로 시트 입력(2026-11-02 검증)**: Handlus chrome_keyboard 는 한글 텍스트를 못 친다(Invalid key string). 대신 `…/edit?gid=<gid>&range=L14` 로 이동 → 2.5초 대기 → JS 로 `#t-name-box` 값이 목표 셀인지 확인 → `document.activeElement.dispatchEvent(new ClipboardEvent('paste',{clipboardData:dt}))`(dt.setData('text/plain', 값), 탭 구분이면 옆 칸까지) 로 붙여넣기. 비우기는 range=L20:M20 선택 후 chrome_keyboard Delete. 노션 앵커는 마지막 토글 뒤 `</toggle>\n\n<p />\n\n<database url=".../349829543f1480af9134e9c2a3cac39a"` 가 안정적. CPC 는 사용자가 검색광고 캠페인 화면(평균 CPC) 캡처를 주면 그 값으로 채운다.

**시트 날짜 행은 예정일일 수 있다(2026-11-09 확인)**: 11월 탭(gid=927443569)은 NO.6~9 에 11/2,3,5,6 이 "작성 중"으로 찍혀 있었지만 실제 발행은 NO.1,2,3,6 키워드였다. 블로그 건수는 시트가 아니라 `rss.blog.naver.com/<id>.xml` 에서 한의원/교통사고/다이어트 제목으로 걸러 센다. 루원 글을 올리는 블로그 = enqn4316, is7717, jm771781, minjaada, dlalsrudsecond1234(10월 탭 URL 기준). 탭 gid 목록은 `…/htmlview` HTML 에서 `{name: "11월", pageUrl: …gid=` 로 뽑힌다. 

**순위 표기는 통합검색, 블로그탭 두 가지만(2026-11-09 사용자 지시)**: 웹문서탭은 보고서와 시트에 쓰지 않는다(칼럼 포함). **`where=m_blog` 는 통합검색이 아니라 블로그 검색이다.** 이걸 통합검색 순위로 보고했다가 사용자가 고쳤다(청라 교통사고 후유증 한의원: 내가 2위, 사용자 확인 4위 / 인천 허리디스크 한의원 칼럼: 사용자 확인 통합 10위). `where=m` 페이지 링크를 세는 방식도 사용자 값과 맞지 않았다(9위, 16위로 나옴). 사용자가 쓰는 통합검색 세는 기준을 확인하기 전까지 통합검색 순위는 추정으로 표시하거나 사용자에게 확인받는다.

**블로그탭 순위는 curl 로 된다(2026-11-30 확인)**: `m.search.naver.com/search.naver?ssc=tab.m_blog.all&query=` 를 아이폰 UA 로 받아 `data-url="https://m.blog.naver.com/<id>/<postid>" data-cr-on="r=N"` 의 N 이 순위(1페이지 30개). 가끔 결과 0개로 오면 몇 초 뒤 재시도. 브라우저 불필요. 시트 블로그 행에는 5개 RSS 블로그 외 계정(dlalsrud0614, eunnediary 등)도 섞이니 시트 K열 URL 도 같이 본다.

**launchd 자동 실행 실패(2026-11-23, 11-30)**: launchd.err 에 `zsh: can't open input file .../auto/run.sh`, exit 127. Desktop 폴더 접근 권한(TCC) 문제로 추정, 미해결.

**How to apply:** 265lu 컨텍스트에서 주간보고 요청이 오면 리트의원 스킬이 아니라 이 절차로 바로 간다.

**자동 실행(2026-11-16 사용자 지시: 매주 월 10시)**: launchd `com.scalemaker.luwon-weekly` → `265lu/weekly_report/auto/run.sh` → `claude -p auto/PROMPT.md`. 로그 `auto/logs/<날짜>.log`, 주 1회 완료 표식 `auto/logs/done_<월요일>`. CPC 는 자동으로 못 채우니 사용자가 캡처를 주면 채운다. 절차를 바꾸면 PROMPT.md 도 같이 고친다.
