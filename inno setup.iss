[Setup]
AppName=Battery Monitor
AppVersion=1.0
DefaultDirName={pf}\BatteryMonitor
DefaultGroupName=Battery Monitor
OutputDir=output
OutputBaseFilename=BatteryInstaller
SetupIconFile=icon.ico

[Files]
Source: "E:\backup\Coding\Battery App\dist\BatteryMonitor.exe"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
; Start Menu shortcut
Name: "{group}\Battery Monitor"; Filename: "{app}\BatteryMonitor.exe"

; Desktop shortcut
Name: "{commondesktop}\Battery Monitor"; Filename: "{app}\BatteryMonitor.exe"

; 🔥 Startup folder (THIS is what you want)
Name: "{userstartup}\Battery Monitor"; Filename: "{app}\BatteryMonitor.exe"

[Run]
Filename: "{app}\BatteryMonitor.exe"; Description: "Launch Battery Monitor"; Flags: nowait postinstall skipifsilent