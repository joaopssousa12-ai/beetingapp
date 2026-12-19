cd /home/user/beetingapp/tools/pipeline/prod
D=/home/user/beetingapp/testes_design_v4/design3.py
mkdir -p final_c3
for spec in "r36_mccoist|0.48|Ally McCoist|Sky Sports" "r36_daltrey|0.55|Roger Daltrey|The Howard Stern Show" "r36_kiefer|0.53|Kiefer Sutherland|The Late Late Show" "r36_wilson|0.5|Ann Wilson|Club Random" "r36_douglas|0.55|Michael Douglas|Club Random"; do
 IFS='|' read id cx nm sh <<< "$spec"
 python3 prod.py $id all > work/$id.log 2>&1; tail -n1 work/$id.log
 f=$(python3 -c "import json;print(json.load(open('clips.json'))['$id']['file'])")
 python3 $D $id C3 final_c3/$f $cx auto "$nm" "$sh" >> work/$id.log 2>&1; echo "$id c3 $?"
done
echo ALLDONE
