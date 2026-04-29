@echo off
echo Starting build process for StudentAID on Windows...

:: Run the flet pack command. For WINDOWS OS
flet pack main.py --name "StudentAID" --icon "assets/Icon.ico" -y

echo Build finished! You can find the StudentAID.exe in the 'dist' folder.
pause
