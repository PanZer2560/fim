@echo off
setlocal
set "PYTHONUTF8=1"
pushd "%~dp0"
pygbag --build .
if errorlevel 1 goto :failed

py prepare_web.py
if errorlevel 1 goto :failed

popd
exit /b 0

:failed
set "RESULT=%ERRORLEVEL%"
popd
exit /b %RESULT%
