import json,sys
rows=json.load(open(sys.argv[1]))['player']['rows']
results=[]
for i,wall in enumerate(['no wall','glass','obsidian','wool','wool gap']):
 r=[a for a in rows if 125*i+48<=a[0]<=125*i+100]
 print(wall,r[0][3],max(x[3] for x in r),r[-1][3],r[0][8],r[-1][8], [x[0]-i*125 for x,y in zip(r[1:],r) if x[8]>y[8]])
 results.append(r[-1][8]>r[0][8])
assert results==[True,True,True,False,True],results
