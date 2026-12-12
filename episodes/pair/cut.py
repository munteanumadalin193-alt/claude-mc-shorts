from compose import *
def hearts(a,b,hp):
 y=378
 box(a,b,193,328,644,98,'281508','33')
 shape=[(0,2),(1,2),(1,1),(4,1),(4,2),(5,2),(5,1),(8,1),(8,2),(9,2),(9,5),(8,5),(8,6),(7,6),(7,7),(6,7),(6,8),(5,8),(5,9),(4,9),(4,8),(3,8),(3,7),(2,7),(2,6),(1,6),(1,5),(0,5)]
 for j in range(10):
  x=218+60*j
  pts='m '+' l '.join(f'{x+6*i} {y-30+6*k}' for i,k in shape)
  def draw(col,layer=1,clip=''):
   event(a,b,r'{\an7\pos(0,0)\bord3\shad0\p1\1c&H'+col+r'&'+clip+r'\fad(40,35)}'+pts,layer)
  draw('544435')
  if hp>j*2:
   draw('4436FF',2,'' if hp>=j*2+2 else rf'\clip({x-3},330,{x+27},420)')
   event(a,b,r'{\an7\pos(0,0)\bord0\shad0\p1\1c&HCEDBFF&\fad(40,35)}'+f'm {x+9} 362 l {x+18} 362 {x+18} 370 {x+9} 370',3)
def drop():
 cuts=[(1.50,'a3',.46),(1.94,'b2',.46),(2.4,'c2',.12),
 (4.39,'a1',.16),(5.6,'a3',.03),(6.87,'a2',.4),(8.23,'a4',.57),
 (9.6,'a5',.44),(10.76,'b1',.22),(11.59,'b2',1.14),(12.23,'b3',.03),
 (13.34,'b4',.77),(14.46,'b5',.45),(15.38,'c2',.79),(16.23,'c3',.05),(16.72,'d3',1.27),
 (17.98,'c4',.775),(20.14,'c5',.08),(21.14,'c1',.27),(22.43,'d3',.21),
 (24.29,'d1',.29),(24.89,'d3',1.24),(25.97,'d4',.76),(27.54,'d5',.63),(28,'a3',0)]
 for a,b,s in [(0,5.6,'*ChunkClue*   /   JAVA 26.3'),(5.6,9.6,'*01*   /   HAY BALE'),(9.6,14.46,'*02*   /   HONEY BLOCK'),(14.46,21.11,'*03*   /   POWDER SNOW'),(21.11,27.54,'*BONUS*   /   BOOT TEST'),(27.54,28,'*ChunkClue*   /   JAVA 26.3')]:badge(a,b,s)
 for a,b,h in [(2.4,7.43,20),(7.43,9.6,15),(9.6,12.58,20),(12.58,14.46,15),(14.46,21.11,20),(22.43,27.54,20)]:hearts(a,b,h)
 headline(.04,2.4,'*32 BLOCKS*  ↓')
 words([(0,'WHICH *BLOCK*'),(.68,'SAVES *EVERY HEART*?'),(1.61,'FROM *THIS FALL*'),(2.4,'I’M *DROPPING*'),(3.09,'*32 BLOCKS*'),(4.01,'NO *ARMOUR*'),(4.84,'NO *WATER*',ice),(5.6,'FIRST UP…'),(6.11,'A *HAY BALE*'),(7.43,'THAT COST ME…'),(8.18,'*2½ HEARTS*',red),(9.6,'*HONEY* LOOKS'),(10.26,'*SOFTER*'),(11,'SAME *TOWER*'),(11.87,'SAME *FALL*'),(12.67,'AND *EXACTLY*'),(13.47,'THE *SAME DAMAGE*',red),(14.46,'WATCH *ONE LAYER*',ice),(15.56,'OF *POWDER SNOW*',ice),(16.94,'I *SANK*',ice),(17.54,'RIGHT THROUGH IT'),(18.82,'LOOK AT MY *HEALTH*'),(20.16,'*TEN HEARTS!*',green),(21.11,'CAN I LAND *ON TOP*?'),(22.17,'WITHOUT *SINKING*?',ice),(22.98,'LET’S TRY…'),(23.42,'*LEATHER BOOTS*'),(25.21,'I *STILL SANK!*',ice),(26.25,'BUT I KEPT'),(26.82,'*EVERY HEART*',green)],27.54,y=1370)
 run('drop','ChunkClue-32-Block-Fall',cuts,28)
if sys.argv[1]=='drop':drop()
def signal():
 cuts=[(2.73,'a_face',.31),(5.18,'b_alone',.12),(7.85,'c_msg',.07),(10.25,'d_street',.45),
 (11.6,'e_me',.14),(12.18,'f_run',.52),(14.52,'g_hit',0),(16.43,'h_still',.44),
 (19.24,'i_reply',.02),(21.82,'j_blue',.28),(24.17,'k_reverse',.04),(27.45,'l_left',.11),
 (29.91,'m_chat',.1),(32.3,'n_close',0),(34.12,'o_me',.03),(37.42,'p_close',0),
 (40.27,'q_both',.13),(40.69,'r_last',1.43),(41,'a_face',0)]
 signal_text(0,2.72,'*Finn left the game*',gold,311)
 signal_text(3.55,5.12,'*Finn*   •   typing…',ice,311)
 signal_text(5.42,7.82,'*Finn*    /    PRIVATE MESSAGE',ice,311)
 signal_text(7.91,10.22,'*OUR CODE*    /    NOTE BLOCKS',gold,311)
 signal_text(10.25,11.77,'*2 KNOCKS*    /    IT’S ME',ice,311)
 signal_text(11.81,12.99,'*3 KNOCKS*    /    RUN',red,311)
 signal_text(13.1,13.69,'*01*    /    MY BLOCK',ice,311)
 signal_text(13.7,14.49,'*02*    /    MY BLOCK',ice,311)
 signal_text(17.61,18.25,'*01*    /    FINN’S BLOCK',red,311)
 signal_text(18.26,19.24,'*02*    /    FINN’S BLOCK',red,311)
 signal_text(21.82,27.45,'*FINN’S SCREEN*',red,297)
 signal_text(24.19,27.45,'*Blue left the game*',gold,432)
 signal_text(27.52,29.88,'*MY SCREEN*',ice,297)
 signal_text(29.94,32.3,'*FINN’S SCREEN*',red,297)
 signal_text(32.32,37.42,'*MY SCREEN*',ice,297)
 words([(0,'MY FRIEND *LEFT*'),(.94,'THE *SERVER*'),(1.78,'HIS CHARACTER'),(2.46,'*STAYED.*',red),
 (3.17,'I THOUGHT'),(3.81,'IT WAS *LAG*'),(4.55,'UNTIL *FINN*',ice),(5.18,'SENT A *MESSAGE*',ice),(6.23,'“WHY ARE *YOU*',ice),(6.92,'*STILL HERE?*”',red),
 (7.85,'WE BUILT'),(8.45,'*TWO NOTE BLOCKS*'),(9.36,'OUTSIDE OUR BASE'),(10.25,'*TWO* MEANT',ice),(11,'“IT’S *ME.*”',ice),(11.85,'*THREE* MEANT…',red),(12.5,'*RUN.*',red),(13,'I TAPPED MINE'),(13.84,'*TWICE.*',ice),
 (14.85,'*FINN* DIDN’T MOVE.',ice),(16.54,'HIS *BLOCK*'),(17.28,'*ANSWERED*',red),(18,'ANYWAY.'),
 (19.36,'THEN HE SENT'),(20.12,'A *SCREENSHOT*',ice),(21.52,'OUR *STREET.*'),(22.47,'SAME *TWO BLOCKS.*'),
 (23.88,'EXCEPT ON *HIS*',red),(24.67,'SCREEN…'),(25.2,'*I* WAS THE ONE',ice),(26,'WHO’D *LEFT.*',red),
 (27.66,'I ASKED WHAT'),(28.28,'*MY CHARACTER*',ice),(29.13,'WAS DOING.'),(30.01,'HE TYPED…'),(30.66,'“*WALKING*',red),(31.33,'TOWARDS *ME.*”',red),(32.29,'I HADN’T *TOUCHED*',ice),(33.27,'MY *KEYBOARD.*',ice),
 (34.35,'THEN *HIS*',red),(35,'STARTED *WALKING*',red),(35.89,'TOO.'),(36.89,'*BOTH* OF US'),(37.56,'HEARD IT.')],38.43,y=1370)
 for n,(a,b) in enumerate([(38.46,39.25),(39.26,40.05),(40.06,40.69)]):
  title(a,b,['*ONE.*','*TWO.*','*RUN.*'][n],1370,151,red if n==2 else ice)
  for j in range(3):box(a,b,400+80*j,355,66,15,(red if n==2 else ice) if j<=n else '706059')
 run('signal','My-Friend-Left-The-Server',cuts,41)
if sys.argv[1]=='signal':signal()
