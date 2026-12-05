# 正本(1024透過)に背景色を敷いて 180px apple-touch-icon 5案と index.html を作る
from PIL import Image
import os
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(D)
V=[("1","#F7F5F3","オフホワイト","ミナ推奨。白より半歩あたたかく、壁紙の上で浮かない",False),
   ("2","#FFFFFF","真っ白","いちばん素直。明るい壁紙だと輪郭が溶けやすい",False),
   ("3","#EFE8DD","グレージュ","紙の色。黒と赤が落ち着いて見える",False),
   ("4","#F6E4E0","薄紅","耳あての赤と同系。やさしいが主張は弱め",False),
   ("5","#161616","黒（線は白に反転）","ダーク壁紙で最も目立つ。黒い線は白に置き換え",True)]
src=Image.open(f"{D}/src.png").convert("RGBA")
def ink_to_white(im):
    px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if a and max(r,g,b)<90 and max(r,g,b)-min(r,g,b)<30: px[x,y]=(245,245,245,a)
    return im
for n,hx,_,_,inv in V:
    lo=src.copy()
    if inv: lo=ink_to_white(lo)
    S=1024; pad=int(S*0.10)  # ponytail: 余白10%固定。iOSの角丸で耳あてが欠けない幅
    lo=lo.crop(lo.getbbox()); k=(S-2*pad)/max(lo.size); lo=lo.resize((round(lo.width*k),round(lo.height*k)),Image.LANCZOS)
    bg=Image.new("RGBA",(S,S),hx); bg.alpha_composite(lo,((S-lo.width)//2,(S-lo.height)//2))
    bg.convert("RGB").resize((180,180),Image.LANCZOS).save(f"{R}/icons/{n}.png")
walls=[("明るい壁紙","linear-gradient(160deg,#cfe3f2,#f4e9da)"),("写真っぽい壁紙","linear-gradient(160deg,#5b7f95,#c9a27e 70%,#7a5c48)"),("ダーク壁紙","linear-gradient(160deg,#1d2230,#0b0d12)")]
apps=["#5AC8FA","#34C759","#FF9500","#AF52DE","#FF2D55","#8E8E93","#007AFF","#FFCC00"]
def phone(n,wall):
    cells="".join(f'<div class="app"><i style="background:{c}"></i><b>App</b></div>' for c in apps[:5])
    cells+=f'<div class="app me"><img src="icons/{n}.png" alt=""><b>よみきき</b></div>'+"".join(f'<div class="app"><i style="background:{c}"></i><b>App</b></div>' for c in apps[5:])
    return f'<div class="ph" style="background:{wall}"><div class="grid">{cells}</div></div>'
cards=""
for n,hx,name,note,_ in V:
    cards+=f'''<section class="card"><header><span class="no">{n}</span><h2>{name}</h2><code>{hx}</code></header>
<p>{note}</p><div class="row">{"".join(f'<figure>{phone(n,w)}<figcaption>{t}</figcaption></figure>' for t,w in walls)}
<figure class="big"><img src="icons/{n}.png" alt="案{n}"><figcaption>180×180 原寸</figcaption></figure></div></section>'''
html=f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>よみきき iOSアイコン 背景色5案</title><link rel="icon" href="icons/1.png">
<meta property="og:title" content="よみきき iOSアイコン 背景色5案"><meta property="og:image" content="https://yukitchy.github.io/mina-yomikiki-iosbg-01/icons/1.png">
<style>
*{{box-sizing:border-box;margin:0}}body{{font-family:"Hiragino Sans","Noto Sans JP",sans-serif;background:#F7F5F3;color:#161616;padding:48px 24px 80px}}
.wrap{{max-width:1120px;margin:0 auto}}h1{{font-size:24px;font-weight:700}}.lead{{margin:8px 0 40px;color:#555;font-size:14px;line-height:1.8}}
.card{{background:#fff;border-radius:12px;padding:24px;margin-bottom:24px}}
header{{display:flex;align-items:baseline;gap:12px}}.no{{font-size:28px;font-weight:700;color:#B02117;width:28px}}h2{{font-size:18px}}
code{{font:13px ui-monospace,Menlo,monospace;background:#F2F0ED;padding:2px 8px;border-radius:4px}}
.card>p{{margin:6px 0 20px 40px;font-size:13px;color:#555}}
.row{{display:flex;gap:16px;flex-wrap:wrap;margin-left:40px}}figure{{text-align:center}}figcaption{{font-size:11px;color:#777;margin-top:6px}}
.ph{{width:196px;height:220px;border-radius:20px;padding:18px 12px}}
.grid{{display:grid;grid-template-columns:repeat(4,1fr);row-gap:14px}}
.app{{display:flex;flex-direction:column;align-items:center;gap:4px}}
.app i,.app img{{width:38px;height:38px;border-radius:9px;display:block;opacity:.85}}.app img{{opacity:1;border-radius:22.37%}}
.app b{{font-size:8px;font-weight:500;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.4)}}
.big img{{width:180px;height:180px;border-radius:22.37%;box-shadow:0 1px 3px rgba(0,0,0,.15)}}
@media(max-width:640px){{h1{{font-size:19px}}body{{padding:32px 16px 64px}}.card{{padding:20px 16px}}.card>p,.row{{margin-left:0}}.row{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}.ph{{width:100%;height:auto;aspect-ratio:196/220;padding:14px 8px}}.big img{{width:100%;height:auto}}.app i,.app img{{width:30px;height:30px}}}}
</style></head><body><div class="wrap"><h1>よみきき iOSアイコン 背景色5案</h1>
<p class="lead">透過のままだとiOSは背景を黒で塗るため、黒い線が沈みます。背景色を敷いた5案を、壁紙3種のホーム画面に置いた想定で並べました。番号で選んでください（本番にはまだ反映していません）。</p>
{cards}</div></body></html>'''
open(f"{R}/index.html","w").write(html)
