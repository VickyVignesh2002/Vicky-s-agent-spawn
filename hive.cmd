@echo off
rem Vicky's agents: hive claude | glm | codex | codex-local | codex-glm | inputs | status | check | stop | go | langflow
pushd "%~dp0"
uv run --quiet python tools\launch\launch.py %*
set HIVE_EXIT=%ERRORLEVEL%
popd
exit /b %HIVE_EXIT%
