---
name: luwon-blog-manuscripts
description: 루원 블로그 원고 납품(심의글 10 + 브랜드 5 / 월) 자동화 위치와 사용자 결정사항
metadata:
  node_type: memory
  type: project
  originSessionId: da4272be-4617-48ea-92c4-0cfaf9672e21
  modified: 2026-12-01T09:48:35.233Z
---

"루원 블로그 원고/심의글/브랜드블로그 써줘" = `265lu/blog/` 자동화. 단일 출처 `265lu/blog/prd.md`. 원고 JSON(drafts/YYYY-MM) → `tools/check.py` → `tools/build.py` → `out/YYYY-MM/<키워드>(심의|브랜드)/` + zip.

결정사항(2026-12-01 사용자 지시): 월 **심의글 10건, 브랜드블로그 5건** (노션 표의 브랜드 10 / 심의 5 와 반대, 사용자 말이 우선). 납품 폴더 형식은 사용자가 준 예시 `~/Downloads/부평교통사고한의원(심의)` 를 따른다.

첫 테스트: 가정동교통사고한의원(심의), 루원시티한의원(브랜드). 사용자 피드백 받기 전. [[luwon-monthly-keywords]] [[luwon-column-photos]]
