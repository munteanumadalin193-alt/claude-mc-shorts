from compose import *
def result(a,b,label,yes):
 c=red if yes else green
 box(a,b,247,335,537,88,'20120B','17')
 box(a,b,247,335,9,88,c)
 title(a,b,'*'+label+'*',379,62,c,485,515,3)
def alarm():
 for a,b,txt in [(0,2.88,'*ChunkClue*   /   JAVA 26.3'),(2.88,6.64,'*00*   /   THE ALARM'),(6.64,9.91,'*01*   /   GLASS'),(9.91,13.23,'*02*   /   OBSIDIAN'),(13.23,18.57,'*03*   /   WOOL'),(18.57,23.93,'*04*   /   THE GAP')]:badge(a,b,txt)
 headline(0,2.88,"*WHICH WALL?*")
 for a,b in [(4.08,6.6),(8.6,9.9),(11.74,13.18),(23.04,23.94)]:result(a,b,'DETECTED',True)
 result(15.68,18.55,'SILENT',False)
 words([(0,'ONLY *ONE*'),(.81,'OF THESE *3 WALLS*'),(1.87,'FOOLS MY *ALARM*'),(2.88,'I *JUMP*'),(3.61,'THE *SENSOR*',ice),(4.18,'PICKS UP MY *LANDING*'),(5.26,'AND THE *LAMP*'),(5.97,'*LIGHTS UP!*'),(6.64,'FIRST UP'),(7.3,'A WALL OF *GLASS*',ice),(8.58,'CAUGHT ME'),(9.12,'*INSTANTLY*',red),(9.91,'WHAT ABOUT…'),(10.58,'*OBSIDIAN?*','FCB9D8'),(11.65,'SAME *JUMP*'),(12.43,'STILL *CAUGHT*',red),(13.23,'SOMETHING *SOFT*'),(14.56,'JUST *WOOL*'),(15.62,'*NOTHING.*',green),(16.38,'THE *WOOL* BLOCKED'),(17.43,'THE *VIBRATION*',ice),(18.57,'BUT *WATCH*'),(19.33,'WHAT HAPPENS'),(20,'IF I LEAVE'),(20.55,'ONE *TINY GAP*'),(21.47,'SAME *WOOL*'),(22.17,'SAME *JUMP*'),(23.02,'*BUSTED.*',red)],23.97,y=1374)
 cuts=[(.63,'a4',.72),(1.39,'b2',.76),(2.13,'c2',1.14),(2.88,'d2',1.59),
 (3.78,'a3',.56),(4.95,'a5',.08),(6.64,'a4',1.04),
 (7.53,'b2',.53),(8.25,'b3',.68),(9.91,'b4',.56),
 (10.55,'c2',.53),(11.3,'c3',.65),(13.23,'c4',.55),
 (14.32,'d2',.34),(15.31,'d3',.51),(16.98,'d4',.57),(18.57,'d5',.51),
 (19.44,'d2',1.68),(20.25,'e4',0),(21.47,'gap',.19),(22.68,'e3',.22),(23.68,'e4',.57),(24,'e5',.47)]
 run('alarm','ChunkClue-Sculk-Alarm',cuts,24)
def blink(a,d=.46):
 # The edges meet for an instant and then the scene changes to the statue's POV.
 for y0,y1 in [(-965,0),(1920,955)]:
  ms=round(d*1000);mid=round(ms*.5)
  def lid(start,end,fromy,toy):
   event(start,end,rf'{{\an7\move(0,{fromy},0,{toy})\bord0\shad0\p1\1c&H080505&}}'+'m 0 0 l 1080 0 1080 965 0 965 0 0',6)
  lid(a,a+d*.41,y0,y1);lid(a+d*.41,a+d*.59,y1,y1);lid(a+d*.59,a+d,y1,y0)
def statue():
 for a,b,n in [(2.51,5.14,'*8 BLOCKS*   /   DAY 1'),(5.14,7.43,'*7 BLOCKS*   /   DAY 2'),(12.23,14.66,'*6 BLOCKS*   /   DAY 3'),(14.66,15.86,'*5 BLOCKS*'),(15.86,16.86,'*4 BLOCKS*'),(16.86,18.06,'*3 BLOCKS*'),(18.06,18.89,'*2 BLOCKS*'),(18.89,20.09,'*1 BLOCK*')]:
  signal_text(a,b,n,red if a>=15 else gold,302)
 blink(25.31,.54)
 words([(0,'MY STATUE *MOVED*',red),(1.52,'WHILE I *SLEPT*',ice),
 (2.51,'I BUILT IT'),(3.14,'*8 BLOCKS* FROM'),(4.04,'MY BEDROOM *WINDOW*',ice),
 (5.14,'BY *MORNING*'),(5.99,'THERE WERE *SEVEN*',red),
 (7.43,'SO I MARKED'),(8.23,'ITS *FEET*'),(8.84,'WITH A LINE OF'),(9.27,'*RED CONCRETE*',red),
 (10.58,'THEN I WENT'),(11.28,'TO *BED*',ice),(12.23,'IT WAS STANDING'),(13.16,'*ON THE LINE*',red),
 (14.44,'EVERY *NIGHT*',ice),(15.31,'ONE BLOCK'),(16.17,'*CLOSER*',red),
 (17.03,'UNTIL IT WAS'),(17.86,'RIGHT UP AGAINST'),(18.67,'MY *WINDOW*',red),
 (19.47,'THAT *NIGHT*',ice),(20.18,'I STAYED *AWAKE*'),(21.62,'FOR *HOURS*',ice),(22.46,'NEITHER OF US'),(23.26,'*MOVED*',red),(24.43,'THEN I *BLINKED*',red),(25.54,''),
 (25.86,'I COULD SEE'),(26.64,'THE *ROOF*',ice),(27.16,'OF MY HOUSE'),
 (28.13,'BUT MY HEAD'),(28.95,'*WOULDN’T TURN*',red),
 (30.24,'*SOMEONE*',red),(30.91,'WAS IN MY ROOM'),(32,'WEARING *MY SKIN*',red),
 (33.04,'IN HIS HAND'),(33.83,'WAS MY'),(34.23,'*RED CONCRETE*',red),
 (35.06,'HE MARKED'),(35.81,'THE *WINDOWSILL*',red),
 (36.93,'THEN HE WENT'),(37.62,'TO *BED.*',ice)],38.75,y=1361,size=103)
 cuts=[(2.51,'a',.18),(5.14,'b',.07),(7.58,'c',.02),(10.28,'d',.024),(12.23,'e',.39),(14.44,'f',.02),
 (16.67,'g',1.27),(18.06,'r',.75),(19.51,'h',1.92),(20.09,'i',.08),(21.62,'j',1.31),(23.59,'k',.43),(25.58,'l',.21),
 (28.13,'m',1.1),(30.24,'s',.29),(32.32,'n',.72),(34.49,'o',.7),(36.82,'p',.22),(38.15,'q',.33),(38.82,'r',.71),(39,'a',0)]
 run('statue','My-Statue-Moved',cuts,39)
if sys.argv[1]=='alarm':alarm()
else:statue()
