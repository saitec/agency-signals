# rebuilds index.html from slides/*.html (order in slides/order.json)
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
deck = json.load(open('slides/order.json'))
slides = [open(f'slides/{i}.html', encoding='utf-8').read() for i in deck['order']]
html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{deck["title"]}</title>
<meta name="description" content="agency signals 2027. a rough, slightly dark field guide for agencies that haven't called ShopOS yet. from friends at ShopOS.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Permanent+Marker&display=swap" rel="stylesheet">
<style>
@font-face {{font-family:"Wiggle Wiggle";src:url(assets/wigglewiggle-regular.woff2) format("woff2");font-weight:400}}
@font-face {{font-family:"Wiggle Wiggle";src:url(assets/wigglewiggle-bold.woff2) format("woff2");font-weight:700}}
html,body {{margin:0;height:100%;background:#151515;overflow:hidden}}
#stage {{position:fixed;left:50%;top:50%;width:1920px;height:1080px;transform-origin:50% 50%}}
#stage > section {{position:absolute;left:0;top:0;width:1920px;height:1080px;box-sizing:border-box;overflow:hidden;display:none}}
#stage > section.on {{display:flex}}
#stage p, #stage h1, #stage h2, #stage h3 {{margin:0}}
p {{font-size:32px}}
#stage .photo video {{display:block;width:100%;height:100%;object-fit:cover}}
#hud {{position:fixed;right:18px;bottom:14px;font:600 14px Inter,Arial,sans-serif;color:#888;user-select:none}}
#hud button {{background:none;border:1px solid #555;color:#aaa;border-radius:6px;padding:4px 10px;margin-left:6px;cursor:pointer;font:inherit}}
</style>
<link rel="stylesheet" href="deck.css">
<style>
@keyframes rise {{from {{opacity:0;translate:0 40px}} to {{opacity:1;translate:0 0}}}}
@keyframes pop {{from {{opacity:0;scale:0.85}} to {{opacity:1;scale:1}}}}
</style>
</head>
<body>
<div id="stage">
{chr(10).join(slides)}
</div>
<div id="hud"><span id="n"></span><button id="prev" aria-label="Previous slide">&larr;</button><button id="next" aria-label="Next slide">&rarr;</button><button id="fs" aria-label="Full screen">full screen</button></div>
<script>
const S=[...document.querySelectorAll('#stage > section')];let i=0;
function fit(){{const k=Math.min(innerWidth/1920,innerHeight/1080);document.getElementById('stage').style.transform=`translate(-50%,-50%) scale(${{k}})`;}}
function go(n){{i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,j)=>{{s.classList.toggle('on',j===i);s.querySelectorAll('video').forEach(v=>{{if(j===i){{v.currentTime=0;v.play().catch(()=>{{}})}}else v.pause()}})}});document.getElementById('n').textContent=(i+1)+' / '+S.length;history.replaceState(null,'','#slide-'+(i+1));}}
addEventListener('keydown',e=>{{if(['ArrowRight','PageDown',' ','Enter'].includes(e.key)){{e.preventDefault();go(i+1)}}if(['ArrowLeft','PageUp','Backspace'].includes(e.key)){{e.preventDefault();go(i-1)}}if(e.key==='Home')go(0);if(e.key==='End')go(S.length-1);if(e.key==='f')toggleFs();}});
document.getElementById('stage').addEventListener('click',e=>{{go(e.clientX>innerWidth/3?i+1:i-1)}});
let tx=null;addEventListener('touchstart',e=>tx=e.touches[0].clientX);addEventListener('touchend',e=>{{if(tx===null)return;const dx=e.changedTouches[0].clientX-tx;if(Math.abs(dx)>40)go(dx<0?i+1:i-1);tx=null;}});
document.getElementById('prev').onclick=e=>{{e.stopPropagation();go(i-1)}};document.getElementById('next').onclick=e=>{{e.stopPropagation();go(i+1)}};
function toggleFs(){{document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen().catch(()=>{{}})}}document.getElementById('fs').onclick=e=>{{e.stopPropagation();toggleFs()}};
addEventListener('resize',fit);fit();addEventListener('hashchange',()=>{{const h=location.hash.match(/slide-(\\d+)/);if(h&&parseInt(h[1])-1!==i)go(parseInt(h[1])-1);}});const m=location.hash.match(/slide-(\\d+)/);go(m?parseInt(m[1])-1:0);
</script>
</body>
</html>
'''
open('index.html', 'w', encoding='utf-8').write(html)
print('built', len(slides), 'slides')
