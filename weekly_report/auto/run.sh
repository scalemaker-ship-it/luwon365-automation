#!/bin/zsh
# 루원365 주간보고 자동 작성: launchd(com.scalemaker.luwon-weekly)가 매주 월 10:00 KST 실행
# 수동 실행: ./auto/run.sh   (강제: FORCE=1 ./auto/run.sh)
export PATH="$HOME/.local/bin:$HOME/.npm-global/bin:/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
export TZ=Asia/Seoul
DIR=C:/Users/com/Desktop/kim/루원365/265lu/weekly_report/auto
cd C:/Users/com/Desktop/kim/루원365/265lu || exit 1
TODAY=$(date +%Y-%m-%d)
LOG="$DIR/logs/$TODAY.log"
notify() { osascript -e "display notification \"$1\" with title \"루원 주간보고\"" 2>/dev/null; }

# 이번 주(월요일 기준) 이미 했으면 건너뜀 (잠자기 후 깨어나 재실행되는 경우)
MON=$(date -v-$(( ($(date +%u)+6)%7 ))d +%Y-%m-%d)
if [[ -z "$FORCE" && -f "$DIR/logs/done_$MON" ]]; then echo "[$(date)] 이번 주 완료됨 skip" >> "$LOG"; exit 0; fi

echo "[$(date)] 시작" >> "$LOG"
claude -p "$(cat $DIR/PROMPT.md)

오늘은 $TODAY ($(date +%A)) 이다." --permission-mode bypassPermissions >> "$LOG" 2>&1
echo "[$(date)] 종료 code=$?" >> "$LOG"

if grep -qE "REPORT_DONE|이미 작성됨" "$LOG"; then
  touch "$DIR/logs/done_$MON"
  notify "$(grep -oE 'REPORT_DONE.*' "$LOG" | tail -1 | sed 's/REPORT_DONE/작성 완료:/') CPC 는 직접 채워주세요."
else
  notify "주간보고 자동 작성 실패. weekly_report/auto/logs/$TODAY.log 확인"
fi
