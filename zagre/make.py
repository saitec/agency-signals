import json
A="/home/claude/site/out/assets/"
AG=[("THE ROOM IS ON FIRE",A+"this-is-fine.gif"),("WHAT AI EATS FIRST","s171_a"),("\"THE MIDDLE\"","s191_a"),
    ("WHAT SURVIVES","s019_d"),("HOW TO THINK ABOUT IT","s195_a"),("THE A24 BIT","s129_a"),("TAKEAWAYS (SORRY)","s130_a")]
def agenda(i): return {"layout":"agenda","bg":"black","current":i,"items":[{"text":t,"image":im} for t,im in AG]}
S=[]
a=S.append
# cold open
a({"layout":"free","bg":A+"wolves.jpg","els":[{"text":"[[AGENCY SIGNALS 2027]]","size":"huge","y":18,"fit":"86","color":"#fff"},{"t":"pill","text":"FROM FRIENDS AT SHOPOS","x":22,"y":86},{"text":"*rough. on purpose.","size":"foot","font":"helv","italic":True,"caps":False,"x":86,"y":94,"color":"#fff"}]})
a({"layout":"free","bg":A+"this-is-fine.gif"})
a({"layout":"tiles","head":"THE THOUGHTS GOING THROUGH OUR HEADS WHILE MAKING THIS","images":["s049_a","s312_c","s126_a","s086_a"],"tilt":True})
a({"layout":"free","els":[{"text":"THIS IS ~~NOT~~ A FIELD GUIDE","size":"large","y":46,"fit":"90"},
  {"text":"KIND OF","font":"kiyahandwritefree","size":110,"x":50,"y":28,"rot":-6,"color":"#e11","boil":False},
  {"text":"*ok fine. it's a little bit a field guide","size":"foot","font":"helv","italic":True,"y":92,"caps":False}]})
a({"layout":"text","bg":"black","text":"GROUND RULE 1:\nNO SWEEPING STATEMENTS","size":"large"})
a({"layout":"text","text":"(EXCEPT A FEW)","size":"medium"})
a({"layout":"overlap","head":"NOTHING","punch":"IS DEAD","image":{"src":"cut:s007_a","fx":"scissor"},"front":False,"ih":82})
a({"layout":"text","bg":"black","text":"BUT SOME THINGS ARE\nON A VENTILATOR","size":"large"})
a({"layout":"free","bg":"white","els":[{"text":"LET'S GO","size":"giant","fit":"94","y":50,"z":5},
  {"src":"cut:s019_c","fx":"halftone+scissor","x":78,"y":60,"h":78,"rot":5,"jiggle":True}]})
a({"layout":"bigword","bg":"s129_a","word":"TODAY"})
a(agenda(0))
# 1 room on fire
a({"layout":"bigword","bg":"s127_a","word":"THE ROOM\nIS ON FIRE","dim":0.15})
a({"layout":"sandwich","head":"SO YOU RUN AN AGENCY","images":[{"src":A+"decks.jpg","fx":"torn"}],"punch":"AND THE WORK STILL LOOKS LIKE THIS"})
a({"layout":"caption","bg":"s191_a","text":"EVERY BRIEF. SAME QUEUE. SAME DECK.","pos":"top","box":True})
a({"layout":"free","els":[{"text":"THE CLIENT ALREADY TRIED IT","size":"large","y":20,"fit":"90"},
  {"src":"cut:s483_a","fx":"scissor","x":50,"y":64,"h":66,"rot":-3}]})
a({"layout":"text","bg":"black","text":"IN A WEEKEND.\nFOR TWENTY BUCKS.","size":"large"})
a({"layout":"overlap","head":"OUCH","image":"s312_c","ih":72})
a({"layout":"collage","head":"STUFF THAT USED TO TAKE A MONTH","bg":"white","seed":4,
  "images":[{"src":A+"catalog.jpg","fx":"polaroid"},{"src":A+"sticky.jpg","fx":"torn+tape"},{"src":A+"decks.jpg","fx":"strip"},
            {"src":A+"mug.jpg","fx":"polaroid"} if False else {"src":A+"hand.jpg","fx":"torn"}],"pill":"NOW TAKES AN AFTERNOON"})
a({"layout":"text","text":"TURNS OUT\nHOURS WERE THE PRODUCT","size":"large"})
# 2 what AI eats first
a(agenda(1))
a({"layout":"bigword","bg":"s171_a","word":"SLOP","sub":"(THE MIDDLE OF THE MENU)"})
a({"layout":"wall","images":["s158_a","s191_a","s380_c","s158_a","s191_a","s380_c","s158_a","s191_a"],"cols":4,"word":"MORE","dim":0.35})
a({"layout":"free","els":[{"text":"RESIZES. VARIANTS.\nTHE 47TH BANNER.","size":"large","y":30},
  {"src":"cut:s096_a","fx":"photocopy+scissor","x":50,"y":72,"h":50,"rot":4}]})
a({"layout":"text","bg":"black","text":"THE STUFF YOU BILLED\nTHE MOST HOURS FOR","size":"large"})
a({"layout":"text","text":"IS THE STUFF\nAI ~~EATS~~ ATE FIRST","size":"large"})
a({"layout":"stat","bg":"black","stats":[{"n":"FINAL","label":"V1"},{"n":"FINAL_\nFINAL","label":"V9"},{"n":"???","label":"V47"}],"foot":"*you know the folder"})
a({"layout":"caption","bg":A+"treadmill.jpg","text":"MORE OUTPUT. SAME RETAINER.","pos":"bottom","box":True})
a({"layout":"free","els":[{"text":"HEADCOUNT\nWAS THE MOAT","size":"huge","y":45,"x":40,"w":70,"align":"left","ax":"center"},
  {"t":"scribble","kind":"x","x":40,"y":45,"w":60,"color":"#e11"},
  {"src":"cut:s149_a","fx":"sticker","x":84,"y":56,"h":80,"rot":-4}]})
a({"layout":"text","bg":"black","text":"NOW IT'S THE ANCHOR","size":"large"})
# 3 the middle
a(agenda(2))
a({"layout":"bigword","bg":"s469_a","word":"THE MIDDLE","sub":"WHERE THE POOL USED TO BE"})
a({"layout":"matrix","head":"WHERE DO YOU SIT?","axes":["WEIRD","CHEAP","SAFE","PRICEY"],
  "cells":[{"image":"cut:s019_d"},{"image":"cut:s096_a"},"most agencies (us, last year)",{"image":"cut:s302_a"}]})
a({"layout":"free","els":[{"text":"MOST AGENCIES","size":"head","x":30,"y":62},
  {"t":"scribble","kind":"circle","x":30,"y":62,"w":30,"h":16,"color":"#e11"},
  {"text":"\"SAFE + PRICEY\"","size":"large","y":30,"fit":"80"},
  {"text":"*the worst square to be in in 2027","size":"foot","font":"helv","italic":True,"y":92,"caps":False}]})
a({"layout":"sandwich","head":"BIG SHOPS GET CHEAPER","images":["cut:s380_c"],"punch":"TINY SHOPS GET LOUDER"})
a({"layout":"overlap","head":"THE MIDDLE","punch":"GETS SQUEEZED","image":{"src":"cut:s096_a","fx":"halftone+scissor"},"front":False,"ih":78})
a({"layout":"caption","bg":A+"laundromat.jpg","text":"WASH, RINSE, PITCH FOR FREE, REPEAT","pos":"top","box":True})
a({"layout":"text","bg":"black","text":"SIDE NOTE:","size":"giant"})
a({"layout":"text","text":"FREE PITCHES WERE ALWAYS\nA WEIRD IDEA","size":"large"})
a({"layout":"free","bg":A+"slot.jpg","els":[{"text":"NOW THEY'RE A SLOT MACHINE","size":"large","y":88,"box":True}]})
# 4 what survives
a(agenda(3))
a({"layout":"bigword","bg":"s019_d","word":"WEIRD"})
a({"layout":"text","bg":"black","size":"medium","boil":False,"text":"WEIRD IS A POINT OF VIEW\nWEIRD IS TASTE YOU CAN'T PROMPT\nWEIRD MAKES THE CLIENT NERVOUS\nWEIRD GETS REMEMBERED\nWEIRD IS SLOW ON PURPOSE\nWEIRD OWNS THE OUTCOME\nWEIRD IS NOT A FILTER"})
a({"layout":"map","bg":"black","center":"WEIRD","current":0,"nodes":[
  {"text":"TASTE","sub":"the eye · the no","image":"s312_c"},
  {"text":"HANDS","sub":"crafted · imperfect","image":A+"hand.jpg"},
  {"text":"MEMORY","sub":"brand · history","image":"s195_a"},
  {"text":"LOOPS","sub":"ship · learn · ship","image":"s143_a"},
  {"text":"OUTCOMES","sub":"not hours","image":"s161_a"},
  {"text":"FRIENDS","sub":"the collective","image":"s326_a"}]})
a({"layout":"text","text":"TASTE IS SAYING NO\nTO 99 GOOD OPTIONS","size":"large"})
a({"layout":"overlap","head":"THE","punch":"EYE","image":{"src":"s040_a","fx":"torn"},"ih":66})
a({"layout":"free","els":[{"text":"THE HUMAN HAND\nGOT EXPENSIVE AGAIN","size":"large","y":25},
  {"src":A+"hand.jpg","fx":"torn","x":50,"y":68,"h":52,"rot":-3}]})
a({"layout":"caption","bg":A+"janitor.jpg","text":"SOMEONE STILL HAS TO CLEAN UP AFTER THE ROBOTS","pos":"bottom","box":True})
a({"layout":"text","bg":"black","text":"MEMORY > MOOD BOARDS","size":"large"})
a({"layout":"free","els":[{"src":"cut:s143_a","fx":"sticker","x":50,"y":50,"h":80,"rot":8},
  {"text":"SHIP. LEARN. SHIP.","size":"large","y":50,"z":30}]})
a({"layout":"text","text":"OUTCOMES ~~HOURS~~","size":"giant","fit":"90"})
a({"layout":"free","bg":"white","els":[{"src":"cut:s161_a","fx":"halftone+scissor","x":30,"y":55,"h":88,"rot":-3},
  {"text":"NOBODY PAID JORDAN\nPER HOUR","size":"large","x":68,"y":50,"w":55,"align":"left"}]})
# 5 how to think
a(agenda(4))
a({"layout":"bigword","bg":"s195_a","word":"HOW TO\nTHINK","dim":0.2})
a({"layout":"sliders","head":"PICK A SIDE","rows":[["BILL HOURS","OWN OUTCOMES",0.85],["MAKE MORE","MAKE WEIRDER",0.8],["FIGHT THE TOOLS","EAT THE TOOLS",0.9]]})
a({"layout":"venn","a":"WHAT AI DOES FAST","b":"WHAT HUMANS DO WEIRD","both":"THE NEW AGENCY"})
a({"layout":"free","els":[{"text":"MAKE 50","size":"giant","y":40,"fit":"80"},
  {"text":"KEEP 1","size":"giant","y":75,"fit":"40","color":"#e11"}]})
a({"layout":"caption","bg":A+"jetpack.jpg","text":"GIVE YOUR TEAM JETPACKS, NOT TIMESHEETS","pos":"bottom","box":True})
a({"layout":"free","els":[{"text":"EVERY PROMPT HAS AN\nEXPIRY DATE","size":"large","y":35},
  {"src":"cut:s130_a","fx":"scissor","x":50,"y":75,"h":45,"rot":5,"jiggle":True}]})
a({"layout":"text","bg":"black","text":"FORGET FASTER\nTHAN YOUR TOOLS DO","size":"large"})
a({"layout":"text","text":"ONE FINAL(ISH) THOUGHT","size":"large"})
a({"layout":"overlap","head":"YOU DON'T","punch":"NEED TO BE BIGGER","image":"s326_a","ih":60})
a({"layout":"text","bg":"black","text":"YOU NEED FRIENDS","size":"giant","fit":"90"})
# 6 A24
a(agenda(5))
a({"layout":"bigword","bg":"s444_a","word":"THE A24 BIT"})
a({"layout":"text","text":"A24 MAKES A FEW\nSTRANGE BETS","size":"large"})
a({"layout":"text","bg":"black","text":"AND PUTS ONE FLAG\nON ALL OF THEM","size":"large"})
a({"layout":"tiles","head":"DIFFERENT STUDIOS. SAME TASTE.","images":["s445_a","s446_a","s202_a","s014_a"],"punch":"(THAT'S THE WHOLE TRICK)"})
a({"layout":"sandwich","head":"SHOPOS IS THAT, FOR","images":["s380_c"],"punch":"CREATIVE STUDIOS"})
a({"layout":"free","els":[{"text":"YOU KEEP YOUR NAME","size":"large","y":22},
  {"text":"YOU KEEP YOUR WEIRD","size":"large","y":46},
  {"text":"WE BRING THE LAB","size":"large","y":70,"color":"#e11"}]})
a({"layout":"caption","bg":A+"i-work-here.jpg","text":"SAME SHIRT. VERY DIFFERENT PEOPLE.","pos":"top","box":True})
a({"layout":"caption","bg":A+"rocks.jpg","text":"THE LAB: AGENTS, MEMORY, PLUMBING","pos":"bottom","box":True})
a({"layout":"free","bg":A+"rock-hand.jpg","els":[{"text":"YOU JUST PLUG IN","size":"large","y":88,"box":True}]})
# 7 takeaways
a(agenda(6))
a({"layout":"bigword","bg":A+"this-is-fine.gif","word":"RIDE THE FIRE","dim":0.2})
a({"layout":"overlap","head":"PRICE THE","punch":"OUTCOME","image":{"src":"cut:s196_a","fx":"sticker"},"ih":62})
a({"layout":"bigword","bg":"s312_c","word":"HIRE TASTE","dim":0.2})
a({"layout":"free","els":[{"text":"MAKE IT WEIRD","size":"giant","y":30,"fit":"90"},{"src":"cut:s019_f","fx":"scissor","x":50,"y":70,"h":55,"rot":-5,"jiggle":True}]})
a({"layout":"bigword","bg":"s326_a","word":"FIND YOUR FRIENDS","dim":0.2})
a({"layout":"single","image":{"src":"build/png/002.png","border":True},"tile_h":70,"pill":"SLIDE 2, FIVE MINUTES AGO"})
a({"layout":"text","text":"THE ROOM IS STILL ON FIRE","size":"large"})
a({"layout":"text","bg":"black","text":"BUT NOW YOU HAVE\nA JETPACK","size":"large"})
# outro
a({"layout":"free","els":[{"text":"THAT WAS A LOT","size":"giant","y":35,"fit":"90"},
  {"text":"COME BUILD WITH US. OR DON'T.\n(BUT DO.)","size":"medium","y":72}]})
a({"layout":"free","bg":"black","els":[{"text":"The End","font":"vinque","size":220,"y":45,"color":"#fff","caps":False,"boil":False},
  {"text":"from friends at shopos","font":"mono","size":40,"y":72,"color":"#fff","caps":False}]})
json.dump({"title":"agency signals 2027","defaults":{"font":"wiggle","boil":True,"seed":7},"slides":S},open("/home/claude/ag2/deck.json","w"),indent=1)
print(len(S))
