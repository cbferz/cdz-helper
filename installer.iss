#define MyAppName "ЦДЗ Helper"
#define MyAppVersion "0.1.0"
#define MyAppPublisher "ЦДЗ Helper"
#define MyAppExeName "ЦДЗ Helper.exe"

[Setup]
AppId={{B1E4F83B-DF54-4D56-A7D9-41D3F9C2B6A1}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={autopf}\CDZ Helper
DefaultGroupName={#MyAppName}
OutputDir=release
OutputBaseFilename=ЦДЗ-Helper-Setup
ArchitecturesInstallIn64BitMode=x64
ArchitecturesAllowed=x64
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
UninstallDisplayIcon={app}\{#MyAppExeName}

[Files]
Source: "cdz_helper\dist\ЦДЗ Helper.exe"; DestDir: "{app}"; Flags: ignoreversion
Source: "cdz_helper\README.md"; DestDir: "{app}"; DestName: "README.txt"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\ЦДЗ Helper"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\ЦДЗ Helper"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Создать ярлык на рабочем столе"; GroupDescription: "Дополнительные задачи:"

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Запустить ЦДЗ Helper"; Flags: postinstall nowait skipifsilent
