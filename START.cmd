@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0" || exit /b 2
set "DC_CHECK=0"
if /i "%~1"=="--check" set "DC_CHECK=1"
set "GIT_TERMINAL_PROMPT=0"
set "GCM_INTERACTIVE=never"
set "GIT_SSH_COMMAND=ssh -o BatchMode=yes -o ConnectTimeout=8 -o StrictHostKeyChecking=yes"
set "PS=%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe"
set "PREVIEW=R07_FINAL\DC001_R07_Pregled.html"
set "FOUND_IAM="
if "%DC_CHECK%"=="1" if not exist "%PREVIEW%" if not exist "HANDOFF.md" echo Nema pregleda ni HANDOFF.md.
if "%DC_CHECK%"=="1" if not exist "%PREVIEW%" if not exist "HANDOFF.md" exit /b 2

rem Read the whole block before an update can replace START.cmd.
(
  if not exist ".git" (
    echo ZIP - koristim lokalne fajlove.
  ) else if exist "%PS%" (
    "%PS%" -NoProfile -NonInteractive -Command ^
      "$ErrorActionPreference='Stop';" ^
      "$git=(Get-Command git.exe -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1).Source;" ^
      "if (!$git) { Write-Host 'Nema Gita. Otvaram lokalnu kopiju.'; exit 0 };" ^
      "function Read-GitOutput { $v = & $git --no-optional-locks @args; if ($LASTEXITCODE -ne 0) { throw 'Git provera nije uspela.' }; return $v };" ^
      "try {" ^
      "if ($env:GIT_DIR -or $env:GIT_WORK_TREE -or $env:GIT_INDEX_FILE) { throw 'Spoljna Git konfiguracija.' };" ^
      "if ((Read-GitOutput branch --show-current) -cne 'main') { throw 'Grana nije main.' };" ^
      "$url=Read-GitOutput remote get-url origin;" ^
      "if ($url -cnotmatch '^(https://github\.com/|git@github\.com:|ssh://git@github\.com/)aleksandar660-sudo/Agrochemie(\.git)?$') { throw 'Origin nije Agrochemie.' };" ^
      "if (Read-GitOutput status --porcelain=v1 --untracked-files=all --ignored) { throw 'Postoje lokalni fajlovi ili izmene.' };" ^
      "if ($env:DC_CHECK -eq '1') { Write-Host 'Git OK. Provera bez mreze.'; exit 0 };" ^
      "Write-Host 'Proveravam najnoviju verziju na GitHubu...';" ^
      "& $git -c http.lowSpeedLimit=1 -c http.lowSpeedTime=12 -c core.hooksPath=NUL -c merge.autoStash=false -c pull.autoStash=false pull --ff-only --no-rebase --no-recurse-submodules origin main;" ^
      "if ($LASTEXITCODE -ne 0) { throw 'Azuriranje nije uspelo.' }" ^
      "} catch { Write-Host $_.Exception.Message 'Koristim lokalnu kopiju.' }"
  ) else (
    echo Nema PowerShell-a. Koristim lokalne fajlove.
  )

  if exist "%PREVIEW%" (
    echo Pregled: %PREVIEW%
    if "%DC_CHECK%"=="0" start "" "%PREVIEW%"
  ) else if exist "HANDOFF.md" (
    echo Pregled nije dostupan. Otvaram HANDOFF.md.
    if "%DC_CHECK%"=="0" start "" "%SystemRoot%\System32\notepad.exe" "HANDOFF.md"
  ) else (
    echo Nema pregleda ni HANDOFF.md. Raspakujte ceo projekat.
    if "%DC_CHECK%"=="0" pause
    popd
    exit /b 2
  )

  if exist "R07_FINAL\" for /r "R07_FINAL" %%F in (DC001_R07.iam) do if not defined FOUND_IAM if exist "%%~fF" (
    set "FOUND_IAM=1"
    echo Inventor: "%%~fF"
    if "%DC_CHECK%"=="0" (
      "%SystemRoot%\System32\choice.exe" /c DN /n /t 15 /d N /m "Otvoriti i sklop u Inventoru? [D/N] "
      if not errorlevel 2 if errorlevel 1 start "" "%%~fF"
    )
  )
  popd
  exit /b 0
)
