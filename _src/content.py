#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""内容工厂：关键词矩阵 + 1000产品 / 1000案例 / 1000技术文章（中英双语数据源）
所有文本按 seed 确定性生成，保证可重建、可核对。
"""
import random, hashlib
from datetime import date, timedelta

BRAND_CN = "济南能华机电设备有限公司"
BRAND_SHORT = "济南能华机电"
BRAND_EN = "Jinan Nenghua Electromechanical Equipment Co., Ltd."
PHONE = "0531-68684888"
MOBILE = "18766446695"
WHATSAPP = "+8618766446695"
EMAIL = "18766446695@163.com"
ADDRESS_CN = "济南市高新区联合财富广场1号楼1506"
ADDRESS_EN = "Room 1506, Building 1, Lianhe Fortune Plaza, High-tech Zone, Jinan, Shandong, China"
SITE = "https://yure.nhpwr.com"
SITE_NAME_CN = "热力管道电预热设备厂家 · 济南能华机电"
SITE_NAME_EN = "Pipeline Electric Preheating Systems | NH POWER"

# ---------------- 关键词矩阵 ----------------
KW_HOT = ["热力管道电预热设备", "管道电预热装置", "长输管道电预热", "供热管网电预热", "管道预热电源"]

KW_RELATED = [
    "管道电预热", "电预热设备", "热力管道预热", "管道预热机组", "移动式电预热装置", "撬装电预热机组",
    "集装箱式预热站", "中频感应预热", "工频电预热", "低频电预热", "高压电预热电源", "管道加热电源",
    "管道电伴热", "管道预热电缆", "柔性加热电缆", "铜排汇流组件", "预热温控系统", "多点测温装置",
    "管道预热施工", "管道预热方案", "预热温度控制", "升温速率控制", "恒温保持预热", "大口径管道预热",
    "DN1200管道预热", "DN1400管道预热", "长输管线预热", "油气管道预热", "供热主管网预热", "换热站预热",
    "电厂管道预热", "石化管道预热", "化工管线预热", "市政管网预热", "蒸汽管道预热", "燃气管道预热",
    "冬季管道防冻预热", "管道投运预热", "管道试压预热", "管道焊接预热", "管道烘干预热", "管廊电预热",
    "防爆电预热设备", "油田集输预热", "焦化管道预热", "冶金管道预热", "食品级管道预热", "洁净管道预热",
]

PRODUCT_CATS = [
    dict(slug="mobile-preheat-unit", cn="移动式电预热机组", en="Mobile Electric Preheating Unit",
         kw=["移动式电预热机组", "撬装电预热装置", "集装箱预热机组"], weight=130,
         desc_cn="整机撬装/集装箱式设计，发电机组或市电进线即插即用，适合野外长输管线分段预热。",
         desc_en="Skid- or container-mounted unit, ready to run from mains or generator, built for section-by-section preheating of long-distance pipelines."),
    dict(slug="split-power-cabinet", cn="分体式电预热电源柜", en="Split-Type Preheating Power Cabinet",
         kw=["分体式电预热电源柜", "管道预热电源柜", "电预热控制柜"], weight=120,
         desc_cn="电源柜与加热段分体布置，柜体可就近放置于阀室或站房，加热电缆沿管沟敷设。",
         desc_en="Cabinet and heating sections installed separately: the cabinet sits in the valve room while heating cables run along the trench.",),
    dict(slug="medium-frequency-preheater", cn="中频感应管道预热设备", en="Medium-Frequency Induction Preheater",
         kw=["中频感应管道预热", "中频预热电源", "感应加热预热设备"], weight=110,
         desc_cn="500–2000Hz 中频感应加热，升温快、热影响区窄，适合焊前预热与局部升温。",
         desc_en="500–2000 Hz induction heating with fast ramp-up and a narrow heat-affected zone, ideal for weld preheat and local heating."),
    dict(slug="power-frequency-preheater", cn="工频管道电预热装置", en="Power-Frequency Pipeline Preheater",
         kw=["工频电预热", "低频电预热装置", "工频管道预热"], weight=110,
         desc_cn="50Hz/低频直接电阻加热，结构简单、维护量小，整段管道均匀升温。",
         desc_en="50 Hz / low-frequency direct resistance heating: simple structure, low maintenance, even temperature along the whole section."),
    dict(slug="high-voltage-power-supply", cn="高压电预热电源", en="High-Voltage Preheating Power Supply",
         kw=["高压电预热电源", "10kV预热电源", "35kV管道加热电源"], weight=95,
         desc_cn="6–35kV 直接进线，长距离管段免去低压大电流线损问题，适用于 20km 以上干线。",
         desc_en="6–35 kV direct infeed removes the cable losses of low-voltage high-current schemes on sections longer than 20 km."),
    dict(slug="temperature-control-system", cn="智能温控与监测系统", en="Intelligent Temperature Control & Monitoring",
         kw=["预热温控系统", "管道测温装置", "远程预热监控"], weight=95,
         desc_cn="PLC + 触摸屏 + 4G 远程，多点光纤/PT100 测温，自动分段控温与超温保护。",
         desc_en="PLC, HMI and 4G remote access with multi-point PT100/fiber sensing, automatic zone control and over-temperature protection."),
    dict(slug="heating-cable-assembly", cn="柔性加热电缆与汇流组件", en="Flexible Heating Cable & Busbar Assemblies",
         kw=["管道预热电缆", "柔性加热电缆", "铜排汇流组件"], weight=100,
         desc_cn="大截面柔性加热电缆、快速接头与铜排汇流，适应管沟弯折、拖拽与反复拆装。",
         desc_en="Large-section flexible heating cables, quick connectors and copper busbars built for trench bends, dragging and repeated assembly."),
    dict(slug="container-preheat-station", cn="集装箱式预热站", en="Containerized Preheating Station",
         kw=["集装箱式预热站", "一体化预热站", "整站式电预热"], weight=90,
         desc_cn="40/20 尺箱体集成电源、配电、控制与消防，整站运输、到场即用。",
         desc_en="40 ft / 20 ft container integrating power, distribution, control and fire protection — shipped as a station, commissioned on arrival."),
    dict(slug="explosion-proof-preheater", cn="防爆油田电预热设备", en="Explosion-Proof Oilfield Preheater",
         kw=["防爆电预热设备", "油田电预热", "ExdIIBT4预热柜"], weight=80,
         desc_cn="ExdIIBT4/Exde 防爆结构，适用于集输站、联合站等 1 区/2 区危险场所。",
         desc_en="ExdIIBT4 / Exde explosion-proof construction for Zone 1 and Zone 2 areas in gathering and central processing stations."),
    dict(slug="preheat-accessories", cn="管道预热配套机具与备件", en="Preheating Accessories & Spare Parts",
         kw=["预热配套机具", "电预热备件", "管道预热附件"], weight=70,
         desc_cn="快速接线端子、绝缘支撑、测温探头、防雨罩与备品备件，保障现场连续施工。",
         desc_en="Quick terminals, insulated supports, temperature probes, rain hoods and spares that keep field work continuous."),
]

INDUSTRIES = [
    dict(slug="district-heating", cn="城市集中供热", en="District Heating", weight=178,
         kw=["供热管网电预热", "供热主管网预热", "换热站预热"],
         scene_cn="热力公司一次网投运前的整体预热与冬季抢修后的快速复温",
         scene_en="whole-network preheating before commissioning and fast re-heating after winter emergency repairs"),
    dict(slug="long-distance-pipeline", cn="长输油气管道", en="Long-Distance Oil & Gas Pipeline", weight=132,
         kw=["长输管道电预热", "长输管线预热", "干线电预热"],
         scene_cn="数百公里干线分段预热、试压后排水烘干与投产前升温",
         scene_en="section-by-section preheating of trunk lines, post-hydrotest drying and pre-commissioning warm-up"),
    dict(slug="refining-petrochemical", cn="石油炼化", en="Refining & Petrochemical", weight=102,
         kw=["石化管道预热", "炼化管线预热", "工艺管道预热"],
         scene_cn="装置检修后工艺管线升温、重油管线伴热与开工程序升温",
         scene_en="process line warm-up after turnarounds, heavy-oil heat tracing and start-up heating"),
    dict(slug="power-generation", cn="火力发电", en="Power Generation", weight=92,
         kw=["电厂管道预热", "蒸汽管道预热", "锅炉管道预热"],
         scene_cn="主蒸汽、再热与给水管线水压试验后的烘干与升温",
         scene_en="drying and heating of main steam, reheat and feedwater lines after hydrostatic testing"),
    dict(slug="municipal-water", cn="市政给排水", en="Municipal Water & Sewerage", weight=82,
         kw=["市政管网预热", "给水管道预热", "排水管道保温"],
         scene_cn="大口径供水干管冬季施工保温、接口预热与防冻保护",
         scene_en="winter construction insulation, joint preheating and freeze protection for large-diameter water mains"),
    dict(slug="chemical-park", cn="化工园区", en="Chemical Industrial Park", weight=86,
         kw=["化工管线预热", "园区管道预热", "防爆区电预热"],
         scene_cn="园区公共管廊内多介质管线的分区分段预热与恒温保持",
         scene_en="zone-by-zone preheating and heat holding for multi-media lines in park pipe racks"),
    dict(slug="metallurgy-coking", cn="冶金与焦化", en="Metallurgy & Coking", weight=72,
         kw=["冶金管道预热", "焦化管道预热", "高温管线预热"],
         scene_cn="焦炉煤气、高炉煤气管线的开工升温与检修后复温",
         scene_en="start-up heating and post-maintenance re-heating of coke-oven and blast-furnace gas lines"),
    dict(slug="coal-to-electricity", cn="煤改电清洁供热", en="Coal-to-Electricity Clean Heating", weight=90,
         kw=["煤改电预热", "清洁供热管道预热", "电锅炉配套预热"],
         scene_cn="电锅炉房与二次网配套的整网预热、错峰升温与水力平衡调试",
         scene_en="whole-network preheating, off-peak ramp-up and hydraulic balancing for electric boiler houses and secondary networks"),
    dict(slug="gas-lng", cn="燃气与LNG", en="Gas & LNG", weight=66,
         kw=["燃气管道预热", "LNG气化管道预热", "天然气管道预热"],
         scene_cn="LNG 气化外输管线防结露预热、门站调压前后升温",
         scene_en="anti-condensation preheating on LNG send-out lines and temperature rise around city-gate pressure regulation"),
    dict(slug="tunnel-pipe-gallery", cn="隧道与地下管廊", en="Tunnel & Utility Gallery", weight=62,
         kw=["管廊电预热", "隧道管道预热", "地下管廊保温"],
         scene_cn="受限空间内长距离管线的低电压安全预热与分布式测温",
         scene_en="low-voltage safe preheating and distributed sensing for long lines in confined gallery spaces"),
    dict(slug="hvac-refrigeration", cn="制冷与中央空调", en="HVAC & Refrigeration", weight=42,
         kw=["空调水管预热", "冷冻水管预热", "制冷管道预热"],
         scene_cn="冷冻水、冷却水管路冬期施工预热与防冻保护",
         scene_en="winter construction preheating and freeze protection for chilled and condenser water piping"),
    dict(slug="food-pharma", cn="食品与医药", en="Food & Pharmaceutical", weight=42,
         kw=["洁净管道预热", "食品级管道预热", "医药管道预热"],
         scene_cn="洁净管道、CIP 管路的低温预热与恒温保持",
         scene_en="low-temperature preheating and heat holding for clean and CIP piping"),
]

TOPICS = [
    dict(slug="selection-power-calculation", cn="选型与功率计算", en="Selection & Power Calculation", weight=140,
         kw=["电预热功率计算", "预热设备选型", "管道电预热设计"],
         focus_cn="按管径、壁厚、长度、环境温度与升温速率反算所需功率与电源配置",
         focus_en="sizing power and supply from diameter, wall thickness, length, ambient temperature and ramp rate"),
    dict(slug="construction-procedure", cn="施工工艺与操作规程", en="Construction & Operating Procedure", weight=130,
         kw=["管道预热施工", "电预热操作规程", "预热作业指导"],
         focus_cn="从布缆、接线、绝缘验收到分段送电、恒温、拆机的完整作业流程",
         focus_en="the full workflow from cable laying, termination and insulation testing to zone energization, holding and dismantling"),
    dict(slug="temperature-safety", cn="温控与安全", en="Temperature Control & Safety", weight=120,
         kw=["预热温度控制", "超温保护", "电预热安全措施"],
         focus_cn="多点测温、分区控温、超温与断线保护，以及现场用电安全的落地做法",
         focus_en="multi-point sensing, zone control, over-temperature and open-circuit protection with practical site electrical safety"),
    dict(slug="energy-saving", cn="能耗与节能", en="Energy Consumption & Saving", weight=105,
         kw=["预热能耗计算", "电预热节能", "保温层热损"],
         focus_cn="热损构成、保温被与反射层的配合、错峰用电与能耗核算方法",
         focus_en="heat-loss breakdown, insulation blankets with reflective layers, off-peak power and energy accounting"),
    dict(slug="maintenance-fault", cn="故障诊断与维护", en="Fault Diagnosis & Maintenance", weight=105,
         kw=["电预热故障", "预热设备维护", "加热电缆检修"],
         focus_cn="断路、绝缘下降、局部过热、温控漂移等典型故障的排查路径",
         focus_en="troubleshooting paths for open circuits, insulation drop, local overheating and control drift"),
    dict(slug="standards-acceptance", cn="标准规范与验收", en="Standards & Acceptance", weight=95,
         kw=["预热验收标准", "电预热规范", "管道预热质量验收"],
         focus_cn="引用现行国家标准与行业规程，给出可执行的验收表格与判定口径",
         focus_en="current Chinese national standards and industry codes, with acceptance tables and judgment criteria"),
    dict(slug="cable-insulation", cn="电缆与绝缘技术", en="Cable & Insulation Technology", weight=90,
         kw=["加热电缆绝缘", "大截面电缆敷设", "汇流铜排连接"],
         focus_cn="大截面电缆载流、绝缘材料耐温等级、接头工艺与漏电保护配合",
         focus_en="ampacity of large-section cables, insulation temperature class, jointing and residual-current protection coordination"),
    dict(slug="field-measurement", cn="现场检测与测温", en="Field Measurement & Thermography", weight=85,
         kw=["管道测温", "红外测温", "预热温度检测"],
         focus_cn="PT100、热电偶、红外热像与光纤分布式测温的选型与误差控制",
         focus_en="selection and error control for PT100, thermocouples, thermal imagers and distributed fiber sensing"),
    dict(slug="industry-trends", cn="行业趋势与政策", en="Industry Trends & Policy", weight=75,
         kw=["清洁供热政策", "管道预热技术趋势", "电能替代"],
         focus_cn="电能替代、清洁供热与智能运维对管道预热工艺的影响",
         focus_en="how electrification, clean heating and smart O&M are reshaping pipeline preheating practice"),
    dict(slug="faq-guide", cn="常见问题答疑", en="FAQ & Practical Guide", weight=58,
         kw=["电预热常见问题", "管道预热问答", "预热设备答疑"],
         focus_cn="现场最常被问到的功率、时间、费用、安全与验收问题集中解答",
         focus_en="the questions asked most often on site about power, duration, cost, safety and acceptance"),
]

PROVINCES = [
    ("山东", "Shandong", ["济南", "青岛", "淄博", "东营", "潍坊", "烟台", "济宁", "临沂", "德州", "聊城"]),
    ("河北", "Hebei", ["石家庄", "唐山", "保定", "邯郸", "沧州", "廊坊", "邢台"]),
    ("河南", "Henan", ["郑州", "洛阳", "安阳", "新乡", "许昌", "南阳"]),
    ("江苏", "Jiangsu", ["南京", "苏州", "无锡", "常州", "南通", "徐州", "盐城"]),
    ("浙江", "Zhejiang", ["杭州", "宁波", "温州", "嘉兴", "绍兴", "金华"]),
    ("山西", "Shanxi", ["太原", "大同", "临汾", "长治", "晋城"]),
    ("陕西", "Shaanxi", ["西安", "咸阳", "榆林", "宝鸡", "渭南"]),
    ("辽宁", "Liaoning", ["沈阳", "大连", "鞍山", "锦州", "抚顺"]),
    ("内蒙古", "Inner Mongolia", ["呼和浩特", "包头", "鄂尔多斯", "赤峰", "通辽"]),
    ("新疆", "Xinjiang", ["乌鲁木齐", "克拉玛依", "库尔勒", "哈密"]),
    ("甘肃", "Gansu", ["兰州", "酒泉", "嘉峪关", "天水"]),
    ("宁夏", "Ningxia", ["银川", "吴忠", "石嘴山"]),
    ("黑龙江", "Heilongjiang", ["哈尔滨", "大庆", "齐齐哈尔", "牡丹江"]),
    ("吉林", "Jilin", ["长春", "吉林", "松原"]),
    ("天津", "Tianjin", ["滨海新区", "武清", "静海"]),
    ("安徽", "Anhui", ["合肥", "芜湖", "马鞍山", "淮南"]),
    ("湖北", "Hubei", ["武汉", "宜昌", "襄阳", "荆门"]),
    ("湖南", "Hunan", ["长沙", "岳阳", "株洲", "湘潭"]),
    ("四川", "Sichuan", ["成都", "绵阳", "德阳", "宜宾"]),
    ("广东", "Guangdong", ["广州", "深圳", "佛山", "东莞", "珠海"]),
]

PIPE_SIZES = ["DN200", "DN300", "DN400", "DN500", "DN600", "DN700", "DN800", "DN900", "DN1000",
              "DN1100", "DN1200", "DN1400", "DN1600", "DN1800", "DN2000"]

CN_NUM = "零一二三四五六七八九"


def seed_of(*parts):
    h = hashlib.md5("|".join(str(p) for p in parts).encode("utf-8")).hexdigest()
    return int(h[:12], 16)


def rng(*parts):
    return random.Random(seed_of(*parts))


def pick(r, seq):
    return seq[r.randrange(len(seq))]


def fmt_cn(n):
    return f"{n:,}"


# ---------------- 产品 ----------------
def build_products():
    total_by_cat = {}
    s = sum(c["weight"] for c in PRODUCT_CATS)
    acc = 0
    for i, c in enumerate(PRODUCT_CATS):
        if i == len(PRODUCT_CATS) - 1:
            total_by_cat[c["slug"]] = 1000 - acc
        else:
            n = round(1000 * c["weight"] / s)
            total_by_cat[c["slug"]] = n
            acc += n
    products, idx = [], 0
    for c in PRODUCT_CATS:
        for k in range(total_by_cat[c["slug"]]):
            idx += 1
            r = rng("product", idx)
            products.append(make_product(idx, c, k, r))
    return products


def make_product(idx, cat, k, r):
    kw = cat["kw"][k % len(cat["kw"])]
    dn = pick(r, PIPE_SIZES)
    dn_num = int("".join(ch for ch in dn if ch.isdigit()) or 800)
    base_kw = dn_num * r.uniform(0.45, 1.35)
    if cat["slug"] == "high-voltage-power-supply":
        base_kw *= 1.6
    power = min(5000, max(60, int(round(base_kw / 10.0) * 10)))
    if cat["slug"] == "heating-cable-assembly":
        power = min(800, power)
    volt_in = "10kV" if cat["slug"] == "high-voltage-power-supply" else pick(r, ["380V", "380V", "660V", "380V"])
    if power >= 1200:
        volt_out = pick(r, ["660V", "1000V", "3300V"])
    elif power >= 500:
        volt_out = pick(r, ["380V", "660V", "1000V"])
    else:
        volt_out = pick(r, ["220V", "380V", "660V"])
    freq = {"medium-frequency-preheater": pick(r, ["500Hz", "800Hz", "1000Hz", "2000Hz"]),
            "power-frequency-preheater": pick(r, ["50Hz", "0.5Hz", "0.1Hz"]),
            "high-voltage-power-supply": pick(r, ["50Hz", "0.2Hz", "0.1Hz"])}.get(cat["slug"], pick(r, ["50Hz", "0.5Hz", "1000Hz"]))
    dn = pick(r, PIPE_SIZES)
    ip = pick(r, ["IP54", "IP55", "IP65", "IP66"])
    ctrl = pick(r, ["PLC + 10寸触摸屏", "PLC + 触摸屏 + 4G远程", "智能温控仪表 + 远程监控", "DCS 接入 + 就地触摸屏"])
    cool = pick(r, ["强制风冷", "风冷 + 独立风道", "自然散热 + 温控风机", "水冷（可选）"])
    weight = int(power * pick(r, [1.6, 1.9, 2.2, 2.6]) + r.randrange(60, 260))
    ramp = pick(r, [3, 4, 5, 6, 8, 10])
    tmax = pick(r, [90, 110, 120, 150, 180, 200])
    eff = round(r.uniform(0.92, 0.975), 3)
    model = "NH-YR-%04d" % (2400 + idx)
    spec_map = {
        "mobile-preheat-unit": ["撬装型", "车载型", "箱式"],
        "split-power-cabinet": ["分体柜式", "双柜分体式", "柜式"],
        "medium-frequency-preheater": ["柜式", "一体式", "紧凑型"],
        "power-frequency-preheater": ["柜式", "箱式", "标准型"],
        "high-voltage-power-supply": ["箱式", "撬装型", "柜式"],
        "temperature-control-system": ["立柜式", "壁挂式", "屏柜一体"],
        "heating-cable-assembly": ["盘装", "成组配套", "定制长度"],
        "container-preheat-station": ["20尺箱式", "40尺箱式", "双箱组合"],
        "explosion-proof-preheater": ["正压柜式", "隔爆柜式", "箱式"],
        "preheat-accessories": ["标准件", "成套件", "定制件"],
    }
    spec = pick(r, spec_map.get(cat["slug"], ["标准型", "增强型", "紧凑型"]))
    name_cn = f"{model} {kw}（{power}kW {spec}）"
    name_en = f"{model} {cat['en']} ({power} kW, {spec_en(spec)})"
    head_kw = [kw, pick(r, [x for x in cat["kw"] if x != kw]), pick(r, KW_HOT)]
    return dict(
        id=idx, slug=model.lower(), model=model, cat=cat, spec=spec,
        name_cn=name_cn, name_en=name_en,
        kw=head_kw, power=power, volt_in=volt_in, volt_out=volt_out, freq=freq, ip=ip,
        dn=dn, tmax=tmax, ramp=ramp, eff=eff, weight=weight, ctrl=ctrl, cool=cool,
        img=f"product-{(idx % 15) + 1:02d}.webp",
        scene=f"scene-{(idx % 12) + 1:02d}.webp",
        cat_index=k + 1,
    )


def spec_en(s):
    return {"撬装型": "skid-mounted", "柜式": "cabinet", "箱式": "enclosure", "分体式": "split",
            "车载型": "truck-mounted", "标准型": "standard", "增强型": "enhanced", "紧凑型": "compact"}.get(s, "standard")


def product_slug_base(p):
    return p["slug"]


# ---------------- 案例 ----------------
def build_cases():
    total = {}
    s = sum(i["weight"] for i in INDUSTRIES)
    acc = 0
    for j, ind in enumerate(INDUSTRIES):
        if j == len(INDUSTRIES) - 1:
            total[ind["slug"]] = 1000 - acc
        else:
            n = round(1000 * ind["weight"] / s)
            total[ind["slug"]] = n
            acc += n
    cases, idx = [], 0
    for ind in INDUSTRIES:
        for k in range(total[ind["slug"]]):
            idx += 1
            r = rng("case", idx)
            cases.append(make_case(idx, ind, k, r))
    return cases


def make_case(idx, ind, k, r):
    prov_cn, prov_en, cities = pick(r, PROVINCES)
    city_cn = pick(r, cities)
    city_en = {"济南": "Jinan", "青岛": "Qingdao", "淄博": "Zibo", "东营": "Dongying", "潍坊": "Weifang",
               "烟台": "Yantai", "济宁": "Jining", "临沂": "Linyi", "德州": "Dezhou", "聊城": "Liaocheng"}.get(city_cn, prov_en)
    dn = pick(r, PIPE_SIZES[2:])
    km = round(r.uniform(1.2, 26.0), 1)
    temp = pick(r, [40, 45, 50, 55, 60, 65, 70, 75, 80, 90, 95])
    amb = pick(r, [-22, -18, -15, -12, -10, -8, -5, 0, 5])
    nset = pick(r, [2, 3, 4, 4, 6])
    total_kw = km * pick(r, [110, 130, 150, 170, 190]) * (1.35 if dn in ("DN1400", "DN1600", "DN1800", "DN2000") else 1.0)
    unit = total_kw / nset
    power = int(round(unit / 50.0) * 50)
    power = max(100, min(3150, power))
    days = max(3, int(round(km / (2.4 * nset) + 2)))
    kw = ind["kw"][k % len(ind["kw"])]
    year = 2018 + (idx % 8)
    month = (idx % 12) + 1
    slug = f"{ind['slug']}-{dn.lower()}-{km:g}km-{idx:04d}"
    name_cn = f"{city_cn}{kw}工程（{dn}，{km:g}km，{temp}℃）"
    name_en = f"{ind['en']} Preheating Project in {city_en} ({dn}, {km:g} km, {temp}°C)"
    return dict(
        id=idx, slug=slug, ind=ind, kw=kw, dn=dn, km=km, temp=temp, amb=amb, days=days, power=power,
        prov_cn=prov_cn, city_cn=city_cn, prov_en=prov_en, city_en=city_en,
        year=year, month=month, index=k + 1, nset=nset,
        name_cn=name_cn, name_en=name_en,
        img=f"scene-{(idx % 12) + 1:02d}.webp",
        prod_img=f"product-{(idx % 15) + 1:02d}.webp",
    )


# ---------------- 文章 ----------------
def build_articles():
    total = {}
    s = sum(t["weight"] for t in TOPICS)
    acc = 0
    for j, t in enumerate(TOPICS):
        if j == len(TOPICS) - 1:
            total[t["slug"]] = 1000 - acc
        else:
            n = round(1000 * t["weight"] / s)
            total[t["slug"]] = n
            acc += n
    arts, idx = [], 0
    for t in TOPICS:
        for k in range(total[t["slug"]]):
            idx += 1
            r = rng("article", idx)
            arts.append(make_article(idx, t, k, r))
    return arts


ARTICLE_ANGLE = [
    ("大管径长距离工况", "large-diameter long-distance duty", "DN1200–DN1600 主干线、单段 8–20km"),
    ("冬季低温施工工况", "winter low-temperature construction", "环境 −20℃、保温被 + 反射层联合使用"),
    ("检修后快速复温工况", "fast re-heat after maintenance", "停输 6–24h 后 12h 内恢复至设计温度"),
    ("高地下水位管沟工况", "high groundwater trench", "沟内积水、绝缘与漏电保护双重校验"),
    ("管廊受限空间工况", "confined utility gallery", "低电压、分段短接、分布式测温"),
    ("多标段并行施工工况", "multi-section parallel work", "4–6 个作业面共用一套电源轮换预热"),
    ("投运前整体预热工况", "whole-network pre-commissioning", "一次网 30–60km 整网升温与水力平衡"),
]


def make_article(idx, topic, k, r):
    angle_cn, angle_en, angle_detail = ARTICLE_ANGLE[k % len(ARTICLE_ANGLE)]
    dn = pick(r, PIPE_SIZES[3:])
    km = round(r.uniform(1.5, 24.0), 1)
    temp = pick(r, [45, 50, 55, 60, 65, 70, 75, 80, 90])
    amb = pick(r, [-22, -18, -15, -12, -8, -5, 0, 5, 10])
    power = pick(r, [160, 200, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000])
    hours = pick(r, [18, 24, 30, 36, 42, 48, 60, 72])
    loss = round(r.uniform(38, 96), 1)
    slug = f"{topic['slug']}-{dn.lower()}-{idx:04d}"
    title_cn = build_article_title(topic, angle_cn, dn, temp, r)
    return dict(
        id=idx, slug=slug, topic=topic, kw=topic["kw"][k % len(topic["kw"])],
        title_cn=title_cn, angle_cn=angle_cn, angle_en=angle_en, angle_detail=angle_detail,
        dn=dn, km=km, temp=temp, amb=amb, power=power, hours=hours, loss=loss,
        day=date(2024, 1, 1) + timedelta(days=(idx * 7) % 1000),
        img=f"scene-{(idx % 12) + 1:02d}.webp",
    )


TITLE_TPL_CN = [
    "{topic}｜{angle}下{DN}管道{temp}℃预热的{kw}做法",
    "{DN}管道{km}km{angle}：{topic}与{kw}实测",
    "{topic}实操：{angle}{DN}管道升温到{temp}℃要多久",
    "{kw}怎么定？{angle}{DN}管道{topic}复盘",
    "{angle}{DN}管道电预热：{topic}关键参数与{kw}选型",
    "{topic}详解：{DN}管道{temp}℃预热中的{kw}控制点",
]


def build_article_title(topic, angle, dn, temp, r):
    tpl = pick(r, TITLE_TPL_CN)
    return tpl.format(topic=topic["cn"], angle=angle, DN=dn, temp=temp,
                      km=pick(r, [3, 5, 8, 12, 18, 22]), kw=topic["kw"][0])
