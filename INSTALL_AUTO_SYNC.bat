@echo off
echo Installing @therealstartups Windows Auto-Sync (checks GitHub every 5 minutes)...
if not exist "D:\eleven Labs\Tools" mkdir "D:\eleven Labs\Tools"
copy /Y "%~dp0sync_final_videos.ps1" "D:\eleven Labs\Tools\sync_final_videos.ps1" >nul
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$Action = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument '-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "D:\eleven Labs\Tools\sync_final_videos.ps1"';" ^
  "$Trigger = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5);" ^
  "Register-ScheduledTask -TaskName 'SyncRealStartupsStudio' -Action $Action -Trigger $Trigger -Force | Out-Null;" ^
  "Write-Host 'Auto-Sync installed! Running first check now...';" ^
  "& 'D:\eleven Labs\Tools\sync_final_videos.ps1'"
echo.
echo Done! Finished videos from GitHub will automatically appear in:
echo   D:\eleven Labs\Final Videos\
pause
