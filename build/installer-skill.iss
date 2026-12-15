; Humanities Learnware skill installer (Inno Setup 6)
; Generic build script for the working skill folder.
; Build: ISCC.exe /DSource=<dir containing humanities-learnware> /DOutDir=<output dir> build/installer-skill.iss
; The skill folder itself is distributed in humanities-learnware-v0.13.20.zip (portable).

#define MyAppName "Humanities Learnware skill"
#define MyAppVersion "0.13.20"
#define MyAppPublisher "Humanities Learnware"
#define MySkillName "humanities-learnware"

[Setup]
AppId={{A7C1F2D3-5B84-4E19-9F26-HLSKILL001}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={%USERPROFILE}\.dsh\skills\{#MySkillName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
OutputDir={#OutDir}
OutputBaseFilename=hl-skill-setup-{#MyAppVersion}
SetupIconFile=build\icon.ico
UninstallDisplayIcon={app}\SKILL.md
Compression=lzma2/max
SolidCompression=yes
WizardStyle=modern
CloseApplications=no
ArchitecturesInstallIn64BitMode=x64compatible
ArchitecturesAllowed=x64compatible
MinVersion=10.0

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Files]
Source: "{#Source}\humanities-learnware\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\Uninstall {#MyAppName}"; Filename: "{uninstallexe}"

[Run]
Filename: "{app}\..\..\..\..\..\Windows\notepad.exe"; Parameters: "{app}\README.md"; Description: "View README"; Flags: nowait postinstall skipifsilent unchecked
