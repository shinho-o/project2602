# 매일 밤 개선 루프 실행 (작업 스케줄러에서 호출)
$ErrorActionPreference = "Continue"
Set-Location "C:\project2602"
$d = Get-Date -Format "yyyyMMdd"
New-Item -ItemType Directory -Force "C:\project2602\data\loop\logs" | Out-Null
$log = "C:\project2602\data\loop\logs\$d.json"
$prompt = "C:/project2602/tools/nightly_loop.md 를 읽고 그 순서대로 끝까지 수행해. 확인을 묻지 말고 진행하고, 막히면 보고서에 적고 끝내."
$tools = "Read Write Edit Glob Grep Bash(python:*) Bash(sha256sum:*) Bash(cp:*) Bash(mkdir:*) Bash(date:*) Bash(cd:*) Bash(ls:*) Bash(git -C C:/p2602_main:*) Bash(claude -p:*) mcp__claude_ai_Google_Sheets__get_values"
claude -p $prompt --allowedTools $tools --no-session-persistence --output-format json --add-dir $env:TEMP --model claude-opus-5-5 *> $log
# 커밋이 남아 있으면 push 재시도 (자격 증명 실패 시 아침에 수동으로)
& "C:\Users\theys\AppData\Local\Programs\Git\bin\bash.exe" -lc "GIT_TERMINAL_PROMPT=0 git -C /c/p2602_main push -q origin main" *>> "C:\project2602\data\loop\logs\$d.push.txt"
