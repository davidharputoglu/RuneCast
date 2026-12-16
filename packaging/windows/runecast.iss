; SPDX-License-Identifier: GPL-3.0-or-later
; RuneCast — Copyright (C) 2026 HARPUTOGLU David
; Created by HARPUTOGLU David, assisted by AI / Créé par HARPUTOGLU David, aidé par l'IA /
; HARPUTOGLU David tarafından yapay zekâ yardımıyla oluşturuldu
; Contact : kasparof57@gmail.com
;
; EN : Inno Setup recipe for RuneCast-Setup.exe, the Windows installer.
;      - Installs for the current user, without administrator rights
;        (folder %LOCALAPPDATA%\Programs\RuneCast); the "for all users" choice
;        stays possible.
;      - Installing a newer version over the old one replaces it: your
;        settings, models and glossaries are elsewhere (%APPDATA%\RuneCast and
;        %LOCALAPPDATA%\RuneCast) and are never touched.
;      - Uninstalling removes only the program, never your data.
;      Usage (GitHub does it automatically):
;        iscc /DAppVersion=0.1.18-dev.12 /DAppVersionNumeric=0.1.18.12 packaging\windows\runecast.iss
; FR : Recette Inno Setup de RuneCast-Setup.exe, l'installateur Windows.
;      - Installe pour l'utilisateur actuel, sans droits administrateur
;        (dossier %LOCALAPPDATA%\Programs\RuneCast) ; le choix « pour tous les
;        utilisateurs » reste possible.
;      - Installer une version plus récente par-dessus remplace l'ancienne :
;        tes réglages, modèles et glossaires sont ailleurs (%APPDATA%\RuneCast
;        et %LOCALAPPDATA%\RuneCast) et ne sont jamais touchés.
;      - La désinstallation ne retire que le programme, jamais tes données.
;      Utilisation (GitHub le fait automatiquement) : voir la commande ci-dessus.
; TR : RuneCast-Setup.exe Windows kurulum programının Inno Setup tarifi.
;      - Yönetici hakları olmadan, yalnızca geçerli kullanıcı için kurar
;        (%LOCALAPPDATA%\Programs\RuneCast klasörü); "tüm kullanıcılar için"
;        seçeneği de mümkündür.
;      - Daha yeni bir sürümü eskisinin üzerine kurmak onu değiştirir:
;        ayarların, modellerin ve sözlüklerin başka yerdedir
;        (%APPDATA%\RuneCast ve %LOCALAPPDATA%\RuneCast) ve asla değiştirilmez.
;      - Kaldırma işlemi yalnızca programı siler, verilerini asla silmez.
;      Kullanım (GitHub bunu otomatik yapar): yukarıdaki komuta bakın.

#ifndef AppVersion
  #define AppVersion "0.0.0"
#endif
#ifndef AppVersionNumeric
  #define AppVersionNumeric "0.0.0.0"
#endif
#ifndef SourceDir
  #define SourceDir "..\..\dist\RuneCast"
#endif
#ifndef OutputDir
  #define OutputDir "..\..\dist\packages"
#endif

[Setup]
; EN : fixed identifier: it is how Windows recognises an older RuneCast to replace.
; FR : identifiant fixe : c'est grâce à lui que Windows reconnaît un ancien RuneCast à remplacer.
; TR : sabit kimlik: Windows, değiştirilecek eski RuneCast'i bununla tanır.
AppId={{D1F72428-A511-4A50-80DE-08E7BF882D46}
AppName=RuneCast
AppVersion={#AppVersion}
AppVerName=RuneCast {#AppVersion}
AppPublisher=HARPUTOGLU David
AppPublisherURL=https://github.com/davidharputoglu/RuneCast
AppSupportURL=https://github.com/davidharputoglu/RuneCast/issues
AppUpdatesURL=https://github.com/davidharputoglu/RuneCast/releases
AppContact=kasparof57@gmail.com
AppCopyright=Copyright (C) 2026 HARPUTOGLU David — GPL-3.0-or-later
VersionInfoVersion={#AppVersionNumeric}
VersionInfoProductVersion={#AppVersionNumeric}
VersionInfoDescription=RuneCast Setup
DefaultDirName={autopf}\RuneCast
DefaultGroupName=RuneCast
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=commandline dialog
OutputDir={#OutputDir}
OutputBaseFilename=RuneCast-Setup
SetupIconFile=..\..\assets\icons\runecast.ico
UninstallDisplayIcon={app}\RuneCast.exe
UninstallDisplayName=RuneCast
LicenseFile=..\..\LICENSE
Compression=lzma2/max
SolidCompression=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
WizardStyle=modern
; EN : closes a running RuneCast before replacing it.
; FR : ferme RuneCast s'il est ouvert avant de le remplacer.
; TR : değiştirmeden önce açık olan RuneCast'i kapatır.
CloseApplications=yes
RestartApplications=no

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "french"; MessagesFile: "compiler:Languages\French.isl"
Name: "turkish"; MessagesFile: "compiler:Languages\Turkish.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked

[InstallDelete]
; EN : removes the previous version's program files (only RuneCast's own
;      "_internal" folder), so that no old library stays behind.
; FR : retire les fichiers du programme de la version précédente (seulement
;      le dossier « _internal » de RuneCast), pour qu'aucune vieille
;      bibliothèque ne reste.
; TR : önceki sürümün program dosyalarını siler (yalnızca RuneCast'in kendi
;      "_internal" klasörü), böylece eski bir kitaplık kalmaz.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "{#SourceDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\RuneCast"; Filename: "{app}\RuneCast.exe"
Name: "{autodesktop}\RuneCast"; Filename: "{app}\RuneCast.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\RuneCast.exe"; Description: "{cm:LaunchProgram,RuneCast}"; Flags: nowait postinstall skipifsilent
