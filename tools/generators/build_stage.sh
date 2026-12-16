#!/bin/bash
set -e
rm -rf /root/stage/project && mkdir -p /root/stage && cp -r /root/mirror_backup_review /root/stage/project
cd /root/yibgen
run(){ g=$1; shift; python3 $g.py >/dev/null 2>/tmp/err_$g.txt || { echo FAIL $g; cat /tmp/err_$g.txt; exit 1; }; for b in "$@"; do cp out/project/$b.dc.html /root/stage/project/; done; }
run wol WheelIntro DecWheel DecWheelNew DecWheelHopes WheelCheckIn WheelReflect Wheel WheelEmpty WheelPetal
run petals Petals DecPetals PetalReveal WheelAreas
run plant PlantHopes PlantIntro DecAhead
run seededit SeedEdit
run review DecWords DecMomentsNew DecPrompts MyHopes Nudges Backup
run recap RecapA
python3 copypass.py /root/stage/project
python3 backpass.py /root/stage/project
python3 lastpass.py /root/stage/project
python3 fitpass.py /root/stage/project
python3 letterseal.py /root/stage/project
python3 suggestpass.py /root/stage/project
python3 sealhopes.py /root/stage/project
python3 junepass.py /root/stage/project
python3 junehome.py /root/stage/project
python3 slowpass.py /root/stage/project
python3 shapekey.py /root/stage/project
python3 scorepass.py /root/stage/project
python3 archpass.py /root/stage/project
python3 notepass.py /root/stage/project
python3 notebox.py /root/stage/project
python3 whypass.py /root/stage/project
python3 howitworks.py /root/stage/project
python3 wheeltab.py /root/stage/project
python3 wordpass.py /root/stage/project
python3 junetab.py /root/stage/project
python3 janhome.py /root/stage/project
python3 polishpass.py /root/stage/project
python3 arrowpass.py /root/stage/project
python3 decinvite.py /root/stage/project
python3 latepass.py /root/stage/project
python3 keepcopy.py /root/stage/project
python3 sharepass.py /root/stage/project
python3 round3b.py /root/stage/project
python3 keeppass.py /root/stage/project
python3 welcomecopy.py /root/stage/project
python3 wheelinfo.py /root/stage/project
python3 glance.py /root/stage/project
python3 noticepass.py /root/stage/project
python3 promptpass.py /root/stage/project
python3 seedcue.py /root/stage/project
python3 seasonpass.py /root/stage/project
(cd "$(dirname "$0")" && python3 markpass.py /root/stage/project)
python3 firstmin.py /root/stage/project
python3 calmpass.py /root/stage/project
python3 shapegroup.py /root/stage/project
python3 seedfeel.py /root/stage/project
python3 hopewhy.py /root/stage/project
python3 hopeideas.py /root/stage/project
python3 musicpass.py /root/stage/project
python3 gardenwalk.py /root/stage/project
python3 gardencards.py /root/stage/project
python3 signin.py /root/stage/project
python3 noyears.py /root/stage/project
python3 readpass.py /root/stage/project
python3 noscrollbar.py /root/stage/project
python3 canvasadd.py /root/stage/project
