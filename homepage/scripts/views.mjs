// 칼럼별 조회수 (버셀 웹 애널리틱스)
// 사용: node scripts/views.mjs [기간]   예) node scripts/views.mjs 7d   (기본 30d)
// 출력: 조회수(페이지뷰), 방문자(고유), 주소. 2026-12-07 애널리틱스 연결 이후 데이터만 있다.
// 대시보드: https://vercel.com/scalemaker123-3965s-projects/lu365/analytics
import { execFileSync } from "node:child_process";

const since = process.argv[2] || "30d";
const data = JSON.stringify({
  metrics: {
    views: { metric: "vercel.analytics.page_view.count", aggregation: "count" },
    visitors: { metric: "vercel.analytics.page_view.count", aggregation: "unique", dimensions: ["visitorId"] },
  },
  outputs: ["views", "visitors"],
  groupBy: ["requestPath"],
  rowLimit: 500,
});

const out = execFileSync("vercel", ["metrics", "--data", "-", "--since", since, "--json"], {
  input: data,
  encoding: "utf8",
  shell: process.platform === "win32",
});
const summary = JSON.parse(out.slice(out.indexOf("{"))).summary ?? [];

const total = summary.reduce((a, r) => a + Number(r.views ?? 0), 0);
const rows = summary
  .filter((r) => r.requestPath.startsWith("/columns/") && r.requestPath !== "/columns/write")
  .map((r) => ({ path: decodeURIComponent(r.requestPath), views: Number(r.views ?? 0), visitors: Number(r.visitors ?? 0) }))
  .sort((a, b) => b.views - a.views);

console.log(`기간: 최근 ${since} | 사이트 전체 조회수 ${total} | 조회된 칼럼 ${rows.length}편\n`);
console.log("조회수\t방문자\t주소");
for (const r of rows) console.log(`${r.views}\t${r.visitors}\thttps://ru1.kr${r.path}`);
