; Windows installer for the GabrielFPV DJI Deal Advisor desktop app (Inno Setup 6).
; Built by GitHub Actions: iscc /DMyAppVersion=2.7.0 desktop\installer.iss
; Installs for the current user only, so no admin rights are needed.
; Keep AppId the same forever: Windows uses it to update the app in place.

#ifndef MyAppVersion
  #define MyAppVersion "0.0.0"
#endif
#define MyAppName "GabrielFPV DJI Deal Advisor"
#define MyAppExe "DJI Deal Advisor.exe"

[Setup]
AppId={{C3101A47-2455-4195-86D2-0EC4741F9875}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher=GabrielFPV
DefaultDirName={localappdata}\Programs\{#MyAppName}
DisableDirPage=yes
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir=..\dist
OutputBaseFilename=DJI-Deal-Advisor-Setup
SetupIconFile=app.ico
UninstallDisplayIcon={app}\{#MyAppExe}
UninstallDisplayName={#MyAppName}
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
CloseApplications=yes

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the desktop"; GroupDescription: "Shortcuts:"

[InstallDelete]
; Remove the old program files before an update, so no stale files are left behind.
; Your deals, ledger and settings are stored elsewhere and are kept.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "..\dist\DJI Deal Advisor\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{userprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExe}"
Name: "{userdesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExe}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExe}"; Description: "Open DJI Deal Advisor now"; Flags: nowait postinstall skipifsilent
