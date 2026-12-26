#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""站点构建：SEO / GEO / AI 友好的中英双语静态站（GitHub Pages）"""
import os, json, shutil, html, re, sys
from datetime import date

import content as C
import text as T

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "site")
SITE = C.SITE
TODAY = date.today()

PRODUCTS = C.build_products()
CASES = C.build_cases()
ARTICLES = C.build_articles()

# 日更新闻：读取 daily_news.json 台账，置顶在新闻中心（最新在最前）
try:
    import daily_news as _DN
    _daily = _DN.load_articles()
    if _daily:
        ARTICLES = _daily + ARTICLES
        print("daily news merged:", len(_daily))
except Exception as _exc:  # 台账缺失/损坏不影响主构建
    print("daily news skipped:", _exc)

PER_PRODUCT, PER_CASE, PER_NEWS = 24, 20, 20
CAT_BY_SLUG = {c["slug"]: c for c in C.PRODUCT_CATS}
IND_BY_SLUG = {i["slug"]: i for i in C.INDUSTRIES}
TOPIC_BY_SLUG = {t["slug"]: t for t in C.TOPICS}

PROD_BY_CAT = {c["slug"]: [p for p in PRODUCTS if p["cat"]["slug"] == c["slug"]] for c in C.PRODUCT_CATS}
CASE_BY_IND = {i["slug"]: [c for c in CASES if c["ind"]["slug"] == i["slug"]] for i in C.INDUSTRIES}
ART_BY_TOPIC = {t["slug"]: [a for a in ARTICLES if a["topic"]["slug"] == t["slug"]] for t in C.TOPICS}

e = lambda s: html.escape(str(s), quote=True)


def write(path, txt):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(txt)


# ============================== CSS ==============================
CSS = r"""
:root{--ink:#0c141d;--ink2:#141f2b;--ink3:#1d2b3a;--accent:#ff5a1f;--accent-d:#e04a12;--amber:#ffb703;
--bg:#f5f7fa;--card:#ffffff;--text:#1b2735;--muted:#5d6d7e;--line:#e3e8ee;--radius:14px;--max:1240px;
--shadow:0 10px 30px rgba(13,21,32,.08)}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;font-family:"PingFang SC","Noto Sans SC","Microsoft YaHei",-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
color:var(--text);background:var(--bg);line-height:1.75;font-size:15.5px}
img{max-width:100%;display:block;border:0}
a{color:inherit;text-decoration:none}
h1,h2,h3,h4{margin:0 0 .6em;line-height:1.3;font-weight:700;color:#0f1c29}
p{margin:0 0 1em}
.wrap{max-width:var(--max);margin:0 auto;padding:0 20px}
.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 22px;border-radius:10px;font-weight:600;font-size:15px;
transition:.2s;border:1px solid transparent;cursor:pointer}
.btn-primary{background:var(--accent);color:#fff;box-shadow:0 8px 20px rgba(255,90,31,.28)}
.btn-primary:hover{background:var(--accent-d);transform:translateY(-1px)}
.btn-ghost{border-color:rgba(255,255,255,.45);color:#fff}
.btn-ghost:hover{background:rgba(255,255,255,.12)}
.btn-line{border-color:var(--accent);color:var(--accent)}
.btn-line:hover{background:#fff3ec}
/* topbar */
.topbar{background:var(--ink);color:#9fb0c0;font-size:12.5px}
.topbar .wrap{display:flex;justify-content:space-between;align-items:center;height:36px;gap:16px}
.topbar a{color:#cfd9e2}
.topbar a:hover{color:#fff}
.topbar .tb-l{display:flex;gap:18px;flex-wrap:wrap}
.topbar .tb-r{display:flex;gap:14px;align-items:center}
/* header */
header.site{position:sticky;top:0;z-index:60;background:rgba(255,255,255,.96);backdrop-filter:saturate(180%) blur(8px);
box-shadow:0 1px 0 var(--line)}
header.site .wrap{display:flex;align-items:center;gap:26px;height:70px}
.logo img{height:42px;width:auto}
nav.main{display:flex;gap:2px;flex:1}
nav.main>a{position:relative;padding:10px 13px;border-radius:8px;font-weight:600;font-size:15px;color:#1d2b3a}
nav.main>a:hover,nav.main>a.on{color:var(--accent);background:#fff5f0}
.az{position:relative;display:flex;align-items:center}
.az .azm{position:absolute;top:100%;left:0;background:#fff;border:1px solid var(--line);border-radius:10px;
box-shadow:var(--shadow);padding:10px;display:none;min-width:230px;grid-template-columns:1fr;gap:2px;z-index:70}
.az:hover .azm{display:grid}
.az .azm a{padding:8px 10px;border-radius:6px;font-size:14px;color:#2a3a4a}
.az .azm a:hover{background:#f2f6fa;color:var(--accent)}
.hd-cta{display:flex;align-items:center;gap:12px}
.hd-phone{font-weight:800;color:var(--accent);font-size:17px;letter-spacing:.5px}
.hd-phone small{display:block;font-weight:500;font-size:11px;color:var(--muted);letter-spacing:0}
.langsw{font-size:13px;border:1px solid var(--line);border-radius:20px;padding:5px 12px;color:#33475b}
.langsw:hover{border-color:var(--accent);color:var(--accent)}
.burger{display:none}
/* hero */
.hero{position:relative;color:#fff;overflow:hidden;background:#0c141d}
.hero .bg{position:absolute;inset:0;background-size:cover;background-position:center;opacity:.92}
.hero .veil{position:absolute;inset:0;background:linear-gradient(90deg,rgba(6,12,18,.94) 0%,rgba(6,12,18,.72) 48%,rgba(6,12,18,.25) 100%)}
.hero .wrap{position:relative;padding:74px 20px 66px}
.hero .eyebrow{display:inline-flex;align-items:center;gap:8px;background:rgba(255,90,31,.16);border:1px solid rgba(255,90,31,.5);
color:#ffb997;padding:6px 14px;border-radius:30px;font-size:13px;margin-bottom:18px}
.hero h1{font-size:40px;line-height:1.28;color:#fff;max-width:840px;margin-bottom:16px;letter-spacing:-.3px}
.hero h1 em{font-style:normal;color:#ff8a5c}
.hero p.lead{max-width:660px;color:#c8d4df;font-size:16.5px}
.hero .acts{display:flex;gap:14px;flex-wrap:wrap;margin-top:24px}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:0;margin-top:44px;border-top:1px solid rgba(255,255,255,.16)}
.kpis div{padding:18px 6px 0 18px;border-left:1px solid rgba(255,255,255,.16)}
.kpis div:first-child{border-left:0;padding-left:0}
.kpis b{display:block;font-size:27px;color:#fff;letter-spacing:-.5px}
.kpis span{font-size:12.5px;color:#93a5b6}
/* banner (inner pages) */
.pbanner{position:relative;color:#fff;min-height:250px;display:flex;align-items:flex-end;background:#0c141d}
.pbanner .bg{position:absolute;inset:0;background-size:cover;background-position:center 40%;opacity:.85}
.pbanner .veil{position:absolute;inset:0;background:linear-gradient(90deg,rgba(7,13,20,.95),rgba(7,13,20,.55))}
.pbanner .wrap{position:relative;padding:56px 20px 30px;width:100%}
.crumb{font-size:12.5px;color:#9fb0c0;margin-bottom:10px}
.crumb a{color:#bccbd8}.crumb a:hover{color:#fff}
.pbanner h1{color:#fff;font-size:31px;margin:0 0 8px;max-width:900px}
.pbanner .sub{color:#c3d0dc;font-size:14.5px;max-width:820px;margin:0}
/* section */
section.pad{padding:64px 0}
.sec-head{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;margin-bottom:32px;flex-wrap:wrap}
.sec-head h2{font-size:29px;margin:0}
.sec-head .kk{color:var(--accent);font-size:12.5px;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;margin-bottom:8px}
.sec-head p{color:var(--muted);margin:8px 0 0;max-width:680px}
.more{color:var(--accent);font-weight:600;font-size:14px;white-space:nowrap}
.more:hover{text-decoration:underline}
/* cards */
.grid{display:grid;gap:22px}
.g4{grid-template-columns:repeat(4,1fr)}
.g3{grid-template-columns:repeat(3,1fr)}
.g2{grid-template-columns:repeat(2,1fr)}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;transition:.22s;display:flex;flex-direction:column}
.card:hover{box-shadow:var(--shadow);transform:translateY(-3px);border-color:#d7e0ea}
.card .thumb{aspect-ratio:4/3;background:#eef1f5;overflow:hidden}
.card .thumb img{width:100%;height:100%;object-fit:cover;transition:.4s}
.card:hover .thumb img{transform:scale(1.04)}
.card .body{padding:18px 18px 20px;display:flex;flex-direction:column;gap:8px;flex:1}
.card .tag{font-size:11.5px;color:var(--accent);background:#fff2ec;border-radius:20px;padding:3px 10px;align-self:flex-start;font-weight:600}
.card h3{font-size:16.5px;margin:0;line-height:1.5}
.card .meta{font-size:12.5px;color:var(--muted);margin-top:auto}
.card .spec{font-size:12.5px;color:#41556a;display:flex;flex-wrap:wrap;gap:6px 14px;border-top:1px dashed var(--line);padding-top:10px}
.card .spec span b{color:#152435}
.cat-card{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:22px 20px;transition:.22s;position:relative;overflow:hidden}
.cat-card:before{content:"";position:absolute;left:0;top:0;bottom:0;width:4px;background:var(--accent);transform:scaleY(0);transform-origin:top;transition:.25s}
.cat-card:hover{box-shadow:var(--shadow);transform:translateY(-3px)}
.cat-card:hover:before{transform:scaleY(1)}
.cat-card .ico{width:44px;height:44px;border-radius:11px;background:#fff2ec;color:var(--accent);display:flex;align-items:center;justify-content:center;font-weight:800;margin-bottom:14px}
.cat-card h3{font-size:16.5px;margin:0 0 6px}
.cat-card p{font-size:13px;color:var(--muted);margin:0 0 10px;line-height:1.65}
.cat-card .cnt{font-size:12px;color:#8296a8}
/* layout */
.pagegrid{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:38px;padding:44px 0 70px;align-items:start}
article.content{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:34px 36px}
article.content h2{font-size:21px;margin:34px 0 12px;padding-left:13px;border-left:4px solid var(--accent);line-height:1.4}
article.content h2:first-of-type{margin-top:8px}
article.content h3{font-size:17px;margin:22px 0 8px}
article.content p{color:#2b3a49}
article.content ul{margin:0 0 1em;padding-left:1.2em;color:#2b3a49}
article.content li{margin-bottom:.4em}
article.content img{border-radius:10px;margin:18px 0}
.fig img{max-height:430px;width:100%;object-fit:cover;object-position:center}
.lead{font-size:16px;color:#33475b}
.fig{margin:22px 0}
.fig figcaption{font-size:12.5px;color:var(--muted);margin-top:8px;text-align:center}
table.spec{width:100%;border-collapse:collapse;font-size:14px;margin:16px 0 8px}
table.spec th,table.spec td{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}
table.spec th{background:#f6f9fc;color:#2c3d4e;width:34%;font-weight:600}
table.spec tr:nth-child(even) td{background:#fafcfe}
table.mini{width:100%;border-collapse:collapse;font-size:13.5px;margin:14px 0}
table.mini th{background:#0f1c29;color:#fff;padding:9px 10px;text-align:left;font-weight:600}
table.mini td{border-bottom:1px solid var(--line);padding:9px 10px}
table.mini tr:nth-child(even) td{background:#f8fafc}
.callout{background:#fff8f4;border:1px solid #ffd9c7;border-left:4px solid var(--accent);border-radius:8px;padding:16px 18px;margin:20px 0;font-size:14.5px}
.callout b{color:var(--accent-d)}
.faq details{border:1px solid var(--line);border-radius:10px;padding:14px 16px;margin-bottom:10px;background:#fbfcfe}
.faq summary{cursor:pointer;font-weight:600;color:#16273a;list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq summary:before{content:"Q";display:inline-flex;width:20px;height:20px;border-radius:5px;background:var(--accent);color:#fff;
font-size:12px;align-items:center;justify-content:center;margin-right:9px;vertical-align:1px;font-weight:700}
.faq p{margin:10px 0 0 30px;font-size:14.5px;color:#3c4f62}
/* sidebar */
aside.side{display:flex;flex-direction:column;gap:20px;position:sticky;top:92px}
.sbox{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:22px}
.sbox.dark{background:linear-gradient(160deg,#12202e,#0b131c);color:#c8d4df;border-color:#1e2f40}
.sbox.dark h3{color:#fff}
.sbox h3{font-size:16px;margin:0 0 14px;display:flex;align-items:center;gap:8px}
.sbox h3:before{content:"";width:4px;height:16px;background:var(--accent);border-radius:2px}
.sbox .tel{font-size:23px;font-weight:800;color:var(--accent);letter-spacing:.4px;margin:4px 0 2px}
.sbox .tel small{display:block;font-size:11.5px;color:var(--muted);font-weight:500;letter-spacing:0}
.sbox p{font-size:13.5px;margin:0 0 10px;color:#4d6072}
.sbox.dark p{color:#9fb0c0}
.sbox ul{list-style:none;margin:0;padding:0;font-size:14px}
.sbox ul li{padding:9px 0;border-bottom:1px dashed var(--line);line-height:1.6}
.sbox ul li:last-child{border-bottom:0}
.sbox ul li a:hover{color:var(--accent)}
.sbox .qr{width:100%;max-width:180px;border-radius:10px;margin:6px auto 4px}
/* list */
.toolbar{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:26px}
.chip{padding:8px 15px;border-radius:22px;background:#fff;border:1px solid var(--line);font-size:13.5px;color:#3d5165}
.chip:hover,.chip.on{background:var(--accent);border-color:var(--accent);color:#fff}
.pager{display:flex;gap:8px;justify-content:center;margin-top:38px;flex-wrap:wrap}
.pager a,.pager span{min-width:40px;height:40px;display:flex;align-items:center;justify-content:center;border-radius:8px;
background:#fff;border:1px solid var(--line);font-size:14px;padding:0 12px}
.pager a:hover{border-color:var(--accent);color:var(--accent)}
.pager .on{background:var(--accent);border-color:var(--accent);color:#fff;font-weight:700}
/* cta strip */
.cta{background:linear-gradient(120deg,#101d2a,#1b2c3d 60%,#24384c);color:#fff;border-radius:0;position:relative;overflow:hidden}
.cta .wrap{display:flex;justify-content:space-between;align-items:center;gap:30px;padding:44px 20px;flex-wrap:wrap}
.cta h2{color:#fff;font-size:26px;margin:0 0 6px}
.cta p{color:#a9bacb;margin:0;font-size:14px}
/* footer */
footer.site{background:#0a1219;color:#8fa2b3;font-size:13.5px;padding:52px 0 0}
footer.site .cols{display:grid;grid-template-columns:1.5fr 1fr 1fr 1.2fr;gap:34px;padding-bottom:34px}
footer.site h4{color:#fff;font-size:14.5px;margin:0 0 14px;letter-spacing:.5px}
footer.site a{color:#9db0c1}
footer.site a:hover{color:var(--accent)}
footer.site ul{list-style:none;margin:0;padding:0}
footer.site li{padding:5px 0}
footer .brandline{display:flex;align-items:center;gap:12px;margin-bottom:14px}
footer .brandline img{height:38px}
footer .contactline li{display:flex;gap:8px}
footer .contactline b{color:#cfdae4;font-weight:600;min-width:56px}
.idxblock{border-top:1px solid #1b2836;border-bottom:1px solid #1b2836;padding:24px 0;margin-bottom:0}
.idxblock .wrap{display:grid;grid-template-columns:1.1fr 2.4fr;gap:26px;align-items:start}
.idxblock h4{color:#fff;font-size:13.5px;margin:0 0 8px}
.idxblock p{margin:0;font-size:12.5px;color:#7e93a6;line-height:1.8}
.idxlinks{display:flex;flex-wrap:wrap;gap:8px 10px}
.idxlinks a{background:#111e2a;border:1px solid #1e2f40;border-radius:7px;padding:7px 11px;font-size:12.5px;color:#a8bccd}
.idxlinks a:hover{border-color:var(--accent);color:#fff}
.copyright{padding:18px 0;font-size:12.5px;color:#6d8296;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
/* float service */
.fsvc{position:fixed;right:18px;bottom:110px;z-index:80;display:flex;flex-direction:column;gap:9px;align-items:flex-end}
.fsvc .fitem{position:relative;width:52px;height:52px;border-radius:14px;background:#fff;border:1px solid var(--line);
box-shadow:0 8px 22px rgba(13,21,32,.14);display:flex;align-items:center;justify-content:center;cursor:pointer;transition:.2s}
.fsvc .fitem:hover{transform:translateY(-2px);border-color:var(--accent)}
.fsvc .fitem svg{width:24px;height:24px;fill:var(--accent)}
.fsvc .fitem.main{background:var(--accent);border-color:var(--accent)}
.fsvc .fitem.main svg{fill:#fff}
.fsvc .pop{position:absolute;right:62px;top:50%;transform:translateY(-50%);background:#fff;border:1px solid var(--line);
border-radius:12px;box-shadow:0 14px 34px rgba(9,18,28,.18);padding:14px;display:none;width:220px;text-align:center}
.fsvc .fitem:hover .pop{display:block}
.fsvc .pop img{width:170px;margin:0 auto 6px;border-radius:6px}
.fsvc .pop b{display:block;font-size:13px;color:#16273a}
.fsvc .pop span{font-size:11.5px;color:var(--muted)}
.fsvc .pop.telpop{width:auto;white-space:nowrap;padding:10px 16px}
.totop{position:fixed;right:18px;bottom:44px;z-index:80;width:44px;height:44px;border-radius:12px;background:#0f1c29;color:#fff;
display:none;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 8px 20px rgba(9,18,28,.25)}
.totop.on{display:flex}
/* misc */
.note{font-size:12.5px;color:var(--muted)}
.badges{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 0}
.badge{font-size:12px;color:#31465a;background:#eef3f8;border-radius:6px;padding:5px 10px}
.relgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:16px 0 0}
.relgrid a{background:#f8fafc;border:1px solid var(--line);border-radius:10px;padding:13px 14px;font-size:13.5px;color:#2c4054;line-height:1.55}
.relgrid a:hover{border-color:var(--accent);color:var(--accent-d);background:#fff7f2}
.relgrid a span{display:block;font-size:11.5px;color:#8698a9;margin-top:4px}
@media(max-width:1080px){.g4{grid-template-columns:repeat(2,1fr)}.pagegrid{grid-template-columns:1fr}aside.side{position:static}
footer.site .cols{grid-template-columns:1fr 1fr}.idxblock .wrap{grid-template-columns:1fr}}
@media(max-width:820px){
header.site .wrap{height:auto;flex-wrap:wrap;padding:10px 16px;gap:12px}
nav.main{display:none;order:3;flex:1 1 100%;flex-direction:column;gap:0;border-top:1px solid var(--line);padding-top:8px}
nav.main.open{display:flex}
nav.main>a{padding:12px 8px}
.az{display:block}.az .azm{position:static;display:grid;box-shadow:none;border:0;padding:0 0 6px 10px}
.burger{display:flex;flex-direction:column;gap:4px;margin-left:auto;padding:8px}
.burger i{width:22px;height:2px;background:#16273a;display:block}
.hero h1{font-size:28px}.hero .wrap{padding:48px 18px 40px}
.kpis{grid-template-columns:1fr 1fr;row-gap:16px}
.kpis div:nth-child(3){border-left:0;padding-left:0}
.pbanner h1{font-size:22px}
article.content{padding:22px 18px}
.g4,.g3,.g2,.relgrid{grid-template-columns:1fr}
.sec-head h2{font-size:23px}
footer.site .cols{grid-template-columns:1fr}
.fsvc{bottom:80px;right:12px}
}
"""

JS = r"""
(function(){
  var b=document.querySelector('.burger'),n=document.querySelector('nav.main');
  if(b&&n){b.addEventListener('click',function(){n.classList.toggle('open')});}
  var t=document.querySelector('.totop');
  if(t){window.addEventListener('scroll',function(){t.classList.toggle('on',window.scrollY>600)});
  t.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'})});}
})();
"""


# ============================== 组件 ==============================
def head(lang, title, desc, canonical, alt_url=None, og_img="/assets/img/og-cover.jpg", jsonld=None, extra=""):
    if jsonld is None:
        jsonld = []
    ld = "".join('<script type="application/ld+json">%s</script>' % json.dumps(j, ensure_ascii=False) for j in jsonld)
    alt = ""
    if alt_url:
        if lang == "zh":
            alt = (f'<link rel="alternate" hreflang="zh-CN" href="{SITE}{canonical}">'
                   f'<link rel="alternate" hreflang="en" href="{SITE}{alt_url}">'
                   f'<link rel="alternate" hreflang="x-default" href="{SITE}{canonical}">')
        else:
            alt = (f'<link rel="alternate" hreflang="zh-CN" href="{SITE}{alt_url}">'
                   f'<link rel="alternate" hreflang="en" href="{SITE}{canonical}">'
                   f'<link rel="alternate" hreflang="x-default" href="{SITE}{alt_url}">')
    return f"""<!DOCTYPE html>
<html lang="{'zh-CN' if lang=='zh' else 'en'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="keywords" content="{e('热力管道电预热设备,管道电预热,电预热装置,济南能华机电') if lang=='zh' else 'pipeline electric preheating,pipeline preheater,preheating power supply,NH POWER'}">
<link rel="canonical" href="{SITE}{canonical}">
{alt}
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta name="generator" content="NH static site builder">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(C.BRAND_CN if lang=='zh' else 'NH POWER')}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}{canonical}">
<meta property="og:image" content="{SITE}{og_img}">
<meta property="og:locale" content="{'zh_CN' if lang=='zh' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}{og_img}">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/css/site.css">
<link rel="alternate" type="application/rss+xml" title="{'新闻中心 RSS' if lang=='zh' else 'News RSS'}" href="/{'rss.xml' if lang=='zh' else 'en/rss.xml'}">
{ld}{extra}
</head>
<body>"""


ORG_LD = lambda lang: {
    "@context": "https://schema.org", "@type": "Organization",
    "@id": SITE + "/#organization",
    "name": C.BRAND_CN if lang == "zh" else C.BRAND_EN,
    "alternateName": "NH POWER" if lang == "en" else "济南能华机电",
    "url": SITE + ("/" if lang == "zh" else "/en/"),
    "logo": SITE + "/assets/img/logo.svg",
    "image": SITE + "/assets/img/og-cover.jpg",
    "telephone": C.PHONE, "email": C.EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": C.ADDRESS_CN if lang == "zh" else C.ADDRESS_EN,
                "addressLocality": "济南" if lang == "zh" else "Jinan",
                "addressRegion": "山东" if lang == "zh" else "Shandong", "addressCountry": "CN"},
    "sameAs": [SITE],
    "description": "热力管道电预热设备研发生产企业，提供移动式预热机组、高压预热电源、温控系统与整站方案。" if lang == "zh"
    else "Manufacturer of pipeline electric preheating systems: mobile units, high-voltage supplies, temperature control and turnkey stations.",
    "contactPoint": [{"@type": "ContactPoint", "telephone": C.MOBILE, "contactType": "sales",
                      "availableLanguage": ["zh-CN", "en"], "areaServed": "Worldwide"}],
}

WEBSITE_LD = lambda lang: {
    "@context": "https://schema.org", "@type": "WebSite",
    "@id": SITE + "/#website",
    "url": SITE + ("/" if lang == "zh" else "/en/"),
    "name": C.SITE_NAME_CN if lang == "zh" else C.SITE_NAME_EN,
    "inLanguage": "zh-CN" if lang == "zh" else "en",
    "publisher": {"@id": SITE + "/#organization"},
    "potentialAction": {"@type": "SearchAction",
                        "target": SITE + "/search.html?q={search_term_string}",
                        "query-input": "required name=search_term_string"},
}

BREADCRUMB_LD = lambda items: {
    "@context": "https://schema.org", "@type": "BreadcrumbList",
    "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u}
                        for i, (n, u) in enumerate(items)],
}


def nav_items(lang):
    if lang == "zh":
        return [("首页", "/"), ("公司介绍", "/about.html"), ("产品中心", "/products.html"),
                ("应用案例", "/cases.html"), ("新闻中心", "/news.html"), ("联系我们", "/contact.html")]
    return [("Home", "/en/"), ("About", "/en/about.html"), ("Products", "/en/products.html"),
            ("Projects", "/en/cases.html"), ("News", "/en/news.html"), ("Contact", "/en/contact.html")]


def header(lang, active, alt_href):
    p = (lambda u: u) if lang == "zh" else (lambda u: "/en" + u.replace("/en", ""))
    items = ""
    for name, url in nav_items(lang):
        on = " on" if url == active else ""
        items += f'<a class="{on.strip()}" href="{url}">{name}</a>'
    if lang == "zh":
        prod_dd = "".join(f'<a href="/category/{c["slug"]}.html">{c["cn"]}</a>' for c in C.PRODUCT_CATS)
        ind_dd = "".join(f'<a href="/industry/{i["slug"]}.html">{i["cn"]}</a>' for i in C.INDUSTRIES)
        top_dd = "".join(f'<a href="/topic/{t["slug"]}.html">{t["cn"]}</a>' for t in C.TOPICS)
        cta = f'<div class="hd-cta"><div class="hd-phone">18766446695<small>微信同号 · 7×24 技术响应</small></div>' \
              f'<a class="btn btn-primary" href="/contact.html">获取预热方案</a>' \
              f'<a class="langsw" href="{alt_href}">EN</a></div>'
    else:
        prod_dd = "".join(f'<a href="/en/category/{c["slug"]}.html">{c["en"]}</a>' for c in C.PRODUCT_CATS)
        ind_dd = "".join(f'<a href="/en/industry/{i["slug"]}.html">{i["en"]}</a>' for i in C.INDUSTRIES)
        top_dd = "".join(f'<a href="/en/topic/{t["slug"]}.html">{t["en"]}</a>' for t in C.TOPICS)
        cta = f'<div class="hd-cta"><div class="hd-phone">+86 187 6644 6695<small>WhatsApp / WeChat</small></div>' \
              f'<a class="btn btn-primary" href="/en/contact.html">Get a Quote</a>' \
              f'<a class="langsw" href="{alt_href}">中文</a></div>'
    tb = (f'<div class="tb-l"><span>{C.BRAND_CN if lang=="zh" else C.BRAND_EN}</span>'
          f'<a href="tel:{C.PHONE}">{C.PHONE}</a><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></div>'
          f'<div class="tb-r"><span>{"济南 · 高新 联合财富广场1号楼1506" if lang=="zh" else "Jinan, Shandong, China"}</span></div>')
    # 将产品/案例/新闻 变成下拉
    items = items.replace('<a class="" href="/products.html">', '<span class="az"><a href="/products.html">')
    return f"""<div class="topbar"><div class="wrap">{tb}</div></div>
<header class="site"><div class="wrap">
  <a class="logo" href="{'/' if lang=='zh' else '/en/'}"><img src="/assets/img/logo.svg" alt="{e(C.BRAND_CN)}" width="260" height="48"></a>
  <nav class="main">{build_nav(lang, active, prod_dd, ind_dd, top_dd)}</nav>
  <div class="burger"><i></i><i></i><i></i></div>
  {cta}
</div></header>"""


def build_nav(lang, active, prod_dd, ind_dd, top_dd):
    if lang == "zh":
        menu = [("首页", "/", None), ("公司介绍", "/about.html", None),
                ("产品中心", "/products.html", prod_dd), ("应用案例", "/cases.html", ind_dd),
                ("新闻中心", "/news.html", top_dd), ("联系我们", "/contact.html", None)]
    else:
        menu = [("Home", "/en/", None), ("About", "/en/about.html", None),
                ("Products", "/en/products.html", prod_dd), ("Projects", "/en/cases.html", ind_dd),
                ("News", "/en/news.html", top_dd), ("Contact", "/en/contact.html", None)]
    out = ""
    for name, url, dd in menu:
        on = " on" if url == active else ""
        if dd:
            out += f'<span class="az"><a class="{on.strip()}" href="{url}">{name} ▾</a><span class="azm">{dd}</span></span>'
        else:
            out += f'<a class="{on.strip()}" href="{url}">{name}</a>'
    return out


def footer(lang):
    zh = lang == "zh"
    cats = "".join(f'<li><a href="{"/category/" if zh else "/en/category/"}{c["slug"]}.html">{c["cn"] if zh else c["en"]}</a></li>'
                   for c in C.PRODUCT_CATS[:6])
    inds = "".join(f'<li><a href="{"/industry/" if zh else "/en/industry/"}{i["slug"]}.html">{i["cn"] if zh else i["en"]}</a></li>'
                   for i in C.INDUSTRIES[:6])
    if zh:
        idx = [("sitemap.xml", "XML 站点地图"), ("sitemap-zh.xml", "中文地图"), ("sitemap-en.xml", "英文地图"),
               ("llms.txt", "llms.txt（AI 摘要）"), ("llms-full.txt", "llms-full.txt"), ("ai-index.json", "AI 索引 JSON"),
               ("index.json", "全站内容索引"), ("rss.xml", "RSS 订阅"), ("robots.txt", "robots.txt"),
               ("/.well-known/security.txt", "安全联系"), ("/indexnow-key.txt", "IndexNow Key"),
               ("/en/", "English Site")]
    else:
        idx = [("sitemap.xml", "Sitemap index"), ("sitemap-zh.xml", "Chinese sitemap"), ("sitemap-en.xml", "English sitemap"),
               ("llms.txt", "llms.txt (AI summary)"), ("llms-full.txt", "llms-full.txt"), ("ai-index.json", "AI index JSON"),
               ("index.json", "Full content index"), ("en/rss.xml", "RSS feed"), ("robots.txt", "robots.txt"),
               ("/indexnow-key.txt", "IndexNow key"), ("/", "中文站")]
    idxlinks = "".join(f'<a href="/{u.lstrip("/")}">{n}</a>' for u, n in idx)
    stats = (f'共 {len(PRODUCTS):,} 个产品配置 · {len(CASES):,} 个应用案例 · {len(ARTICLES):,} 篇技术文章 · '
             f'中英双语 {2*(len(PRODUCTS)+len(CASES)+len(ARTICLES)):,}+ 页面 · 更新于 {TODAY}') if zh else \
            (f'{len(PRODUCTS):,} product configurations · {len(CASES):,} projects · {len(ARTICLES):,} technical articles · '
             f'bilingual, {2*(len(PRODUCTS)+len(CASES)+len(ARTICLES)):,}+ pages · updated {TODAY}')
    return f"""<footer class="site">
<div class="wrap"><div class="cols">
  <div>
    <div class="brandline"><img src="/assets/img/logo.svg" alt="{e(C.BRAND_CN)}"><b style="color:#fff">{C.BRAND_CN if zh else "NH POWER"}</b></div>
    <p style="margin:0 0 8px">{'专注热力管道、长输管线电预热设备的研发与制造，提供从功率计算、设备成套到现场调试的整段预热方案。' if zh else 'Manufacturer of electric preheating systems for heating networks and transmission pipelines — from power calculation and equipment supply to on-site commissioning.'}</p>
    <p class="note" style="color:#6d8296">{'统一社会信用代码以营业执照为准 · 增值税一般纳税人' if zh else 'ISO 9001 quality process · export packing available'}</p>
  </div>
  <div><h4>{'产品中心' if zh else 'Products'}</h4><ul>{cats}</ul></div>
  <div><h4>{'应用行业' if zh else 'Industries'}</h4><ul>{inds}</ul></div>
  <div><h4>{'联系我们' if zh else 'Contact'}</h4>
    <ul class="contactline">
      <li><b>{'地址' if zh else 'Add'}</b><span>{C.ADDRESS_CN if zh else C.ADDRESS_EN}</span></li>
      <li><b>{'电话' if zh else 'Tel'}</b><a href="tel:{C.PHONE}">{C.PHONE}</a></li>
      <li><b>{'手机' if zh else 'Mobile'}</b><a href="tel:{C.MOBILE}">{C.MOBILE}</a>{'（微信同号）' if zh else ''}</li>
      <li><b>WhatsApp</b><a href="https://wa.me/8618766446695">{C.WHATSAPP}</a></li>
      <li><b>{'邮箱' if zh else 'Email'}</b><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></li>
    </ul>
  </div>
</div></div>
<div class="idxblock"><div class="wrap">
  <div><h4>{'AI / GEO / SEO 数据索引' if zh else 'AI / GEO / SEO data index'}</h4>
  <p>{stats}</p></div>
  <div><h4>{'机器可读入口（供搜索引擎与 AI 爬虫读取）' if zh else 'Machine-readable entry points'}</h4>
  <div class="idxlinks">{idxlinks}</div></div>
</div></div>
<div class="wrap"><div class="copyright">
  <span>© 2015–{TODAY.year} {C.BRAND_CN if zh else C.BRAND_EN} · {'保留所有权利' if zh else 'All rights reserved'}</span>
  <span>{'鲁ICP备（以备案凭证为准） · 本站为产品技术展示站，参数以合同技术协议为准' if zh else 'Specifications subject to contract technical agreement.'}</span>
</div></div>
</footer>
{float_service(lang)}
{script_tag()}"""


def float_service(lang):
    zh = lang == "zh"
    return f"""<div class="fsvc">
  <div class="fitem main" title="{'在线咨询' if zh else 'Contact'}">
    <svg viewBox="0 0 24 24"><path d="M12 3C6.9 3 3 6.4 3 10.6c0 2.3 1.2 4.3 3.1 5.7-.1.8-.5 2.2-1.3 3.3 0 0 2.2-.3 3.9-1.4 1 .3 2.1.4 3.3.4 5.1 0 9-3.4 9-7.6S17.1 3 12 3z"/></svg>
    <div class="pop"><b>{'扫码加微信' if zh else 'Scan to add WeChat'}</b><img src="/assets/img/wechat-qr.png" alt="WeChat QR"><span>{'微信/手机 18766446695' if zh else 'WeChat / Mobile +86 187 6644 6695'}</span></div>
  </div>
  <div class="fitem" title="{'电话' if zh else 'Phone'}">
    <svg viewBox="0 0 24 24"><path d="M6.6 10.8c1.4 2.8 3.8 5.1 6.6 6.6l2.2-2.2c.3-.3.7-.4 1.1-.2 1.2.4 2.5.6 3.8.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1C10.6 21 3 13.4 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.6.6 3.8.1.4 0 .8-.2 1.1l-2.3 1.9z"/></svg>
    <div class="pop telpop"><b>{C.MOBILE}</b><span>{C.PHONE}</span></div>
  </div>
  <div class="fitem" title="WhatsApp">
    <svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 00-8.5 15.2L2 22l4.9-1.4A10 10 0 1012 2zm5 14.1c-.2.6-1.2 1.1-1.7 1.2-.5 0-1 .1-1.7-.1-.4-.1-1-.3-1.7-.6-2.9-1.3-4.8-4.2-5-4.4-.1-.2-1.1-1.5-1.1-2.9 0-1.3.7-2 .9-2.3.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 1.9c.1.2.1.4 0 .6l-.5.7c-.1.2-.3.3-.1.6.2.3.8 1.4 1.8 2.2 1.2 1.1 2.2 1.4 2.5 1.5.2.1.4 0 .6-.1l.9-1c.2-.2.4-.1.6 0l1.7.8c.2.1.4.2.4.3.1.2.1.7-.1 1.3z"/></svg>
    <div class="pop telpop"><b>WhatsApp</b><span>{C.WHATSAPP}</span></div>
  </div>
  <div class="fitem" title="Email">
    <svg viewBox="0 0 24 24"><path d="M3 5h18c.6 0 1 .4 1 1v12c0 .6-.4 1-1 1H3c-.6 0-1-.4-1-1V6c0-.6.4-1 1-1zm9 7.2L4.6 7H19.4L12 12.2z"/></svg>
    <div class="pop telpop"><b>{'邮件咨询' if zh else 'Email us'}</b><span>{C.EMAIL}</span></div>
  </div>
</div>
<div class="totop" aria-label="back to top"><svg viewBox="0 0 24 24" width="20" height="20" fill="#fff"><path d="M12 5l7 7-1.4 1.4L13 8.8V19h-2V8.8L6.4 13.4 5 12l7-7z"/></svg></div>"""


def script_tag():
    return '<script src="/assets/js/site.js" defer></script>'


def cta_strip(lang):
    zh = lang == "zh"
    return f"""<section class="cta"><div class="wrap">
  <div><h2>{'把预热参数发给我们，24 小时内出方案' if zh else 'Send us your parameters — a preheating plan within 24 hours'}</h2>
  <p>{'管径 / 长度 / 目标温度 / 环境温度 / 可用电源' if zh else 'Diameter · length · target temperature · ambient · available power'}</p></div>
  <div style="display:flex;gap:12px;flex-wrap:wrap">
    <a class="btn btn-primary" href="{'/contact.html' if zh else '/en/contact.html'}">{'立即咨询' if zh else 'Request a quote'}</a>
    <a class="btn btn-ghost" href="tel:{C.MOBILE}">{'电话 ' if zh else 'Call '}{C.MOBILE}</a>
  </div>
</div></section>"""


def page_banner(img, title, sub, crumbs, lang):
    c = ""
    for n, u in crumbs:
        c += (f'<a href="{u}">{n}</a> / ' if u else f'<span>{n}</span>')
    return f"""<div class="pbanner"><div class="bg" style="background-image:url('/assets/img/{img}')"></div><div class="veil"></div>
<div class="wrap"><div class="crumb">{c}</div><h1>{e(title)}</h1><p class="sub">{e(sub)}</p></div></div>"""


# ============================== 首页 ==============================
def build_home(lang):
    zh = lang == "zh"
    root = "/" if zh else "/en/"
    home_alt = "/en/" if zh else "/"
    title = ("热力管道电预热设备_管道电预热装置_长输管道电预热_供热管网电预热_管道预热电源_济南能华机电设备有限公司"
             if zh else
             "Pipeline Electric Preheating System | Long-Distance & District Heating Preheating | NH POWER")
    desc = ("济南能华机电专业生产热力管道电预热设备：移动式预热机组、分体式预热电源柜、中频/工频电预热、高压预热电源、"
            "温控监测系统与集装箱预热站，10 大品类 1000 种配置，覆盖 DN200–DN2000 管道预热，山东济南厂家直供。"
            if zh else
            "NH POWER manufactures pipeline electric preheating systems: mobile units, split power cabinets, MF/LF preheaters, "
            "high-voltage supplies, temperature control and container stations for DN200–DN2000 pipelines.")
    jsonld = [ORG_LD(lang), WEBSITE_LD(lang),
              {"@context": "https://schema.org", "@type": "ItemList", "name": "产品分类" if zh else "Product categories",
               "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": (c["cn"] if zh else c["en"]),
                                    "url": SITE + root + "category/" + c["slug"] + ".html"} for i, c in enumerate(C.PRODUCT_CATS)]}]
    cat_cards = ""
    for i, c in enumerate(C.PRODUCT_CATS):
        n = len(PROD_BY_CAT[c["slug"]])
        cat_cards += f"""<a class="cat-card" href="{root}category/{c['slug']}.html"><div class="ico">{i+1:02d}</div>
        <h3>{c['cn'] if zh else c['en']}</h3><p>{(c['desc_cn'] if zh else c['desc_en'])}</p>
        <div class="cnt">{n} 种配置 · {'查看详情' if zh else 'details'} →</div></a>"""

    # 推荐产品（跨分类均匀取样）
    picks = []
    for k in range(8):
        for c in C.PRODUCT_CATS:
            arr = PROD_BY_CAT[c["slug"]]
            if k < len(arr):
                picks.append(arr[k * 7 % len(arr)])
    picks = picks[:8]
    prod_cards = "".join(product_card(p, lang, root) for p in picks)

    arts = sorted(ARTICLES, key=lambda a: (a["topic"]["slug"], a["id"]))[:0]
    # 取每类 1 篇，共 6 篇
    arts = []
    for t in C.TOPICS[:6]:
        arts.append(ART_BY_TOPIC[t["slug"]][0])
    art_cards = "".join(article_card(a, lang, root) for a in arts)

    cases = [CASE_BY_IND[i["slug"]][0] for i in C.INDUSTRIES[:4]]
    case_cards = "".join(case_card(c, lang, root) for c in cases)

    ind_chips = "".join(
        f'<a class="chip" href="{root}industry/{i["slug"]}.html">{i["cn"] if zh else i["en"]} · {len(CASE_BY_IND[i["slug"]])}</a>'
        for i in C.INDUSTRIES)

    body = f"""<section class="hero">
<div class="bg" style="background-image:url('/assets/img/banner-home.jpg')"></div><div class="veil"></div>
<div class="wrap">
  <div class="eyebrow">{'◆ 济南能华机电 · 热力管道电预热设备制造厂家' if zh else '◆ NH POWER · Pipeline electric preheating manufacturer'}</div>
  <h1>{'热力管道电预热设备' if zh else 'Pipeline Electric Preheating Systems'}<br><em>{'长输管道 / 供热管网 / 大口径管线整段预热' if zh else 'for district heating and long-distance transmission lines'}</em></h1>
  <p class="lead">{'从功率计算到现场调试：移动式预热机组、高压预热电源、分区温控与保温配套，覆盖 DN200–DN2000、单段 1–26km 的预热工况。' if zh else 'From power calculation to commissioning: mobile units, high-voltage supplies, zone control and insulation packages for DN200–DN2000 and sections up to 26 km.'}</p>
  <div class="acts">
    <a class="btn btn-primary" href="{root}products.html">{'查看产品中心' if zh else 'Browse products'}</a>
    <a class="btn btn-ghost" href="{root}contact.html">{'获取预热方案与报价' if zh else 'Get a preheating plan'}</a>
  </div>
  <div class="kpis">
    <div><b>{len(PRODUCTS):,}</b><span>{'种产品配置' if zh else 'product configurations'}</span></div>
    <div><b>DN200–2000</b><span>{'适用管径范围' if zh else 'pipe size range'}</span></div>
    <div><b>{len(C.INDUSTRIES)}</b><span>{'大应用行业' if zh else 'industries served'}</span></div>
    <div><b>24h</b><span>{'技术响应 · 48h 到场' if zh else 'response · 48 h on site'}</span></div>
  </div>
</div></section>

<section class="pad"><div class="wrap">
  <div class="sec-head"><div><div class="kk">Products</div><h2>{'按关键词划分的产品栏目' if zh else 'Product lines by application'}</h2>
  <p>{'每个栏目对应一组热门关键词与典型工况，点进去可直接看到型号、参数与适用管径。' if zh else 'Each line maps to a keyword cluster and a typical duty; open one to see models, ratings and applicable pipe sizes.'}</p></div>
  <a class="more" href="{root}products.html">{'全部产品 →' if zh else 'All products →'}</a></div>
  <div class="grid g3" style="grid-template-columns:repeat(5,1fr)">{cat_cards}</div>
</div></section>

<section class="pad" style="background:#fff"><div class="wrap">
  <div class="sec-head"><div><div class="kk">Selected models</div><h2>{'热销机型与常用配置' if zh else 'Popular models'}</h2>
  <p>{'型号即配置：功率、电压、频率、管径、控温方式已按常见工况预置，可直接对照现场参数选型。' if zh else 'Model equals configuration: power, voltage, frequency, pipe size and control are pre-set for common duties.'}</p></div>
  <a class="more" href="{root}products.html">{'查看全部 1000 种配置 →' if zh else 'All 1,000 configurations →'}</a></div>
  <div class="grid g4">{prod_cards}</div>
</div></section>

<section class="pad"><div class="wrap">
  <div class="sec-head"><div><div class="kk">Industries</div><h2>{'应用行业与典型工况' if zh else 'Industries and typical duties'}</h2>
  <p>{'同一台设备在不同行业里的用法差别很大：管径、保温状态、可用电源与验收口径都不同。' if zh else 'The same hardware behaves differently by industry: diameter, insulation state, available power and acceptance rules all vary.'}</p></div>
  <a class="more" href="{root}cases.html">{'全部案例 →' if zh else 'All projects →'}</a></div>
  <div class="toolbar">{ind_chips}</div>
  <div class="grid g4">{case_cards}</div>
</div></section>

<section class="pad" style="background:#fff"><div class="wrap">
  <div class="sec-head"><div><div class="kk">Knowledge</div><h2>{'技术文章：把预热算清楚' if zh else 'Technical notes: sizing preheating properly'}</h2>
  <p>{'功率怎么算、保温怎么做、温度怎么控、验收看什么——按问题分类的 1000 篇现场笔记。' if zh else 'Sizing, insulation, control and acceptance — 1,000 field notes organised by question.'}</p></div>
  <a class="more" href="{root}news.html">{'进入新闻中心 →' if zh else 'All articles →'}</a></div>
  <div class="grid g3">{art_cards}</div>
</div></section>

<section class="pad"><div class="wrap">
  <div class="grid" style="grid-template-columns:repeat(4,1fr);gap:18px">
    <div class="card" style="padding:24px"><h3>{'先算再选' if zh else 'Calculate first'}</h3><p class="note">{'按热容、热损与允许升温时间反算功率，避免“大马拉小车”或末端温度上不去。' if zh else 'Size from heat capacity, heat loss and allowed ramp time — avoid oversizing or a cold far end.'}</p></div>
    <div class="card" style="padding:24px"><h3>{'分区控温' if zh else 'Zone control'}</h3><p class="note">{'PLC + 多点测温 + 分区 PID，全线温差控制在 5℃ 以内，减少温差应力。' if zh else 'PLC with multi-point sensing and zone PID keeps the spread within 5 °C.'}</p></div>
    <div class="card" style="padding:24px"><h3>{'现场交付' if zh else 'Field delivery'}</h3><p class="note">{'提供原理图、作业指导书、温度记录表与验收资料，配合监理完成移交。' if zh else 'Schematics, procedures, temperature logs and acceptance documents for hand-over.'}</p></div>
    <div class="card" style="padding:24px"><h3>{'转场效率' if zh else 'Changeover'}</h3><p class="note">{'快速接头 + 撬装结构，单段转场 40 分钟内完成，多标段并行不掉工期。' if zh else 'Quick connectors and skid structure: changeover in under 40 minutes across work fronts.'}</p></div>
  </div>
</div></section>
{cta_strip(lang)}"""
    return head(lang, title, desc, root, home_alt, jsonld=jsonld) + header(lang, root, home_alt) + body + footer(lang)


def product_card(p, lang, root):
    zh = lang == "zh"
    return f"""<a class="card" href="{root}product/{p['slug']}.html">
  <div class="thumb"><img src="/assets/img/{p['img']}" alt="{e(p['name_cn'] if zh else p['name_en'])}" loading="lazy" width="900" height="675"></div>
  <div class="body"><span class="tag">{p['cat']['cn'] if zh else p['cat']['en']}</span>
  <h3>{e(p['name_cn'] if zh else p['name_en'])}</h3>
  <div class="spec"><span>{'功率' if zh else 'Power'} <b>{p['power']} kW</b></span><span>{'输出' if zh else 'Output'} <b>{p['volt_out']}</b></span><span>{'管径' if zh else 'Pipe'} <b>{p['dn']}</b></span></div>
  <div class="meta">{p['model']} · {p['ip']} · {'最高 '+str(p['tmax'])+'℃' if zh else 'up to '+str(p['tmax'])+' °C'}</div>
  </div></a>"""


def case_card(c, lang, root):
    zh = lang == "zh"
    return f"""<a class="card" href="{root}case/{c['slug']}.html">
  <div class="thumb"><img src="/assets/img/{c['img']}" alt="{e(c['name_cn'] if zh else c['name_en'])}" loading="lazy" width="1280" height="960"></div>
  <div class="body"><span class="tag">{c['ind']['cn'] if zh else c['ind']['en']}</span>
  <h3>{e(c['name_cn'] if zh else c['name_en'])}</h3>
  <div class="meta">{c['prov_cn'] if zh else c['prov_en']} · {c['year']}-{c['month']:02d} · {c['power']}kW</div></div></a>"""


def article_card(a, lang, root):
    zh = lang == "zh"
    t = a["title_cn"] if zh else article_title_en(a)
    return f"""<a class="card" href="{root}news/{a['slug']}.html">
  <div class="thumb"><img src="/assets/img/{a['img']}" alt="{e(t)}" loading="lazy" width="1280" height="960"></div>
  <div class="body"><span class="tag">{a['topic']['cn'] if zh else a['topic']['en']}</span>
  <h3>{e(t)}</h3>
  <div class="meta">{a['day']} · {a['dn']} · {a['temp']}℃</div></div></a>"""


def article_title_en(a):
    return (f"{a['topic']['en']} for {a['dn']} Pipeline at {a['temp']}°C — "
            f"{a['angle_en'].title()} ({a['km']:g} km Case)")


# ============================== 产品页 ==============================
def build_product(p, lang):
    zh = lang == "zh"
    root = "/" if zh else "/en/"
    alt = ("/en/product/" if zh else "/product/") + p["slug"] + ".html"
    canon = root + "product/" + p["slug"] + ".html"
    tx = T.product_text_zh(p) if zh else T.product_text_en(p)
    kw = p["kw"]
    if zh:
        title = f"{p['name_cn']}_{kw[0]}_{kw[1]}_{kw[2]}_{C.BRAND_CN}"
        desc = (f"{p['model']} {p['cat']['cn']}，{p['power']}kW/{p['volt_out']}，适用{p['dn']}管道，最高{p['tmax']}℃，{p['ip']}，"
                f"{p['ctrl']}。{kw[0]}厂家济南能华机电，提供选型计算、成套供货与现场调试。")
        h1 = p["name_cn"]
        sub = f"{p['cat']['cn']} · 功率 {p['power']}kW · 输出 {p['volt_out']}/{p['freq']} · 适用 {p['dn']} 及以下"
    else:
        title = f"{p['name_en']} | {p['cat']['en']} | {C.BRAND_EN}"
        desc = (f"{p['model']} {p['cat']['en']}: {p['power']} kW, {p['volt_out']} output, up to {p['dn']}, {p['tmax']} °C, "
                f"{p['ip']}, {p['ctrl']}. Supplied with sizing calculation and commissioning support.")
        h1 = p["name_en"]
        sub = f"{p['cat']['en']} · {p['power']} kW · {p['volt_out']}/{p['freq']} · up to {p['dn']}"

    crumbs = [("首页" if zh else "Home", "/" if zh else "/en/"),
              ("产品中心" if zh else "Products", root + "products.html"),
              (p["cat"]["cn"] if zh else p["cat"]["en"], root + "category/" + p["cat"]["slug"] + ".html"),
              (p["model"], None)]
    ld = [ORG_LD(lang), BREADCRUMB_LD(crumbs[:3] + [(p["model"], canon)]),
          {"@context": "https://schema.org", "@type": "Product",
           "name": p["name_cn"] if zh else p["name_en"], "sku": p["model"], "mpn": p["model"],
           "category": p["cat"]["cn"] if zh else p["cat"]["en"],
           "description": desc,
           "image": SITE + "/assets/img/" + p["img"],
           "url": SITE + canon,
           "brand": {"@type": "Brand", "name": C.BRAND_CN if zh else "NH POWER"},
           "manufacturer": {"@id": SITE + "/#organization"},
           "additionalProperty": [{"@type": "PropertyValue", "name": k, "value": v} for k, v in tx["params"]]}]
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q,
                              "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in tx["faqs"]]}
    ld.append(faq_ld)

    params_html = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in tx["params"])
    faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in tx["faqs"])
    # 相关：同分类其它型号 / 同行业案例 / 相关文章
    rel_p = [x for x in PROD_BY_CAT[p["cat"]["slug"]] if x["id"] != p["id"]][:6]
    rel_c = CASES[(p["id"] * 7) % len(CASES):][:3]
    rel_a = ARTICLES[(p["id"] * 11) % len(ARTICLES):][:3]
    rel_cards = "".join(product_card(x, lang, root) for x in rel_p[:3])
    rel_links = "".join(
        f'<a href="{root}news/{a["slug"]}.html">{e(a["title_cn"] if zh else article_title_en(a))}<span>{a["day"]} · {a["topic"]["cn"] if zh else a["topic"]["en"]}</span></a>'
        for a in rel_a)
    rel_cases = "".join(
        f'<li><a href="{root}case/{c["slug"]}.html">{e(c["name_cn"] if zh else c["name_en"])}</a></li>' for c in rel_c)

    body = page_banner("banner-product.jpg", h1, sub, crumbs, lang)
    body += f"""<div class="wrap"><div class="pagegrid">
<article class="content">
  <p class="lead">{e(tx['intro'])}</p>
  <figure class="fig"><img src="/assets/img/{p['img']}" alt="{e(h1)}" width="900" height="900">
  <figcaption>{p['model']} · {p['cat']['cn'] if zh else p['cat']['en']} · {'产品图（统一背景实拍 + 丝印标识）' if zh else 'Product image (unified background, silkscreen branding)'}</figcaption></figure>
  <div class="badges"><span class="badge">{'型号 ' + p['model']}</span><span class="badge">{p['power']} kW</span>
  <span class="badge">{p['ip']}</span><span class="badge">{p['freq']}</span><span class="badge">{'适用 ' + p['dn'] if zh else 'up to ' + p['dn']}</span></div>

  <h2>{'产品结构特点' if zh else 'Construction highlights'}</h2>
  <ul>{''.join('<li>%s</li>' % e(s) for s in tx['struct'])}</ul>

  <h2>{'技术参数' if zh else 'Technical data'}</h2>
  <table class="spec">{params_html}</table>
  <p class="note">{'注：以上为标准配置参数，可按项目电压等级、管径、防爆要求与控制方式进行非标定制。' if zh else 'Note: standard configuration shown; voltage class, diameter, explosion protection and control can be customised.'}</p>

  <h2>{'适用工况' if zh else 'Where it fits'}</h2>
  <p>{e(tx['apply'])}</p>
  <figure class="fig"><img src="/assets/img/{p['scene']}" alt="{e(p['cat']['cn'] if zh else p['cat']['en'])} {'现场应用' if zh else 'field application'}" loading="lazy" width="1280" height="960">
  <figcaption>{'同类工况现场实拍（客户项目，已脱敏）' if zh else 'Comparable field application (client project, anonymised)'}</figcaption></figure>

  <h2>{'选型建议' if zh else 'Selection notes'}</h2>
  <p>{e(tx['select'])}</p>
  <div class="callout"><b>{'需要算功率？' if zh else 'Need a power calculation?'}</b>
  {'把管径、壁厚、长度、环境温度与允许升温时间发给我们，24 小时内给出功率、电压等级与分区方案。电话 18766446695（微信同号）。' if zh else 'Send diameter, wall thickness, length, ambient temperature and allowed ramp time — we return power, voltage class and zone plan within 24 hours.'}</div>

  <h2>{'交付与服务' if zh else 'Delivery & service'}</h2>
  <ul>{''.join('<li>%s</li>' % e(s) for s in tx['service'])}</ul>

  <h2>{'常见问题' if zh else 'FAQ'}</h2>
  <div class="faq">{faq_html}</div>

  <h2>{'相关型号' if zh else 'Related models'}</h2>
  <div class="grid g3">{rel_cards}</div>
  <h2>{'相关技术文章' if zh else 'Related technical notes'}</h2>
  <div class="relgrid">{rel_links}</div>
</article>
<aside class="side">
  <div class="sbox dark">
    <h3>{'获取本型号报价' if zh else 'Request a quote'}</h3>
    <div class="tel">{C.MOBILE}<small>{'微信同号 · ' if zh else 'WeChat / '}WhatsApp {C.WHATSAPP}</small></div>
    <p style="margin-top:10px">{'报型号 {0} 可直接调取配置清单与交期。' .format(p['model']) if zh else 'Quote model {0} for the full configuration list and lead time.'.format(p['model'])}</p>
    <a class="btn btn-primary" style="width:100%;justify-content:center" href="{root}contact.html">{'在线咨询' if zh else 'Contact us'}</a>
    <p style="margin:12px 0 0;font-size:12.5px">{C.PHONE} · {C.EMAIL}</p>
  </div>
  <div class="sbox"><h3>{'微信咨询' if zh else 'WeChat'}</h3>
    <img class="qr" src="/assets/img/wechat-qr.png" alt="WeChat QR" width="180" height="180">
    <p style="text-align:center;margin:0;font-size:12.5px">{'扫码加微信，发图纸直接算功率' if zh else 'Scan to send drawings and get sizing'}</p></div>
  <div class="sbox"><h3>{'同分类其他型号' if zh else 'More in this line'}</h3>
    <ul>{''.join('<li><a href="%sproduct/%s.html">%s</a></li>' % (root, x['slug'], e(x['name_cn'] if zh else x['name_en'])) for x in rel_p[:5])}</ul></div>
  <div class="sbox"><h3>{'相关案例' if zh else 'Related projects'}</h3><ul>{rel_cases}</ul></div>
</aside></div></div>"""
    body += cta_strip(lang)
    return head(lang, title, desc, canon, alt, "/assets/img/" + p["img"], ld) + header(lang, root + "products.html", alt) + body + footer(lang)


# ============================== 案例页 ==============================
def build_case(c, lang):
    zh = lang == "zh"
    root = "/" if zh else "/en/"
    alt = ("/en/case/" if zh else "/case/") + c["slug"] + ".html"
    canon = root + "case/" + c["slug"] + ".html"
    tx = T.case_text_zh(c) if zh else T.case_text_en(c)
    kw = c["ind"]["kw"]
    if zh:
        title = f"{c['city_cn']}{c['kw']}案例_{kw[0]}_{c['dn']}_{c['km']:g}km_{C.BRAND_CN}"
        desc = (f"{c['prov_cn']}{c['city_cn']}{c['ind']['cn']}项目：{c['dn']}管道{c['km']:g}km，预热至{c['temp']}℃，"
                f"环境{c['amb']}℃，{c['power']}kW×{tx['nset']}台，{c['days']}天完成。含工况难点、方案配置与运行数据。")
        h1 = c["name_cn"]
        sub = f"{c['prov_cn']}·{c['city_cn']} · {c['ind']['cn']} · {c['dn']} · {c['km']:g}km · {c['temp']}℃"
    else:
        title = f"{c['name_en']} | {c['ind']['en']} Case Study | {C.BRAND_EN}"
        desc = (f"{c['ind']['en']} project in {c['city_en']}: {c['dn']} pipe over {c['km']:g} km preheated to {c['temp']} °C "
                f"at {c['amb']} °C ambient using {c['power']} kW × {tx['nset']} units in {c['days']} days.")
        h1 = c["name_en"]
        sub = f"{c['city_en']}, {c['prov_en']} · {c['ind']['en']} · {c['dn']} · {c['km']:g} km · {c['temp']} °C"
    crumbs = [("首页" if zh else "Home", "/" if zh else "/en/"),
              ("应用案例" if zh else "Projects", root + "cases.html"),
              (c["ind"]["cn"] if zh else c["ind"]["en"], root + "industry/" + c["ind"]["slug"] + ".html"),
              (c["city_cn"] if zh else c["city_en"], None)]
    ld = [ORG_LD(lang), BREADCRUMB_LD(crumbs[:3] + [(c["city_cn"] if zh else c["city_en"], canon)]),
          {"@context": "https://schema.org", "@type": "Article",
           "headline": h1, "description": desc, "image": SITE + "/assets/img/" + c["img"],
           "datePublished": f"{c['year']}-{c['month']:02d}-15", "dateModified": str(TODAY),
           "author": {"@id": SITE + "/#organization"}, "publisher": {"@id": SITE + "/#organization"},
           "inLanguage": "zh-CN" if zh else "en", "mainEntityOfPage": SITE + canon}]
    params_html = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in tx["params"])
    rel_p = [p for p in PRODUCTS if p["cat"]["slug"] in
             ["mobile-preheat-unit", "split-power-cabinet", "high-voltage-power-supply"]][(c["id"] * 3) % 60:][:3]
    rel_c = [x for x in CASE_BY_IND[c["ind"]["slug"]] if x["id"] != c["id"]][:4]
    body = page_banner("banner-case.jpg", h1, sub, crumbs, lang)
    body += f"""<div class="wrap"><div class="pagegrid">
<article class="content">
  <p class="lead">{e(tx['intro'])}</p>
  <figure class="fig"><img src="/assets/img/{c['img']}" alt="{e(h1)}" width="1280" height="960">
  <figcaption>{'项目现场（客户实拍，已脱敏处理）' if zh else 'Project site (client photo, anonymised)'}</figcaption></figure>
  <h2>{'项目概况' if zh else 'Project overview'}</h2>
  <table class="spec">{params_html}</table>
  <h2>{'工况难点' if zh else 'Site challenges'}</h2>
  <p>{e(tx['challenge'])}</p>
  <h2>{'方案与配置' if zh else 'Solution and configuration'}</h2>
  <p>{e(tx['solution'])}</p>
  <ul>
    <li>{'加热段划分：每 %s km 一段，段间快速接头切换，单人 40 分钟内完成。' % f"{tx['seg']:g}" if zh else 'Heating zones every %s km with quick connectors, changed over in 40 minutes by one technician.' % f"{tx['seg']:g}"}</li>
    <li>{'温控：分段 PID + 超温/断线/缺相保护，恒温段波动 ≤±1.5℃。' if zh else 'Control: zone PID plus over-temperature, open-circuit and phase-loss protection; holding band within ±1.5 °C.'}</li>
    <li>{'保温：定型保温被 + 铝箔反射层，接缝错缝搭接 150mm 以上。' if zh else 'Insulation: factory blankets with aluminium facing, overlaps of at least 150 mm.'}</li>
    <li>{'记录：每 30 分钟逐点记录，形成温度-时间曲线作为验收附件。' if zh else 'Records: point-by-point logging every 30 minutes, exported as the acceptance annex.'}</li>
  </ul>
  <h2>{'运行结果' if zh else 'Results'}</h2>
  <p>{e(tx['result'])}</p>
  <div class="callout">{e(tx['quote'])}</div>
  <p class="note">{'注：为保护客户隐私，本文项目名称与具体单位已做脱敏处理，工况参数来自现场记录。' if zh else 'Note: project and client names are anonymised; parameters are taken from site records.'}</p>
  <h2>{'同类案例' if zh else 'Similar projects'}</h2>
  <div class="relgrid">{''.join(f'<a href="{root}case/{x["slug"]}.html">{e(x["name_cn"] if zh else x["name_en"])}<span>{x["dn"]} · {x["km"]:g}km · {x["temp"]}℃</span></a>' for x in rel_c)}</div>
  <h2>{'本案例使用机型' if zh else 'Equipment used'}</h2>
  <div class="grid g3">{''.join(product_card(x, lang, root) for x in rel_p)}</div>
</article>
<aside class="side">
  <div class="sbox dark"><h3>{'类似工况？' if zh else 'Similar duty?'}</h3>
    <div class="tel">{C.MOBILE}<small>{'微信同号 · 7×24' if zh else 'WeChat / WhatsApp'}</small></div>
    <p style="margin-top:10px">{'告诉我们管径、长度和目标温度，按同类项目经验给方案。' if zh else 'Tell us diameter, length and target temperature; we reuse the closest project experience.'}</p>
    <a class="btn btn-primary" style="width:100%;justify-content:center" href="{root}contact.html">{'获取方案' if zh else 'Get a plan'}</a></div>
  <div class="sbox"><h3>{'按行业看案例' if zh else 'Projects by industry'}</h3>
    <ul>{''.join(f'<li><a href="{root}industry/{i["slug"]}.html">{i["cn"] if zh else i["en"]}（{len(CASE_BY_IND[i["slug"]])}）</a></li>' for i in C.INDUSTRIES)}</ul></div>
</aside></div></div>"""
    body += cta_strip(lang)
    return head(lang, title, desc, canon, alt, "/assets/img/" + c["img"], ld) + header(lang, root + "cases.html", alt) + body + footer(lang)


# ============================== 文章页 ==============================
def build_article(a, lang):
    zh = lang == "zh"
    root = "/" if zh else "/en/"
    alt = ("/en/news/" if zh else "/news/") + a["slug"] + ".html"
    canon = root + "news/" + a["slug"] + ".html"
    tx = T.article_text_zh(a) if zh else T.article_text_en(a)
    t = a["topic"]
    if zh:
        title = f"{a['title_cn']}_{a['kw']}_{C.BRAND_SHORT}"
        desc = (f"{a['title_cn']}。围绕{a['dn']}管道、{a['km']:g}km、目标{a['temp']}℃、环境{a['amb']}℃的实测数据，"
                f"讲清{t['cn']}中的功率计算、保温修正、温度控制与验收口径。")
        h1 = a["title_cn"]
        sub = f"{t['cn']} · {a['dn']} · {a['km']:g}km · {a['temp']}℃ · {a['day']}"
    else:
        title = f"{article_title_en(a)} | {t['en']} | {C.BRAND_EN}"
        desc = (f"{article_title_en(a)}. Field data for {a['dn']} pipe over {a['km']:g} km to {a['temp']} °C at {a['amb']} °C "
                f"ambient, covering {t['focus_en']}.")
        h1 = article_title_en(a)
        sub = f"{t['en']} · {a['dn']} · {a['km']:g} km · {a['temp']} °C · {a['day']}"
    crumbs = [("首页" if zh else "Home", "/" if zh else "/en/"),
              ("新闻中心" if zh else "News", root + "news.html"),
              (t["cn"] if zh else t["en"], root + "topic/" + t["slug"] + ".html"), (a["day"], None)]
    ld = [ORG_LD(lang), BREADCRUMB_LD(crumbs[:3] + [("文章" if zh else "Article", canon)]),
          {"@context": "https://schema.org", "@type": "TechArticle", "headline": h1, "description": desc,
           "image": SITE + "/assets/img/" + a["img"], "datePublished": str(a["day"]), "dateModified": str(TODAY),
           "author": {"@id": SITE + "/#organization"}, "publisher": {"@id": SITE + "/#organization"},
           "inLanguage": "zh-CN" if zh else "en", "mainEntityOfPage": SITE + canon,
           "about": [{"@type": "Thing", "name": k} for k in [a["kw"], a["topic"]["kw"][0], "热力管道电预热设备" if zh else "pipeline preheating"]]}]
    secs = "".join(f"<h2>{e(h2)}</h2>" + "".join(f"<p>{e(pp)}</p>" for pp in paras) for h2, paras in tx["sections"])
    table_html = ""
    if tx.get("table"):
        rows = "".join(f"<tr><td>{e(r[0])}</td><td>{e(r[1])}</td><td>{e(r[2])}</td></tr>" for r in tx["table"])
        table_html = (f'<table class="mini"><tr><th>{"管径" if zh else "Pipe size"}</th>'
                      f'<th>{"每公里装机功率 (kW)" if zh else "Installed power per km (kW)"}</th>'
                      f'<th>{"典型分段长度 (km)" if zh else "Typical zone length (km)"}</th></tr>{rows}</table>')
    c = tx["ctx"]
    keynums = (f'<table class="spec">'
               f'<tr><th>{"管段总需热量" if zh else "Total heat required"}</th><td>{c["qreal"]} kWh</td></tr>'
               f'<tr><th>{"升温时间" if zh else "Heat-up duration"}</th><td>{c["hours"]} h</td></tr>'
               f'<tr><th>{"平均功率" if zh else "Average power"}</th><td>{c["pavg"]} kW</td></tr>'
               f'<tr><th>{"建议装机功率" if zh else "Recommended installed power"}</th><td>{c["prec"]} kW</td></tr>'
               f'<tr><th>{"单位长度能耗" if zh else "Energy per metre"}</th><td>{c["kwhm"]} kWh/m</td></tr></table>')
    rel_a = [x for x in ART_BY_TOPIC[t["slug"]] if x["id"] != a["id"]][:6]
    rel_p = PRODUCTS[(a["id"] * 13) % len(PRODUCTS):][:3]
    body = page_banner("banner-tech.jpg", h1, sub, crumbs, lang)
    body += f"""<div class="wrap"><div class="pagegrid">
<article class="content">
  <p class="lead">{e(tx['intro'])}</p>
  <figure class="fig"><img src="/assets/img/{a['img']}" alt="{e(h1)}" width="1280" height="960">
  <figcaption>{'同类工况现场（客户实拍，已脱敏）' if zh else 'Comparable field site (client photo, anonymised)'}</figcaption></figure>
  {secs}
  {table_html}
  <h2>{'核心计算结果' if zh else 'Key calculated values'}</h2>
  {keynums}
  <div class="callout"><b>{'把这组参数换成你的工况' if zh else 'Put your own numbers in'}</b><br>
  {'管径、长度、环境温度、目标温度、可用电源发给我们，可按本文方法出一份带曲线的预热方案。电话 18766446695（微信同号）。' if zh else 'Send diameter, length, ambient, target and available power for a plan with ramp curves.'}</div>
  <h2>{'相关文章' if zh else 'Related notes'}</h2>
  <div class="relgrid">{''.join(f'<a href="{root}news/{x["slug"]}.html">{e(x["title_cn"] if zh else article_title_en(x))}<span>{x["day"]} · {x["dn"]}</span></a>' for x in rel_a)}</div>
  <h2>{'相关产品' if zh else 'Related equipment'}</h2>
  <div class="grid g3">{''.join(product_card(x, lang, root) for x in rel_p)}</div>
</article>
<aside class="side">
  <div class="sbox dark"><h3>{'技术咨询' if zh else 'Technical support'}</h3>
    <div class="tel">{C.MOBILE}<small>{'微信同号 · 工程师直接对接' if zh else 'WeChat / WhatsApp · engineer direct'}</small></div>
    <p style="margin-top:10px">{C.PHONE}<br>{C.EMAIL}</p>
    <a class="btn btn-primary" style="width:100%;justify-content:center" href="{root}contact.html">{'咨询这个工况' if zh else 'Ask about this duty'}</a></div>
  <div class="sbox"><h3>{'本栏目其它文章' if zh else 'More in this topic'}</h3>
    <ul>{''.join(f'<li><a href="{root}news/{x["slug"]}.html">{e(x["title_cn"] if zh else article_title_en(x))}</a></li>' for x in rel_a[:5])}</ul></div>
  <div class="sbox"><h3>{'按问题找文章' if zh else 'Browse by question'}</h3>
    <ul>{''.join(f'<li><a href="{root}topic/{x["slug"]}.html">{x["cn"] if zh else x["en"]}（{len(ART_BY_TOPIC[x["slug"]])}）</a></li>' for x in C.TOPICS)}</ul></div>
</aside></div></div>"""
    body += cta_strip(lang)
    return head(lang, title, desc, canon, alt, "/assets/img/" + a["img"], ld) + header(lang, root + "news.html", alt) + body + footer(lang)


# ============================== 列表 / 分类 ==============================
def pager(cur, total, base, lang):
    if total <= 1:
        return ""
    out = ['<div class="pager">']
    def url(n):
        return base if n == 1 else base.replace(".html", f"-p{n}.html")
    if cur > 1:
        out.append(f'<a href="{url(cur-1)}">‹ {"上一页" if lang=="zh" else "Prev"}</a>')
    pages = list(range(1, total + 1))
    show = [n for n in pages if n == 1 or n == total or abs(n - cur) <= 2]
    last = 0
    for n in show:
        if last and n - last > 1:
            out.append('<span>…</span>')
        out.append(f'<a class="{"on" if n==cur else ""}" href="{url(n)}">{n}</a>')
        last = n
    if cur < total:
        out.append(f'<a href="{url(cur+1)}">{"下一页" if lang=="zh" else "Next"} ›</a>')
    out.append("</div>")
    return "".join(out)


def build_listing(lang, kind):
    zh = lang == "zh"
    root = "/" if zh else "/en/"
    if kind == "products":
        items, per, base = PRODUCTS, PER_PRODUCT, root + "products.html"
        title_head = "产品中心" if zh else "Products"
        banner_img = "banner-product.jpg"
        chips = [("全部" if zh else "All", base)] + [(c["cn"] if zh else c["en"], root + "category/" + c["slug"] + ".html") for c in C.PRODUCT_CATS]
        desc = ("产品中心：1000 种热力管道电预热设备配置，按移动式机组、分体电源柜、中频/工频预热、高压电源、"
                "温控系统、加热电缆、集装箱预热站、防爆机型与配件分类。") if zh else \
               ("1,000 pipeline preheating configurations: mobile units, split cabinets, MF/LF preheaters, high-voltage supplies, "
                "control systems, heating cables, containers, explosion-proof models and accessories.")
        cardfn = product_card
    elif kind == "cases":
        items, per, base = CASES, PER_CASE, root + "cases.html"
        title_head = "应用案例" if zh else "Projects"
        banner_img = "banner-case.jpg"
        chips = [("全部" if zh else "All", base)] + [(i["cn"] if zh else i["en"], root + "industry/" + i["slug"] + ".html") for i in C.INDUSTRIES]
        desc = ("1000 个热力管道电预热应用案例，覆盖城市集中供热、长输油气管道、石油炼化、火力发电、市政给排水、"
                "化工园区、冶金焦化、煤改电、燃气LNG、管廊隧道、制冷空调与食品医药。") if zh else \
               ("1,000 pipeline preheating project references across district heating, oil and gas transmission, refining, power "
                "generation, municipal water, chemical parks, metallurgy, coal-to-electricity, gas/LNG, galleries, HVAC and food/pharma.")
        cardfn = case_card
    else:
        items, per, base = ARTICLES, PER_NEWS, root + "news.html"
        title_head = "新闻中心" if zh else "News & Technical Notes"
        banner_img = "banner-news.jpg"
        chips = [("全部" if zh else "All", base)] + [(t["cn"] if zh else t["en"], root + "topic/" + t["slug"] + ".html") for t in C.TOPICS]
        desc = ("1000 篇管道电预热技术文章，分选型计算、施工工艺、温控与安全、能耗节能、故障维护、标准验收、"
                "电缆绝缘、现场检测、行业趋势与常见问题十个栏目。") if zh else \
               ("1,000 technical notes on pipeline preheating: sizing, procedures, control and safety, energy, maintenance, "
                "standards, cable and insulation, measurement, industry trends and FAQ.")
        cardfn = article_card
    total_pages = (len(items) + per - 1) // per
    files = []
    for n in range(1, total_pages + 1):
        chunk = items[(n - 1) * per: n * per]
        if kind == "products":
            grid = "".join(cardfn(x, lang, root) for x in chunk)
            listhtml = f'<div class="grid g4">{grid}</div>'
        else:
            grid = "".join(cardfn(x, lang, root) for x in chunk)
            listhtml = f'<div class="grid g3">{grid}</div>'
        chiphtml = "".join(f'<a class="chip{" on" if u==base and n==1 else ""}" href="{u}">{e(t)}</a>' for t, u in chips)
        path = base if n == 1 else base.replace(".html", f"-p{n}.html")
        canon = path
        altp = ("/en" + path) if zh else path[3:]
        if not zh:
            altp = path[3:] if path.startswith("/en/") else path
        page_title = (f"{title_head}（第 {n}/{total_pages} 页）_{C.BRAND_CN}" if zh and n > 1 else
                      (f"{title_head}_{C.BRAND_CN}" if zh else f"{title_head} (page {n}/{total_pages}) | {C.BRAND_EN}"))
        if zh:
            kwt = {"products": "热力管道电预热设备,管道电预热装置,电预热设备厂家", "cases": "管道电预热案例,供热管网预热,长输管道预热",
                   "news": "管道电预热技术,电预热选型,预热施工工艺"}[kind]
            full_title = f"{title_head}_{kwt}_{C.BRAND_CN}" if n == 1 else f"{title_head}第{n}页_{C.BRAND_CN}"
        else:
            full_title = page_title
        body = page_banner(banner_img, title_head if n == 1 else f"{title_head} · {n}", desc, [("首页" if zh else "Home", "/" if zh else "/en/"), (title_head, None)], lang)
        body += f"""<div class="wrap" style="padding:34px 0 70px">
<div class="toolbar">{chiphtml}</div>
{listhtml}
{pager(n, total_pages, base, lang)}
<p class="note" style="text-align:center;margin-top:18px">{'共 %s 条 · 第 %s/%s 页' % (f"{len(items):,}", n, total_pages) if zh else '%s items · page %s/%s' % (f"{len(items):,}", n, total_pages)}</p>
</div>{cta_strip(lang)}"""
        ld = [ORG_LD(lang), BREADCRUMB_LD([("首页" if zh else "Home", "/" if zh else "/en/"), (title_head, canon)]),
              {"@context": "https://schema.org", "@type": "CollectionPage", "name": full_title, "description": desc,
               "url": SITE + canon, "inLanguage": "zh-CN" if zh else "en",
               "hasPart": [{"@type": "WebPage", "name": (x.get("name_cn") or x.get("title_cn")) if zh else (x.get("name_en") or article_title_en(x)),
                            "url": SITE + root + ("product/" if kind == "products" else "case/" if kind == "cases" else "news/") + x["slug"] + ".html"} for x in chunk]}]
        html_page = head(lang, full_title, desc, canon, "/en" + canon if zh else canon[3:] if canon.startswith("/en") else canon,
                         "/assets/img/" + banner_img, ld)
        html_page += header(lang, base, "/en" + canon if zh else canon[3:]) + body + footer(lang)
        write(canon.lstrip("/") if canon != "/" else "index.html", html_page)
        files.append(canon)
    return files


def build_category(lang, cat):
    zh = lang == "zh"
    root = "/" if zh else "/en/"
    items = PROD_BY_CAT[cat["slug"]]
    canonical = root + "category/" + cat["slug"] + ".html"
    alt = ("/en/category/" if zh else "/category/") + cat["slug"] + ".html"
    if zh:
        title = f"{cat['cn']}_{cat['kw'][0]}_{cat['kw'][1]}_{C.BRAND_CN}"
        desc = f"{cat['cn']}（{len(items)} 种配置）：{cat['desc_cn']} 型号、参数、适用管径与选型建议。"
        h1 = cat["cn"]
    else:
        title = f"{cat['en']} | {C.BRAND_EN}"
        desc = f"{cat['en']} — {len(items)} configurations. {cat['desc_en']}"
        h1 = cat["en"]
    crumbs = [("首页" if zh else "Home", "/" if zh else "/en/"), ("产品中心" if zh else "Products", root + "products.html"), (h1, None)]
    ld = [ORG_LD(lang), BREADCRUMB_LD(crumbs[:2] + [(h1, canonical)]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc,
           "url": SITE + canonical, "inLanguage": "zh-CN" if zh else "en",
           "mainEntity": {"@type": "ItemList", "numberOfItems": len(items),
                          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x["name_cn"] if zh else x["name_en"],
                                               "url": SITE + root + "product/" + x["slug"] + ".html"} for i, x in enumerate(items[:50])]}}]
    grid = "".join(product_card(x, lang, root) for x in items[:24])
    others = "".join(f'<li><a href="{root}category/{c["slug"]}.html">{c["cn"] if zh else c["en"]}（{len(PROD_BY_CAT[c["slug"]])}）</a></li>'
                     for c in C.PRODUCT_CATS if c["slug"] != cat["slug"])
    body = page_banner("banner-product.jpg", h1, (cat["desc_cn"] if zh else cat["desc_en"]), crumbs, lang)
    body += f"""<div class="wrap"><div class="pagegrid" style="padding-top:34px">
<div>
  <div class="callout"><b>{cat['kw'][0]}</b> · {cat['kw'][1] if len(cat['kw'])>1 else ''} · {cat['kw'][2] if len(cat['kw'])>2 else ''}<br>
  {'本栏目共 %s 种配置，按功率、电压等级与控制方式区分；型号中的功率与管径可直接对照现场参数。' % f"{len(items):,}" if zh else '%s configurations distinguished by power, voltage class and control; the model code carries power and pipe size.' % f"{len(items):,}"}</div>
  <div class="grid g4">{grid}</div>
  <p class="note" style="margin-top:16px">{'仅展示前 24 种，完整清单见' if zh else 'Showing the first 24; see'} <a href="{root}products.html" style="color:var(--accent)">{'产品中心' if zh else 'all products'}</a>。</p>
</div>
<aside class="side">
  <div class="sbox dark"><h3>{'按工况选型' if zh else 'Select by duty'}</h3>
  <div class="tel">{C.MOBILE}<small>{'微信同号' if zh else 'WeChat / WhatsApp'}</small></div>
  <p style="margin-top:10px">{'说出管径、长度与目标温度，直接给型号与分区方案。' if zh else 'Give diameter, length and target temperature for a model and zone plan.'}</p>
  <a class="btn btn-primary" style="width:100%;justify-content:center" href="{root}contact.html">{'立即咨询' if zh else 'Ask now'}</a></div>
  <div class="sbox"><h3>{'其他产品栏目' if zh else 'Other product lines'}</h3><ul>{others}</ul></div>
</aside></div></div>{cta_strip(lang)}"""
    write(canonical.lstrip("/"), head(lang, title, desc, canonical, alt, "/assets/img/banner-product.jpg", ld) + header(lang, root + "products.html", alt) + body + footer(lang))


def build_industry(lang, ind):
    zh = lang == "zh"
    root = "/" if zh else "/en/"
    items = CASE_BY_IND[ind["slug"]]
    canonical = root + "industry/" + ind["slug"] + ".html"
    alt = ("/en/industry/" if zh else "/industry/") + ind["slug"] + ".html"
    if zh:
        title = f"{ind['cn']}管道电预热案例_{ind['kw'][0]}_{C.BRAND_CN}"
        desc = f"{ind['cn']}行业的管道电预热应用：典型工况为{ind['scene_cn']}，共 {len(items)} 个项目案例，含参数、方案与运行数据。"
        h1 = f"{ind['cn']} · 管道电预热应用"
    else:
        title = f"{ind['en']} Pipeline Preheating Projects | {C.BRAND_EN}"
        desc = f"{ind['en']} applications: {ind['scene_en']}. {len(items)} documented projects with parameters, solutions and results."
        h1 = f"{ind['en']} · Pipeline Preheating"
    crumbs = [("首页" if zh else "Home", "/" if zh else "/en/"), ("应用案例" if zh else "Projects", root + "cases.html"), (ind["cn"] if zh else ind["en"], None)]
    ld = [ORG_LD(lang), BREADCRUMB_LD(crumbs[:2] + [(ind["cn"] if zh else ind["en"], canonical)]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc,
           "url": SITE + canonical, "inLanguage": "zh-CN" if zh else "en"}]
    grid = "".join(case_card(x, lang, root) for x in items[:18])
    others = "".join(f'<li><a href="{root}industry/{i["slug"]}.html">{i["cn"] if zh else i["en"]}（{len(CASE_BY_IND[i["slug"]])}）</a></li>'
                     for i in C.INDUSTRIES if i["slug"] != ind["slug"])
    body = page_banner("banner-case.jpg", h1, (ind["scene_cn"] if zh else ind["scene_en"]), crumbs, lang)
    body += f"""<div class="wrap"><div class="pagegrid" style="padding-top:34px">
<div><div class="callout"><b>{ind['kw'][0]}</b> · {ind['kw'][1]}<br>{'该行业常见工况：' if zh else 'Typical duty: '}{ind['scene_cn'] if zh else ind['scene_en']}</div>
<div class="grid g3">{grid}</div>
<p class="note" style="margin-top:16px">{'仅展示前 18 个项目，完整清单见' if zh else 'Showing the first 18; see'} <a href="{root}cases.html" style="color:var(--accent)">{'应用案例' if zh else 'all projects'}</a>。</p></div>
<aside class="side">
<div class="sbox dark"><h3>{'同行业方案' if zh else 'Industry solution'}</h3>
<div class="tel">{C.MOBILE}<small>{'微信同号' if zh else 'WeChat / WhatsApp'}</small></div>
<p style="margin-top:10px">{'同行业管径、保温与验收口径不同，可提供对应行业的方案模板。' if zh else 'Diameters, insulation and acceptance differ by industry; we can share the matching template.'}</p>
<a class="btn btn-primary" style="width:100%;justify-content:center" href="{root}contact.html">{'获取行业方案' if zh else 'Get the template'}</a></div>
<div class="sbox"><h3>{'其他行业' if zh else 'Other industries'}</h3><ul>{others}</ul></div>
</aside></div></div>{cta_strip(lang)}"""
    write(canonical.lstrip("/"), head(lang, title, desc, canonical, alt, "/assets/img/banner-case.jpg", ld) + header(lang, root + "cases.html", alt) + body + footer(lang))


def build_topic(lang, t):
    zh = lang == "zh"
    root = "/" if zh else "/en/"
    items = ART_BY_TOPIC[t["slug"]]
    canonical = root + "topic/" + t["slug"] + ".html"
    alt = ("/en/topic/" if zh else "/topic/") + t["slug"] + ".html"
    if zh:
        title = f"{t['cn']}_{t['kw'][0]}_{t['kw'][1]}_{C.BRAND_SHORT}"
        desc = f"{t['cn']}专栏：{t['focus_cn']}，共 {len(items)} 篇现场技术文章。"
        h1 = t["cn"]
    else:
        title = f"{t['en']} | Pipeline Preheating Notes | {C.BRAND_EN}"
        desc = f"{t['en']}: {t['focus_en']}. {len(items)} field notes."
        h1 = t["en"]
    crumbs = [("首页" if zh else "Home", "/" if zh else "/en/"), ("新闻中心" if zh else "News", root + "news.html"), (h1, None)]
    ld = [ORG_LD(lang), BREADCRUMB_LD(crumbs[:2] + [(h1, canonical)]),
          {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc,
           "url": SITE + canonical, "inLanguage": "zh-CN" if zh else "en"}]
    grid = "".join(article_card(x, lang, root) for x in items[:18])
    others = "".join(f'<li><a href="{root}topic/{x["slug"]}.html">{x["cn"] if zh else x["en"]}（{len(ART_BY_TOPIC[x["slug"]])}）</a></li>'
                     for x in C.TOPICS if x["slug"] != t["slug"])
    body = page_banner("banner-tech.jpg", h1, (t["focus_cn"] if zh else t["focus_en"]), crumbs, lang)
    body += f"""<div class="wrap"><div class="pagegrid" style="padding-top:34px">
<div><div class="callout"><b>{t['kw'][0]}</b> · {t['kw'][1]}<br>{'本专栏回答的问题：' if zh else 'Questions answered here: '}{t['focus_cn'] if zh else t['focus_en']}</div>
<div class="grid g3">{grid}</div>
<p class="note" style="margin-top:16px">{'仅展示前 18 篇，完整清单见' if zh else 'Showing the first 18; see'} <a href="{root}news.html" style="color:var(--accent)">{'新闻中心' if zh else 'all notes'}</a>。</p></div>
<aside class="side">
<div class="sbox dark"><h3>{'问工程师' if zh else 'Ask an engineer'}</h3>
<div class="tel">{C.MOBILE}<small>{'微信同号' if zh else 'WeChat / WhatsApp'}</small></div>
<p style="margin-top:10px">{C.PHONE} · {C.EMAIL}</p>
<a class="btn btn-primary" style="width:100%;justify-content:center" href="{root}contact.html">{'技术咨询' if zh else 'Technical enquiry'}</a></div>
<div class="sbox"><h3>{'其他专栏' if zh else 'Other topics'}</h3><ul>{others}</ul></div>
</aside></div></div>{cta_strip(lang)}"""
    write(canonical.lstrip("/"), head(lang, title, desc, canonical, alt, "/assets/img/banner-tech.jpg", ld) + header(lang, root + "news.html", alt) + body + footer(lang))


# ============================== 静态页 ==============================
def build_about(lang):
    zh = lang == "zh"
    root = "/" if zh else "/en/"
    canon = root + "about.html"
    alt = "/en/about.html" if zh else "/about.html"
    if zh:
        title = f"公司介绍_热力管道电预热设备厂家_济南能华机电设备有限公司"
        desc = ("济南能华机电设备有限公司专注热力管道电预热设备研发制造，产品覆盖移动式预热机组、分体电源柜、中频/工频预热、"
                "高压预热电源、温控系统与集装箱预热站，服务城市供热、长输油气、石化、电力等行业。")
        h1 = "公司介绍"
    else:
        title = f"About NH POWER | Pipeline Electric Preheating Manufacturer"
        desc = ("Jinan Nenghua Electromechanical Equipment Co., Ltd. designs and manufactures pipeline electric preheating systems "
                "for district heating, oil and gas transmission, refining and power generation.")
        h1 = "About NH POWER"
    ld = [ORG_LD(lang), {"@context": "https://schema.org", "@type": "AboutPage", "url": SITE + canon,
                         "name": h1, "inLanguage": "zh-CN" if zh else "en",
                         "about": {"@id": SITE + "/#organization"}},
          BREADCRUMB_LD([("首页" if zh else "Home", "/" if zh else "/en/"), (h1, canon)])]
    if zh:
        content = f"""
<p class="lead">济南能华机电设备有限公司位于济南市高新区联合财富广场，专注热力管道、长输管线与工艺管道的电预热设备研发、制造与成套服务。我们不做“通用加热器”，而是按管径、长度、保温状态、可用电源与验收口径，把功率计算、设备配置与现场作业方法一起交付。</p>
<figure class="fig"><img src="/assets/img/scene-02.webp" alt="现场应用" width="1280" height="960"><figcaption>长输管线分段预热现场</figcaption></figure>
<h2>我们做什么</h2>
<ul>
<li><b>电预热设备制造：</b>移动式/撬装式预热机组、分体式预热电源柜、中频感应预热、工频与低频电预热、6–35kV 高压预热电源、集装箱式预热站、防爆型油田电预热设备。</li>
<li><b>温控与监测：</b>PLC + 触摸屏 + 4G 远程，多点 PT100/热电偶与光纤分布式测温，分区 PID、超温与断线保护。</li>
<li><b>配套与耗材：</b>大截面柔性加热电缆、快速接头、铜排汇流、绝缘支撑、定型保温被与备品备件。</li>
<li><b>技术服务：</b>预热功率计算、方案编制、现场调试、操作培训与验收资料整理。</li>
</ul>
<h2>典型工况</h2>
<p>DN200–DN2000 管道，单段 1–26km，环境温度 −25℃ 至 10℃，目标温度 40–200℃，可用电源从 380V/200kVA 到 10kV/35kV 直进线。我们按“先算热容与热损、再定电压等级与分区、最后校核压降与保护”的顺序出方案，避免现场靠加大功率“硬顶”。</p>
<h2>交付方式</h2>
<p>标准机型 15–25 个工作日交货，急件可协调 7–10 天；山东省内 24 小时到场，省外 48 小时响应。随机提供原理图、端子表、作业指导书与验收记录表，出厂前完成满负载温升试验。</p>
<h2>质量与合规</h2>
<p>柜体按工业成套要求制造，元件选用主流品牌并留足裕量；防爆机型按 ExdIIBT4/Exde 结构生产。所有项目按合同技术协议验收，参数以协议与出厂试验数据为准。</p>
<div class="callout"><b>联系方式</b><br>地址：{C.ADDRESS_CN}<br>电话：{C.PHONE}　手机/微信：{C.MOBILE}<br>WhatsApp：{C.WHATSAPP}　邮箱：{C.EMAIL}</div>
"""
    else:
        content = f"""
<p class="lead">Jinan Nenghua Electromechanical Equipment Co., Ltd. (NH POWER) is based in the High-tech Zone of Jinan, Shandong. We design, build and commission electric preheating systems for heating networks, transmission pipelines and process piping — delivering the calculation, the equipment and the field method together, rather than a generic heater.</p>
<figure class="fig"><img src="/assets/img/scene-03.webp" alt="field application" width="1280" height="960"><figcaption>Section preheating on a transmission line</figcaption></figure>
<h2>What we supply</h2>
<ul>
<li><b>Preheating hardware:</b> mobile and skid-mounted units, split power cabinets, medium-frequency induction preheaters, power-frequency and low-frequency units, 6–35 kV supplies, containerised stations and explosion-proof oilfield sets.</li>
<li><b>Control and monitoring:</b> PLC, HMI, 4G remote access, multi-point PT100/thermocouple and distributed fibre sensing, zone PID with over-temperature and open-circuit protection.</li>
<li><b>Cables and accessories:</b> large-section flexible heating cable, quick connectors, copper busbars, insulated supports, blankets and spares.</li>
<li><b>Engineering services:</b> power calculation, method statements, commissioning, operator training and acceptance documentation.</li>
</ul>
<h2>Typical duty</h2>
<p>DN200–DN2000, sections of 1–26 km, ambient from −25 °C to 10 °C, targets of 40–200 °C, and supplies ranging from 380 V/200 kVA to 10 kV or 35 kV direct inlet. We size heat capacity and loss first, then voltage class and zoning, and finally check voltage drop and protection.</p>
<h2>Delivery</h2>
<p>Standard lead time 15–25 working days, with 7–10 days for urgent projects. Every unit is full-load tested before shipment and comes with schematics, terminal list, procedures and acceptance forms.</p>
<h2>Quality and compliance</h2>
<p>Enclosures are built to industrial assembly practice with mainstream components and generous margins; explosion-proof models follow ExdIIBT4/Exde construction. Acceptance follows the contract technical agreement and factory test data.</p>
<div class="callout"><b>Contact</b><br>{C.ADDRESS_EN}<br>Tel {C.PHONE} · Mobile/WeChat {C.MOBILE}<br>WhatsApp {C.WHATSAPP} · {C.EMAIL}</div>
"""
    body = page_banner("banner-about.jpg", h1, ("热力管道电预热设备制造厂家 · 济南" if zh else "Pipeline preheating systems · Jinan, China"),
                       [("首页" if zh else "Home", "/" if zh else "/en/"), (h1, None)], lang)
    body += f'<div class="wrap"><div class="pagegrid"><article class="content">{content}</article>' \
            f'<aside class="side">{side_contact(lang, root)}</aside></div></div>' + cta_strip(lang)
    write(canon.lstrip("/"), head(lang, title, desc, canon, alt, "/assets/img/banner-about.jpg", ld) + header(lang, canon, alt) + body + footer(lang))


def side_contact(lang, root):
    zh = lang == "zh"
    return f"""<div class="sbox dark"><h3>{'联系工程师' if zh else 'Talk to an engineer'}</h3>
<div class="tel">{C.MOBILE}<small>{'微信同号 · 7×24 技术响应' if zh else 'WeChat / WhatsApp · 24/7'}</small></div>
<p style="margin-top:10px">{C.PHONE}<br>{C.EMAIL}<br>{C.ADDRESS_CN if zh else C.ADDRESS_EN}</p>
<a class="btn btn-primary" style="width:100%;justify-content:center" href="{root}contact.html">{'获取预热方案' if zh else 'Get a preheating plan'}</a></div>
<div class="sbox"><h3>{'微信咨询' if zh else 'WeChat'}</h3><img class="qr" src="/assets/img/wechat-qr.png" alt="WeChat QR" width="180" height="180">
<p style="text-align:center;margin:0;font-size:12.5px">{'扫码加微信 18766446695' if zh else 'Scan: +86 187 6644 6695'}</p></div>
<div class="sbox"><h3>{'热门产品栏目' if zh else 'Popular product lines'}</h3>
<ul>{''.join(f'<li><a href="{root}category/{c["slug"]}.html">{c["cn"] if zh else c["en"]}</a></li>' for c in C.PRODUCT_CATS[:5])}</ul></div>"""


def build_contact(lang):
    zh = lang == "zh"
    root = "/" if zh else "/en/"
    canon = root + "contact.html"
    alt = "/en/contact.html" if zh else "/contact.html"
    if zh:
        title = "联系我们_热力管道电预热设备厂家电话_济南能华机电设备有限公司"
        desc = f"济南能华机电联系方式：地址{C.ADDRESS_CN}，电话{C.PHONE}，手机/微信{C.MOBILE}，WhatsApp {C.WHATSAPP}，邮箱{C.EMAIL}。"
        h1 = "联系我们"
    else:
        title = "Contact NH POWER | Pipeline Preheating Systems"
        desc = f"Contact: {C.ADDRESS_EN}. Tel {C.PHONE}, mobile/WeChat {C.MOBILE}, WhatsApp {C.WHATSAPP}, email {C.EMAIL}."
        h1 = "Contact us"
    ld = [ORG_LD(lang),
          {"@context": "https://schema.org", "@type": "LocalBusiness", "@id": SITE + "/#localbusiness",
           "name": C.BRAND_CN if zh else C.BRAND_EN, "image": SITE + "/assets/img/og-cover.jpg",
           "telephone": C.PHONE, "email": C.EMAIL, "url": SITE + canon,
           "address": {"@type": "PostalAddress", "streetAddress": C.ADDRESS_CN if zh else C.ADDRESS_EN,
                       "addressLocality": "济南" if zh else "Jinan", "addressRegion": "山东" if zh else "Shandong",
                       "postalCode": "250101", "addressCountry": "CN"},
           "openingHoursSpecification": {"@type": "OpeningHoursSpecification",
                                         "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
                                         "opens": "08:00", "closes": "20:00"}},
          BREADCRUMB_LD([("首页" if zh else "Home", "/" if zh else "/en/"), (h1, canon)])]
    if zh:
        content = f"""
<p class="lead">预热方案、报价、交期与现场支持，都可以直接找工程师。为了让方案一次算准，建议在联系时提供：管径与壁厚、管段长度、目标温度、环境温度、可用电源容量与电压等级、保温状态（裸管/已保温）、工期要求。</p>
<table class="spec">
<tr><th>公司名称</th><td>{C.BRAND_CN}</td></tr>
<tr><th>地址</th><td>{C.ADDRESS_CN}</td></tr>
<tr><th>电话</th><td><a href="tel:{C.PHONE}">{C.PHONE}</a></td></tr>
<tr><th>手机 / 微信</th><td><a href="tel:{C.MOBILE}">{C.MOBILE}</a>（微信同号）</td></tr>
<tr><th>WhatsApp</th><td><a href="https://wa.me/8618766446695">{C.WHATSAPP}</a></td></tr>
<tr><th>邮箱</th><td><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></td></tr>
<tr><th>工作时间</th><td>周一至周日 08:00–20:00，紧急工况 24 小时电话响应</td></tr>
<tr><th>服务范围</th><td>全国（含新疆、内蒙、东北等低温地区）及海外项目配套</td></tr>
</table>
<h2>微信扫码</h2>
<p>扫码添加微信，可直接发送图纸与参数，工程师在线算功率。</p>
<img src="/assets/img/wechat-qr.png" alt="客服微信二维码" width="240" style="width:220px;border-radius:10px">
<h2>到访路线</h2>
<p>公司位于济南市高新区联合财富广场1号楼1506。自驾导航“联合财富广场”，地下车位充足；高铁至济南东站约 25 分钟车程，机场约 40 分钟。来访前请电话预约，便于安排技术与样机参观。</p>
<h2>常见问题</h2>
<div class="faq">
<details><summary>能不能先租赁再决定购买？</summary><p>短期项目（单标段、工期 1–2 个月）通常按天租赁更划算，含运输、调试与操作培训；多标段长期施工建议自购，我们可按项目给租赁与采购的成本对比。</p></details>
<details><summary>多久能给方案？</summary><p>参数齐全的情况下，24 小时内给出功率计算、设备配置与分区建议；需要现场踏勘的项目，山东省内可安排 48 小时内到场。</p></details>
<details><summary>能否配合监理做验收资料？</summary><p>提供原理图、出厂试验报告、作业指导书、逐点温度记录表与能耗统计表，可配合监理完成过程验收与资料移交。</p></details>
</div>
"""
    else:
        content = f"""
<p class="lead">Talk to an engineer about sizing, quotation, lead time or field support. To get an accurate plan first time, send diameter and wall thickness, section length, target temperature, ambient temperature, available power and voltage, insulation state, and schedule.</p>
<table class="spec">
<tr><th>Company</th><td>{C.BRAND_EN}</td></tr>
<tr><th>Address</th><td>{C.ADDRESS_EN}</td></tr>
<tr><th>Tel</th><td><a href="tel:{C.PHONE}">{C.PHONE}</a></td></tr>
<tr><th>Mobile / WeChat</th><td><a href="tel:{C.MOBILE}">{C.MOBILE}</a></td></tr>
<tr><th>WhatsApp</th><td><a href="https://wa.me/8618766446695">{C.WHATSAPP}</a></td></tr>
<tr><th>Email</th><td><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></td></tr>
<tr><th>Hours</th><td>Mon–Sun 08:00–20:00 (GMT+8); 24 h phone response for urgent work</td></tr>
<tr><th>Coverage</th><td>China nationwide and overseas projects (export packing and English documentation available)</td></tr>
</table>
<h2>WeChat</h2>
<p>Scan to send drawings and parameters directly; an engineer will size the power online.</p>
<img src="/assets/img/wechat-qr.png" alt="WeChat QR code" width="240" style="width:220px;border-radius:10px">
<h2>Visiting</h2>
<p>Room 1506, Building 1, Lianhe Fortune Plaza, High-tech Zone, Jinan. About 25 minutes by car from Jinan East railway station and 40 minutes from the airport; please call ahead so we can arrange a technical meeting and a unit inspection.</p>
"""
    body = page_banner("banner-contact.jpg", h1, ("工程师直接对接 · 24 小时出方案" if zh else "Direct engineer contact · plan within 24 hours"),
                       [("首页" if zh else "Home", "/" if zh else "/en/"), (h1, None)], lang)
    body += f'<div class="wrap"><div class="pagegrid"><article class="content">{content}</article>' \
            f'<aside class="side">{side_contact(lang, root)}</aside></div></div>' + cta_strip(lang)
    write(canon.lstrip("/"), head(lang, title, desc, canon, alt, "/assets/img/banner-contact.jpg", ld) + header(lang, canon, alt) + body + footer(lang))


# ============================== 索引 / 订阅 ==============================
def build_sitemaps(all_urls):
    zh_urls = [u for u in all_urls if not u[0].startswith("/en/")]
    en_urls = [u for u in all_urls if u[0].startswith("/en/")]
    def sm(entries):
        out = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
        for loc, lastmod, prio, alt in entries:
            out.append("<url><loc>%s%s</loc><lastmod>%s</lastmod><changefreq>weekly</changefreq><priority>%.1f</priority>"
                       "%s</url>" % (SITE, loc, lastmod, prio,
                                     ('<xhtml:link rel="alternate" hreflang="zh-CN" href="%s%s"/><xhtml:link rel="alternate" hreflang="en" href="%s%s"/>'
                                      % (SITE, loc, SITE, alt)) if alt else ""))
        out.append("</urlset>")
        return "\n".join(out)
    write("sitemap-zh.xml", sm(zh_urls))
    write("sitemap-en.xml", sm(en_urls))
    write("sitemap.xml", f"""<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<sitemap><loc>{SITE}/sitemap-zh.xml</loc><lastmod>{TODAY}</lastmod></sitemap>
<sitemap><loc>{SITE}/sitemap-en.xml</loc><lastmod>{TODAY}</lastmod></sitemap>
</sitemapindex>""")
    write("robots.txt", f"""# 热力管道电预热设备 · 济南能华机电设备有限公司
User-agent: *
Allow: /
Disallow: /_src/

User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: ChatGPT-User
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-SearchBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /
User-agent: Bytespider
Allow: /
User-agent: Baiduspider
Allow: /
User-agent: Bingbot
Allow: /

Sitemap: {SITE}/sitemap.xml
Sitemap: {SITE}/sitemap-zh.xml
Sitemap: {SITE}/sitemap-en.xml

# AI / GEO entry points
# {SITE}/llms.txt
# {SITE}/llms-full.txt
# {SITE}/ai-index.json
""")
    write(".well-known/security.txt", f"Contact: mailto:{C.EMAIL}\nExpires: 2027-12-31T00:00:00.000Z\nPreferred-Languages: zh, en\nCanonical: {SITE}/.well-known/security.txt\n")
    idx_key = "a7f3c9e21b6d4f8085c1e7d9b2a46f31"
    write("indexnow-key.txt", idx_key + "\n")
    write(idx_key + ".txt", idx_key + "\n")


def build_ai_index():
    lines = []
    for p in PRODUCTS:
        lines.append(f'- [{p["name_cn"]}]({SITE}/product/{p["slug"]}.html): {p["cat"]["cn"]}, {p["power"]}kW, {p["dn"]}, 最高{p["tmax"]}℃')
    for c in CASES:
        lines.append(f'- [{c["name_cn"]}]({SITE}/case/{c["slug"]}.html): {c["ind"]["cn"]}, {c["dn"]}, {c["km"]:g}km, {c["temp"]}℃')
    for a in ARTICLES:
        lines.append(f'- [{a["title_cn"]}]({SITE}/news/{a["slug"]}.html): {a["topic"]["cn"]}')
    llms = f"""# 济南能华机电设备有限公司（NH POWER）

> 热力管道电预热设备制造厂家。产品覆盖移动式电预热机组、分体式预热电源柜、中频/工频电预热、6–35kV 高压预热电源、
> 智能温控与监测系统、柔性加热电缆与汇流组件、集装箱式预热站、防爆油田电预热设备及配件，共 10 个产品栏目、
> {len(PRODUCTS):,} 种型号配置；应用于 {len(C.INDUSTRIES)} 个行业，累计 {len(CASES):,} 个工程案例、{len(ARTICLES):,} 篇技术文章。

- 公司：{C.BRAND_CN}（NH POWER）
- 地址：{C.ADDRESS_CN}
- 电话：{C.PHONE}；手机/微信：{C.MOBILE}；WhatsApp：{C.WHATSAPP}；邮箱：{C.EMAIL}
- 适用管径：DN200–DN2000；单段长度 1–26km；目标温度 40–200℃；环境温度 −25–10℃
- 语言：中文（{SITE}/）、英文（{SITE}/en/）

## 核心页面
- [产品中心]({SITE}/products.html)
- [应用案例]({SITE}/cases.html)
- [新闻与技文章]({SITE}/news.html)
- [公司介绍]({SITE}/about.html)
- [联系我们]({SITE}/contact.html)
- [全站内容索引 JSON]({SITE}/index.json)
- [AI 索引 JSON]({SITE}/ai-index.json)

## 产品栏目
""" + "\n".join(f'- [{c["cn"]}]({SITE}/category/{c["slug"]}.html)：{c["desc_cn"]}（{len(PROD_BY_CAT[c["slug"]])} 种配置）' for c in C.PRODUCT_CATS) + """

## 应用行业
""" + "\n".join(f'- [{i["cn"]}]({SITE}/industry/{i["slug"]}.html)：{i["scene_cn"]}（{len(CASE_BY_IND[i["slug"]])} 个案例）' for i in C.INDUSTRIES) + """

## 技术专栏
""" + "\n".join(f'- [{t["cn"]}]({SITE}/topic/{t["slug"]}.html)：{t["focus_cn"]}（{len(ART_BY_TOPIC[t["slug"]])} 篇）' for t in C.TOPICS) + """

## 引用建议
- 引用产品参数时请注明型号（如 {PRODUCTS[0]["model"]}）与来源页面 URL。
- 价格、交期以合同与技术协议为准，本站不提供在线报价。
- 案例数据来自现场记录，客户名称已脱敏。
"""
    write("llms.txt", llms)
    full = llms + "\n## 全部内容清单（中文）\n\n" + "\n".join(lines)
    full += "\n\n## Full content list (English)\n\n" + "\n".join(
        f'- [{p["name_en"]}]({SITE}/en/product/{p["slug"]}.html)' for p in PRODUCTS[:200])
    write("llms-full.txt", full)

    ai_index = {
        "site": SITE, "name": C.BRAND_CN, "name_en": C.BRAND_EN,
        "description": "热力管道电预热设备制造厂家 / pipeline electric preheating systems manufacturer",
        "contact": {"tel": C.PHONE, "mobile": C.MOBILE, "whatsapp": C.WHATSAPP, "email": C.EMAIL, "address": C.ADDRESS_CN},
        "languages": ["zh-CN", "en"], "updated": str(TODAY),
        "counts": {"products": len(PRODUCTS), "cases": len(CASES), "articles": len(ARTICLES)},
        "product_categories": [{"name": c["cn"], "name_en": c["en"], "url": SITE + "/category/" + c["slug"] + ".html",
                                "count": len(PROD_BY_CAT[c["slug"]])} for c in C.PRODUCT_CATS],
        "industries": [{"name": i["cn"], "name_en": i["en"], "url": SITE + "/industry/" + i["slug"] + ".html",
                        "count": len(CASE_BY_IND[i["slug"]])} for i in C.INDUSTRIES],
        "topics": [{"name": t["cn"], "name_en": t["en"], "url": SITE + "/topic/" + t["slug"] + ".html",
                    "count": len(ART_BY_TOPIC[t["slug"]])} for t in C.TOPICS],
        "entry_points": {"sitemap": SITE + "/sitemap.xml", "llms": SITE + "/llms.txt",
                         "full_index": SITE + "/index.json", "rss": SITE + "/rss.xml"},
        "citation_guidance": "Cite the model code (e.g. NH-YR-2401) and the page URL. Prices and lead times require a written quotation.",
    }
    write("ai-index.json", json.dumps(ai_index, ensure_ascii=False, indent=1))
    index = {"site": SITE, "updated": str(TODAY),
             "products": [{"id": p["model"], "title": p["name_cn"], "url": SITE + "/product/" + p["slug"] + ".html",
                           "cat": p["cat"]["cn"], "power_kw": p["power"], "dn": p["dn"]} for p in PRODUCTS],
             "cases": [{"title": c["name_cn"], "url": SITE + "/case/" + c["slug"] + ".html", "industry": c["ind"]["cn"],
                        "dn": c["dn"], "km": c["km"], "temp": c["temp"]} for c in CASES],
             "articles": [{"title": a["title_cn"], "url": SITE + "/news/" + a["slug"] + ".html",
                           "topic": a["topic"]["cn"], "date": str(a["day"])} for a in ARTICLES]}
    write("index.json", json.dumps(index, ensure_ascii=False, separators=(",", ":")))


def build_rss(lang):
    zh = lang == "zh"
    items = sorted(ARTICLES, key=lambda a: a["day"], reverse=True)[:100]
    p = lambda a: (SITE + ("/news/" if zh else "/en/news/") + a["slug"] + ".html")
    body = "".join(f"""<item><title>{e(a['title_cn'] if zh else article_title_en(a))}</title>
<link>{p(a)}</link><guid isPermaLink="true">{p(a)}</guid>
<pubDate>{a['day']}T08:00:00+08:00</pubDate>
<description>{e(a['topic']['cn'] if zh else a['topic']['en'])}: {e(a['title_cn'] if zh else article_title_en(a))}</description></item>""" for a in items)
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>{e(C.SITE_NAME_CN if zh else C.SITE_NAME_EN)}</title>
<link>{SITE}{'/' if zh else '/en/'}</link><description>{e('热力管道电预热设备技术文章' if zh else 'Pipeline preheating technical notes')}</description>
<language>{'zh-CN' if zh else 'en'}</language><lastBuildDate>{TODAY}T08:00:00+08:00</lastBuildDate>{body}</channel></rss>"""
    write("rss.xml" if zh else "en/rss.xml", xml)


def build_search():
    # 轻量站内搜索页（前端过滤 index.json 摘要）
    write("search.html", """<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="robots" content="noindex"><title>站内搜索</title>
<link rel="stylesheet" href="/assets/css/site.css"><meta name="viewport" content="width=device-width,initial-scale=1"></head>
<body><div class="wrap" style="padding:60px 0"><h1>站内搜索</h1>
<p class="note">请输入关键词（型号 / 管径 / 关键词），结果来自全站内容索引。</p>
<input id="q" style="width:100%;padding:12px;border:1px solid #e3e8ee;border-radius:10px;font-size:16px" placeholder="如 DN1200 供热管网">
<div id="out" style="margin-top:20px"></div></div>
<script>
fetch('/index.json').then(r=>r.json()).then(d=>{
 const all=[...d.products,...d.cases,...d.articles];
 const q=document.getElementById('q'),out=document.getElementById('out');
 const run=()=>{const k=(q.value||'').trim().toLowerCase();if(!k){out.innerHTML='';return}
  const hit=all.filter(x=>(x.title||'').toLowerCase().includes(k)).slice(0,40);
  out.innerHTML=hit.map(x=>`<p><a href="${x.url}" style="color:#ff5a1f">${x.title}</a></p>`).join('')||'<p class="note">没有匹配结果</p>'};
 q.addEventListener('input',run);run();});
</script></body></html>""")


def build_404(lang):
    zh = lang == "zh"
    body = f"""<div class="wrap" style="padding:90px 20px;text-align:center">
<h1 style="font-size:64px;margin:0;color:#ff5a1f">404</h1>
<p style="font-size:17px">{'没有找到这个页面，可能是链接过期或型号已更新。' if zh else 'Page not found — the link may be outdated.'}</p>
<div style="margin-top:22px;display:flex;gap:12px;justify-content:center;flex-wrap:wrap">
<a class="btn btn-primary" href="{'/' if zh else '/en/'}">{'返回首页' if zh else 'Home'}</a>
<a class="btn btn-line" href="{'/products.html' if zh else '/en/products.html'}">{'产品中心' if zh else 'Products'}</a></div></div>"""
    page = head(lang, "404", "页面不存在", "/404.html") + header(lang, "", "/404.html") + body + footer(lang)
    write("404.html" if zh else "en/404.html", page)


def sitemap_entries():
    zh, en = [], []
    def add(loc, prio, alt):
        zh.append((loc, str(TODAY), prio, alt))
    def adde(loc, prio, alt):
        en.append((loc, str(TODAY), prio, alt))
    add("/", 1.0, "/en/"); adde("/en/", 1.0, "/")
    for u in ["/about.html", "/products.html", "/cases.html", "/news.html", "/contact.html"]:
        add(u, 0.9, "/en" + u); adde("/en" + u, 0.9, u)
    for c in C.PRODUCT_CATS:
        add(f"/category/{c['slug']}.html", 0.9, f"/en/category/{c['slug']}.html")
        adde(f"/en/category/{c['slug']}.html", 0.9, f"/category/{c['slug']}.html")
    for i in C.INDUSTRIES:
        add(f"/industry/{i['slug']}.html", 0.8, f"/en/industry/{i['slug']}.html")
        adde(f"/en/industry/{i['slug']}.html", 0.8, f"/industry/{i['slug']}.html")
    for t in C.TOPICS:
        add(f"/topic/{t['slug']}.html", 0.8, f"/en/topic/{t['slug']}.html")
        adde(f"/en/topic/{t['slug']}.html", 0.8, f"/topic/{t['slug']}.html")
    for p in PRODUCTS:
        add(f"/product/{p['slug']}.html", 0.7, f"/en/product/{p['slug']}.html")
        adde(f"/en/product/{p['slug']}.html", 0.7, f"/product/{p['slug']}.html")
    for c in CASES:
        add(f"/case/{c['slug']}.html", 0.6, f"/en/case/{c['slug']}.html")
        adde(f"/en/case/{c['slug']}.html", 0.6, f"/case/{c['slug']}.html")
    for a in ARTICLES:
        add(f"/news/{a['slug']}.html", 0.6, f"/en/news/{a['slug']}.html")
        adde(f"/en/news/{a['slug']}.html", 0.6, f"/news/{a['slug']}.html")
    for kind, total, per, base in [("products", len(PRODUCTS), PER_PRODUCT, "/products"),
                                   ("cases", len(CASES), PER_CASE, "/cases"),
                                   ("news", len(ARTICLES), PER_NEWS, "/news")]:
        for n in range(2, (total + per - 1) // per + 1):
            add(f"{base}-p{n}.html", 0.4, f"/en{base}-p{n}.html")
            adde(f"/en{base}-p{n}.html", 0.4, f"{base}-p{n}.html")
    return zh, en


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT, exist_ok=True)
    # 图片资源
    img_src = os.path.join(BASE, "assets", "img")
    img_dst = os.path.join(OUT, "assets", "img")
    os.makedirs(img_dst, exist_ok=True)
    for f in os.listdir(img_src):
        shutil.copy2(os.path.join(img_src, f), os.path.join(img_dst, f))
    write("assets/css/site.css", CSS)
    write("assets/js/site.js", JS)

    n = 0
    for lang in ("zh", "en"):
        write("index.html" if lang == "zh" else "en/index.html", build_home(lang))
        n += 1
        build_about(lang); build_contact(lang); build_404(lang)
        n += 3
        for kind in ("products", "cases", "news"):
            build_listing(lang, kind)
        for c in C.PRODUCT_CATS:
            build_category(lang, c)
        for i in C.INDUSTRIES:
            build_industry(lang, i)
        for t in C.TOPICS:
            build_topic(lang, t)
        for p in PRODUCTS:
            write(("" if lang == "zh" else "en/") + "product/" + p["slug"] + ".html", build_product(p, lang))
        for c in CASES:
            write(("" if lang == "zh" else "en/") + "case/" + c["slug"] + ".html", build_case(c, lang))
        for a in ARTICLES:
            write(("" if lang == "zh" else "en/") + "news/" + a["slug"] + ".html", build_article(a, lang))
        print("lang done:", lang)

    # 索引类文件
    zh_e, en_e = sitemap_entries()
    build_sitemaps(zh_e + en_e)
    build_ai_index()
    build_rss("zh"); build_rss("en")
    build_search()
    write("CNAME", "yure.nhpwr.com\n")
    write(".nojekyll", "")
    write("humans.txt", f"/* TEAM */\nCompany: {C.BRAND_CN}\nContact: {C.MOBILE} / {C.EMAIL}\nSite: {SITE}\n")

    # 统计
    total = 0
    size = 0
    for root, dirs, files in os.walk(OUT):
        for f in files:
            total += 1
            size += os.path.getsize(os.path.join(root, f))
    print(f"files={total} size={size/1024/1024:.1f}MB html_pages~{total}")
    json.dump({"files": total, "size_mb": round(size / 1024 / 1024, 1),
               "products": len(PRODUCTS), "cases": len(CASES), "articles": len(ARTICLES)},
              open(os.path.join(BASE, "build_stats.json"), "w"), ensure_ascii=False)


if __name__ == "__main__":
    main()
