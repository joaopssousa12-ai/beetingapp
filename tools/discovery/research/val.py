import sys,json; sys.path.insert(0,'/home/user/beetingapp')
from tools.discovery.mdcat import comment_classifier as CC
T=json.load(open('r4/val_texts.json'))
GOLD={0,1,3,4,5,8,9,10,11,12,13,26,28,30,34,35,55,56,57,58,59,60,61,62,64,69,74,75,76,77,86,89,95,101,102,103,105,106,107,111,112,113,114,118,119,121,123,124,125,129,132,133,135,137,138,139,144,146,162,165,167}
PREV9={0,1,3,35,58,10,111,77,102}
pred={i for i,(s,t) in enumerate(T) if CC.classify(t)[0]=='moment'}
tp=len(pred&GOLD); print('n',len(T),'gold',len(GOLD),'pred',len(pred),'precision',round(tp/len(pred),2),'recall',round(tp/len(GOLD),2),'prev9 recall',len(pred&PREV9),'/9')
print('FN',sorted(GOLD-pred)); print('FP',sorted(pred-GOLD))
for i in sorted((GOLD-pred)|(pred-GOLD)): print(i, CC.classify(T[i][1]), T[i][1][:90].replace('\n',' '))
