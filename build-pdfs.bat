@echo off
setlocal
pushd "%~dp0." || exit /b 1
where py >nul 2>nul
if errorlevel 1 goto python
py -3 -c "import sys; sys.exit(sys.version_info[:2] < (3, 11))" >nul 2>nul
if errorlevel 1 goto python
py -3 "scripts\compile_manuscripts.py" --export
goto done

:python
where python >nul 2>nul
if errorlevel 1 goto missing_python
python -c "import sys; sys.exit(sys.version_info[:2] < (3, 11))" >nul 2>nul
if errorlevel 1 goto missing_python
python "scripts\compile_manuscripts.py" --export
goto done

:missing_python
echo Python 3.11 or newer is required. Install Python and retry. >&2
set "rc=1"
goto finish

:done
set "rc=%ERRORLEVEL%"
:finish
popd
exit /b %rc%
