# Human Fighter HP/MP growth


## HP/MP growth — decision 116
Owner approved C2 mapping MOBA 1/10/20/30/40 to Interlude 1/20/40/68/80, piecewise linear effective level. Normalize intermediate growth segments to meet the next class base anchor continuously, preserving source endpoints and no artificial promotion bonus. For a segment of length N, source base B, increment A and next base C, use M=2*(C-B-A*N)/(N*(N+1)); evaluate B+A*n+M*n*(n+1)/2. Keep final segment source coefficient. Third-job kit unlock at MOBA 30 does not move the original growth boundary at effective level 76. Apply racial CON/MEN multipliers separately; preserve resource percentages. No CP. See [HP-MP-GROWTH.md](hp-mp-growth.md). This is a MOBA adaptation, not verified retail data. Dark Fighter numeric validation and Unity integration remain pending.

Source: https://github.com/Hl4p3x/L2JServer_C6_Interlude/tree/f3d3b329657c0f031dab107e6d4ceb5ddad0bea6 ; dist/game/data/stats/playerTemplates.xml and statBonus.xml; java/org/l2jserver/gameserver/model/skills/Formulas.java. Historical formula corroboration: https://github.com/oonym/l2InterludeServer/blob/4a89de6427a4148308aaedc24f87c5db93b35f40/L2J_Server/java/net/sf/l2j/gameserver/skills/Formulas.java . Independent coefficient corroboration unavailable. All source HP mods .37, MP mods .14; CON43=1.58, MEN25=1.28.

|ID|Class|Base level|HP base|HP add|MP base|MP add|
|---|---|---|---|---|---|---|
|0|Human Fighter|1|80|11.83|30|5.46|
|1|Warrior|20|327|33|144|9.9|
|4|Knight|20|327|29.7|144|9.9|
|7|Rogue|20|327|27.5|144|9.9|
|2|Gladiator|40|1044|49.4|359.1|19.5|
|3|Warlord|40|1044|54.6|359.1|19.5|
|5|Paladin|40|972.3|46.8|359.1|19.5|
|6|Dark Avenger|40|972.3|46.8|359.1|19.5|
|8|Treasure Hunter|40|924.5|41.6|359.1|19.5|
|9|Hawkeye|40|924.5|44.2|359.1|19.5|
|88|Duelist|76|3061.8|63.08|1155.6|24.9|
|89|Dreadnought|76|3274.2|69.72|1155.6|24.9|
|90|Phoenix Knight|76|2883.9|59.76|1155.6|24.9|
|91|Hell Knight|76|2883.9|59.76|1155.6|24.9|
|93|Adventurer|76|2623.7|53.12|1155.6|24.9|
|92|Sagittarius|76|2729.9|56.44|1155.6|24.9|

All six routes checked monotonic across 40 levels. CSV values rounded to six decimal places for export; formula is authoritative. No equipment or skills included. Delayed class choice behavior not specified by this table (assumes on-time transfers).


## Dark Fighter growth validation
Same pinned C6 source and decision 116 method. STR/DEX/CON/INT/WIT/MEN 41/34/32/25/12/26; CON32 multiplier 1.14, MEN26 multiplier 1.30. All four routes monotonic across 40 levels; shared MP confirmed. Source coefficients HP .37 and MP .14. See [dark-fighter-hp-mp.csv](../../Reference/fighter/dark-fighter-hp-mp.csv). On-time transfers assumed; delayed transfer and Unity integration pending. Independent coefficient corroboration remains pending.

|ID|Class|Base level|HP base|HP add|MP base|MP add|
|---|---|---|---|---|---|---|
|31|DE Fighter|1|94.0|13.65|30.0|5.46|
|32|Palus Knight|20|379.0|35.20|144.0|9.90|
|33|Shillien Knight|40|1143.8|54.60|359.1|19.50|
|34|Bladedancer|40|1143.8|58.50|359.1|19.50|
|35|Assassin|20|379.0|33.00|144.0|9.90|
|36|Abyss Walker|40|1096.0|49.40|359.1|19.50|
|37|Phantom Ranger|40|1096.0|52.00|359.1|19.50|
|106|Shillien Templar|76|3374.0|69.72|1155.6|24.90|
|107|Spectral Dancer|76|3533.3|74.70|1155.6|24.90|
|108|Ghost Hunter|76|3113.8|63.08|1155.6|24.90|
|109|Ghost Sentinel|76|3220.0|66.40|1155.6|24.90|


117. Owner approved delayed class transfer resource behavior: team level and natural HP/MP growth continue while the current class remains active. On transfer recalculate maxima for the selected class at current effective level and preserve current HP/MP percentages, without bonus healing, shot refill or cooldown reset. Implementation proposal (not separately owner-approved): extend the current normalized segment beyond its next growth anchor using its terminal derivative, rather than extrapolating quadratic acceleration; verify against all legal delayed-transfer routes before adoption. Shared ancestry segments have identical next base anchors in the current Fighter dataset. Decision 116 on-time tables remain unchanged. HP/MP growth design baseline complete for both Fighter races; independent coefficient corroboration and Unity implementation/tests remain outstanding. Regeneration and skill/equipment modifiers are separate balance work.
