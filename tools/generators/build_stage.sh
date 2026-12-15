#!/bin/bash
# Regenerates the boards changed in the 15 Dec review into ./stage/project.
# Each generator writes every board it knows to ./out/project; only the boards it owns are kept.
# copypass.py is a one-time string pass over freshly generated boards (it is not idempotent).
set -e
cd "$(dirname "$0")"
rm -rf stage/project && mkdir -p stage && cp -r ../../design/boards stage/project
run(){ g=$1; shift; python3 $g.py >/dev/null; for b in "$@"; do cp out/project/$b.dc.html stage/project/; done; }
run wol WheelIntro DecWheel DecWheelNew DecWheelHopes WheelCheckIn WheelReflect Wheel WheelEmpty WheelPetal
run petals Petals DecPetals PetalReveal WheelAreas
run plant PlantHopes PlantIntro DecAhead
run seededit SeedEdit
run review DecWords DecMomentsNew DecPrompts MyHopes Nudges Backup
run recap RecapA
python3 copypass.py stage/project
python3 backpass.py stage/project
python3 lastpass.py stage/project
python3 fitpass.py stage/project
python3 letterseal.py stage/project
python3 suggestpass.py stage/project
python3 sealhopes.py stage/project
python3 junepass.py stage/project
python3 junehome.py stage/project
python3 slowpass.py stage/project
python3 shapekey.py stage/project
python3 scorepass.py stage/project
python3 archpass.py stage/project
python3 whypass.py stage/project
python3 notepass.py stage/project
python3 notebox.py stage/project
python3 howitworks.py stage/project
python3 wheeltab.py stage/project
python3 wordpass.py stage/project
python3 junetab.py stage/project
python3 janhome.py stage/project
python3 polishpass.py stage/project
python3 arrowpass.py stage/project
python3 decinvite.py stage/project
python3 latepass.py stage/project
python3 keepcopy.py stage/project
python3 sharepass.py stage/project
python3 round3b.py stage/project
python3 readpass.py stage/project
python3 noscrollbar.py stage/project
python3 canvasadd.py stage/project
echo "Boards in tools/generators/stage/project"
