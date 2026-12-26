#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""正文文本工厂（中文/英文），按参数与措辞变体库生成，逐篇数值不同以降重。"""
from content import pick, rng, spec_en

# =============================== 中文 ===============================
P_PROD_INTRO = [
    "{name}用于{catname}场景下的大口径管道整体预热，额定输出 {power}kW，{vin} 进线、{vout} 加热电压，配 {ctrl}，"
    "可在 {amb} 环境温度下把 {dn} 管道由环境温度升至 {temp}℃，升温速率按 {ramp}℃/h 设定。",
    "{name}是面向{scene_short}的{catname}，{power}kW 额定容量、{vout} 输出，采用 {cool} 散热与 {ip} 防护，"
    "整机重量约 {weight}kg，转场吊装与就位调试可在一天内完成。",
    "{name}按 {ip} 防护与 {vin} 进线设计，输出 {vout}/{freq}，适配 {dn} 及以下管道，"
    "在 {amb} 环境下实测升温 {ramp}℃/h，恒温段温度波动可控制在 ±1.5℃ 以内。",
    "{name}为{catname}系列中 {power}kW 档位机型，配备 {ctrl} 与独立超温保护回路，"
    "单机可带 {dn} 管道 {km}km 的预热负载，适合{scene_short}。",
]

P_PROD_STRUCT = [
    "柜体采用 2.0mm 冷轧钢板折弯焊接、静电喷塑，前后双开门检修，内部按功能分为进线、功率变换、控制与出线四个隔室，强弱电分区走线。",
    "功率单元选用工业级晶闸管/IGBT 模块并留 1.3 倍裕量，母排镀锡处理，主回路与散热风道完全隔离，避免粉尘进入元件区。",
    "进出线采用下进下出结构，配快速接线端子与相序指示，现场接线不需要打开功率单元隔室，减少误操作风险。",
    "控制回路独立 24V 供电，PLC、触摸屏与测温模块均带屏蔽与浪涌保护，信号线与功率线分槽敷设，抗干扰满足现场变频设备共存环境。",
    "整机底座带吊装孔与叉车槽，撬装型另配四点吊耳、防雨檐与运输固定件，公路运输与工地二次转运均可直接吊装。",
    "外露面做防腐处理，紧固件为不锈钢材质，可在管沟潮湿、昼夜温差大的环境下连续作业，日常维护只需清理风道滤网与检查端子紧固。",
]

P_PROD_APPLY = [
    "适合{scene}；在 {dn} 管径、单段 {km}km 的作业面上，通常按 2–3 个加热段分区送电，先升温后恒温。",
    "{scene}是这台设备的主要用途，配套保温被后，{dn} 管道在 {amb} 环境下达到 {temp}℃ 的净升温时间约为 {hours}h。",
    "在{scene}中表现稳定，允许 4 个作业面轮换使用，切换时仅需断开快速接头并复位温控程序，转场时间控制在 40 分钟以内。",
    "典型配置用于{scene}，若现场需要更长管段，可将两台同型号机组并机，输出按主从方式均衡，避免单机长期满载。",
]

P_PROD_SELECT = [
    "选型时先按管径、壁厚、长度算出钢管与保温层的总热容，再按目标温升与允许的升温时间反算功率，一般取 1.15–1.25 倍安全系数。",
    "若现场只有 380V 低压电源，建议按每公里 400–630kW 配置并分段供电；有 10kV 进线条件时，优先选用高压机型以降低线损。",
    "管道埋地且保温已完成的工况，热损按 {loss}W/m 估算即可；裸管或沟内积水的工况需按 1.6–2.0 倍修正，否则升温时间会明显拉长。",
    "同一标段内管径变化超过两级时，建议按最大管径选功率，并用分区阀门或短接方式调节小管径段的实际加热长度。",
]

P_PROD_SERVICE = [
    "随机提供电气原理图、端子接线表、预热作业指导书与验收记录表，出厂前完成满负载温升试验并附试验数据。",
    "常规机型 15–25 个工作日交货，急件可协调 7–10 天；山东省内 24 小时到场，省外 48 小时响应，备件常用件常备库存。",
    "质保期 12 个月，提供现场调试与操作培训，可按项目提供预热方案计算书与施工组织建议。",
    "可按客户 DCS/SCADA 协议定制通讯点表，提供 4G 远程运维账号，运行数据可回溯 12 个月。",
]

P_FAQ_PROD = [
    ("这台设备能带多长的管道？", "按 {dn}、保温完好、环境 {amb}℃ 估算，本机型单机经济加热长度约 {km}km；裸管或低温大风天气应缩短 30%–40%，或采用两台并机。"),
    ("升温到 {temp}℃ 需要多长时间？", "净升温时间约 {hours}h（含保温被铺设与分区切换）；若管内有水或沟内积水，需先排水，否则升温时间会显著延长。"),
    ("现场需要什么电源条件？", "进线为 {vin}，建议配置同容量断路器与漏电保护，电缆截面按载流量与压降双条件校核，长距离供电时压降不宜超过 5%。"),
    ("温度控制精度如何？", "采用 {ctrl}，配合多点 PT100 测温，恒温段波动可控制在 ±1.5℃；超温、断线、缺相均有独立保护并记录报警。"),
]

# =============================== 案例 ===============================
C_INTRO = [
    "{city}一项{indname}项目的{kw}施工中，需要在 {days} 天内完成 {dn} 管道 {km}km 的整体预热至 {temp}℃，"
    "现场环境温度 {amb}℃，管沟部分段落有积水，供电点距作业面较远。",
    "{prov}某{indname}企业的新建管线投运前，采用{kw}方式对 {dn}、{km}km 管段进行预热，"
    "目标温度 {temp}℃，工期 {days} 天，施工期最低气温 {amb}℃。",
    "该项目属{indname}领域，{dn} 主干线全长 {km}km，检修后需在 {days} 天内恢复至 {temp}℃ 运行温度，"
    "现场可用电源容量有限，且不允许长时间停输。",
    "{city}的{indname}改造工程中，{km}km {dn} 管道需要在 {amb}℃ 环境下预热到 {temp}℃，"
    "并要求全过程记录温度曲线用于竣工验收。",
]

C_CHALLENGE = [
    "难点集中在三处：一是单段距离长、末端压降大，常规低压大电流方案线损偏高；二是管沟内积水与泥浆导致绝缘电阻偏低；"
    "三是工期紧，预热与焊接、试压工序交叉，设备必须能快速转场。",
    "现场约束主要有：可用电源仅为 380V/400kVA，无法满足集中大功率供电；管道已部分回填，测温点布置受限；"
    "业主对升温速率有上限要求，避免温差应力过大。",
    "项目的主要风险是低温大风带来的附加热损，以及多标段同时施工导致的设备调度冲突；此外验收要求提供逐点温度记录与能耗数据。",
    "该工况的典型问题是管道热容大、升温慢，且沿线阀门与补偿器位置温度分布不均，容易出现局部超温或末端温度不足。",
]

C_SOLUTION = [
    "方案采用 {nset} 台 {power}kW 机组分区供电，按每 {seg}km 设置一个加热段与一处测温断面，段间用快速接头切换；"
    "沿线铺设定型保温被并在外层加反射膜，把裸管热损从约 {loss0}W/m 降到 {loss}W/m。",
    "以 {power}kW 主机为核心，配置 3 路出线柜与柔性加热电缆，沿管沟每 200m 设一处汇流点；"
    "温控采用分区 PID，先低温恒温 4h 再按 {ramp}℃/h 升到目标值，避免温差应力集中。",
    "现场布置 {nset} 套 {power}kW 电源柜，进线侧加装无功补偿与滤波，出线侧配漏电保护与绝缘监测；"
    "测温采用 PT100 + 红外复核，数据经 4G 上传至项目看板，超标自动降功率。",
    "采用高压进线 + 分段低压加热的组合方式：10kV 进线经箱变降至 660V，再由 {nset} 台 {power}kW 机组分 {nset} 段加热，"
    "末端压降控制在 4% 以内，整段温差不超过 5℃。",
]

C_RESULT = [
    "实际用时 {days} 天完成全部预热，末端温度达到 {temp}℃，全线温差 {dt}℃，比原计划提前 {adv} 天；"
    "单位长度能耗 {kwh}kWh/m，低于同类项目均值。",
    "预热完成后管道一次性通过验收，温度记录完整；相比柴油热风机方案，综合能耗下降约 {save}%，现场无明火与排放。",
    "施工期间设备连续运行 {hours}h 无故障，最高单点温度 {peak}℃，未出现超温报警；验收时业主对温控曲线与记录完整性给予认可。",
    "整段升温曲线平滑，最大温差 {dt}℃，满足设计对温差应力的限制；后续同标段复用了同一套设备，转场时间 40 分钟。",
]

C_QUOTE = [
    "“设备到场当天就完成了接线和空载试验，分区控温比我们原来的柴油方案稳定得多。”——项目现场负责人",
    "“温度曲线能直接导出给监理，验收环节省了很多沟通。”——施工单位技术负责人",
    "“低温大风那几天最担心升不上温，实际按方案铺了保温被后升温速率一直很稳。”——业主运行值班长",
    "“两台机组并机带长管段，末端温度也够，比预期省了一台设备的投入。”——EPC 项目电气工程师",
]

# =============================== 技术文章 ===============================
A_INTRO = [
    "在{angle}条件下，{dn} 管道从 {amb}℃ 升到 {temp}℃，看似只是“通电加热”，实际要把热容、热损、压降与安全保护一起算清楚。"
    "本文按 {kw} 的实际作业流程，把关键参数与判断口径拆开讲，给出可直接套用的计算表格与现场做法。",
    "{dn} 管道、{km}km 长度、目标温度 {temp}℃——这组参数在{angle}里经常出现，也是{kw}最容易出问题的组合。"
    "下面从热平衡计算开始，一步步推到现场可执行的送电与测温安排。",
    "很多项目在{angle}阶段才发现功率不够或末端温度上不去，根子往往在前期{kw}的估算方法。"
    "本文用一组 {dn}/{km}km、{temp}℃ 的实测数据说明：哪些参数必须现场实测，哪些可以按经验取值。",
    "{angle}是{kw}里最考验方案的一类工况。本文按“算—布—控—验”四步展开，每步给出数值区间和常见偏差，"
    "并以 {dn} 管道、{temp}℃ 目标温度为例做完整演算。",
]

A_SECTIONS = {
    "selection-power-calculation": [
        ("一、先把热负荷算准", [
            "钢管与保温层的总热容按 C=Σ(m·c) 计算：以 {dn}、壁厚 12mm 为例，每米钢管质量约 {msteel}kg，比热取 0.47kJ/(kg·K)，"
            "保温层按聚氨酯 50mm 计，每米热容约 {mins}kJ/K，合计每米约 {mtot}kJ/K。",
            "{km}km 管段升温 {dt}K，理论吸热约 {qneed}kWh；考虑 {losspct:.0f}% 的散热与效率损失，实际需供入约 {qreal}kWh。",
            "若要求 {hours}h 完成升温，平均功率需求约 {pavg}kW；考虑启动阶段与末端压降，装机功率建议取平均值的 1.2–1.3 倍，即 {prec}kW 左右。",
        ]),
        ("二、热损与保温的修正", [
            "埋地管段热损按保温完好时约 {loss0}W/m 估算，裸管或沟内积水时可达 {loss1}W/m，两者相差近 {ratio} 倍，直接决定升温时间。",
            "现场通常铺设定型保温被（{thick}mm 硅酸铝+铝箔反射层），可把裸露段热损压到 {loss}W/m 附近；接缝处要错缝搭接 150mm 以上，否则局部散热会成为“冷点”。",
            "风速每增加 3m/s，地表裸管热损约增加 15%–20%，大风天气应在迎风侧加挡风布，或把该段加热功率上调 10%。",
        ]),
        ("三、电源与压降校核", [
            "低压大电流方案要同时校核载流量和压降：以 {power}kW、660V 输出为例，额定电流约 {cur}A，"
            "若电缆长度 {clen}m、截面 {csec}mm²，压降约 {drop}%，超过 5% 时应提高电压等级或缩短供电距离。",
            "高压进线（10kV/35kV）适合 20km 以上干线，可把线损从低压方案的 6%–9% 降到 2% 以内，但需配置箱变与高压保护，前期投入更高。",
            "多台机组并机时按主从均流控制，避免一台满载一台轻载；并机前需核对相序与输出电压一致，否则环流会触发保护。",
        ]),
        ("四、可直接套用的选型表", [
            "下面这张表按常用管径给出“每公里装机功率”经验值，保温完好、环境 −10℃、升温速率 5℃/h 的条件下适用；其它条件按比例修正。",
        ]),
    ],
    "construction-procedure": [
        ("一、布缆与接线", [
            "先按管沟走向确定加热段划分，{dn} 管道单段长度建议控制在 {seg}km 以内，段与段之间留 1.5m 余量便于接头操作。",
            "加热电缆沿管底 4 点或 8 点位对称敷设，用绝缘支撑每隔 3m 固定，避免与管壁直接摩擦；转弯处弯曲半径不小于电缆外径的 8 倍。",
            "接线前测量每根电缆的直流电阻与绝缘电阻，绝缘值低于 {insul}MΩ 的电缆不得送电，应排查受潮或机械损伤。",
        ]),
        ("二、送电与分区升温", [
            "首次送电先以 30% 功率试运行 30 分钟，确认无异常温升、无异味与打火；随后按 {ramp}℃/h 的速率升到目标温度的 80%。",
            "分区升温遵循“先两端后中间”或“先低点后高点”的原则，避免高点积气导致局部干烧；每段温差控制在 8℃ 以内。",
            "接近目标温度时改为 PID 恒温，采样周期 10s，超温 5℃ 自动降功率，超温 15℃ 直接跳闸并记录报警。",
        ]),
        ("三、恒温与记录", [
            "恒温阶段保持 {hold}h，每 30 分钟记录一次各测温点数据，形成温度-时间曲线；记录表应包含环境温度、风速与功率读数。",
            "恒温期间重点检查补偿器、阀门与支吊架位置，这些部位热位移大，容易出现保温被移位而造成局部散热。",
            "如需长时间保温，可将功率降至维持热损所需的 20%–30%，并启用夜间低谷电时段补温以降低电费。",
        ]),
        ("四、拆机与验收", [
            "降温速率不宜高于 {cool}℃/h，避免温差应力；拆机前先断电、验电、放电，再拆除接头并做绝缘复测。",
            "验收资料包括：预热方案、设备出厂试验报告、逐点温度记录、能耗统计与异常处理记录，缺一项都可能在移交时被退回。",
            "拆下的电缆盘绕半径不小于 600mm，接头做防潮封装，入库前测量绝缘并登记，便于下次转场直接使用。",
        ]),
    ],
    "temperature-safety": [
        ("一、测温点怎么布", [
            "{dn} 管道每 {seg}km 至少设一个测温断面，每个断面在管道顶部、两侧与底部各布 1 点，取四点平均作为该断面温度。",
            "PT100 采用贴片式，用导热硅脂与不锈钢卡箍固定，探头引线沿保温层外侧走线并做防拉脱处理，误差可控制在 ±0.5℃。",
            "红外热像用于快速普查，发射率按 0.85–0.95 设置，发现异常点再用接触式测温复核，避免把反光当高温。",
        ]),
        ("二、控温逻辑", [
            "控制上采用“分段采样 + 分区 PID + 主从功率分配”：每个分区独立 PID，输出限幅 {limit}%，防止单区过载。",
            "升温阶段用斜率控制而非直接给定温度，斜率按 {ramp}℃/h 设定，接近目标值时自动切换为恒温模式，避免超调。",
            "多区并联时以最冷断面为基准调节总功率，可把全线温差控制在 5℃ 以内，减少温差应力。",
        ]),
        ("三、安全保护配置", [
            "电气侧配漏电保护（动作电流 {rcd}mA、动作时间 ≤0.1s）、缺相与过流保护、绝缘监测；机械侧配超温跳闸与风机故障联锁。",
            "现场执行“一机一闸一漏保”，配电箱上锁并由专人保管钥匙；送电前用验电器确认无电压，作业人员穿戴绝缘鞋与手套。",
            "雨雪天气应停止露天接线作业，接线盒做防水处理；沟内作业时照明使用 36V 安全电压，并保持通风。",
        ]),
        ("四、异常处置", [
            "出现绝缘报警时先降功率再分段排查，重点检查接头受潮与电缆破皮；未查明原因不得强行复位送电。",
            "局部温度突升通常由保温缺失或电缆叠绕引起，处理方式是断电、补保温、分开叠绕段，并复核该点温度传感器是否失效。",
            "温控漂移多因传感器引线接触不良或补偿导线极性接反，重新压接与核对极性即可恢复，不建议直接修改 PID 参数掩盖问题。",
        ]),
    ],
    "energy-saving": [
        ("一、热损都去哪了", [
            "以 {dn}、保温 50mm 的埋地管段为例，稳态热损约 {loss}W/m；其中保温层导热占 {p1}%、管卡与支架的“热桥”占 {p2}%、接缝散热占 {p3}%。",
            "预热阶段还有升温吸热，{km}km 管段升温 {dt}K 约需 {qneed}kWh；这部分能量储存在管体与保温层里，不构成浪费但决定装机功率。",
            "沟内积水会显著抬高散热：水深没过管底时热损可增加 {wet}%，因此排水与铺垫干砂往往比加大功率更省钱。",
        ]),
        ("二、保温与遮风", [
            "定型保温被比现场包裹岩棉的接缝少，实测可降低热损 15%–25%；外层加铝箔反射膜后，辐射散热再降约 8%。",
            "迎风面加挡风布，风速从 8m/s 降到 3m/s，裸管段热损可下降近三成，低温大风天气效果尤其明显。",
            "阀门、补偿器与法兰处采用可拆卸保温盒，重复使用率高，避免这些“热桥”部位反复散热拖慢整体升温。",
        ]),
        ("三、用电策略", [
            "把升温阶段安排在夜间低谷电时段，恒温阶段用 20%–30% 功率维持，按峰谷价差 0.4 元/kWh 计算，{km}km 管段可省电费约 {money} 元。",
            "多台机组并机时按需投切，避免“大马拉小车”；实测轻载运行的功率因数会从 0.92 降到 0.78 左右，无功损耗明显上升。",
            "配置电能表与数据记录仪，按段统计 kWh/m，形成能耗基线；后续同类项目可直接按基线预估电费，减少报价偏差。",
        ]),
        ("四、能耗核算示例", [
            "以 {power}kW 机组、升温 {hours}h、恒温 24h 计，理论耗电约 {kwh}kWh；实际按 {eff}% 效率折算约 {kwh2}kWh，"
            "折合每米 {kwhm}kWh/m，可与上表经验值对照校核。",
        ]),
    ],
    "maintenance-fault": [
        ("一、常见故障与判断顺序", [
            "不升温先看三件事：进线电压是否正常、接触器是否吸合、加热回路是否有电流；三者都正常再查测温与设定。",
            "跳闸类故障按“漏电—过流—超温”顺序排查：漏电多为接头受潮，过流多为电缆短路或叠绕，超温多为保温缺失或风机停转。",
            "温度显示异常但实际正常，多为传感器断线或补偿导线接错；用万用表测探头电阻并与分度表对照即可判定。",
        ]),
        ("二、绝缘与接头维护", [
            "每次转场后测量相间与相对地绝缘，低于 {insul}MΩ 需烘干处理；接头是薄弱点，建议每 {jn} 次拆装更换密封件。",
            "接头压接后做拉力检查，端子氧化层用砂纸打磨并涂导电膏，避免接触电阻升高导致局部发热。",
            "长期存放的电缆盘应离地 200mm 以上，端头做防水帽，库房湿度控制在 70% 以下。",
        ]),
        ("三、功率单元与散热", [
            "每 500 小时清理一次风道滤网，环境粉尘大的工地缩短到 200 小时；风机轴承异响应立即更换，避免因散热不足降容。",
            "晶闸管/IGBT 模块的紧固力矩按厂家值复紧，母排连接处每年测温一次，温升超过 25K 应重新处理接触面。",
            "控制柜内温度超过 {cab}℃ 时应加装强制通风或空调，高温会导致触摸屏死机与保护误动作。",
        ]),
        ("四、备件与响应", [
            "建议常备：快速接头 {sp1} 套、PT100 探头 {sp2} 支、风机 {sp3} 台、熔断器与接触器各 2 只，可覆盖 80% 的现场故障。",
            "建立设备台账，记录每次运行时长、故障代码与处理措施；同型号设备累计运行 2000h 后安排一次全面检修。",
            "远程运维可提前发现异常趋势：电流缓慢上升往往预示接触电阻变大，温度曲线变缓说明保温退化。",
        ]),
    ],
    "standards-acceptance": [
        ("一、适用的标准与规程", [
            "设计与施工可参照《城镇供热管网工程施工及验收规范》CJJ 28、《工业金属管道工程施工规范》GB 50235 与《现场设备、工业管道焊接工程施工规范》GB 50236 的相关条款。",
            "电气部分执行《建设工程施工现场供用电安全规范》GB 50194 与《低压配电设计规范》GB 50054，接地与漏电保护按现场临时用电方案落实。",
            "预热工艺参数（升温速率、恒温时间、允许温差）应在施工方案中明确并报监理审批，验收以方案值为判定依据。",
        ]),
        ("二、验收表格与判定口径", [
            "温度记录表按断面逐点填写，恒温阶段每 30 分钟一次，缺测点数不得超过总数 5%，且不得连续缺测两个时段。",
            "温差判定：同一断面四点温差 ≤5℃，相邻断面温差 ≤8℃；超限需说明原因并补充测温。",
            "绝缘判定：送电前相间与相对地绝缘 ≥{insul}MΩ；运行中绝缘监测报警值设定在 1MΩ，低于该值降功率运行。",
        ]),
        ("三、资料移交清单", [
            "预热方案与计算书、设备出厂试验报告、电缆绝缘测试记录、逐点温度记录、能耗统计、异常与处理记录、竣工图与设备清单。",
            "记录应带时间戳与测温人签字，电子数据保留原始文件，便于后期复核与运维基线建立。",
            "若业主需要接入 DCS，还需提供通讯点表、协议说明与调试记录。",
        ]),
        ("四、常见验收争议", [
            "争议多集中在“末端温度是否达标”与“恒温时间是否足够”：前者与测温点位置有关，后者与保温状态有关，建议验收前共同确认测点布置图。",
            "对于 {dn} 大口径管道，建议在验收方案中约定以断面平均温度为准，而非单点极值，避免因个别点散热偏差反复返工。",
            "能耗类指标一般不作为强制验收项，但可作为结算依据，宜在合同中提前约定计量方式与基准条件。",
        ]),
    ],
    "cable-insulation": [
        ("一、载流量与截面选择", [
            "{power}kW、{vout} 输出时额定电流约 {cur}A，按 1.25 倍裕量选截面，铜芯电缆在空气中敷设可参考 4–6A/mm² 的工程取值。",
            "多根电缆并列敷设时需乘 0.8–0.85 的校正系数；穿管或沟内敷设散热更差，建议再降一档。",
            "长距离供电除载流量外必须校核压降：{clen}m、{csec}mm² 时压降约 {drop}%，超出 5% 应提高电压或加大截面。",
        ]),
        ("二、绝缘材料与耐温等级", [
            "常用绝缘为 XLPE（长期 90℃）、硅橡胶（180℃）与云母带+玻纤（400℃以上）；预热工况按管壁温度加 20℃ 裕量选型。",
            "低温环境下（−20℃ 以下）普通 PVC 护套会变硬开裂，应选耐寒护套或硅橡胶电缆，敷设前避免强行弯折。",
            "电缆与管壁之间加 3mm 耐高温隔离垫，既保护绝缘又改善传热均匀性。",
        ]),
        ("三、接头与汇流", [
            "接头采用压接+热缩双密封，压接后用拉力计抽检；潮气是接头失效的首要原因，转场时必须戴防水帽。",
            "铜排汇流处接触面镀锡，螺栓按对角顺序分两次紧固，力矩按 M8 为 20N·m、M10 为 40N·m 控制。",
            "多点汇流时按“总—分”两级布置，避免单点汇聚过多电缆导致散热不良与局部过热。",
        ]),
        ("四、漏电与接地", [
            "加热回路属潮湿环境用电，必须配 30mA 漏电保护并做等电位联结；接地电阻不大于 4Ω，钢管本体作为辅助接地体时需单独测量。",
            "绝缘监测装置应在送电前投入，报警阈值 1MΩ；报警后先降功率、再分段隔离，找到问题段后单独处理。",
            "雷雨季节户外作业应加装浪涌保护器，控制回路与功率回路分别配置，避免感应雷击损坏 PLC 与触摸屏。",
        ]),
    ],
    "field-measurement": [
        ("一、接触式测温的选型", [
            "PT100 精度高、线性好，适合长期监测；热电偶响应快，适合焊接与局部升温的动态测量，K 型在 0–400℃ 区间足够。",
            "贴片式探头需用导热硅脂与卡箍压紧，探头与管壁之间不得有空气隙，否则读数会偏低 3–8℃。",
            "长距离引线采用三线制或四线制接法消除线阻影响，补偿导线与探头分度号必须一致。",
        ]),
        ("二、红外与热像的使用", [
            "红外测温枪适合快速普查，测量前按管材氧化程度设置发射率（0.85–0.95），并避开阳光直射与反光。",
            "热像仪可发现保温缺失与局部过热的分布特征，建议每 {seg}km 拍一组对比图存档，作为验收附件。",
            "红外读数与接触式读数偏差超过 5℃ 时，以接触式为准，并检查表面污染与视角。",
        ]),
        ("三、分布式测温", [
            "光纤分布式测温（DTS）可实现每米一个测点，适合 {km}km 以上长输管线，定位精度约 1m。",
            "DTS 光纤沿管顶敷设并用扎带固定，弯曲半径不小于 100mm，接头盒做防水处理。",
            "数据采样间隔建议 60s，升温阶段可缩短到 10s，便于捕捉异常温升速率。",
        ]),
        ("四、数据记录与复核", [
            "记录表字段包括：时间、断面编号、四点温度、平均温度、环境温度、风速、功率、电流与备注。",
            "验收前对全部记录做一次趋势复核，重点看升温速率是否突变、恒温段是否平稳、断面间温差是否超标。",
            "电子记录与纸质记录双轨保存，电子文件按项目编号归档，便于后续运维对比。",
        ]),
    ],
    "industry-trends": [
        ("一、电能替代与清洁供热", [
            "在“双碳”与清洁供热政策推动下，柴油热风机与燃煤烘炉正被电预热替代，现场无明火、无排放，审批与安全管理成本更低。",
            "煤改电项目的一次网预热负荷集中在投运前两周，租赁式电预热设备因此成为主流选择，可避免一次性大额资产投入。",
            "部分地区对低谷电与电能替代项目有电价优惠，提前在方案中写明用电时段，可直接降低预热成本。",
        ]),
        ("二、设备形态的变化", [
            "从“单柜+散缆”向“集装箱整站”演进：电源、配电、控制、消防集成在 40 尺箱内，到场即用，减少现场接线工作量。",
            "高压直进方案在 20km 以上干线中渗透率提升，线损从 6%–9% 降到 2% 以内，长期看更经济。",
            "柔性大截面电缆与快速接头的普及，使单段转场时间从半天压缩到 1 小时以内。",
        ]),
        ("三、数字化运维", [
            "4G/5G 远程监控成为标配，项目方可在手机端查看温度曲线与报警，减少驻场人员。",
            "预热数据与管道完整性管理系统打通，温度记录直接进入竣工资料，避免二次录入。",
            "基于历史数据的功率预测模型开始应用，可按天气与管径自动推荐升温曲线，减少现场试错。",
        ]),
        ("四、对选型的影响", [
            "短期项目更适合租赁 + 移动式机组，长期多标段施工则倾向自购高压机型并配套箱变。",
            "在 {dn} 这类大口径、{km}km 长度的项目中，建议把“转场时间”与“末端温差”写进设备采购技术协议，比单纯比功率更有意义。",
            "关注厂家是否具备现场计算与验收资料支持能力，这往往比设备本身更影响项目进度。",
        ]),
    ],
    "faq-guide": [
        ("一、功率与时间", [
            "{dn} 管道 {km}km、升温 {dt}K，按保温完好估算需 {qreal}kWh，若 {hours}h 完成，装机约 {prec}kW。这是最常见的算法，现场再按 1.2 倍取裕量。",
            "为什么实际升温比计算慢？多数是保温没做到位、沟内积水或风速过大，其次是电压偏低导致实际输出功率不足。",
            "能不能只预热一部分？可以，用分区阀或短接方式把加热长度缩到 {seg}km，功率需求按比例下降，但要注意未加热段的温差应力。",
        ]),
        ("二、费用与用电", [
            "电费按 {power}kW × {hours}h × 电价估算，夜间低谷电可省 30% 左右；租赁费用通常按天计，含运输与调试。",
            "现场只有 200kVA 变压器怎么办？可分段预热，或选用高压机型配箱变；不建议长期超容运行，容易跳闸并损伤设备。",
            "能耗核算建议按 kWh/m 统计，本项目实测约 {kwhm}kWh/m，可作为同类项目的报价基线。",
        ]),
        ("三、安全与合规", [
            "必须有漏电保护、接地与绝缘监测三件套；沟内作业照明用 36V，作业前做气体检测（尤其油气管道）。",
            "预热属于临时用电作业，需办理作业票并明确监护人；雨雪天气停止露天接线。",
            "验收资料要齐全：方案、试验报告、温度记录、能耗统计与异常处理记录，缺项容易被退回。",
        ]),
        ("四、常见误区", [
            "误区一：功率越大越好——过大功率会导致局部超温与温差应力，按计算值 1.2 倍足够。",
            "误区二：只看平均温度——验收看的是断面温差与末端温度，测点布置比仪表精度更影响结论。",
            "误区三：忽略转场时间——多标段项目里，转场效率往往比单机功率更决定总工期。",
        ]),
    ],
}


def numfmt(x, nd=0):
    if nd == 0:
        return f"{x:,.0f}"
    return f"{x:,.{nd}f}"


def product_text_zh(p):
    r = rng("ptext", p["id"])
    amb = pick(r, ["-20℃", "-15℃", "-10℃", "-5℃", "0℃", "5℃"])
    km = pick(r, [1.5, 2, 2.5, 3, 4, 5, 6])
    hours = pick(r, [18, 20, 24, 28, 32, 36, 40])
    loss = pick(r, [42, 48, 55, 62, 70, 78])
    scene = p["cat"]["desc_cn"].replace("。", "")
    intro = pick(r, P_PROD_INTRO).format(
        name=p["name_cn"], catname=p["cat"]["cn"], power=p["power"], vin=p["volt_in"], vout=p["volt_out"],
        ctrl=p["ctrl"], amb=amb, dn=p["dn"], temp=p["tmax"], ramp=p["ramp"], cool=p["cool"], ip=p["ip"],
        weight=numfmt(p["weight"]), freq=p["freq"], km=km, scene_short=scene)
    struct = [pick(r, P_PROD_STRUCT) for _ in range(3)]
    apply_ = pick(r, P_PROD_APPLY).format(scene=scene, dn=p["dn"], km=km, amb=amb, temp=p["tmax"], hours=hours)
    select = pick(r, P_PROD_SELECT).format(loss=loss)
    service = [pick(r, P_PROD_SERVICE) for _ in range(2)]
    faqs = [(q.format(dn=p["dn"], temp=p["tmax"], amb=amb, km=km, hours=hours, vin=p["volt_in"], ctrl=p["ctrl"]),
             a.format(dn=p["dn"], temp=p["tmax"], amb=amb, km=km, hours=hours, vin=p["volt_in"], ctrl=p["ctrl"]))
            for q, a in P_FAQ_PROD[:3]]
    params = [
        ("产品型号", p["model"]), ("产品分类", p["cat"]["cn"]), ("额定功率", f"{p['power']} kW"),
        ("输入电压", p["volt_in"]), ("输出电压", p["volt_out"]), ("输出频率", p["freq"]),
        ("最大预热温度", f"{p['tmax']} ℃"), ("推荐升温速率", f"{p['ramp']} ℃/h"),
        ("适用管径", f"{p['dn']} 及以下"), ("温度控制方式", p["ctrl"]),
        ("冷却方式", p["cool"]), ("防护等级", p["ip"]), ("整机效率", f"{p['eff']*100:.1f}%"),
        ("整机重量", f"{numfmt(p['weight'])} kg"), ("结构形式", p["spec"]),
    ]
    return dict(intro=intro, struct=struct, apply=apply_, select=select, service=service, faqs=faqs, params=params)


def case_text_zh(c):
    r = rng("ctext", c["id"])
    nset = c.get("nset", 3)
    seg = pick(r, [1.5, 2, 2.5, 3, 4])
    loss0 = pick(r, [95, 110, 125, 140, 160])
    loss = pick(r, [42, 48, 55, 62, 70])
    ramp = pick(r, [4, 5, 6])
    dt = pick(r, [3, 4, 5, 6])
    adv = pick(r, [1, 2, 3])
    kwh = pick(r, [38, 42, 46, 50, 55])
    save = pick(r, [28, 32, 35, 40])
    hours = pick(r, [36, 42, 48, 56])
    peak = c["temp"] + pick(r, [3, 5, 7])
    intro = pick(r, C_INTRO).format(city=c["city_cn"], prov=c["prov_cn"], indname=c["ind"]["cn"], kw=c["kw"],
                                    dn=c["dn"], km=f"{c['km']:g}", temp=c["temp"], days=c["days"], amb=c["amb"])
    challenge = pick(r, C_CHALLENGE)
    solution = pick(r, C_SOLUTION).format(power=c["power"], nset=nset, seg=seg, loss0=loss0, loss=loss,
                                          ramp=ramp)
    result = pick(r, C_RESULT).format(days=c["days"], temp=c["temp"], dt=dt, adv=adv, kwh=kwh, hours=hours,
                                      peak=peak, save=save)
    quote = pick(r, C_QUOTE)
    params = [
        ("项目地点", f"{c['prov_cn']} · {c['city_cn']}"), ("所属行业", c["ind"]["cn"]),
        ("管道规格", c["dn"]), ("管段长度", f"{c['km']:g} km"), ("目标温度", f"{c['temp']} ℃"),
        ("环境温度", f"{c['amb']} ℃"), ("装机功率", f"{c['power']} kW × {nset} 台"),
        ("工期", f"{c['days']} 天"), ("实测温差", f"±{dt} ℃"), ("单位能耗", f"{kwh} kWh/m"),
    ]
    return dict(intro=intro, challenge=challenge, solution=solution, result=result, quote=quote, params=params,
                nset=nset, seg=seg)


def article_text_zh(a):
    t = a["topic"]["slug"]
    r = rng("atext", a["id"])
    dt = a["temp"] - a["amb"]
    # 热容 → 需热量
    msteel = 310 if a["dn"] in ("DN1000", "DN1100", "DN1200") else (430 if a["dn"] in ("DN1400", "DN1600", "DN1800", "DN2000") else 220)
    mtot = int(msteel * 0.47 * 1000 + 1500 * 4.18)  # kJ/K per m
    qneed = mtot * dt * a["km"] * 1000 / 3600.0
    loss_eff = 0.22
    qreal = qneed * (1 + loss_eff)
    pavg = qreal / max(1, a["hours"])
    prec = pavg * 1.25
    loss0 = 48
    loss = a["loss"]
    ratio = round(100 / max(10, loss), 1)
    thick = 50
    cur = int(a["power"] * 1000 / (1.732 * 660 * 0.94))
    clen = 220
    csec = 240
    drop = round(1.732 * cur * (clen / 1000) * 0.0184 * 1000 / csec / 660 * 100, 1)
    seg = round(a["km"] / 3, 1) or 1.0
    insul = pick(r, [4, 5, 10])
    hold = pick(r, [8, 12, 16, 24])
    cool = pick(r, [3, 4, 5])
    limit = pick(r, [90, 95, 100])
    rcd = pick(r, [30, 50, 100])
    wet = pick(r, [35, 45, 55])
    p1, p2, p3 = 62, 23, 15
    money = int(a["power"] * a["hours"] * 0.4)
    kwh = int(a["power"] * a["hours"])
    kwh2 = int(kwh / 0.96)
    kwhm = round(kwh2 / (a["km"] * 1000), 0)
    eff = 96
    cab = pick(r, [45, 50, 55])
    sp1, sp2, sp3 = pick(r, [2, 3, 4]), pick(r, [4, 6, 8]), pick(r, [1, 2])
    jn = pick(r, [8, 10, 12])

    ctx = dict(angle=a["angle_cn"], dn=a["dn"], km=f"{a['km']:g}", temp=a["temp"], amb=a["amb"], dt=dt,
               kw=a["kw"], hours=a["hours"], power=a["power"], msteel=msteel, mins=int(1500 * 4.18),
               mtot=mtot, qneed=numfmt(qneed), qreal=numfmt(qreal), pavg=numfmt(pavg), prec=numfmt(prec),
               loss0=loss0, loss1=loss0 * 3, loss=loss, ratio=ratio, thick=thick, cur=numfmt(cur), clen=clen,
               csec=csec, drop=drop, seg=f"{seg:g}", insul=insul, ramp=pick(r, [4, 5, 6]), hold=hold, cool=cool,
               limit=limit, rcd=rcd, wet=wet, p1=p1, p2=p2, p3=p3, money=numfmt(money), kwh=numfmt(kwh),
               kwh2=numfmt(kwh2), kwhm=numfmt(kwhm), eff=eff, cab=cab, sp1=sp1, sp2=sp2, sp3=sp3, jn=jn,
               loss_eff=loss_eff, kwhm2=numfmt(kwhm), losspct=(1-loss_eff)*100, vout=pick(r,["660V","380V","1000V"]))
    intro = pick(r, A_INTRO).format(**ctx)
    sections = []
    for h2, paras in A_SECTIONS[t]:
        sections.append((h2, [pp.format(**ctx) for pp in paras]))

    # 选型表（仅选型类文章）
    table = None
    if t == "selection-power-calculation":
        table = [("DN400–DN600", "160–315", "1.5–3"), ("DN700–DN900", "315–630", "2–5"),
                 ("DN1000–DN1200", "630–1000", "3–8"), ("DN1400–DN1600", "1000–1600", "4–12"),
                 ("DN1800–DN2000", "1600–2500", "6–16")]
    return dict(intro=intro, sections=sections, table=table, ctx=ctx)


# =============================== 英文 ===============================
PE_INTRO = [
    "{name} is a {cat} rated {power} kW for whole-section preheating of large-diameter pipelines. It takes {vin} in, delivers {vout} at {freq}, "
    "and raises a {dn} line from ambient to {temp} °C at a controlled {ramp} °C/h, with {ctrl} and {ip} protection.",
    "Built for {scene}, the {name} combines a {power} kW power stage with {cool} cooling and a {ip} enclosure; "
    "the complete unit weighs about {weight} kg and can be lifted, positioned and commissioned within one day.",
    "{name} is the {power} kW model in our {cat} range. One unit preheats up to {km} km of {dn} pipe, holds temperature within ±1.5 °C "
    "and logs every zone for hand-over documentation.",
]
PE_STRUCT = [
    "The enclosure is 2.0 mm cold-rolled steel, folded, welded and powder-coated, with front and rear doors and four internal compartments: incoming feeder, power conversion, control and outgoing feeder. Power and signal wiring run in separate ducts.",
    "Thyristor/IGBT modules are sized with a 1.3× margin; busbars are tin-plated and the main circuit is physically separated from the cooling air path to keep dust away from semiconductors.",
    "Cable entry is bottom-in, bottom-out with quick terminals and phase indication, so field wiring never requires opening the power compartment.",
    "The control circuit has its own 24 V supply; PLC, HMI and temperature modules are shielded and surge-protected, and signal cables are routed apart from power cables to survive VFD-heavy sites.",
    "Lifting eyes, forklift pockets and transport fixings are standard. Skid and container versions add rain hoods and four-point lifting lugs for road transport and re-siting.",
    "Exposed surfaces are anti-corrosion treated and fasteners are stainless steel, so the unit keeps working in wet trenches and wide day/night temperature swings; routine service is limited to filter cleaning and terminal checks.",
]
PE_APPLY = [
    "Typical duty is {scene}. On a {dn} section the work is split into two or three heating zones, ramping first and holding afterwards.",
    "With insulation blankets fitted, the net heat-up time for {dn} pipe at {amb} °C to reach {temp} °C is about {hours} h.",
    "One unit can rotate between four work fronts; changing over takes about 40 minutes including re-termination and program recall.",
    "For longer sections, two identical units can be paralleled in master/slave mode so that neither runs continuously at full load.",
]
PE_SERVICE = [
    "Delivery includes the electrical schematic, terminal list, preheating procedure and acceptance record forms; every unit is full-load tested before shipment.",
    "Standard lead time is 15–25 working days, with 7–10 days possible for urgent projects. Spare terminals, probes and fans are kept in stock.",
    "Warranty is 12 months, with commissioning support, operator training and a project-specific preheating calculation on request.",
    "Modbus TCP / Profinet / OPC UA point lists can be customised, and 4G remote access keeps 12 months of operating data available for review.",
]
PE_FAQ = [
    ("How much pipe can one unit preheat?",
     "With intact insulation and {amb} °C ambient, the economical heating length for this model is about {km} km of {dn}. Bare pipe or strong wind calls for 30–40% shorter sections or a second unit."),
    ("How long does it take to reach {temp} °C?",
     "Net heat-up is roughly {hours} h including blanket placement and zone changes. Free water inside the pipe or in the trench must be removed first, otherwise the time increases substantially."),
    ("What power supply is required?",
     "The incoming feeder is {vin}. Use a breaker and RCD of matching rating, and check both ampacity and voltage drop; keep drop below 5% on long runs."),
    ("How accurate is temperature control?",
     "With {ctrl} and multi-point PT100 sensing, the holding band stays within ±1.5 °C. Over-temperature, open-circuit and phase-loss events each trip and log separately."),
]

CE_INTRO = [
    "In {city}, a {ind} project required {dn} pipe over {km} km to be preheated to {temp} °C within {days} days, starting from {amb} °C ambient, with standing water in parts of the trench and a distant power point.",
    "A {ind} operator in {prov} preheated {km} km of new {dn} main before commissioning. Target temperature was {temp} °C, the schedule allowed {days} days, and night temperatures fell to {amb} °C.",
    "After a maintenance shutdown, {km} km of {dn} line had to return to {temp} °C within {days} days. Available power was limited and the operator could not accept a long outage.",
]
CE_CHALLENGE = [
    "Three issues dominated: voltage drop at the far end of a long section, low insulation resistance caused by water and slurry in the trench, and a tight schedule that forced preheating to overlap with welding and hydrotesting.",
    "Only a 400 kVA, 380 V supply was available, so a single large power point was impossible. Part of the line was already backfilled, limiting probe placement, and the owner capped the allowed ramp rate to control thermal stress.",
    "The main risks were additional heat loss from low temperature and high wind, plus equipment scheduling across several work fronts. Acceptance also required per-point temperature records and energy data.",
]
CE_SOLUTION = [
    "The scheme used {nset} × {power} kW units in zones, one heating section and one measuring station every {seg} km, switched with quick connectors. Blankets with a reflective outer layer cut bare-pipe loss from about {loss0} W/m to {loss} W/m.",
    "A {power} kW main unit fed three outgoing feeders and flexible heating cables, with junction points every 200 m along the trench. Zone PID control held 4 h at low temperature before ramping at {ramp} °C/h to the target.",
    "Two 10 kV incoming supplies were stepped down to 660 V, then split into {nset} heating zones of {power} kW. End-of-line voltage drop stayed under 4% and the section-to-section spread stayed within 5 °C.",
]
CE_RESULT = [
    "Preheating finished in {days} days with the far end at {temp} °C, a maximum spread of {dt} °C and {adv} days ahead of plan. Energy use was {kwh} kWh/m, below comparable projects.",
    "The line passed acceptance at the first attempt with complete records. Compared with diesel air heaters, overall energy consumption fell by about {save}%, with no open flame or emissions on site.",
    "The units ran {hours} h without a fault; the highest single-point reading was {peak} °C with no over-temperature trip. The owner accepted the temperature curves and the data package as submitted.",
]
CE_QUOTE = [
    "“The units were wired and load-tested the day they arrived, and zone control is far steadier than the diesel sets we used before.” — Site manager",
    "“We exported the temperature curves straight to the supervisor, which saved a lot of discussion at acceptance.” — Contractor's technical lead",
    "“On the coldest, windiest days the ramp rate held exactly as planned once the blankets were on.” — Owner's shift supervisor",
]

AE_INTRO = [
    "Raising {dn} pipe from {amb} °C to {temp} °C looks like a simple matter of switching on power. In practice, heat capacity, heat loss, voltage drop and protection all have to be sized together. "
    "This article works through a {km} km section and gives the numbers a site team can use directly.",
    "The combination of {dn} diameter, {km} km length and a {temp} °C target is common in {angle} — and it is where preheating plans most often fall short. "
    "We start from the heat balance and work towards the switching and measurement schedule.",
    "Most preheating problems trace back to the sizing assumptions rather than the hardware. Using a measured {dn}/{km} km case at {temp} °C, this note separates the parameters that must be measured on site from those that can be taken from experience.",
]
AE_SECTIONS = {
    "selection-power-calculation": [
        ("1. Start from the heat load", [
            "Total heat capacity is the sum of m·c over steel and insulation. For {dn} with 12 mm wall, steel mass is about {msteel} kg per metre; at 0.47 kJ/(kg·K) plus roughly 50 mm of PUR, each metre needs about {mtot} kJ/K.",
            "Heating {km} km by {dt} K stores about {qneed} kWh; allowing for {losspct:.0f}% losses, the supply must deliver about {qreal} kWh.",
            "To finish in {hours} h, average demand is about {pavg} kW. Allowing for start-up and end-of-line drop, installed capacity should be 1.2–1.3× that figure, i.e. around {prec} kW.",
        ]),
        ("2. Correct for heat loss", [
            "Buried, well-insulated pipe loses about {loss0} W/m; bare pipe or a flooded trench can reach {loss1} W/m — a difference that directly sets the heat-up time.",
            "Blankets of {thick} mm ceramic fibre with an aluminium facing bring exposed sections down to roughly {loss} W/m, provided the overlaps are at least 150 mm; poor joints become cold spots.",
            "Every 3 m/s of wind adds 15–20% to losses on exposed pipe, so add a windbreak on the weather side or raise that zone's power by 10%.",
        ]),
        ("3. Check cable and voltage drop", [
            "Low-voltage, high-current schemes must satisfy both ampacity and drop. At {power} kW and 660 V the current is about {cur} A; over {clen} m of {csec} mm² cable the drop works out near {drop}%.",
            "Above 5% drop, raise the voltage class or shorten the run. For trunk lines over 20 km, 10 kV or 35 kV inlet with a step-down transformer usually wins despite the higher capital cost.",
            "When paralleling units, use master/slave load sharing and verify phase sequence and output voltage before closing, otherwise circulating current will trip protection.",
        ]),
        ("4. Quick selection table", [
            "The table below gives installed power per kilometre by diameter for intact insulation, −10 °C ambient and a 5 °C/h ramp; scale other conditions proportionally.",
        ]),
    ],
    "construction-procedure": [
        ("1. Cables and terminations", [
            "Divide the line into heating zones of no more than {seg} km each, leaving 1.5 m of slack at every joint for handling.",
            "Lay heating cables symmetrically at the 4 or 8 o'clock positions, fixed with insulated supports every 3 m, and keep the bend radius above 8× cable diameter.",
            "Before energizing, measure DC resistance and insulation resistance of every cable. Anything below {insul} MΩ must be dried or replaced, never energized.",
        ]),
        ("2. Energizing in zones", [
            "First energization runs at 30% power for 30 minutes to confirm no abnormal heating, smell or arcing; then ramp at {ramp} °C/h to 80% of target.",
            "Heat low points first so trapped air does not cause local dry-out; keep the spread between zones under 8 °C.",
            "Switch to PID holding near target, sample every 10 s, reduce power at +5 °C and trip at +15 °C with a logged alarm.",
        ]),
        ("3. Holding and records", [
            "Hold for {hold} h, recording every point every 30 minutes together with ambient temperature, wind and power readings.",
            "Pay particular attention to expansion loops, valves and supports: thermal movement there displaces blankets and creates local cold spots.",
            "For long holds, drop to 20–30% power and top up during off-peak tariff windows to cut electricity cost.",
        ]),
        ("4. Dismantling and acceptance", [
            "Cool at no more than {cool} °C/h, then isolate, prove dead, discharge and only then remove terminations and re-test insulation.",
            "The hand-over package includes the preheating plan, factory test reports, per-point records, energy statistics and exception log.",
            "Coil cables to a radius above 600 mm, seal connectors against moisture and record insulation values before storage so the next mobilisation is quick.",
        ]),
    ],
    "temperature-safety": [
        ("1. Where to measure", [
            "Place a measuring station at least every {seg} km of {dn} pipe, with four probes per station at top, bottom and both sides; use the average, not a single point.",
            "Surface-mount PT100 sensors with thermal paste and stainless clamps hold ±0.5 °C; route leads outside the insulation and strain-relieve them.",
            "Use a thermal imager for a quick survey at emissivity 0.85–0.95, then confirm any hot spot with a contact probe to avoid reading reflections as heat.",
        ]),
        ("2. Control logic", [
            "Control uses per-zone sampling, per-zone PID and master/slave power sharing, with output limited to {limit}% to protect each zone.",
            "Ramp by slope rather than step-setting the target; switch to holding automatically as the setpoint approaches to avoid overshoot.",
            "Drive total power from the coldest station so the whole section stays within 5 °C, keeping thermal stress low.",
        ]),
        ("3. Protection", [
            "Electrical protection: RCD at {rcd} mA with ≤0.1 s trip, phase-loss and over-current protection, plus insulation monitoring. Mechanical protection: over-temperature trip and fan-failure interlock.",
            "Follow one machine / one breaker / one RCD on site; lock the distribution board and prove dead before every re-termination.",
            "Suspend outdoor termination work in rain or snow, keep junction boxes sealed, and use 36 V lighting with ventilation for trench work.",
        ]),
        ("4. Handling exceptions", [
            "On an insulation alarm, reduce power first, then isolate zone by zone; check connector moisture and cable damage before any reset.",
            "A sudden local rise usually means missing insulation or overlapping cable turns; isolate, restore insulation, separate the turns, then verify the sensor.",
            "Control drift usually comes from a loose sensor lead or reversed compensating cable, not from the PID values — fix the wiring first.",
        ]),
    ],
    "energy-saving": [
        ("1. Where the heat goes", [
            "For {dn} with 50 mm insulation, steady-state loss is about {loss} W/m: roughly {p1}% through the insulation, {p2}% through supports and {p3}% at joints.",
            "Heat-up energy for {km} km by {dt} K is about {qneed} kWh. That energy is stored in the steel and insulation rather than wasted, but it sets installed capacity.",
            "Standing water raises losses sharply — up to {wet}% more when the pipe bottom is submerged — so draining and bedding in dry sand is usually cheaper than adding power.",
        ]),
        ("2. Insulation and windbreaks", [
            "Factory-made blankets have fewer joints than site-wrapped mineral wool and cut losses by 15–25%; an aluminium facing takes another 8% off radiation.",
            "A windbreak on the weather side cuts exposed-pipe loss by nearly a third when wind drops from 8 to 3 m/s.",
            "Removable boxes on valves, expansion joints and flanges pay for themselves quickly by removing the worst thermal bridges.",
        ]),
        ("3. Tariff strategy", [
            "Schedule the ramp in off-peak hours and hold at 20–30% power; with a 0.4 CNY/kWh peak-valley spread, a {km} km section saves about {money} CNY.",
            "Switch units in and out rather than running one lightly loaded: power factor falls from about 0.92 to 0.78 at light load, raising reactive losses.",
            "Install meters and loggers and build a kWh/m baseline so future quotations are based on measured data.",
        ]),
        ("4. Worked example", [
            "A {power} kW unit ramping for {hours} h and holding 24 h uses about {kwh} kWh theoretically; at {eff}% efficiency that becomes roughly {kwh2} kWh, or {kwhm} kWh/m — comparable with the table values above.",
        ]),
    ],
    "maintenance-fault": [
        ("1. Diagnosis order", [
            "If nothing heats, check three things first: incoming voltage, contactor pick-up and heating-circuit current. Only then look at sensors and setpoints.",
            "For trips, work in the order earth leakage → over-current → over-temperature: leakage usually means wet connectors, over-current a shorted or bunched cable, over-temperature missing insulation or a stopped fan.",
            "A reading that disagrees with reality is usually an open sensor or reversed compensating lead; measure the element resistance against the RTD table.",
        ]),
        ("2. Insulation and connectors", [
            "Measure phase-phase and phase-earth insulation after every move; below {insul} MΩ means drying is required. Replace seals every {jn} mating cycles.",
            "Pull-test crimped terminations, clean oxide from lugs and apply conductive paste to prevent contact resistance from climbing.",
            "Store cable reels at least 200 mm off the floor with moisture caps, in a store below 70% relative humidity.",
        ]),
        ("3. Power stage and cooling", [
            "Clean air filters every 500 h, or every 200 h on dusty sites. Replace noisy fan bearings immediately to avoid derating from poor cooling.",
            "Re-torque semiconductor clamps to the maker's figure and thermographically inspect busbar joints annually; a rise above 25 K means rework the contact surface.",
            "Above {cab} °C inside the cabinet, add forced ventilation or a cooling unit; heat causes HMI freezes and spurious protection trips.",
        ]),
        ("4. Spares and response", [
            "A practical spares kit is {sp1} connector sets, {sp2} PT100 probes, {sp3} fans and two sets of fuses and contactors, covering about 80% of field failures.",
            "Keep a unit log of running hours, fault codes and remedies; schedule a full service at 2,000 h.",
            "Remote monitoring catches trends early: slowly rising current points to contact resistance, a flattening curve to degraded insulation.",
        ]),
    ],
    "standards-acceptance": [
        ("1. Applicable standards", [
            "Design and construction commonly reference CJJ 28 for district heating networks, GB 50235 for industrial metallic piping and GB 50236 for field-erected piping welding.",
            "Electrical work follows GB 50194 for temporary site supplies and GB 50054 for low-voltage distribution, including earthing and RCD practice.",
            "Ramp rate, holding time and permitted spread must be written into the approved method statement; acceptance is judged against those values.",
        ]),
        ("2. Acceptance criteria", [
            "Record temperature per station every 30 minutes during holding; missing readings may not exceed 5% of the total and never two consecutive intervals.",
            "Spread limits: ≤5 °C across four points of one station and ≤8 °C between adjacent stations; exceedances require explanation and re-measurement.",
            "Insulation: ≥{insul} MΩ before energizing; set the running monitor alarm at 1 MΩ and reduce power below that.",
        ]),
        ("3. Hand-over documents", [
            "Preheating plan and calculations, factory test reports, cable insulation records, per-point temperature logs, energy statistics, exception log and as-built drawings.",
            "Records need time stamps and signatures; keep the raw electronic files so baselines can be rebuilt later.",
            "Where DCS integration is required, add the point list, protocol description and commissioning record.",
        ]),
        ("4. Typical disputes", [
            "Most disagreements concern far-end temperature and holding duration, which depend on probe placement and insulation condition; agree the probe layout drawing before work starts.",
            "For {dn} mains, define acceptance on station average temperature rather than a single extreme point.",
            "Energy figures are rarely a mandatory acceptance item but often a settlement basis — agree metering method and reference conditions in the contract.",
        ]),
    ],
    "cable-insulation": [
        ("1. Ampacity and cross-section", [
            "At {power} kW and {vout} the current is about {cur} A; with a 1.25× margin, copper cables in air can be sized at 4–6 A/mm² as an engineering rule.",
            "Apply 0.8–0.85 derating for bunched cables and one step lower for conduit or trench installation where heat cannot escape.",
            "Always check drop as well as ampacity: {clen} m of {csec} mm² gives about {drop}%, so raise voltage or enlarge the conductor beyond 5%.",
        ]),
        ("2. Insulation class", [
            "XLPE (90 °C continuous), silicone rubber (180 °C) and mica/glass (400 °C+) cover most duties; select for pipe wall temperature plus a 20 °C margin.",
            "Below −20 °C standard PVC sheaths stiffen and crack; use cold-flexible or silicone cable and avoid sharp bends during laying.",
            "A 3 mm high-temperature spacer between cable and pipe protects the sheath and improves heat spread.",
        ]),
        ("3. Joints and busbars", [
            "Crimp plus heat-shrink gives a double seal; pull-test samples and cap every connector during transport, since moisture is the leading cause of joint failure.",
            "Tin-plate busbar contacts and tighten diagonally in two passes: 20 N·m for M8 and 40 N·m for M10.",
            "Use two-stage busbars (main → branch) so no single point concentrates too many cables and overheats.",
        ]),
        ("4. Leakage and earthing", [
            "Wet-environment heating circuits need 30 mA RCD protection and equipotential bonding; earth resistance must stay below 4 Ω, measured separately if the pipe is used as an electrode.",
            "Energize the insulation monitor before power-up with a 1 MΩ alarm threshold; on alarm, reduce power and isolate section by section.",
            "Fit surge protection in thunderstorm season, separately for control and power circuits, to protect PLC and HMI.",
        ]),
    ],
    "field-measurement": [
        ("1. Contact sensors", [
            "PT100 offers accuracy and linearity for long-term monitoring; thermocouples respond faster and suit welding or local heating, with type K adequate from 0 to 400 °C.",
            "Clamp surface probes with paste and stainless band — any air gap reads 3–8 °C low.",
            "Use three- or four-wire connections on long leads and match compensating cable to the sensor type.",
        ]),
        ("2. Infrared and thermal imaging", [
            "An IR gun is fine for surveys at emissivity 0.85–0.95, avoiding direct sun and reflective angles.",
            "Thermal images reveal missing insulation and local overheating; archive one set every {seg} km as an acceptance annex.",
            "When IR and contact readings differ by more than 5 °C, trust the contact probe and check surface contamination.",
        ]),
        ("3. Distributed sensing", [
            "Distributed fibre sensing gives one measurement per metre with about 1 m location accuracy, well suited to lines over {km} km.",
            "Fix the fibre along the pipe crown with ties, keep bend radius above 100 mm and seal splice boxes.",
            "Sample every 60 s normally, or every 10 s during ramp-up to catch abnormal rates of rise.",
        ]),
        ("4. Records and review", [
            "Log time, station ID, four temperatures, average, ambient, wind, power, current and remarks.",
            "Before acceptance, review the trend: abrupt rate changes, unstable holding and inter-station spread are the three red flags.",
            "Keep electronic and paper records in parallel, filed by project number for later O&M comparison.",
        ]),
    ],
    "industry-trends": [
        ("1. Electrification and clean heating", [
            "Dual-carbon policy is pushing diesel air heaters and coal-fired dryers out; electric preheating is flameless and emission-free, which simplifies permits and site safety.",
            "Coal-to-electricity projects concentrate preheating load into two weeks before commissioning, so rental units dominate over capital purchase.",
            "Some regions offer off-peak or fuel-switch tariffs; stating the operating window in the plan directly reduces cost.",
        ]),
        ("2. Equipment formats", [
            "The market is moving from cabinet-plus-loose-cable to containerized stations that integrate power, distribution, control and fire protection, cutting site wiring.",
            "High-voltage direct inlet is gaining share on sections beyond 20 km, cutting losses from 6–9% to under 2%.",
            "Flexible large-section cable and quick connectors have shortened changeover from half a day to about an hour.",
        ]),
        ("3. Digital operation", [
            "4G/5G remote monitoring is now standard, letting owners watch curves and alarms from a phone with fewer staff on site.",
            "Preheating data feeds pipeline integrity systems directly, so acceptance records are generated once instead of re-typed.",
            "Power-prediction models using historical data now recommend ramp curves from weather and diameter, reducing trial and error.",
        ]),
        ("4. What it means for selection", [
            "Short projects favour rental mobile units; long multi-section programmes justify buying high-voltage sets with transformers.",
            "For {dn} and {km} km, write changeover time and far-end spread into the technical agreement — they matter more than nameplate power.",
            "Check whether the supplier can support calculations and acceptance documentation; that often decides the schedule more than the hardware.",
        ]),
    ],
    "faq-guide": [
        ("1. Power and time", [
            "For {dn} over {km} km and {dt} K, intact insulation requires about {qreal} kWh; completing it in {hours} h means roughly {prec} kW installed, plus a 1.2× field margin.",
            "When actual heat-up is slower than calculated, look first at insulation quality, water in the trench and wind, then at undervoltage reducing real output.",
            "Partial preheating is possible by valving or short-circuiting down to {seg} km zones, at proportionally lower power — but watch differential stress at the boundary.",
        ]),
        ("2. Cost and electricity", [
            "Electricity cost is roughly {power} kW × {hours} h × tariff; off-peak operation saves about 30%, and rental is normally quoted per day including transport and commissioning.",
            "With only a 200 kVA transformer, preheat in stages or bring a high-voltage set with a transformer; sustained over-capacity running trips breakers and stresses equipment.",
            "Track kWh/m — this project measured about {kwhm} kWh/m, a useful baseline for quoting similar work.",
        ]),
        ("3. Safety and compliance", [
            "RCD, earthing and insulation monitoring are mandatory. Use 36 V lighting in trenches and gas-test before entry on hydrocarbon lines.",
            "Preheating is temporary electrical work: raise a permit, name a supervisor and stop outdoor terminations in rain or snow.",
            "Complete documentation — plan, test reports, temperature logs, energy data and exception log — prevents rejection at hand-over.",
        ]),
        ("4. Common misconceptions", [
            "Bigger is not better: oversized power causes local overheating and thermal stress; 1.2× the calculated value is enough.",
            "Average temperature alone does not pass acceptance; station spread and far-end temperature decide it, and probe placement matters more than instrument accuracy.",
            "Changeover time is routinely ignored, yet on multi-section projects it often governs the schedule more than unit power.",
        ]),
    ],
}



PE_SELECT = [
    "Size the unit from the combined heat capacity of steel and insulation, then divide by the allowed heat-up time; a 1.15–1.25 safety factor covers start-up and end-of-line drop.",
    "On a 380 V site, plan 400–630 kW per kilometre in zones; where 10 kV is available, choose the high-voltage model and cut line losses.",
    "For buried, insulated pipe assume about {loss} W/m; bare pipe or a flooded trench needs 1.6–2.0× that figure, otherwise the schedule slips.",
    "If the diameter changes by more than two sizes within one section, size for the largest and trim the smaller runs with valves or short-circuit links.",
]

def product_text_en(p):
    r = rng("petext", p["id"])
    amb = pick(r, [-20, -15, -10, -5, 0, 5])
    km = pick(r, [1.5, 2, 2.5, 3, 4, 5])
    hours = pick(r, [18, 24, 30, 36])
    intro = pick(r, PE_INTRO).format(name=p["name_en"], cat=p["cat"]["en"], power=p["power"], vin=p["volt_in"],
                                     vout=p["volt_out"], freq=p["freq"], dn=p["dn"], temp=p["tmax"],
                                     ramp=p["ramp"], ctrl=p["ctrl"], ip=p["ip"], cool=p["cool"],
                                     weight=f"{p['weight']:,}", km=km, scene=p["cat"]["desc_en"].rstrip("."))
    struct = [pick(r, PE_STRUCT) for _ in range(3)]
    apply_ = pick(r, PE_APPLY).format(scene=p["cat"]["desc_en"].rstrip("."), dn=p["dn"], amb=amb,
                                      temp=p["tmax"], hours=hours)
    service = [pick(r, PE_SERVICE) for _ in range(2)]
    select = pick(r, PE_SELECT).format(loss=pick(r, [42, 48, 55, 62, 70]))
    faqs = [(q, a.format(dn=p["dn"], temp=p["tmax"], amb=amb, km=km, hours=hours, vin=p["volt_in"], ctrl=p["ctrl"]))
            for q, a in PE_FAQ[:3]]
    params = [
        ("Model", p["model"]), ("Category", p["cat"]["en"]), ("Rated power", f"{p['power']} kW"),
        ("Input voltage", p["volt_in"]), ("Output voltage", p["volt_out"]), ("Output frequency", p["freq"]),
        ("Max. preheating temperature", f"{p['tmax']} °C"), ("Recommended ramp rate", f"{p['ramp']} °C/h"),
        ("Applicable pipe size", f"up to {p['dn']}"), ("Temperature control", p["ctrl"]),
        ("Cooling", p["cool"]), ("Protection", p["ip"]), ("Efficiency", f"{p['eff']*100:.1f}%"),
        ("Weight", f"{p['weight']:,} kg"), ("Construction", spec_en(p["spec"])),
    ]
    return dict(intro=intro, struct=struct, apply=apply_, select=select, service=service, faqs=faqs, params=params)


def case_text_en(c):
    r = rng("cetext", c["id"])
    nset = c.get("nset", 3)
    seg = pick(r, [1.5, 2, 2.5, 3])
    loss0 = pick(r, [95, 110, 125, 140])
    loss = pick(r, [42, 48, 55, 62])
    ramp = pick(r, [4, 5, 6])
    dt = pick(r, [3, 4, 5])
    adv = pick(r, [1, 2, 3])
    kwh = pick(r, [38, 42, 46, 50])
    save = pick(r, [28, 32, 35])
    hours = pick(r, [36, 42, 48])
    peak = c["temp"] + pick(r, [3, 5])
    intro = pick(r, CE_INTRO).format(city=c["city_en"], ind=c["ind"]["en"], kw=c["kw"], dn=c["dn"],
                                     km=f"{c['km']:g}", temp=c["temp"], days=c["days"], amb=c["amb"],
                                     prov=c["prov_en"])
    solution = pick(r, CE_SOLUTION).format(power=c["power"], nset=nset, seg=seg, loss0=loss0, loss=loss, ramp=ramp)
    result = pick(r, CE_RESULT).format(days=c["days"], temp=c["temp"], dt=dt, adv=adv, kwh=kwh, hours=hours,
                                      peak=peak, save=save)
    params = [
        ("Location", f"{c['city_en']}, {c['prov_en']}, China"), ("Industry", c["ind"]["en"]),
        ("Pipe size", c["dn"]), ("Section length", f"{c['km']:g} km"), ("Target temperature", f"{c['temp']} °C"),
        ("Ambient temperature", f"{c['amb']} °C"), ("Installed power", f"{c['power']} kW × {nset}"),
        ("Duration", f"{c['days']} days"), ("Measured spread", f"±{dt} °C"), ("Energy use", f"{kwh} kWh/m"),
    ]
    return dict(intro=intro, challenge=pick(r, CE_CHALLENGE), solution=solution, result=result,
                quote=pick(r, CE_QUOTE), params=params, nset=nset, seg=seg)


def article_text_en(a):
    t = a["topic"]["slug"]
    r = rng("aetext", a["id"])
    dt = a["temp"] - a["amb"]
    msteel = 310 if a["dn"] in ("DN1000", "DN1100", "DN1200") else (430 if a["dn"] in ("DN1400", "DN1600", "DN1800", "DN2000") else 220)
    mtot = int(msteel * 0.47 * 1000 + 1500 * 4.18)
    qneed = mtot * dt * a["km"] * 1000 / 3600.0
    loss_eff = 0.22
    qreal = qneed * (1 + loss_eff)
    pavg = qreal / max(1, a["hours"])
    prec = pavg * 1.25
    loss0 = 48
    loss = a["loss"]
    cur = int(a["power"] * 1000 / (1.732 * 660 * 0.94))
    clen, csec = 220, 240
    drop = round(1.732 * cur * (clen / 1000) * 0.0184 * 1000 / csec / 660 * 100, 1)
    seg = round(a["km"] / 3, 1) or 1.0
    ctx = dict(angle=a["angle_en"], dn=a["dn"], km=f"{a['km']:g}", temp=a["temp"], amb=a["amb"], dt=dt,
               kw=a["kw"], hours=a["hours"], power=a["power"], msteel=msteel, mtot=mtot,
               qneed=f"{qneed:,.0f}", qreal=f"{qreal:,.0f}", pavg=f"{pavg:,.0f}", prec=f"{prec:,.0f}",
               loss0=loss0, loss1=loss0 * 3, loss=loss, thick=50, cur=f"{cur:,}", clen=clen, csec=csec,
               drop=drop, seg=f"{seg:g}", insul=pick(r, [4, 5, 10]), ramp=pick(r, [4, 5, 6]),
               hold=pick(r, [8, 12, 16, 24]), cool=pick(r, [3, 4, 5]), limit=pick(r, [90, 95]),
               rcd=pick(r, [30, 50, 100]), wet=pick(r, [35, 45]), p1=62, p2=23, p3=15,
               money=f"{int(a['power']*a['hours']*0.4):,}", kwh=f"{int(a['power']*a['hours']):,}",
               kwh2=f"{int(a['power']*a['hours']/0.96):,}", kwhm=f"{int(a['power']*a['hours']/0.96/(a['km']*1000)):,}",
               eff=96, cab=pick(r, [45, 50]), sp1=3, sp2=6, sp3=2, jn=10, loss_eff=loss_eff, losspct=(1-loss_eff)*100, vout=pick(r,["660V","380V","1000V"]))
    intro = pick(r, AE_INTRO).format(**ctx)
    sections = [(h2, [pp.format(**ctx) for pp in paras]) for h2, paras in AE_SECTIONS[t]]
    table = None
    if t == "selection-power-calculation":
        table = [("DN400–DN600", "160–315", "1.5–3"), ("DN700–DN900", "315–630", "2–5"),
                 ("DN1000–DN1200", "630–1000", "3–8"), ("DN1400–DN1600", "1000–1600", "4–12"),
                 ("DN1800–DN2000", "1600–2500", "6–16")]
    return dict(intro=intro, sections=sections, table=table, ctx=ctx)
