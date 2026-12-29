@echo off
setlocal
pushd "%~dp0." || exit /b 1
where py >nul 2>nul
if errorlevel 1 goto python
py -3 -c "import sys" >nul 2>nul
if errorlevel 1 goto python
py -3 "scripts\compile_manuscripts.py" --export
goto done

:python
where python >nul 2>nul
if errorlevel 1 (
    echo Python 3 is required. Install Python and retry. >&2
    set "rc=1"
    goto finish
)
python "scripts\compile_manuscripts.py" --export

:done
set "rc=%ERRORLEVEL%"
:finish
popd
exit /b %rc%
