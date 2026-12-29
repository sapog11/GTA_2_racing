# light pedestrians from the PC version:  bash people.sh
B="C:/Program Files/Blender Foundation/Blender 5.3/blender.exe"; W=D:/Usti_web; export B W
r(){ PARTS=$3 "$B" -b -P $W/blender/zombies/lite.py -- $1 $W/public/models/people/v3/$2.glb 5000 1024 none none 2>&1 | grep -aE "LITE|Error|line [0-9]|^parts"; }; export -f r
printf '%s\n' "Ped_Girl u_girl Hair" "Ped_Granny u_babicka Hat" "Ped_Suit u_office Hair" "Ped_Man u_pub Hair" "Ped_Hoodie u_street Hair" "Ped_Worker u_worker Hat,HairHat" "Ped_Woman u_zena Hair" "Ped_Grandpa u_deda Hat,HairHat" | xargs -P 3 -L 1 bash -c 'r "$@"' _
