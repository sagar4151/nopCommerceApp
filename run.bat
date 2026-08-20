@echo off
cd /d C:\Users\sahus\PycharmProjects\nopCommerceApp
echo Running Pytest Tests...
venv\Scripts\python.exe -m pytest -s -v -m sanity --html=Reports\report.html testCases\ --browser chrome
pause
rem pytest -s -v -m "regression" --html=./Reports/report.html testCases/ --browser chrome
rem pytest -s -v -m "sanity or regression" --html=./Reports/report.html testCases/ --browser chrome
rem pytest -s -v -m "sanity and regression" --html=./Reports/report.html testCases/ --browser chrome