---
name: luwon-column-photos
description: "루원 홈페이지 칼럼 사진 출처는 구글드라이브 실사진 폴더, 썸네일은 반드시 실사진"
metadata:
  node_type: memory
  type: feedback
  originSessionId: bef291ba-27f7-414d-b129-9298031f7d00
  modified: 2026-10-29T06:35:38.354Z
---

루원365 홈페이지 칼럼 이미지는 구글 드라이브 폴더 1G-1viT4mNIfPxrpqiyhRIOHdlQWv0lnx 의 실사진을 쓴다(실사진 = `블로그용사진/촬영본_26년10월`, `블로그용사진/루원365사진_폰카`, `보정본`). 썸네일은 무조건 실제 사진, 본문 인포그래픽/예시 이미지만 AI 허용.

**Why:** 2026-10-29 사용자 지시. 기존 칼럼(oct28, oct31 등)은 AI 이미지 위주였음.
**How to apply:** 새 칼럼 작성 시 드라이브에서 주제 맞는 실사진을 받아 `-00.jpg` 썸네일로 쓰고, 중복 방지 기록은 `homepage/content/photo_sources.txt`. 상세 규칙은 `homepage/CLAUDE.md` 「칼럼 이미지 규칙」.

**2026-11-02 실사용 메모(11월 칼럼 11편 예약 때)**
- 실사진에 침, 추나 같은 "치료 장면"은 없다. 있는 것: 보정본 원장 진료실 컷(A9_03485, 03487 여원장 / 03507 남원장), 치료실(A9_03519), 입원실(A9_03525), 라운지(A9_03516), 촬영본/폰카의 데스크, 입구, 입원실, 체형분석기, 보험청구 키오스크. 치료 장면 자리는 치료실, 진료실 사진으로 대체하고 alt 를 사진 그대로 쓴다.
- 11월에 쓴 썸네일 11장은 `content/photo_sources.txt` 참고, 다음 달엔 다른 컷을 쓴다. 남은 썸네일 후보가 적으니 새 촬영 요청이 필요할 수 있다.
- 드라이브 사진 받기: Drive MCP 는 원본 3MB base64 라 못 쓴다. Handlus 로 폴더를 열고 `[data-id][aria-label]` 로 id 수집 → 페이지 JS 에서 `drive.google.com/thumbnail?id=ID&sz=w1600` fetch → 하나로 묶어 `<a download>` 로 ~/Downloads 에 저장 → scratchpad 의 unpack 스크립트로 풂. localhost 서버로 POST 하는 방식은 막혔다.
- gen.sh 는 `--orientation landscape` 만 주면 1024x1024 로 잘려 인포그래픽 글자가 잘린다. 반드시 `--width 1536 --height 1024` 를 같이 주고, 프롬프트에 "가운뎃점(·) 금지" 를 넣는다(안 넣으면 "목·허리" 식으로 그림).
