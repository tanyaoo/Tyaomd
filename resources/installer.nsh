; Per-user Default Apps registration. Windows chooses the actual default.
!macro customInstall
  WriteRegStr HKCU "Software\Classes\Tyaomd.Markdown" "" "Tyaomd Markdown Document"
  WriteRegStr HKCU "Software\Classes\Tyaomd.Markdown\DefaultIcon" "" "$\"$INSTDIR\Tyaomd.exe$\",0"
  WriteRegStr HKCU "Software\Classes\Tyaomd.Markdown\shell\open\command" "" "$\"$INSTDIR\Tyaomd.exe$\" $\"%1$\""
  WriteRegStr HKCU "Software\Tyaomd\Capabilities" "ApplicationName" "Tyaomd"
  WriteRegStr HKCU "Software\Tyaomd\Capabilities" "ApplicationDescription" "Tyaomd Markdown editor"
  WriteRegStr HKCU "Software\Tyaomd\Capabilities\FileAssociations" ".md" "Tyaomd.Markdown"
  WriteRegStr HKCU "Software\Tyaomd\Capabilities\FileAssociations" ".markdown" "Tyaomd.Markdown"
  WriteRegStr HKCU "Software\Tyaomd\Capabilities\FileAssociations" ".mdown" "Tyaomd.Markdown"
  WriteRegStr HKCU "Software\Tyaomd\Capabilities\FileAssociations" ".mkd" "Tyaomd.Markdown"
  WriteRegStr HKCU "Software\RegisteredApplications" "Tyaomd" "Software\Tyaomd\Capabilities"
!macroend

!macro customUnInstall
  DeleteRegValue HKCU "Software\RegisteredApplications" "Tyaomd"
  DeleteRegKey HKCU "Software\Tyaomd\Capabilities"
  DeleteRegKey /ifempty HKCU "Software\Tyaomd"
  DeleteRegKey HKCU "Software\Classes\Tyaomd.Markdown"
!macroend
