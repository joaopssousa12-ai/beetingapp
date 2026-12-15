cd /home/user/beetingapp/tools/pipeline/prod
for c in r31_moore r31_hopwayne r31_hophath r31_cooper; do python3 prod.py $c all > work/${c}.log 2>&1; tail -n1 work/${c}.log; done
python3 /home/user/beetingapp/testes_design_v4/design3.py r31_moore C3 final_c3/R31_01_DickCavett_RogerMoore_BrookeBond.mp4 0.5 auto "Roger Moore" "The Dick Cavett Show"
python3 /home/user/beetingapp/testes_design_v4/design3.py r31_hopwayne C3 final_c3/R31_02_DickCavett_DennisHopper_JohnWayneSecret.mp4 0.5 auto "Dennis Hopper" "The Dick Cavett Show"
python3 /home/user/beetingapp/testes_design_v4/design3.py r31_hophath C3 final_c3/R31_03_DickCavett_DennisHopper_JustSmarter.mp4 0.5 auto "Dennis Hopper" "The Dick Cavett Show"
python3 /home/user/beetingapp/testes_design_v4/design3.py r31_cooper C3 final_c3/R31_04_LateLateShow_JillyCooper_ConneryKiss.mp4 0.5 auto "Jilly Cooper" "The Late Late Show"
touch work/r31_done
