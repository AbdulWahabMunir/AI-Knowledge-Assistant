@echo off

echo ==============================
echo AI Knowledge Assistant
echo ==============================

cd /d "%~dp0"


echo Activating Virtual Environment...

call venv\Scripts\activate


if errorlevel 1 (
    echo ERROR: Virtual environment not found.
    pause
    exit
)


echo Checking Ollama...

ollama list

if errorlevel 1 (
    echo ERROR: Ollama is not running.
    pause
    exit
)


echo Starting Streamlit Application...

streamlit run app.py


pause