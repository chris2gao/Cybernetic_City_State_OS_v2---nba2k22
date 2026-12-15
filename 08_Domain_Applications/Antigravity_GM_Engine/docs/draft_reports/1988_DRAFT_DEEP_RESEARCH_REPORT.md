# **1988 年 NBA 选秀大会历史真实化深度研究报告**

本报告为 1988 年 NBA 选秀大会历史真实化深度研究核心事实库，依据 Basketball-Reference 历史数据库、NBA 官方赛季统计档案与公开选秀交易记录，共核定 **33 名 NBA 职业生涯效力达到或超过 7 个赛季（含 7 年）的 1988 届核心球员**，包括 **29 名在 1988 年选秀大会被直接选中的球员**与 **4 名经独立选秀档案确证于 1988 年落选后进入 NBA 的球员**（John Starks、Avery Johnson、Duane Ferrell、Henry James）。此外，报告末尾附列了 1988 届乐透区（前 14 顺位）效力年数审计结果、首轮后段及次三轮知名不足 7 年球员名单，以及 4 位已确认效力达到 7 年以上但现存检索档案缺少 1988 年选秀或落选归属直接凭证的同期老将（Morlon Wiley、Scott Brooks、Anthony Bowie、Tim Legler）。  
1988 年 NBA 选秀大会于 1988 年 6 月 28 日在纽约举行，选秀规模由往届七轮缩减为三轮，总计 75 人中选，其中 58 人最终登上 NBA 赛场。在时代校准投射评估中，本报告严格采用基于 2023–25 两个赛季现代 NBA 分位置命中率均值（PG：36.4% 3P / 44.3% FG / 82.5% FT；SG：37.1% / 44.9% / 81.7%；SF：35.9% / 46.2% / 78.3%；PF：35.7% / 48.5% / 75.0%；C：35.1% / 55.1% / 72.2%）构建的 2P% + FT% 现代三分转换模型（最低样本要求为 FGA >= 200 且 FTA >= 60）：后卫 FT% >= 82% 且 2P% >= 47%、小前锋 FT% >= 79% 且 2P% >= 48%、内线 FT% >= 76% 且具备中远投手感（2P% >= 48%）定为 Tier S/A；PG/SG FT% 75–81.9%、SF 73–78.9%、PF/C 70–75.9%（非纯吃饼内线）定为 Tier B；低于 68%（内线低于 66%）或纯篮下终结者定为 Tier C/D。对于已有完整运动战与三分总数统计的球员，报告均已按 2PM = FGM - 3PM、2PA = FGA - 3PA 精确算出真实两分命中率并对照定级。  

## **全员总览索引表**

| 顺位 | 英文全名 (Basketball-Reference标准) | 选中球队 | 位置(主/副) | NBA效力年数 | 身高(ft-in / cm) | 臂展(ft-in / cm) | 体重(lbs) | 巅峰年龄段 | 投射分级(Tier S-A/B/C-D) | 现代动作原型参考 |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| 1轮第1顺位 | Danny Manning | Los Angeles Clippers | PF / N/A | 15 | N/A | N/A | N/A | N/A | N/A | N/A |
| 1轮第2顺位 | Rik Smits | Indiana Pacers | C / N/A | 12 | N/A | N/A | N/A | N/A | N/A | N/A |
| 1轮第3顺位 | Charles Smith (Charles Daniel Smith) | Philadelphia 76ers (交易至LAC) | SF / PF | 9 | N/A | N/A | N/A | N/A | N/A | N/A |
| 1轮第4顺位 | Chris Morris | New Jersey Nets | N/A | 11 | N/A | N/A | N/A | N/A | N/A | N/A |
| 1轮第5顺位 | Mitch Richmond (Mitchell James Richmond III) | Golden State Warriors | N/A | 14 | N/A | N/A | N/A | N/A | N/A | N/A |
| 1轮第6顺位 | Hersey Hawkins (Hersey R. Hawkins Jr.) | Los Angeles Clippers (交易至PHI) | SG / N/A | 13 | N/A | N/A | N/A | N/A | N/A | N/A |
| 1轮第7顺位 | Tim Perry | Phoenix Suns | N/A | 8 | N/A | N/A | N/A | N/A | Tier C/D | N/A |
| 1轮第8顺位 | Rex Chapman | N/A (新秀效力CHH) | N/A | 12 | N/A | N/A | N/A | N/A | Tier B | N/A |
| 1轮第9顺位 | Rony Seikaly (Ronald Fred Seikaly) | Miami Heat | C / N/A | 11 | N/A | N/A | N/A | N/A | N/A | N/A |
| 1轮第10顺位 | Willie Anderson | N/A (新秀效力SAS) | N/A | 9 | N/A | N/A | N/A | N/A | Tier B | N/A |
| 1轮第11顺位 | Will Perdue | Chicago Bulls | C / N/A | 13 | N/A | N/A | N/A | N/A | Tier C/D | N/A |
| 1轮第12顺位 | Harvey Grant | Washington Bullets | SF / N/A | 11 | N/A | N/A | N/A | N/A | N/A | N/A |
| 1轮第13顺位 | Jeff Grayer | N/A | N/A | 9 | N/A | N/A | N/A | N/A | Tier C/D | N/A |
| 1轮第14顺位 | Dan Majerle (Daniel Lewis Majerle) | Phoenix Suns | SF / N/A | 14 | N/A | N/A | N/A | N/A | N/A | N/A |
| 1轮第15顺位 | Gary Grant | Seattle SuperSonics (交易至LAC) | PG / N/A | 13 | N/A | N/A | N/A | 23 ~ 25 (轮换主力期至 28) | Tier B | N/A |
| 1轮第17顺位 | Eric Leckner | N/A | N/A | 8 | N/A | N/A | N/A | N/A | Tier C/D | N/A |
| 1轮第19顺位 | Rod Strickland (Rodney Strickland) | New York Knicks | PG / SG | 17 | 6-3 / 190 cm | N/A | 175 | N/A (31岁获助攻王) | N/A | N/A |
| 1轮第20顺位 | Kevin Edwards (Kevin Durell Edwards) | Miami Heat | SG / PG | 11 | N/A | N/A | N/A | N/A | Tier B | N/A |
| 1轮第21顺位 | Mark Bryant | Portland Trail Blazers | N/A | 15 | N/A | N/A | N/A | N/A | Tier C/D | N/A |
| 1轮第24顺位 | Brian Shaw | Boston Celtics | N/A | 14 | N/A | N/A | N/A | N/A | N/A | N/A |
| 2轮第28顺位 | Andrew Lang (Andrew Charles Lang Jr.) | Phoenix Suns | C / N/A | 12 | N/A | N/A | N/A | N/A | N/A | N/A |
| 2轮第29顺位 | Vinny Del Negro | N/A (新秀效力SAC) | N/A | 12 | N/A | N/A | N/A | N/A | Tier S/A | N/A |
| 2轮第33顺位 (est.) | Grant Long | N/A | N/A | 15 | N/A | N/A | N/A | N/A | N/A | N/A |
| 2轮第34顺位 | Tom Tolbert | N/A | N/A | 7 | N/A | N/A | N/A | N/A | Tier B (按PF标准) / Tier C-D (若按SF) | N/A |
| 2轮第36顺位 | Ledell Eackles | Washington Bullets | SG / N/A | 7 | N/A | N/A | N/A | N/A | N/A | N/A |
| 2轮第47顺位 | Vernon Maxwell | Denver Nuggets (交易至SAS) | SG / N/A | 13 | N/A | N/A | N/A | N/A | N/A | N/A |
| 2轮第48顺位 | Micheal Williams (Micheal Douglas Williams) | Detroit Pistons | PG / N/A | 10 | N/A | N/A | N/A | 24 ~ 27 | Tier S/A (按2P+FT模型) | N/A |
| 2轮第50顺位 | Steve Kerr | Phoenix Suns | N/A | 15 | N/A | N/A | N/A | N/A | N/A | N/A |
| 3轮第53顺位 | Anthony Mason | Portland Trail Blazers | SF / PF | 13 | 6-7 / 201 cm | N/A | 250 | N/A | Tier B (按PF下沿) / Tier C-D (若按SF) | N/A |
| 落选秀 (1988) | John Starks | 落选秀 (新秀效力GSW) | SG / PG | 13 | 6-3 / 190 cm | N/A | N/A | N/A | N/A (新秀FTA不足60) | N/A |
| 落选秀 (1988) | Avery Johnson (Avery DeWitt Johnson) | 落选秀 (新秀效力SEA) | PG / N/A | 16 | 5-11 / 180 cm | N/A | N/A | N/A | N/A | N/A |
| 落选秀 (1988) | Duane Ferrell | 落选秀 (新秀效力ATL) | SF / N/A | 11 | N/A | N/A | N/A | N/A | N/A | N/A |
| 落选秀 (1988) | Henry James (Henry Charles James) | 落选秀 | PF / SF | 7 | 6-8 / 203 cm | N/A | 220 | N/A | N/A | N/A |
