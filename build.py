# -*- coding: utf-8 -*-
"""단단룩 룩북 쇼룸(dandan-lookbook) 빌드 스크립트.
index.html 을 products.py 의 실제 마플샵 상품 목록으로 생성한다.
"""
import json
import re
from products import PRODUCTS, SHOP, STORE

IG_HANDLE = "atelier.dalbit"
IG_URL = f"https://www.instagram.com/{IG_HANDLE}/"

SITE = "https://dandankong95.github.io/dandan-lookbook/"
TITLE = "단단룩 룩북 쇼룸 · 모찌 굿즈 & 겨울 데일리룩 | 단단콩"
DESC = ("똥머리모찌·보리랑치즈·눈꼬치 굿즈 28종과 단단룩(@atelier.dalbit) 겨울 꾸안꾸 코디 룩북. "
        "마플샵 'LUNEMOA 루네모아'에서 바로 구매하세요.")

MARQUEE = ["DANDAN LOOK", "LUNEMOA 루네모아", "여리여리 꾸안꾸", "겨울 데일리룩",
           "똥머리모찌", "보리랑치즈", "눈꼬치", "WINTER 2026"]

LOOKS = [
    dict(no="LOOK 01", date="2026.12.02", title="아이보리 롱코트로 시작하는 겨울 아침",
         pal=["#efe7da", "#cfc0aa", "#8fa3b8", "#d8c3a5"],
         pal_names="아이보리 · 오트밀 · 연청 · 베이지",
         quote="겨울 아침마다 옷장 앞에서 10분 넘게 고민한다면, 일단 이 조합부터 저장해 두세요.",
         points=["아이보리 롱 코트로 화사하게",
                 "오트밀 니트 + 연청 데님으로 여리여리한 핏",
                 "베이지 앵클부츠로 톤을 맞춰 꾸안꾸 완성"],
         goods=["26107708", "26107639"]),
    dict(no="LOOK 02", date="2026.12.05", title="네이비 자켓에 생지 데님, 실패 없는 조합",
         pal=["#2c3244", "#3f4a63", "#8ea3b8", "#e7e2da"],
         pal_names="네이비 · 생지 · 연청 · 크림",
         quote="네이비 자켓에 생지 데님 조합은 실패할 수가 없죠. 요즘 최애 꾸안꾸 데일리룩.",
         points=["네이비 자켓은 어깨선이 살짝 떨어지는 걸로",
                 "생지 데님은 일자로 떨어지는 핏",
                 "가방은 검정 하나만, 나머지는 비우기"],
         goods=["26107786", "26124253"]),
    dict(no="LOOK 03", date="2026.12.05", title="햇살 좋은 날의 크림 니트 가디건",
         pal=["#f1e8db", "#e2d3bd", "#9fb2c4", "#c9b6a3"],
         pal_names="크림 · 아이보리 · 연청 · 모카",
         quote="햇살 좋은 날엔 괜히 크림 니트 가디건에 연청 데님 꺼내 입게 돼요.",
         points=["가디건은 단추를 반만 잠가 여리여리하게",
                 "연청 데님은 발목이 보이는 기장으로",
                 "카페 거울샷엔 손에 든 컵 하나면 충분"],
         goods=["26117992", "26122876"]),
    dict(no="LOOK 04", date="2026.12.05", title="아이보리 코트 · 베이지 니트 · 데님",
         pal=["#f4ecdf", "#e3d2b8", "#9db0c2", "#b9a894"],
         pal_names="아이보리 · 베이지 · 데님 · 샌드",
         quote="아이보리 코트에 베이지 니트, 데님 하나면 아침에 고민이 없어요. 따뜻해 보이는데 부해 보이지 않는 게 제일 어렵더라구요.",
         points=["코트 색은 아이보리 추천",
                 "니트는 코트 안에 여유가 남을 만큼만",
                 "데님은 무릎이 살짝 붙는 스트레이트로"],
         goods=["26127741", "26124257"]),
]

FOOT_LINKS = [
    dict(name="단단콩 디지털 템플릿 쇼룸", desc="플래너·노션·전자책 22종",
         url="https://dandankong95.github.io/dandan-showroom/", icon="🗂"),
    dict(name="단단콩 픽", desc="꿀템·숙소·레시피 큐레이션",
         url="https://dandankong95.github.io/dandan-pick/", icon="🛍"),
    dict(name="달빛콩 타로", desc="오늘의 운세 카드 뽑기",
         url="https://dandankong95.github.io/dandan-tarot/", icon="🔮"),
    dict(name="LUNEMOA 루네모아", desc="마플샵 굿즈 28종",
         url=f"{SHOP}/kr/{STORE}", icon="🎀"),
    dict(name=f"@{IG_HANDLE}", desc="단단룩 겨울 꾸안꾸 코디",
         url=IG_URL, icon="🌙"),
]

BY_ID = {p["id"]: p for p in PRODUCTS}
n_all = len(PRODUCTS)
n_mochi = sum(1 for p in PRODUCTS if p["mochi"])
n_look = sum(1 for p in PRODUCTS if p["look"])


def won(v):
    return f"{v:,}원"


def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            .replace('"', "&quot;"))


def badge(p):
    if p["mochi"]:
        return '<span class="badge mochi">모찌 굿즈</span>'
    if p["look"]:
        return '<span class="badge look">룩북</span>'
    return '<span class="badge live">리빙</span>'


def card(p):
    w, h = p["wh"]
    cls = "card" + (" is-mochi" if p["mochi"] else "") + (" is-look" if p["look"] else "")
    tip = f'<p class="tip">{esc(p["tip"])}</p>' if p["tip"] else ""
    return f"""      <article class="{cls}" data-mochi="{int(p['mochi'])}" data-look="{int(p['look'])}">
        <a href="{p['url']}" target="_blank" rel="noopener noreferrer">
          <div class="thumb">
            {badge(p)}
            <img src="{p['img']}" width="{w}" height="{h}" loading="lazy" decoding="async"
                 alt="{esc(p['name'])} — LUNEMOA 루네모아 굿즈">
          </div>
          <p class="cat">{p['cat']}</p>
          <h3 class="name">{esc(p['name'])}</h3>
          <p class="price">{won(p['price'])}</p>
          {tip}
        </a>
      </article>"""


def look_chips(ids):
    out = []
    for pid in ids:
        p = BY_ID[pid]
        out.append(f'<a href="{p["url"]}" target="_blank" rel="noopener noreferrer">'
                   f'<img src="{p["img"]}" width="26" height="26" alt="" loading="lazy">'
                   f'<span>{esc(p["name"].replace("[단단콩] ", "").replace("[단단무드] ", ""))}</span></a>')
    return "\n            ".join(out)


def look_card(l):
    dots = "".join(f'<i style="background:{c}"></i>' for c in l["pal"])
    pts = "".join(f"<li>{esc(x)}</li>" for x in l["points"])
    return f"""        <article class="look">
          <div class="pal" aria-label="{esc(l['pal_names'])}">{dots}</div>
          <p class="no">{l['no']} <span>{l['date']}</span></p>
          <h3>{esc(l['title'])}</h3>
          <blockquote>“{esc(l['quote'])}”</blockquote>
          <ul class="points">{pts}</ul>
          <div class="lgoods">
            {look_chips(l['goods'])}
          </div>
        </article>"""


def itemlist_jsonld():
    items = []
    for i, p in enumerate(PRODUCTS, 1):
        items.append({
            "@type": "ListItem", "position": i,
            "item": {
                "@type": "Product",
                "name": p["name"],
                "image": SITE + p["img"],
                "url": p["url"],
                "category": p["cat"],
                "offers": {"@type": "Offer", "price": p["price"],
                           "priceCurrency": "KRW", "availability": "https://schema.org/InStock"},
            },
        })
    data = {"@context": "https://schema.org", "@type": "ItemList",
            "name": "LUNEMOA 루네모아 굿즈 28종", "itemListElement": items}
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


CSS = r"""
:root{
  --paper:#f8f4ee; --paper-0:#fffdf9; --paper-1:#f2ece3;
  --ink:#2a2320; --ink-2:#5d514a; --ink-3:#91827a;
  --line:#e7ddd2; --line-2:#d9cabb;
  --rose:#b9777a; --rose-soft:#f4e3e1; --sage:#7f9276; --sage-soft:#e6ece0;
  --cocoa:#7a5c4b; --gold:#b08f57;
  --serif:"Gowun Batang","Nanum Myeongjo","Apple SD Gothic Neo",serif;
  --sans:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Pretendard","Malgun Gothic",system-ui,sans-serif;
  --shadow:0 1px 0 rgba(58,44,36,.03),0 18px 40px -32px rgba(58,44,36,.7);
  color-scheme:light;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);
  font-size:16px;line-height:1.65;-webkit-font-smoothing:antialiased;letter-spacing:-.01em;
  word-break:keep-all;overflow-wrap:break-word}
img{max-width:100%;display:block}
a{color:inherit}
::selection{background:rgba(185,119,122,.22)}
.wrap{max-width:1180px;margin:0 auto;padding:0 22px}
.sr{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}

/* header */
.header{position:sticky;top:0;z-index:60;background:rgba(248,244,238,.88);
  -webkit-backdrop-filter:saturate(140%) blur(12px);backdrop-filter:saturate(140%) blur(12px);
  border-bottom:1px solid var(--line)}
.header .wrap{display:flex;align-items:center;gap:18px;height:64px}
.brand{display:flex;align-items:baseline;gap:9px;text-decoration:none;margin-right:auto;min-width:0}
.brand b{font-family:var(--serif);font-size:21px;font-weight:700;letter-spacing:-.02em}
.brand span{font-family:var(--serif);font-size:10.5px;letter-spacing:.24em;color:var(--ink-3);white-space:nowrap}
.nav{display:flex;gap:22px}
.nav a{font-size:13.5px;color:var(--ink-2);text-decoration:none;padding:4px 0;border-bottom:1px solid transparent}
.nav a:hover{border-bottom-color:var(--line-2);color:var(--ink)}
.btn{display:inline-flex;align-items:center;gap:7px;border-radius:999px;text-decoration:none;
  font-size:13.5px;line-height:1;padding:11px 16px;border:1px solid var(--ink);background:var(--ink);
  color:var(--paper-0);transition:transform .25s ease,background .25s ease,color .25s ease}
.btn:hover{transform:translateY(-1px)}
.btn.ghost{background:transparent;color:var(--ink);border-color:var(--line-2)}
.btn.cream{background:var(--paper-0);color:var(--ink);border-color:var(--paper-0)}
.btn.sm{padding:9px 14px;font-size:12.5px}

/* hero */
.hero{padding:58px 0 30px;overflow:hidden}
.hero-grid{display:grid;grid-template-columns:1.04fr .96fr;gap:56px;align-items:center}
.kicker{font-family:var(--serif);font-size:11.5px;letter-spacing:.26em;color:var(--gold);margin:0}
.hero h1{font-family:var(--serif);font-weight:700;font-size:clamp(33px,4.5vw,54px);
  line-height:1.24;letter-spacing:-.025em;margin:16px 0 0}
.hero h1 em{font-style:normal;position:relative;white-space:nowrap;
  background:linear-gradient(to top,rgba(244,227,225,.85) 30%,transparent 30%)}
.hero .lead{margin:20px 0 0;color:var(--ink-2);font-size:15.5px;line-height:1.85;max-width:46ch}
.hero .actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}
.hero .chips{display:flex;flex-wrap:wrap;gap:7px;margin-top:26px;padding-top:22px;border-top:1px solid var(--line)}
.hero .chips span{font-size:12px;color:var(--ink-3);border:1px solid var(--line);border-radius:999px;padding:5px 11px}

.collage{position:relative;aspect-ratio:1/1.03;max-width:520px;justify-self:end;width:100%}
.collage figure{position:absolute;margin:0;border-radius:16px;overflow:hidden;background:#f6f6f6;
  box-shadow:0 24px 50px -34px rgba(58,44,36,.75),0 2px 0 rgba(255,255,255,.7) inset;
  border:1px solid rgba(255,255,255,.65)}
.collage img{width:100%;height:100%;object-fit:cover}
.collage .c1{width:60%;left:0;top:2%;aspect-ratio:4/5;transform:rotate(-2.2deg)}
.collage .c1 figcaption{top:9px;bottom:auto}
.collage .c2{width:45%;right:0;top:23%;aspect-ratio:1/1;transform:rotate(2.6deg)}
.collage .c3{width:41%;left:14%;bottom:0;aspect-ratio:1/1;transform:rotate(-1.4deg)}
.collage figcaption{position:absolute;left:9px;bottom:9px;right:9px;font-size:10.5px;line-height:1.4;
  color:var(--ink-2);background:rgba(255,253,249,.88);border-radius:8px;padding:5px 8px;
  -webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}

/* marquee */
.marquee{border-top:1px solid var(--line);border-bottom:1px solid var(--line);
  margin-top:46px;padding:11px 0;overflow:hidden;background:var(--paper-0)}
.marquee div{display:flex;gap:34px;width:max-content;animation:slide 42s linear infinite}
.marquee span{font-family:var(--serif);font-size:11.5px;letter-spacing:.24em;color:var(--ink-3);white-space:nowrap}
.marquee span:before{content:"✦";margin-right:34px;color:var(--line-2)}
@keyframes slide{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.marquee div{animation:none}}

/* section */
.section{padding:76px 0 8px}
.section-head{max-width:62ch}
.section h2{font-family:var(--serif);font-size:clamp(25px,3.2vw,36px);line-height:1.3;
  letter-spacing:-.02em;margin:14px 0 0;font-weight:700}
.section .sub{color:var(--ink-2);font-size:14.5px;line-height:1.8;margin:14px 0 0}

/* filters */
.filters{display:flex;flex-wrap:wrap;gap:8px;margin:26px 0 8px}
.fbtn{border:1px solid var(--line-2);background:transparent;color:var(--ink-2);cursor:pointer;
  padding:10px 16px;border-radius:999px;font-size:13.5px;font-family:var(--sans);
  transition:background .2s,color .2s,border-color .2s;letter-spacing:-.01em}
.fbtn:hover{border-color:var(--ink-3)}
.fbtn .n{opacity:.55;margin-left:5px;font-variant-numeric:tabular-nums}
.fbtn[aria-pressed="true"]{background:var(--ink);color:var(--paper-0);border-color:var(--ink)}
.fbtn[aria-pressed="true"] .n{opacity:.7}
.filters .note{margin-left:auto;align-self:center;font-size:12px;color:var(--ink-3)}

/* grid */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(212px,1fr));gap:30px 20px;
  margin-top:26px;list-style:none;padding:0}
.card.hide{display:none}
.card a{text-decoration:none;display:block}
.thumb{position:relative;aspect-ratio:1/1;border-radius:14px;overflow:hidden;background:#f6f6f6;
  border:1px solid #ece5dc}
.thumb img{width:100%;height:100%;object-fit:cover;transition:transform .7s cubic-bezier(.2,.7,.2,1)}
.card a:hover .thumb img{transform:scale(1.045)}
.badge{position:absolute;top:10px;left:10px;z-index:2;font-size:10.5px;letter-spacing:.02em;
  padding:4px 9px;border-radius:999px;background:rgba(255,253,249,.92);border:1px solid rgba(58,44,36,.06);
  -webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px)}
.badge.mochi{background:var(--rose-soft);color:#8d4f52}
.badge.look{background:var(--sage-soft);color:#4d6044}
.badge.live{background:#f0ebe2;color:var(--ink-3)}
.card .cat{font-size:11px;letter-spacing:.08em;color:var(--ink-3);margin:11px 0 0}
.card .name{font-family:var(--sans);font-size:14px;font-weight:600;line-height:1.5;margin:5px 0 0;
  letter-spacing:-.015em;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;
  min-height:3em}
.card .price{font-size:14.5px;font-weight:700;margin:7px 0 0;font-variant-numeric:tabular-nums}
.card .tip{font-size:12px;line-height:1.6;color:var(--ink-3);margin:9px 0 0;padding-top:9px;
  border-top:1px dashed var(--line)}
.grid-foot{margin:34px 0 0;font-size:12.5px;color:var(--ink-3);line-height:1.75}

/* lookbook */
.looks{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:30px}
.look{background:var(--paper-0);border:1px solid var(--line);border-radius:18px;
  padding:26px 26px 24px;box-shadow:var(--shadow)}
.pal{display:flex;gap:6px;margin-bottom:18px}
.pal i{display:block;width:36px;height:9px;border-radius:999px;box-shadow:0 0 0 1px rgba(58,44,36,.05) inset}
.look .no{font-family:var(--serif);font-size:12px;letter-spacing:.2em;color:var(--gold);margin:0}
.look .no span{color:var(--ink-3);margin-left:6px;letter-spacing:.12em}
.look h3{font-family:var(--serif);font-size:20px;line-height:1.45;margin:10px 0 12px;
  letter-spacing:-.02em;font-weight:700}
.look blockquote{margin:0;font-family:var(--serif);font-size:14.5px;line-height:1.85;color:var(--ink-2)}
.points{list-style:none;padding:0;margin:16px 0 20px;display:grid;gap:7px}
.points li{font-size:13px;color:var(--ink-2);padding-left:15px;position:relative;line-height:1.6}
.points li:before{content:"";position:absolute;left:0;top:.66em;width:5px;height:5px;border-radius:50%;background:var(--gold)}
.lgoods{display:flex;flex-wrap:wrap;gap:8px;border-top:1px solid var(--line);padding-top:16px}
.lgoods a{display:inline-flex;align-items:center;gap:8px;border:1px solid var(--line);border-radius:999px;
  padding:4px 13px 4px 4px;text-decoration:none;font-size:12px;color:var(--ink-2);background:var(--paper)}
.lgoods a:hover{border-color:var(--line-2);color:var(--ink)}
.lgoods img{width:26px;height:26px;border-radius:50%;object-fit:cover;border:1px solid var(--line)}

/* instagram */
.insta-band{margin:80px 0 0}
.insta{position:relative;overflow:hidden;background:var(--ink);color:#f7f0e7;border-radius:24px;
  padding:52px 52px 48px;display:grid;grid-template-columns:1.25fr .75fr;gap:36px;align-items:center}
.insta:after{content:"";position:absolute;right:-70px;top:-90px;width:320px;height:320px;border-radius:50%;
  background:radial-gradient(circle at 30% 30%,rgba(213,163,150,.34),rgba(213,163,150,0) 70%)}
.insta .kicker{color:#d9b98f}
.insta h2{font-family:var(--serif);font-size:clamp(24px,3.2vw,34px);margin:12px 0 0;line-height:1.35}
.insta .bio{margin:16px 0 0;color:#ddd0c4;font-size:14px;line-height:1.85;max-width:44ch}
.insta .actions{margin-top:26px;display:flex;flex-wrap:wrap;gap:10px}
.insta .actions .btn{border-color:rgba(247,240,231,.35);color:#f7f0e7;background:transparent}
.insta .actions .btn.cream{background:#f7f0e7;color:var(--ink);border-color:#f7f0e7}
.insta .tags{display:grid;gap:8px;justify-items:start;position:relative;z-index:2}
.insta .tags span{font-size:12px;color:#cbb9ab;border:1px solid rgba(247,240,231,.18);
  border-radius:999px;padding:6px 12px}

/* footer */
.footer{margin-top:84px;border-top:1px solid var(--line);padding:52px 0 40px}
.footer h2{font-family:var(--serif);font-size:18px;margin:0 0 4px}
.footer .flead{font-size:13px;color:var(--ink-3);margin:0 0 26px}
.flinks{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:10px}
.flinks a{display:block;text-decoration:none;border:1px solid var(--line);border-radius:14px;
  padding:15px 16px;background:var(--paper-0);transition:border-color .2s,transform .2s}
.flinks a:hover{border-color:var(--line-2);transform:translateY(-2px)}
.flinks b{display:flex;gap:8px;align-items:center;font-size:13.5px;font-weight:600}
.flinks em{display:block;font-style:normal;font-size:11.5px;color:var(--ink-3);margin-top:4px}
.small{margin:30px 0 0;font-size:11.5px;line-height:1.85;color:var(--ink-3)}
.small strong{color:var(--ink-2);font-weight:600}

@media (max-width:980px){
  .hero-grid{grid-template-columns:1fr;gap:38px}
  .collage{justify-self:start;max-width:440px;aspect-ratio:1/1}
  .insta{grid-template-columns:1fr;padding:38px 30px 34px}
  .nav{display:none}
}
@media (max-width:720px){
  .hero{padding:38px 0 18px}
  .hero .lead{font-size:14.5px}
  .section{padding:58px 0 6px}
  .looks{grid-template-columns:1fr}
  .grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:22px 12px;margin-top:22px}
  .card .name{font-size:13px;min-height:2.9em}
  .card .price{font-size:13.5px}
  .card .tip{display:none}
  .badge{top:8px;left:8px;font-size:10px;padding:3px 7px}
  .filters .note{display:none}
  .fbtn{padding:8px 11px;font-size:12px}
  .filters{gap:6px;margin:20px 0 4px}
  .footer{margin-top:62px}
}
@media (max-width:420px){
  .brand span{display:none}
}
"""

JS = r"""
(function(){
  var btns = Array.prototype.slice.call(document.querySelectorAll('.fbtn'));
  var cards = Array.prototype.slice.call(document.querySelectorAll('.card'));
  function apply(key){
    cards.forEach(function(c){
      var show = key === 'all' || (key === 'mochi' ? c.dataset.mochi === '1' : c.dataset.look === '1');
      c.classList.toggle('hide', !show);
    });
    btns.forEach(function(b){ b.setAttribute('aria-pressed', String(b.dataset.filter === key)); });
    var u = new URL(location.href);
    if (key === 'all') { u.searchParams.delete('f'); } else { u.searchParams.set('f', key); }
    history.replaceState(null, '', u.toString());
  }
  btns.forEach(function(b){
    b.addEventListener('click', function(){ apply(b.dataset.filter);
      document.getElementById('goods').scrollIntoView({behavior:'smooth', block:'start'});
    });
  });
  var q = new URL(location.href).searchParams.get('f');
  if (q === 'mochi' || q === 'look') apply(q);
})();
"""


def main():
    cards = "\n".join(card(p) for p in PRODUCTS)
    looks = "\n".join(look_card(l) for l in LOOKS)
    foot = "\n        ".join(
        f'<a href="{f["url"]}" target="_blank" rel="noopener noreferrer">'
        f'<b>{f["icon"]} {esc(f["name"])}</b><em>{esc(f["desc"])}</em></a>'
        for f in FOOT_LINKS)
    marq = "".join(f"<span>{esc(m)}</span>" for m in MARQUEE * 3)

    hero_imgs = ["26107685", "26099459", "26117944"]
    c1, c2, c3 = (BY_ID[i] for i in hero_imgs)

    html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(TITLE)}</title>
<meta name="description" content="{esc(DESC)}">
<meta name="theme-color" content="#f8f4ee">
<link rel="canonical" href="{SITE}">
<meta property="og:title" content="단단룩 룩북 쇼룸 · 모찌 굿즈 &amp; 겨울 데일리룩">
<meta property="og:description" content="똥머리모찌·보리랑치즈·눈꼬치 굿즈 28종과 단단룩 겨울 꾸안꾸 코디 룩북.">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%232a2320'/%3E%3Cpath d='M40 16a17 17 0 1 0 7 23 14 14 0 0 1-7-23z' fill='%23f4e3e1'/%3E%3C/svg%3E">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header class="header">
  <div class="wrap">
    <a class="brand" href="#top"><b>단단룩</b><span>DANDAN LOOK</span></a>
    <nav class="nav" aria-label="주요 섹션">
      <a href="#goods">굿즈</a>
      <a href="#lookbook">룩북</a>
      <a href="#instagram">인스타</a>
    </nav>
    <a class="btn sm" href="{SHOP}/kr/{STORE}" target="_blank" rel="noopener noreferrer">마플샵 ↗</a>
  </div>
</header>

<main id="top">
  <section class="hero">
    <div class="wrap hero-grid">
      <div>
        <p class="kicker">2026 WINTER · LOOKBOOK &amp; GOODS</p>
        <h1>여리여리하게,<br><em>꾸안꾸</em>로 입는 겨울</h1>
        <p class="lead">겨울 데일리룩에 하나씩 얹기 좋은 것만 모았어요. 옷과 가방, 그리고 매일 드는 컵과 폰케이스까지.
          결제와 배송은 마플샵 ‘LUNEMOA 루네모아’에서 이뤄져요.</p>
        <div class="actions">
          <a class="btn" href="#goods">굿즈 {n_all}종 보기</a>
          <a class="btn ghost" href="#lookbook">겨울 룩북 4편</a>
        </div>
        <div class="chips">
          <span>똥머리모찌</span><span>보리랑치즈</span><span>눈꼬치</span>
          <span>마플샵 제작배송</span><span>@{IG_HANDLE}</span>
        </div>
      </div>
      <div class="collage" aria-hidden="true">
        <figure class="c1"><img src="{c1['img']}" width="600" height="600" alt="" fetchpriority="high">
          <figcaption>똥머리모찌 비니 패션 후드티</figcaption></figure>
        <figure class="c2"><img src="{c2['img']}" width="600" height="600" alt=""></figure>
        <figure class="c3"><img src="{c3['img']}" width="432" height="432" alt=""><figcaption>2027 럭키 폰케이스</figcaption></figure>
      </div>
    </div>
    <div class="marquee" aria-hidden="true"><div>{marq}{marq}</div></div>
  </section>

  <section class="section" id="goods">
    <div class="wrap">
      <div class="section-head">
        <p class="kicker">GOODS · {n_all}</p>
        <h2>모찌 굿즈 &amp; 겨울 데일리</h2>
        <p class="sub">마플샵에 올라와 있는 {n_all}종이에요. 가격은 2026년 12월 8일 확인 기준이고,
          색상·사이즈·배송비는 상품 페이지에서 확인할 수 있어요. 카드를 누르면 마플샵으로 이동해요.</p>
      </div>
      <div class="filters" role="group" aria-label="굿즈 분류">
        <button class="fbtn" data-filter="all" aria-pressed="true">전체<span class="n">{n_all}</span></button>
        <button class="fbtn" data-filter="mochi" aria-pressed="false">모찌 굿즈<span class="n">{n_mochi}</span></button>
        <button class="fbtn" data-filter="look" aria-pressed="false">겨울·데일리 룩북<span class="n">{n_look}</span></button>
        <span class="note">누르면 바로 걸러져요</span>
      </div>
      <div class="grid" role="list">
{cards}
      </div>
      <p class="grid-foot">가격과 재고는 바뀔 수 있어요. 구매·배송·교환은 마플샵에서 처리되고,
        제작배송 상품이라 단순 변심 교환은 어려워요.</p>
    </div>
  </section>

  <section class="section" id="lookbook">
    <div class="wrap">
      <div class="section-head">
        <p class="kicker">LOOKBOOK · 4 LOOKS</p>
        <h2>겨울 데일리 룩북</h2>
        <p class="sub">단단룩(@{IG_HANDLE})에 올린 코디를 그대로 정리했어요. 문장은 그날 올린 캡션에서 가져왔고,
          아래 코디 팁은 제안이에요.</p>
      </div>
      <div class="looks">
{looks}
      </div>
    </div>
  </section>

  <section class="insta-band" id="instagram">
    <div class="wrap">
      <div class="insta">
        <div>
          <p class="kicker">INSTAGRAM</p>
          <h2>매일의 코디는<br>@{IG_HANDLE}</h2>
          <p class="bio">겨울 데일리룩 · 여리여리 꾸안꾸 코디 🧥 실패 없는 룩북 &amp; 코디 꿀템 기록.
            협찬·제휴 문의는 DM으로 받고 있어요.</p>
          <div class="actions">
            <a class="btn cream" href="{IG_URL}" target="_blank" rel="noopener noreferrer">피드 보기 ↗</a>
            <a class="btn" href="{SHOP}/kr/{STORE}" target="_blank" rel="noopener noreferrer">굿즈샵 가기</a>
          </div>
        </div>
        <div class="tags">
          <span>#겨울코디</span><span>#꾸안꾸룩</span><span>#여리여리룩</span>
          <span>#데일리룩</span><span>#겨울룩북</span><span>#단단룩</span>
        </div>
      </div>
    </div>
  </section>
</main>

<footer class="footer">
  <div class="wrap">
    <h2>단단룩 · DANDAN LOOK</h2>
    <p class="flead">단단콩이 만든 것들을 모아 둔 곳</p>
    <div class="flinks">
        {foot}
    </div>
    <p class="small"><strong>안내</strong> · 이 페이지는 단단콩이 직접 만든 굿즈와 코디를 소개하는 공간이에요.
      상품 결제·배송·교환·환불은 모두 마플샵에서 처리되고, 가격과 재고는 마플샵 기준으로 바뀔 수 있어요.
      코디 문장은 단단룩 인스타그램에 올린 캡션에서 가져왔고, 코디 팁은 스타일 제안이에요.</p>
    <p class="small">© 2026 단단룩 · DANDAN LOOK · 상품 이미지 ⓒ LUNEMOA 루네모아</p>
  </div>
</footer>
<script>{JS}</script>
<script type="application/ld+json">{itemlist_jsonld()}</script>
</body>
</html>
"""
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("index.html written:", len(html), "bytes ·", n_all, "products")


if __name__ == "__main__":
    main()
