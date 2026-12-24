# SELIO generator: edit ROWS / COLS then run  python build.py
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs('images', exist_ok=True)
# id|collection|name|brand|type|family|price|sizes|notes top,heart,base|badge|color|available
ROWS = """m1|men|Noir Atlas|SELIO|Eau de Parfum|Woody|1150|50ml,100ml|Bergamot,Cedar,Vetiver|BESTSELLER|#1c1b1a|1
m2|men|Desert Code|SELIO Privé|Extrait|Amber|1650|50ml,100ml|Saffron,Leather,Amber|NEW|#6b4a2f|1
m3|men|Blue Harbor|SELIO|Eau de Toilette|Fresh|850|50ml,100ml|Lemon,Sea salt,Musk||#31506b|1
m4|men|Smoke Oud|SELIO Privé|Extrait|Oud|1900|50ml|Pepper,Oud,Tonka|SOLD OUT|#3a2a22|0
w1|women|Velvet Iris|SELIO|Eau de Parfum|Floral|1100|50ml,100ml|Pear,Iris,Vanilla|BESTSELLER|#8d6f86|1
w2|women|Rose Silk|SELIO|Eau de Parfum|Floral|990|50ml,100ml|Lychee,Rose,White musk|NEW|#b87f7c|1
w3|women|Ambre Femme|SELIO Privé|Extrait|Amber|1550|50ml|Mandarin,Jasmine,Amber||#a9713c|1
w4|women|Cashmere Day|SELIO|Eau de Toilette|Woody|820|50ml,100ml|Neroli,Cashmere wood,Musk|NEW|#b9a48a|1
k1|musk|White Musk|SELIO|White Musk|Musky|390|30ml,50ml|Aldehydes,Cotton,White musk|BESTSELLER|#d8d2c8|1
k2|musk|Black Musk|SELIO|Black Musk|Musky|450|30ml,50ml|Plum,Patchouli,Dark musk||#232122|1
k3|musk|Concentrated Musk|SELIO Privé|Concentrated Musk|Musky|620|6ml,12ml|Iris,Musk,Sandalwood|NEW|#8a7868|1
k4|musk|Amber Musk Oil|SELIO|Musk Oil|Amber|340|6ml,12ml|Honey,Amber,Musk||#9c6a2e|1
b1|body-splashes|Citrus Rush|SELIO|Body Splash|Fresh|280|150ml,250ml|Grapefruit,Mint,Musk|NEW|#e3a32f|1
b2|body-splashes|Berry Cloud|SELIO|Body Splash|Fruity|280|150ml,250ml|Raspberry,Peony,Vanilla|BESTSELLER|#c4476a|1
b3|body-splashes|Coco Shore|SELIO|Body Splash|Gourmand|300|150ml,250ml|Coconut,Tiare,Tonka||#c9a67b|1
b4|body-splashes|Green Fig|SELIO|Body Splash|Fresh|290|250ml|Fig leaf,Water,Cedar||#6f8a55|1
h1|home-fragrances|Linen Room Spray|SELIO Home|Room Spray|Fresh|320|250ml,500ml|Linen,Lavender,Musk|BESTSELLER|#aab4b5|1
h2|home-fragrances|Cedar Air Freshener|SELIO Home|Air Freshener|Woody|260|300ml|Pine,Cedar,Moss||#596650|1
h3|home-fragrances|Cotton Fabric Mist|SELIO Home|Fabric Fragrance|Musky|290|250ml,500ml|Cotton,Lily,White musk|NEW|#c9bfae|1
h4|home-fragrances|Oud House Set|SELIO Home|Home Collection|Oud|890|Set of 3|Saffron,Rose,Oud||#4b332a|1"""
# slug: title, hero line, hero colors, category chips
COLS = {
 'men':["Men's Collection","Built to be remembered",['#1c1b1a','#6b4a2f','#31506b'],'#2b2724'],
 'women':["Women's Collection","Soft, with a long memory",['#b87f7c','#8d6f86','#a9713c'],'#b7a093'],
 'musk':["Musk","Close to the skin",['#d8d2c8','#232122','#8a7868'],'#8f877d'],
 'body-splashes':["Body Splashes","Spray on the whole day",['#e3a32f','#c4476a','#6f8a55'],'#d98f6c'],
 'home-fragrances':["Home Fragrances","The room, before you speak",['#aab4b5','#596650','#4b332a'],'#857668']}

def bottle(x,y,s,c,round_=False):
    body = f'<circle cx="100" cy="190" r="92" fill="{c}"/>' if round_ else f'<rect x="25" y="90" width="150" height="200" rx="10" fill="{c}"/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="105" cy="293" rx="112" ry="13" opacity=".28"/>'
     f'<rect x="68" y="28" width="64" height="52" rx="4" fill="#151413"/><rect x="82" y="76" width="36" height="28" fill="#b9a583"/>{body}'
     '<rect x="42" y="100" width="12" height="175" rx="6" fill="#fff" opacity=".22"/>'
     '<rect x="55" y="165" width="90" height="62" fill="#f3eee6"/><text x="100" y="202" text-anchor="middle" font-family="Arial" font-weight="900" font-size="22" fill="#111">SELIO</text></g>')
def svg(path,w,h,bg,inner):
    open(path,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice"><defs><radialGradient id="l" cx=".3" cy=".25" r="1"><stop stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-opacity=".45"/></radialGradient></defs><rect width="{w}" height="{h}" fill="{bg}"/><rect width="{w}" height="{h}" fill="url(#l)"/><rect y="{h*.73}" width="{w}" height="{h*.27}" opacity=".18"/>{inner}</svg>')
def pick(name, fallback):  # a real photo dropped in images/ wins
    return f'images/{name}.jpg' if os.path.exists(f'images/{name}.jpg') else fallback

P=[]
for i,r in enumerate(ROWS.split('\n')):
    id,col,name,brand,typ,fam,price,sizes,notes,badge,color,av=r.split('|')
    bg=['#cfc5b8','#bdb7ae','#d9d0c3','#a89b8d'][i%4]; rd=i%3==1
    svg(f'images/{id}-1.svg',600,800,bg,bottle(150,230,1.5,color,rd))
    svg(f'images/{id}-2.svg',600,800,'#3a332d',bottle(40,120,2.6,color,rd))
    P.append(dict(id=id,col=col,name=name,brand=brand,type=typ,family=fam,price=int(price),sizes=sizes.split(','),notes=notes.split(','),badge=badge,available=av=='1',
      images=[pick(f'{id}-1',f'images/{id}-1.svg'),pick(f'{id}-2',f'images/{id}-2.svg')],
      desc=f'{name} is a {typ.lower()} with a {fam.lower()} character. It opens with {notes.split(",")[0].lower()} and settles into {notes.split(",")[2].lower()}.'))
for k,v in COLS.items():
    svg(f'images/hero-{k}.svg',900,1100,v[3],bottle(90,450,1.5,v[2][0])+bottle(500,500,1.35,v[2][2],True)+bottle(280,330,1.9,v[2][1]))
svg('images/hero-main.svg',900,1300,'#5b4330',bottle(60,620,1.5,'#b87f7c',True)+bottle(540,600,1.6,'#31506b')+bottle(240,380,2.2,'#1c1b1a'))
HERO={k:pick('hero-'+k,f'images/hero-{k}.svg') for k in list(COLS)+['main']}

CSS = r"""
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{font:14px/1.6 Poppins,Arial,sans-serif;color:#111;background:#fff;overflow-x:hidden}
h1,h2,h3,.logo,.name{font-family:Syne,Arial Black,sans-serif;font-weight:800;text-transform:uppercase;line-height:1.2}
a{color:inherit;text-decoration:none}img{display:block;width:100%}button,input,select,textarea{font:inherit;color:inherit}button{cursor:pointer;background:none;border:0}
.mq{background:#000;color:#fff;overflow:hidden;white-space:nowrap;font:700 11px/32px Syne,sans-serif}.mq div{display:inline-block;animation:mq 22s linear infinite}.mq span{padding:0 28px}@keyframes mq{to{transform:translateX(-50%)}}
.ex{display:block;background:#000;color:#fff;text-align:center;text-decoration:underline;font:700 11px/44px Syne,sans-serif;border-top:1px solid #fff}
header{position:sticky;top:0;z-index:20;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;height:60px;padding:0 16px;background:#000;color:#fff;border-bottom:1px solid #fff;transition:background .3s}
.hashero header{margin-bottom:-60px}.hashero header:not(.solid){background:transparent}.logo{font-size:26px;letter-spacing:1px}
.icons{display:flex;justify-content:flex-end;gap:16px}header svg{width:24px;height:24px;fill:none;stroke:currentColor;stroke-width:1.6;vertical-align:middle}
#count{font-size:11px;font-weight:700}
.hero{position:relative;height:82svh;min-height:460px;color:#fff}.hero.short{height:55svh;min-height:360px}.hero>img{height:100%;object-fit:cover}
.over{position:absolute;inset:auto 20px 34px;display:flex;flex-direction:column;align-items:flex-start;gap:14px}.over h1{font-size:clamp(28px,7vw,64px)}
.btn{display:inline-block;border:2px solid currentColor;border-radius:5px;padding:11px 26px;font:700 12px Syne,sans-serif;letter-spacing:2px;text-transform:uppercase;transition:.25s}.btn:hover{background:#111;color:#fff}.btn.dark{background:#111;color:#fff;border-color:#111;width:100%;text-align:center}.btn:disabled{opacity:.4}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:3px;padding:3px}.tile{position:relative;overflow:hidden;aspect-ratio:2/3;color:#fff}.tile.wide{grid-column:1/-1;aspect-ratio:4/5}.tile img{height:100%;object-fit:cover;transition:transform .6s}.tile:hover img{transform:scale(1.04)}.tile h3{position:absolute;left:16px;bottom:16px;right:8px;font-size:clamp(14px,3vw,30px)}
.title{text-align:center;font-size:clamp(24px,5vw,40px);padding:34px 12px 18px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:30px 3px;padding:0 3px 30px}@media(min-width:800px){.grid{grid-template-columns:repeat(4,1fr)}.tile.wide{aspect-ratio:21/9}.hero{height:90vh}}
.card{text-align:center;position:relative;min-width:0}.pic{position:relative}.slides{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}.slides a{flex:0 0 100%;scroll-snap-align:start}.slides img{aspect-ratio:3/4;object-fit:cover}
.badge{position:absolute;top:0;right:0;background:#fff;padding:7px 14px;font-weight:600;font-size:11px}
.add{position:absolute;right:10px;bottom:28px;width:42px;height:42px;border-radius:50%;background:#ffffffb0;font-size:24px}
.dots{position:absolute;bottom:8px;width:100%;display:flex;justify-content:center;gap:10px}.dots button{width:9px;height:9px;border-radius:50%;background:#ddd}.dots .on{background:#000}
.name{font-size:13px;padding:12px 6px 4px}.price{font-weight:700;font-family:Syne,sans-serif}
.chips{display:flex;gap:20px;overflow-x:auto;padding:0 16px 16px;justify-content:safe center}.chips button{flex:0 0 76px;font:700 11px Syne,sans-serif;text-transform:uppercase}.chips img{aspect-ratio:1;object-fit:cover;border-radius:50%;margin-bottom:6px}.chips .on{text-decoration:underline}
.bar{display:grid;grid-template-columns:1fr 1fr;margin:0 16px 14px;border-block:2px solid #e8e6e0}.bar button{display:flex;justify-content:space-between;padding:18px;font-weight:700;letter-spacing:1px}.bar button+button{border-left:2px solid #e8e6e0}
.panel{display:none;margin:0 16px 16px;gap:10px;grid-template-columns:1fr 1fr}.panel.open{display:grid}
select,input,textarea{width:100%;padding:12px;border:1px solid #ccc;border-radius:0;background:#fff}
.shade{position:fixed;inset:0;background:#0007;backdrop-filter:blur(5px);z-index:30;opacity:0;visibility:hidden;transition:.3s}.shade.open{opacity:1;visibility:visible}
.drawer{position:fixed;top:0;bottom:0;width:min(88vw,400px);background:#fff;z-index:31;padding:20px;overflow-y:auto;transition:transform .35s,visibility .35s;visibility:hidden}.drawer.open{transform:none;visibility:visible}#menu{left:0;transform:translateX(-100%)}#bag{right:0;transform:translateX(100%)}#menu.open,#bag.open{transform:none}#info{left:0}
#menu a{display:block;padding:14px 0;border-bottom:1px solid #eee;font:800 15px Syne,sans-serif;text-transform:uppercase}.x{float:right;font-size:28px;line-height:1}
.line{display:grid;grid-template-columns:76px 1fr auto;gap:12px;padding:14px 0;border-bottom:1px solid #eee}.line img{aspect-ratio:3/4;object-fit:cover}.qty{display:inline-flex;border:1px solid #ccc}.qty button,.qty span{min-width:34px;text-align:center;padding:4px}
.sum{display:flex;justify-content:space-between;padding:6px 0}.sum.t{font-weight:700;font-size:17px;border-top:2px solid #111;margin:8px 0}
.wrap{max-width:720px;margin:auto;padding:0 18px 40px}.wrap form{display:grid;gap:12px}.err{color:#b00020;font-size:12px}
.pdp{display:grid;gap:20px;max-width:1100px;margin:auto}@media(min-width:800px){.pdp{grid-template-columns:1.1fr 1fr;padding:24px}}.info{padding:0 18px;display:flex;flex-direction:column;gap:14px;align-items:flex-start}
.sizes button{border:1px solid #bbb;padding:8px 18px;margin-right:8px}.sizes .on{background:#111;color:#fff}
.edit{background:#d9d0c3;text-align:center;padding:60px 22px}.edit p{max-width:52ch;margin:12px auto 22px}
footer{background:#101010;color:#fff;text-align:center;padding:44px 24px}footer .news{display:flex;border-bottom:2px solid #fff;max-width:440px;margin:18px auto}footer input{background:none;border:0;color:#fff}footer nav{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 18px;margin:18px 0}
#toast{position:fixed;bottom:20px;left:50%;transform:translateX(-50%);background:#111;color:#fff;padding:10px 20px;z-index:40;opacity:0;pointer-events:none;transition:.3s}#toast.on{opacity:1}
:focus-visible{outline:2px solid #a9713c;outline-offset:2px}@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
"""

JS = r"""
const $=(s,e=document)=>e.querySelector(s),$$=(s,e=document)=>[...e.querySelectorAll(s)];
const money=n=>n.toLocaleString('en-US')+' EGP',find=id=>PRODUCTS.find(p=>p.id===id);
const priceOf=(p,s)=>Math.round(p.price*[1,1.5,2.1][Math.max(0,p.sizes.indexOf(s))]/10)*10;
let mem=[];
function getCart(){let c=mem;try{c=JSON.parse(localStorage.getItem('selio_cart'))||[]}catch(e){}return c.filter(i=>find(i.id)&&i.q>0)}
function setCart(c){mem=c;try{localStorage.setItem('selio_cart',JSON.stringify(c))}catch(e){}renderCart()}
function add(id,size,q=1){const p=find(id);if(!p.available)return toast('This product is sold out');size=size||p.sizes[0];const c=getCart(),i=c.find(x=>x.id===id&&x.size===size);i?i.q+=q:c.push({id,size,q});setCart(c);open_('bag')}
function totals(){const sub=getCart().reduce((a,i)=>a+priceOf(find(i.id),i.size)*i.q,0),ship=!sub||sub>=2500?0:80;return{sub,ship,total:sub+ship}}
const sums=()=>{const t=totals();return `<div class="sum"><span>Subtotal</span><span>${money(t.sub)}</span></div><div class="sum"><span>Shipping</span><span>${t.ship?money(t.ship):'Free'}</span></div><div class="sum t"><span>Total</span><span>${money(t.total)}</span></div>`};
function lines(){return getCart().map(i=>{const p=find(i.id),a=`data-id="${i.id}" data-size="${i.size}"`;return `<div class="line"><img src="${p.images[0]}" alt="${p.name}"><div><b>${p.name}</b><br>${i.size} · ${money(priceOf(p,i.size))}<br><span class="qty"><button ${a} data-d="-1" aria-label="Decrease">−</button><span>${i.q}</span><button ${a} data-d="1" aria-label="Increase">+</button></span></div><button ${a} data-d="0">Remove</button></div>`}).join('')}
function renderCart(){const c=getCart();$('#count').textContent=c.reduce((a,i)=>a+i.q,0)||'';
 const body=c.length?lines()+sums():'<p style="padding:30px 0">Your bag is empty.</p>';
 $('#bagBody').innerHTML=body+(c.length?'<a class="btn dark" href="checkout.html">Checkout</a><p></p><a class="btn dark" href="cart.html">View bag</a>':'')+'<p style="text-align:center;margin-top:14px"><button data-close><u>Continue shopping</u></button></p>';
 if($('#cartPage'))$('#cartPage').innerHTML=body+(c.length?'<a class="btn dark" href="checkout.html">Proceed to checkout</a>':'')+'<p style="margin-top:16px"><a href="index.html"><u>Continue shopping</u></a></p>';
 if($('#summary'))$('#summary').innerHTML=c.length?lines()+sums():'<p>Your bag is empty. <a href="index.html"><u>Shop now</u></a></p>'}
function card(p){return `<article class="card"><div class="pic"><div class="slides">${p.images.map(s=>`<a href="product.html?id=${p.id}"><img loading="lazy" src="${s}" alt="${p.name}"></a>`).join('')}</div>${p.badge?`<span class="badge">${p.badge}</span>`:''}${p.available?`<button class="add" data-add="${p.id}" aria-label="Quick add ${p.name}">+</button>`:''}<div class="dots">${p.images.map((_,n)=>`<button class="${n?'':'on'}" data-slide="${n}" aria-label="Image ${n+1}"></button>`).join('')}</div></div><a href="product.html?id=${p.id}"><h3 class="name">${p.name}</h3><div class="price">${money(p.price)}</div></a></article>`}
const fill=(el,list)=>{el.innerHTML=list.map(card).join('')||'<p style="grid-column:1/-1;text-align:center;padding:30px">No products match. Try another filter or search.</p>';$$('.slides',el).forEach(s=>s.onscroll=()=>{const n=Math.round(s.scrollLeft/s.clientWidth);$$('.dots button',s.parentNode).forEach((d,i)=>d.classList.toggle('on',i===n))})};
function open_(id){$$('.drawer').forEach(d=>d.classList.toggle('open',d.id===id));$('.shade').classList.add('open');document.body.style.overflow='hidden'}
function close_(){$$('.drawer,.shade').forEach(d=>d.classList.remove('open'));document.body.style.overflow=''}
function toast(m){const t=$('#toast');t.textContent=m;t.classList.add('on');setTimeout(()=>t.classList.remove('on'),2200)}
const INFO={shipping:'Shipping is 80 EGP, free on orders of 2,500 EGP or more.',returns:'Contact us within 14 days about unopened products.',privacy:'Your details are used only to process your order.',contact:'Email us at hello@selio.example'};
document.addEventListener('click',e=>{const t=e.target.closest('button,.shade');if(!t)return;const d=t.dataset;
 if(d.open)open_(d.open);else if('close' in d||t.matches('.shade'))close_();else if(d.add)add(d.add);
 else if(d.info){$('#infoBody').textContent=INFO[d.info];open_('info')}
 else if(d.slide){const s=$('.slides',t.closest('.pic'));s.scrollTo({left:s.clientWidth*d.slide,behavior:'smooth'})}
 else if(d.d!==undefined){const c=getCart(),i=c.find(x=>x.id===d.id&&x.size===d.size);i.q=+d.d?i.q+ +d.d:0;setCart(c.filter(x=>x.q>0))}});
addEventListener('keydown',e=>e.key==='Escape'&&close_());
addEventListener('scroll',()=>$('header').classList.toggle('solid',scrollY>150));
addEventListener('storage',renderCart);addEventListener('pageshow',renderCart);
$('#news').onsubmit=e=>{e.preventDefault();try{localStorage.setItem('selio_email',e.target.email.value)}catch(x){}e.target.reset();toast('Email saved on this device')};

function collection(){const all=PRODUCTS.filter(p=>p.col===PAGE);let type='';
 $$('[data-row]').forEach(el=>{const b=el.dataset.row;const l=all.filter(p=>p.badge===b);fill(el,l.length?l:all.slice(0,2))});
 const uniq=a=>[...new Set(a)];
 [['brand',all.map(p=>p.brand)],['family',all.map(p=>p.family)],['size',all.flatMap(p=>p.sizes)]].forEach(([n,v])=>uniq(v).forEach(x=>$('#'+n).add(new Option(x,x))));
 $('#chips').innerHTML=['',...uniq(all.map(p=>p.type))].map(x=>`<button data-type="${x}" class="${x?'':'on'}"><img src="${(all.find(p=>p.type===x)||all[0]).images[0]}" alt="">${x||'All'}</button>`).join('');
 const run=()=>{const v=id=>$('#'+id).value;let l=all.filter(p=>(!type||p.type===type)&&(!v('brand')||p.brand===v('brand'))&&(!v('family')||p.family===v('family'))&&(!v('size')||p.sizes.includes(v('size')))&&(!v('stock')||String(p.available)===v('stock'))&&(!v('max')||p.price<=+v('max')));
  const s=v('sort'),score=p=>s==='best'?+(p.badge==='BESTSELLER'):+(p.badge==='NEW');
  if(s==='low')l.sort((a,b)=>a.price-b.price);else if(s==='high')l.sort((a,b)=>b.price-a.price);else if(s)l.sort((a,b)=>score(b)-score(a));fill($('#grid'),l)};
 $$('.panel select').forEach(s=>s.onchange=run);
 $('#chips').onclick=e=>{const b=e.target.closest('button');if(!b)return;type=b.dataset.type;$$('#chips button').forEach(x=>x.classList.toggle('on',x===b));run()};
 $$('[data-panel]').forEach(b=>b.onclick=()=>$('#'+b.dataset.panel).classList.toggle('open'));run()}

function product(){const p=find(new URLSearchParams(location.search).get('id'))||PRODUCTS[0];let size=p.sizes[0],q=1;document.title=p.name+' | SELIO';
 $('#pdp').innerHTML=`<div class="pic"><div class="slides">${p.images.map(s=>`<a href="${s}"><img src="${s}" alt="${p.name}"></a>`).join('')}</div><div class="dots">${p.images.map((_,n)=>`<button data-slide="${n}" class="${n?'':'on'}" aria-label="Image ${n+1}"></button>`).join('')}</div></div>
 <div class="info"><h1>${p.name}</h1><div>${p.brand}, ${p.type}</div><h2 id="pr"></h2><p>${p.desc}</p><p><b>Top:</b> ${p.notes[0]}<br><b>Heart:</b> ${p.notes[1]}<br><b>Base:</b> ${p.notes[2]}</p><div class="sizes">${p.sizes.map((s,n)=>`<button data-s="${s}" class="${n?'':'on'}">${s}</button>`).join('')}</div><div class="qty"><button id="less" aria-label="Decrease">−</button><span id="q">1</span><button id="more" aria-label="Increase">+</button></div><b>${p.available?'In stock':'Sold out'}</b><button class="btn dark" id="addBtn" ${p.available?'':'disabled'}>${p.available?'Add to cart':'Sold out'}</button></div>`;
 const show=()=>{$('#pr').textContent=money(priceOf(p,size));$('#q').textContent=q};show();
 $$('[data-s]').forEach(b=>b.onclick=()=>{size=b.dataset.s;$$('[data-s]').forEach(x=>x.classList.toggle('on',x===b));show()});
 $('#less').onclick=()=>{q=Math.max(1,q-1);show()};$('#more').onclick=()=>{q++;show()};$('#addBtn').onclick=()=>add(p.id,size,q);
 const s=$('#pdp .slides');s.onscroll=()=>$$('#pdp .dots button').forEach((d,i)=>d.classList.toggle('on',i===Math.round(s.scrollLeft/s.clientWidth)));
 fill($('#related'),PRODUCTS.filter(x=>x.col===p.col&&x.id!==p.id));fill($('#also'),PRODUCTS.filter(x=>x.col!==p.col&&x.badge==='BESTSELLER').slice(0,4))}

function search(){const i=$('#query');i.value=new URLSearchParams(location.search).get('q')||'';
 const run=()=>{const w=i.value.toLowerCase().trim().split(/\s+/);fill($('#grid'),PRODUCTS.filter(p=>{const h=[p.name,p.brand,p.type,p.family,p.col.replace('-',' '),...p.notes].join(' ').toLowerCase();return w.every(x=>h.includes(x))}))};i.oninput=run;run()}

// Connect a backend here: send `order` with fetch() and return only after it succeeds.
async function submitOrder(order){const all=JSON.parse(localStorage.getItem('selio_orders')||'[]');all.push(order);localStorage.setItem('selio_orders',JSON.stringify(all))}
function checkout(){const f=$('#order');f.onsubmit=async e=>{e.preventDefault();const d=Object.fromEntries(new FormData(f));let ok=true;
 const rules={name:v=>v.trim().length>2,phone:v=>/^01[0125]\d{8}$/.test(v.replace(/\s/g,'')),email:v=>/^\S+@\S+\.\S+$/.test(v),city:v=>v.trim().length>1,address:v=>v.trim().length>7};
 for(const k in rules){const good=rules[k](d[k]);$('#e-'+k).hidden=good;if(!good)ok=false}
 if(!ok)return;if(!getCart().length)return toast('Your bag is empty');
 const order={number:'SL'+Date.now().toString().slice(-7),customer:d,items:getCart(),...totals()};
 try{await submitOrder(order)}catch(x){return toast('Order was not saved. Please try again.')}
 setCart([]);$('#main').innerHTML=`<div class="wrap" style="text-align:center;padding-top:60px"><h1>Order received</h1><p>Order ${order.number}<br>Total ${money(order.total)}</p><p>${d.pay==='Cash on Delivery'?'You pay when the order arrives.':'We will contact you with the '+d.pay+' transfer details.'}</p><p><a class="btn" href="index.html">Back to home</a></p></div>`;scrollTo(0,0)}}

renderCart();({collection,product,search,checkout}[KIND]||(()=>{}))();
$$('[data-fill]').forEach(el=>{const k=el.dataset.fill;fill(el,(k==='featured'?PRODUCTS.filter(p=>['m2','w1','k1','h1'].includes(p.id)):PRODUCTS.filter(p=>p.badge===k)).slice(0,4))});
"""

NAV=[('index.html','Home'),('men.html',"Men's Fragrances"),('women.html',"Women's Fragrances"),('musk.html','Musk'),('body-splashes.html','Body Splashes'),('home-fragrances.html','Home Fragrances'),('search.html','Search'),('cart.html','Shopping Bag')]
def ic(d): return f'<svg viewBox="0 0 24 24"><path d="{d}"/></svg>'
def page(file,title,main,kind='',slug='',hero=False):
    msg=''.join(f'<span>{m}</span>' for m in ['DISCOVER YOUR SIGNATURE SCENT','FREE SHIPPING ON ORDERS OVER 2,500 EGP','YOUR NEXT FAVORITE FRAGRANCE IS HERE'])
    links=''.join(f'<a href="{a}">{b}</a>' for a,b in NAV)
    info=''.join(f'<button data-info="{k}">{k.title()}</button>' for k in ['shipping','returns','privacy','contact'])
    html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} | SELIO</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&family=Syne:wght@700;800&display=swap"><style>{CSS}</style></head>
<body class="{'hashero' if hero else ''}"><div class="mq"><div>{msg*4}</div></div><a class="ex" href="index.html#new">EXCLUSIVE. ELEVATED. UNFORGETTABLE.</a>
<header><div><button data-open="menu" aria-label="Menu">{ic("M2 5h20M2 12h17M2 19h20")}</button></div><a class="logo" href="index.html">SELIO</a><div class="icons"><a href="search.html" aria-label="Search">{ic("M10 3a7 7 0 1 0 0 14 7 7 0 0 0 0-14zm5 12 6 6")}</a><button data-open="bag" aria-label="Shopping bag">{ic("M5 8h14l1 13H4zM8 8V6a4 4 0 0 1 8 0v2")}<span id="count"></span></button></div></header>
<main id="main">{main}</main>
<footer><h2 class="logo">SELIO</h2><p>New launches and restocks, straight to your inbox.</p><form class="news" id="news"><input type="email" name="email" required placeholder="Enter your email" aria-label="Email"><button>Subscribe</button></form>
<nav><a href="https://instagram.com" target="_blank" rel="noopener">Instagram</a><a href="https://facebook.com" target="_blank" rel="noopener">Facebook</a><a href="https://tiktok.com" target="_blank" rel="noopener">TikTok</a></nav><nav>{info}</nav><small>© 2026 SELIO</small></footer>
<div class="shade"></div><aside class="drawer" id="menu"><button class="x" data-close aria-label="Close">×</button><h2 class="logo">SELIO</h2>{links}</aside><aside class="drawer" id="bag"><button class="x" data-close aria-label="Close">×</button><h2>Your bag</h2><div id="bagBody"></div></aside><aside class="drawer" id="info"><button class="x" data-close aria-label="Close">×</button><p id="infoBody" style="padding-top:50px"></p></aside><div id="toast" role="status"></div>
<script>const PRODUCTS={json.dumps(P,ensure_ascii=False)},PAGE="{slug}",KIND="{kind}";{JS}</script></body></html>'''
    open(file,'w').write(html)

def hero(k,title,line,href,label,cls=''):
    return f'<section class="hero {cls}"><img src="{HERO[k]}" alt="SELIO {title} campaign"><div class="over"><h1>{title}</h1><p>{line}</p><a class="btn" href="{href}">{label}</a></div></section>'
def sec(title,attr,id=''): return f'<h2 class="title" id="{id}">{title}</h2><div class="grid" {attr}></div>'
tiles=''.join(f'<a class="tile {"wide" if k=="home-fragrances" else ""}" href="{k}.html"><img loading="lazy" src="{HERO[k]}" alt="{v[0]}"><h3>{v[0]}</h3></a>' for k,v in COLS.items())
page('index.html','Luxury Fragrances',hero('main','Wear your signature','Something new is here','#new','Shop new arrivals')+sec('New arrivals','data-fill="NEW"','new')+sec('Best sellers','data-fill="BESTSELLER"')+f'<div class="tiles">{tiles}</div>'+sec('Featured','data-fill="featured"')+'<section class="edit"><h2>Scent is the last thing you put on</h2><p>And the first thing people remember. Start with one that feels like you.</p><a class="btn" href="search.html">Explore all fragrances</a></section>',hero=True)
for k,v in COLS.items():
    m=hero(k,v[0],v[1],'#shop','Shop now','short')
    if k=='women': m+=sec('Best sellers','data-row="BESTSELLER"')+sec('New arrivals','data-row="NEW"')
    if k in('men','musk'): m+=sec('Featured','data-row="BESTSELLER"')
    sel=lambda i,label,opts='': f'<select id="{i}" aria-label="{label}"><option value="">{label}</option>{opts}</select>'
    o=lambda *a:''.join(f'<option value="{x}">{y}</option>' for x,y in a)
    m+=f'<h2 class="title" id="shop">Shop {v[0]}</h2><div class="chips" id="chips"></div><div class="bar"><button data-panel="filters">FILTER <span>☰</span></button><button data-panel="sorting">SORT <span>+</span></button></div><div class="panel" id="filters">{sel("max","Any price",o((300,"Up to 300 EGP"),(500,"Up to 500 EGP"),(1000,"Up to 1,000 EGP"),(1500,"Up to 1,500 EGP")))}{sel("brand","All brands")}{sel("family","All families")}{sel("stock","Any availability",o(("true","In stock"),("false","Sold out")))}{sel("size","All sizes")}</div><div class="panel" id="sorting">{sel("sort","Featured",o(("best","Best selling"),("low","Price low to high"),("high","Price high to low"),("new","Newest")))}</div><div class="grid" id="grid"></div>'
    page(k+'.html',v[0],m,'collection',k,True)
page('product.html','Product','<div class="pdp" id="pdp"></div>'+sec('Related products','id="related"')+sec('You may also like','id="also"'),'product')
page('cart.html','Shopping Bag','<h1 class="title">Shopping bag</h1><div class="wrap" id="cartPage"></div>')
fields=''.join(f'<div><input name="{n}" type="{t}" placeholder="{l}" aria-label="{l}" autocomplete="{a}"><div class="err" id="e-{n}" hidden>{err}</div></div>' for n,t,l,a,err in [('name','text','Full name','name','Enter your full name'),('phone','tel','Phone number','tel','Enter an 11-digit Egyptian mobile number'),('email','email','Email','email','Enter a valid email'),('city','text','City','address-level2','Enter your city'),('address','text','Full address','street-address','Enter street, building and apartment')])
pays=''.join(f'<label><input style="width:auto" type="radio" name="pay" value="{x}" {"checked" if not i else ""}> {x}</label>' for i,x in enumerate(['Cash on Delivery','InstaPay','Vodafone Cash']))
page('checkout.html','Checkout',f'<h1 class="title">Checkout</h1><div class="wrap"><h3>Order summary</h3><div id="summary"></div><br><form id="order" novalidate>{fields}<textarea name="notes" placeholder="Delivery notes (optional)" aria-label="Delivery notes"></textarea><h3>Payment</h3>{pays}<button class="btn dark">Place order</button></form></div>','checkout')
page('search.html','Search','<h1 class="title">Search</h1><div class="wrap"><input id="query" type="search" placeholder="Name, brand, type or category" aria-label="Search"></div><div class="grid" id="grid"></div>','search')
