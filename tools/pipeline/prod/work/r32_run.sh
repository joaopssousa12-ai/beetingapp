cd /home/user/beetingapp/tools/pipeline/prod
for c in r32_damon r32_lane r32_hardy r32_stone r32_bean; do python3 prod.py $c all > work/${c}.log 2>&1; tail -n1 work/${c}.log; done
D=/home/user/beetingapp/testes_design_v4/design3.py
python3 $D r32_damon C3 final_c3/R32_01_ConanNeedsAFriend_MattDamon_ClintUnforgiven.mp4 0.5 auto "Matt Damon" "Conan O'Brien Needs a Friend"
python3 $D r32_lane C3 final_c3/R32_02_HowardStern_NathanLane_RobinWilliams.mp4 0.5 auto "Nathan Lane" "The Howard Stern Show"
python3 $D r32_hardy C3 final_c3/R32_03_JonathanRoss_TomHardy_ChristianBale.mp4 0.5 auto "Tom Hardy" "The Jonathan Ross Show"
python3 $D r32_stone C3 final_c3/R32_04_JimmyKimmel_SharonStone_StevieWonder.mp4 0.5 auto "Sharon Stone" "Jimmy Kimmel Live"
python3 $D r32_bean C3 final_c3/R32_05_JonathanRoss_SeanBean_MrBeanLetter.mp4 0.5 auto "Sean Bean" "The Jonathan Ross Show"
cd final_c3; for f in R32_*.mp4; do echo "$f $(ffmpeg -nostats -i $f -af ebur128 -f null - 2>&1 | grep ' I:' | tail -1) $(ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 $f | tr '\n' ' ')"; done
