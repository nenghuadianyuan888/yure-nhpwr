#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""每日新闻增量生成器（内容工厂日更线）

用法：
    python3 daily_news.py --count 10            # 为「今天」生成 10 篇（已生成则跳过）
    python3 daily_news.py --count 10 --date 2026-12-27
    python3 daily_news.py --list                # 查看台账

台账：同目录 daily_news.json（追加写入，idempotent：同一天重复执行不会重复生成）
新文章由 build.py 读取后置顶在新闻中心第一页，并自动进入 sitemap / RSS / llms / ai-index。
"""
import json, os, sys, argparse
from datetime import date, datetime

import content as C

BASE = os.path.dirname(os.path.abspath(__file__))
LEDGER = os.path.join(BASE, "daily_news.json")

# 日更新闻专用角度池（与固定 1000 篇技术文章的角度池区分，避免标题撞车）
NEWS_ANGLE = [
    ("市政供热主干线投运", "municipal heat-supply trunk commissioning", "一次网主干线整体预热与水力平衡"),
    ("长输管线冬季抢工期", "winter schedule recovery on long-distance lines", "低温大风环境下压缩预热窗口"),
    ("园区蒸汽管网改造", "steam network retrofit in industrial parks", "老旧管网更换后分段复温"),
    ("电厂机组检修后复温", "post-outage reheating at power plants", "检修停运后快速恢复设计温度"),
    ("化工装置停车检修", "chemical plant shutdown turnaround", "易燃易爆区域防爆预热作业"),
    ("跨河穿越段预热", "river-crossing section preheating", "定向钻穿越段布缆与绝缘控制"),
    ("管廊受限空间施工", "confined utility gallery work", "低电压短分段与分布式测温"),
    ("集中供热二次网调试", "secondary network commissioning", "换热站侧升温与用户端平衡"),
    ("高地下水位沟槽作业", "high-groundwater trench work", "沟内积水条件下的绝缘与漏电保护"),
    ("多标段并行抢节点", "multi-section parallel delivery", "一套电源在多个作业面轮换"),
]

TITLE_TPL_CN = [
    "{city}{angle}：{dn}管道{km}km预热到{temp}℃的{kw}实录",
    "{prov}{city}{angle}项目{kw}落地：{dn}×{km}km、{hours}h 升温",
    "{dn}管道{km}km、{temp}℃预热——{city}{angle}中的{kw}要点",
    "{kw}怎么落地？{city}{angle}{dn}管线{temp}℃实测复盘",
    "{city}{angle}：{power}kW 电预热机组投运，{kw}全流程复盘",
    "{prov}{angle}：{dn}管道{km}km 电预热{kw}方案与现场数据",
    "{angle}现场：{dn}管道{temp}℃预热，{kw}关键控制点拆解",
    "{kw}案例｜{city}{angle}，{dn}管段{hours}h 升至{temp}℃",
]

TITLE_TPL_EN = [
    "{topic_en} — {angle_en} on a {dn} line ({km} km, {temp}°C)",
    "{dn} pipeline preheated to {temp}°C in {hours} h: {angle_en}",
    "{power} kW preheating unit commissioned for {angle_en} ({dn}, {km} km)",
]


def load():
    if not os.path.exists(LEDGER):
        return []
    with open(LEDGER, "r", encoding="utf-8") as f:
        return json.load(f)


def save(items):
    with open(LEDGER, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=1)


def already(ds):
    return [x for x in load() if x["day"] == ds]


def make_one(ds, i):
    r = C.rng("daily-news", ds, i)
    topic = C.TOPICS[(C.seed_of("dtop", ds) + i * 3) % len(C.TOPICS)]
    angle_cn, angle_en, angle_detail = NEWS_ANGLE[(C.seed_of("dang", ds) + i) % len(NEWS_ANGLE)]
    prov_cn, prov_en, cities = C.PROVINCES[(C.seed_of("dprov", ds) + i) % len(C.PROVINCES)]
    city_cn = C.pick(r, cities)
    dn = C.pick(r, C.PIPE_SIZES[3:])
    km = round(r.uniform(1.8, 26.0), 1)
    temp = C.pick(r, [50, 55, 60, 65, 70, 75, 80, 90])
    amb = C.pick(r, [-22, -18, -15, -10, -5, 0, 5, 10])
    power = C.pick(r, [200, 315, 400, 500, 630, 800, 1000, 1250, 1600])
    hours = C.pick(r, [18, 24, 30, 36, 42, 48, 60])
    loss = round(r.uniform(40, 95), 1)
    kw = topic["kw"][i % len(topic["kw"])]
    kwhm = int(power * hours / (km * 1000) * r.uniform(0.85, 1.15)) or 45
    day = datetime.strptime(ds, "%Y-%m-%d").date()
    seq = len([x for x in load() if x["day"] <= ds]) + 1
    tpl = TITLE_TPL_CN[(C.seed_of("dtpl", ds) + i) % len(TITLE_TPL_CN)]
    title = tpl.format(city=city_cn, prov=prov_cn, angle=angle_cn, dn=dn, dn2=dn, km=f"{km:g}",
                       temp=temp, kw=kw, hours=hours, power=power, kwhm=kwhm)
    return dict(
        id=900000 + seq, slug=f"daily-{day.strftime('%Y%m%d')}-{i + 1:02d}",
        topic_slug=topic["slug"], kw=kw, title_cn=title,
        title_en=TITLE_TPL_EN[i % len(TITLE_TPL_EN)].format(
            topic_en=topic["en"], angle_en=angle_en, dn=dn, km=f"{km:g}", temp=temp,
            hours=hours, power=power),
        angle_cn=angle_cn, angle_en=angle_en, angle_detail=angle_detail,
        dn=dn, km=km, temp=temp, amb=amb, power=power, hours=hours, loss=loss,
        city=city_cn, prov=prov_cn, day=ds, img=f"scene-{(C.seed_of('dimg', ds, i) % 12) + 1:02d}.webp",
    )


def load_articles():
    """供 build.py 调用：返回可直接渲染的文章 dict 列表（按日期倒序，最新在最前）"""
    items = load()
    tmp = {t["slug"]: t for t in C.TOPICS}
    out = []
    for x in items:
        a = dict(x)
        a["topic"] = tmp[x["topic_slug"]]
        a["day"] = datetime.strptime(x["day"], "%Y-%m-%d").date()
        a.pop("topic_slug", None)
        a.pop("title_en", None)
        out.append(a)
    out.sort(key=lambda a: (a["day"], a["id"]), reverse=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=10)
    ap.add_argument("--date", default=date.today().isoformat())
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()
    if args.list:
        rows = load()
        print("共 %d 篇日更文章" % len(rows))
        for x in rows[-20:]:
            print(x["day"], x["slug"], x["title_cn"])
        return
    if already(args.date):
        print("%s 已有 %d 篇，跳过生成" % (args.date, len(already(args.date))))
        return
    items = load()
    new = [make_one(args.date, i) for i in range(args.count)]
    items.extend(new)
    items.sort(key=lambda x: (x["day"], x["id"]))
    save(items)
    print("%s 新增 %d 篇，台账共 %d 篇" % (args.date, len(new), len(items)))
    for x in new:
        print(" + /news/%s.html  %s" % (x["slug"], x["title_cn"]))


if __name__ == "__main__":
    main()
