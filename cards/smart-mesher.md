# Smart Mesher · Preview 0.14.0

![Smart Mesher](https://raw.githubusercontent.com/freeCADelka/scad_lira/main/tools/smart-mesher/desktop.png)

Генерация четырёхузловых сеток перекрытий и связанных моделей, адаптивное уточнение по моментам.

- Directions: structural / BIM / integrations. Risk level 2, experimental.
- Requirements: Windows x64, Microsoft .NET Framework 4.8; optional licensed LIRA-SAPR 2024 COM.
- Formats: documented static SCAD/LIRA text exchange; Smart Mesher also uses its documented .mesh plan format.
- Source and full English guide: [tools/smart-mesher](https://github.com/freeCADelka/scad_lira/tree/main/tools/smart-mesher).
- Download: [Preview release](https://github.com/freeCADelka/scad_lira/releases/tag/smart-mesher-v0.14.0); source is public in the same repository.
- Limitations: Supported plan/quad profiles only; recheck restraints, loads, units and solver assumptions after refinement; no independent engineering validation.
- Security: deterministic source/history checks and software tests; no independent security certification.
- Engineering status: not_validated. Passing software tests is not a design-method approval.
- License: Apache-2.0 for original materials. External solver rights are separate.

Release links are activated when the checked Preview is published. See repository Releases for actual availability.

Local service data: the GUI stores only its language preference in
`%LOCALAPPDATA%/SCAD LIRA Toolbox/Smart Mesher/language.txt`. Optional COM integration discovers
installed LIRA components through the Windows registry. The passport's selected-file scope describes
project data; these service operations are additional disclosed behavior. The passport does not enforce
an operating-system sandbox. Review the source and use the manual integration procedure before design use.
