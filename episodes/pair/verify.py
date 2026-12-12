from pathlib import Path
import json,sys
f=Path(sys.argv[1])
trace=json.loads(f.read_text())
rows={r[0]:r for r in trace['player']['rows']}
for i,(health,y) in enumerate([(15,6),(15,5.9375),(20,5),(20,5)]):
 start=rows[54+i*145];end=rows[105+i*145]
 assert start[13]==20 and start[3]-trace['origin'][1]==38
 assert abs(end[3]-trace['origin'][1]-y)<.01 and end[13]==health
print('All four landing results verified')
