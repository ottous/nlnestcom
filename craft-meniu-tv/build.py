# Generează meniul Craft Coffee & More pentru TV 4K (3840x2160), temă întunecată.
import json, pathlib
HERE = pathlib.Path(__file__).parent

# fiecare ecran: 3 coloane; fiecare coloană: listă de blocuri
# bloc categorie: (titlu, notă, [ (nume, notă, preț, descriere) ])
def I(n, p, note="", desc=""): return {"n": n, "p": p, "note": note, "desc": desc}

SCREENS = {
 "ecran-1-cafea": {
  "sub": "Cafea · Dulciuri · Fresh",
  "cols": [
   [
    {"t": "Cafea & Specialități", "items": [
      I("Espresso", 8), I("Espresso Dublu", 14), I("Americano", 8),
      I("Cappuccino", 12), I("Macchiato", 9), I("Espresso cu Lapte", 9),
      I("Latte", 16), I("Flat White", 16)]},
    {"t": "Extra", "items": [I("Lapte Vegetal", 2), I("Sirop", 2)]},
    {"t": "Best Sellers", "items": [I("Cappuccino + Croissant", 15), I("Frappé", 16)]},
   ],
   [
    {"t": "Happy Hour", "note": "15:00 – 17:00", "hl": True, "items": [
      I("Espresso", 6), I("Cappuccino", 10), I("Latte", 14)]},
    {"t": "Combo", "items": [
      I("Cappuccino + Croissant", 15), I("Cappuccino + Apă", 15),
      I("XXL Caffe Latte", 20, "400ml")]},
    {"t": "Cool Drink", "items": [
      I("Iced Latte", 16), I("Frappé", 16), I("Milkshake", 16), I("Ceai Natural", 20, "1l")]},
    {"t": "Calde", "items": [
      I("Ciocolată Caldă", 16, "200ml"), I("Ceai Natural", 12, "400ml")]},
   ],
   [
    {"t": "Sweet & Snack", "items": [
      I("Croissant", 5), I("Croissant Umplut", 8), I("Chio Chips", 14), I("2 Nachos + Sos", 35)]},
    {"t": "Fresh", "note": "300ml", "items": [
      I("Portocale", 15), I("Portocale Kiwi", 15), I("Portocale Mango", 15),
      I("Portocale Zmeură", 15), I("Portocale Căpșuni", 15)]},
    {"t": "Limonadă", "note": "400ml", "items": [I("Clasică", 15), I("Arome Diverse", 15)]},
    {"promo": True},
   ],
  ]},
 "ecran-2-bauturi": {
  "sub": "Băuturi Răcoritoare & Alcoolice",
  "cols": [
   [
    {"t": "Răcoritoare", "note": "sticlă 250ml", "items": [
      I("Gama Cola", 10), I("Gama Cappy Nectar", 12), I("Fuze Tea", 10)]},
    {"t": "Energizant", "note": "doză 250ml", "items": [
      I("Red Bull", 12), I("Red Bull Ediții", 12), I("Burn", 10)]},
    {"t": "Bere", "items": [
      I("Birra Moretti Draft", 8, "250ml"), I("Birra Moretti Draft", 12, "400ml"),
      I("Birra Moretti", 10, "sticlă 500ml"), I("Ciuc", 10, "sticlă 500ml"),
      I("Heineken", 12, "330ml"), I("Heineken 0.0%", 11, "330ml"),
      I("Radler Ciuc", 10, "500ml")]},
   ],
   [
    {"t": "Whiskey", "note": "50ml", "items": [
      I("Jameson Irish", 14), I("Jack Daniel's Old No.7", 16), I("Chivas Regal 12 yo", 18)]},
    {"t": "Vodcă", "note": "50ml", "items": [
      I("Absolut Blue", 10), I("Absolut Raspberry", 12), I("Finlandia", 10)]},
    {"t": "Rom & Brandy", "note": "50ml", "items": [I("Bacardi", 14), I("Metaxa 7*", 14)]},
    {"t": "Apă", "items": [I("Dorna", 8, "330ml"), I("Dorna", 14, "750ml")]},
    {"t": "Shots", "note": "20ml", "items": [I("Tequila Camino", 7), I("Jägermeister", 7)]},
   ],
   [
    {"t": "Vin la pahar", "note": "rece · 200ml", "items": [
      I("Vin Alb Sec", 15), I("Roze", 15), I("Prosecco", 20)]},
    {"t": "Vin la sticlă", "note": "750ml", "items": [
      I("Alb · Roșu · Roze", 80), I("Prosecco Terra di Marca", 100)]},
    {"t": "Cocktails of Summer", "items": [
      I("Cuba Libre", 22, "200ml", "Bacardi, gheață, lime, cola"),
      I("Mojito", 22, "300ml", "Rom, zahăr brun, lime, mentă, apă minerală"),
      I("Aperol Spritz", 24, "250ml", "Aperol, prosecco, apă minerală, portocală"),
      I("Hugo", 24, "250ml", "Prosecco, sirop soc, lime, mentă")]},
   ],
  ]},
}

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Great+Vibes&display=block');
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:3840px;height:2160px;overflow:hidden}
body{
  font-family:'Manrope',sans-serif;color:#f3e9d6;
  background:
    radial-gradient(1500px 620px at 50% 0%, rgba(46,150,136,.22), transparent 70%),
    radial-gradient(1400px 900px at 0% 100%, rgba(150,95,40,.13), transparent 70%),
    radial-gradient(1400px 900px at 100% 100%, rgba(150,95,40,.10), transparent 70%),
    linear-gradient(180deg,#1c1814 0%,#16120f 100%);
}
.wrap{position:absolute;inset:0;padding:50px 150px 60px;display:flex;flex-direction:column}
header{display:flex;flex-direction:column;align-items:center;flex:none}
.logo{font-family:'Great Vibes',cursive;font-size:200px;line-height:.9;color:#f6ecd8;
  text-shadow:0 6px 30px rgba(0,0,0,.45)}
.tag{font-weight:700;font-size:36px;letter-spacing:.55em;margin-right:-.55em;color:#f6ecd8;margin-top:-10px}
.rule{width:100%;height:4px;margin:28px 0 0;
  background:linear-gradient(90deg,transparent,rgba(58,176,160,.85) 20%,rgba(58,176,160,.85) 80%,transparent)}
.sub{font-weight:600;font-size:38px;letter-spacing:.3em;text-transform:uppercase;color:rgba(243,233,214,.55);
  margin-top:18px}
main{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr 1fr;column-gap:0;margin-top:40px;font-size:var(--s)}
.col{padding:0 1.6em;display:flex;flex-direction:column;justify-content:space-between;min-height:0}
.col+.col{border-left:3px solid rgba(58,176,160,.16)}
.cat{margin-bottom:.55em}
.ct{display:flex;align-items:baseline;gap:.6em;margin-bottom:.35em}
.ct h2{font-weight:800;font-size:1.02em;letter-spacing:.16em;text-transform:uppercase;color:#3fb4a3}
.ct span{font-weight:600;font-size:.62em;letter-spacing:.08em;color:rgba(243,233,214,.55);text-transform:lowercase}
.bar{width:2.6em;height:.07em;background:#3fb4a3;border-radius:1em;margin:-.05em 0 .35em}
.it{display:flex;align-items:baseline;gap:.35em;padding:.17em 0}
.nm{font-weight:600;white-space:nowrap}
.nt{font-weight:500;font-size:.62em;color:rgba(243,233,214,.55);white-space:nowrap}
.ld{flex:1;border-bottom:.07em dotted rgba(243,233,214,.22);transform:translateY(-.22em);min-width:.6em}
.pr{font-weight:800;color:#ebbb4a;font-variant-numeric:tabular-nums;white-space:nowrap}
.ds{font-weight:500;font-size:.62em;color:rgba(243,233,214,.62);margin:-.1em 0 .25em;line-height:1.25}
.hl{background:linear-gradient(180deg,rgba(235,187,74,.10),rgba(235,187,74,.04));
  border:2px solid rgba(235,187,74,.35);border-radius:.5em;padding:.45em .7em .3em;margin-left:-.7em;margin-right:-.7em}
.hl .ct h2{color:#ebbb4a}.hl .bar{background:#ebbb4a}
.promo{border:2px solid rgba(58,176,160,.45);border-radius:.6em;padding:.6em .8em;
  background:linear-gradient(180deg,rgba(58,176,160,.12),rgba(58,176,160,.04));margin:0 -.8em}
.promo h2{font-weight:800;font-size:1.02em;letter-spacing:.16em;color:#3fb4a3;text-transform:uppercase}
.promo p{font-weight:500;font-size:.66em;line-height:1.35;color:rgba(243,233,214,.8);margin-top:.35em}
.promo .big{display:flex;align-items:baseline;justify-content:space-between;margin-top:.3em}
.promo .big b{font-weight:600}
.promo .big .pr{font-size:1.15em}
footer{flex:none;display:flex;justify-content:space-between;align-items:center;margin-top:30px;
  font-weight:600;font-size:34px;color:rgba(243,233,214,.5);letter-spacing:.06em}
footer .soc{display:flex;gap:80px}
footer em{font-style:normal;color:#ebbb4a}
"""

def render_cat(c):
    if c.get("promo"):
        return ('<div class="promo"><h2>Fă-ți cafeaua ta</h2>'
                '<p>Alege tipul cafelei, siropul preferat (vanilie, caramel, alune) și crema de lapte. '
                'Ai o ceașcă preferată? Las-o la noi!</p>'
                '<div class="big"><b>Cafeaua ta, gustul tău</b><span class="pr">18</span></div></div>')
    h = f'<div class="cat{" hl" if c.get("hl") else ""}"><div class="ct"><h2>{c["t"]}</h2>'
    if c.get("note"): h += f'<span>{c["note"]}</span>'
    h += '</div><div class="bar"></div>'
    for it in c["items"]:
        h += f'<div class="it"><span class="nm">{it["n"]}</span>'
        if it["note"]: h += f'<span class="nt">{it["note"]}</span>'
        h += f'<span class="ld"></span><span class="pr">{it["p"]}</span></div>'
        if it["desc"]: h += f'<div class="ds">{it["desc"]}</div>'
    return h + '</div>'

FIT = r"""
<script>
async function fit(){
  await document.fonts.ready;
  const main=document.querySelector('main');
  const ok=()=>[...document.querySelectorAll('.col')].every(c=>{
    const cs=getComputedStyle(c);c.style.justifyContent='flex-start';
    const r=c.getBoundingClientRect();const last=c.lastElementChild.getBoundingClientRect();
    const fits=last.bottom<=r.bottom*1-2;c.style.justifyContent='';
    return fits && c.scrollWidth<=c.clientWidth+1;});
  let lo=30,hi=120;
  for(let i=0;i<20;i++){const m=(lo+hi)/2;main.style.setProperty('--s',m+'px');ok()?lo=m:hi=m;}
  main.style.setProperty('--s',lo+'px');document.body.dataset.size=lo.toFixed(1);document.body.dataset.done=1;
}
fit();
</script>"""

for name, s in SCREENS.items():
    cols = "".join('<div class="col">' + "".join(render_cat(c) for c in col) + '</div>' for col in s["cols"])
    html = f"""<!DOCTYPE html><html lang="ro"><head><meta charset="utf-8"><title>Craft – {s['sub']}</title>
<style>{CSS}</style></head><body><div class="wrap">
<header><div class="logo">Craft</div><div class="tag">COFFEE &amp; MORE</div><div class="rule"></div>
<div class="sub">{s['sub']}</div></header>
<main>{cols}</main>
<footer><span>Prețuri în <em>lei</em></span><div class="soc"><span>f · Craft Coffee &amp; More</span><span>◎ Craft Coffee &amp; More</span><span>♪ @craft.coffee</span></div></footer>
</div>{FIT}</body></html>"""
    (HERE / f"{name}.html").write_text(html, encoding="utf-8")
print("ok")
