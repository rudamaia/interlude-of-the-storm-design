# Dark Fighter equipment

## Class legality

| Class | Weapon configuration | Armor |
|---|---|---|
| Dark Fighter (31) | No Grade sword, blunt, greatsword, polearm, dagger or bow. Optional No Grade shield with sword or blunt. | Light or heavy |
| Palus Knight (32), Shillien Knight (33), Shillien Templar (106) | One-handed sword or one-handed blunt with a required shield. | Heavy |
| Bladedancer (34), Spectral Dancer (107) | Dual swords. | Light or heavy |
| Assassin (35) | Dagger or bow. | Light or heavy |
| Abyss Walker (36), Ghost Hunter (108) | Dagger. | Light or heavy |
| Phantom Ranger (37), Ghost Sentinel (109) | Bow. | Light or heavy |

Shield eligibility requires a class that permits a shield and a compatible one-handed sword or one-handed blunt. Daggers, dual swords, greatswords, polearms and bows use configurations without a shield. Validate handedness against the Interlude equipment rules. For example, Barakiel's Axe #8680 is a one-handed blunt despite its client group body-part value. [Interlude Barakiel's Axe](https://l2place.com/en/db/interlude/item/barakiels-axe/)

## Grade and transfer rules

- Confirm one weapon configuration and one armor set per grade. The weapon and its shield are a single choice. A confirmed selection stays locked until the next grade in that category. Equipped armor supplies the chest icon, chest and legs, gloves and boots. Full-body items occupy both chest and legs. Use matching pieces where available and designate same-grade generic gloves or boots where no dedicated piece exists. Exclude helmets. Preserve Interlude set bonuses under this MOBA piece rule. The associated shield adds the original conditional bonus when its armor set is active.
- Grade unlocks leave current gear, stats, set bonuses and visuals active until each replacement is confirmed. Weapon and armor may progress independently, manually or from a template. Unapplied template choices can be changed during the match. A player can confirm any eligible higher unlocked grade and discard superseded choices for that category. An eligible lower-grade configuration may carry forward across a class transfer.
- Validate the whole loadout against the destination class before transferring. Keep the current class, gear and skills while either category is incompatible. Allow the player to pick compatible replacements from eligible unlocked grades. Apply the destination class, required replacements, visuals, bonuses and skill changes in a single transaction. If an automatic template cannot supply the complete compatible loadout, leave the transfer pending for correction. A pending transfer grants no skills or passives from the destination class, and later unlocks never bypass its prerequisites. With a compatible loadout, the transfer can commit while optional upgrades remain pending.

## Interlude item matrix

Each cell lists the shared catalog for that grade and family. Filter by the class table before presenting choices. Armor IDs identify the set chest or full-body item. [Machine-readable catalog](../fighter-gear.tsv)

| Family | NG (1) | D (10) | C (20) | B (30) | A (35) | S (40) |
|---|---|---|---|---|---|---|
| Sword | Falchion #68 | Elven Long Sword #2499 | Samurai Longsword #135 | Sword of Damascus #79 | Dark Legion's Edge #2500 | Forgotten Blade #6364 |
| Blunt | Buzdygan #155 | Bonebreaker #159 | Yaksa Mace #2503 | Deadman's Glory #171 | Barakiel's Axe #8680 | Basalt Battlehammer #6365 |
| Greatsword | Zweihander #5284 | Claymore #70 | Berserker Blade #5286 | Guardian Sword #7883 | Sword of Ipos #8679 | Heaven's Divider #6372 |
| Polearm | Long Spear #16 | Glaive #297 | Orcish Poleaxe #299 | Lance #97 | Tiphon's Spear #8683 | Saint Spear #6370 |
| Dagger | Shining Knife #217 | Mithril Dagger #225 | Crystal Dagger #228 | Demon Dagger #234 | Naga Storm #8682 | Angel Slayer #6367 |
| Bow | Composition Bow #273 | Light Crossbow #280 | Eminence Bow #286 | Bow of Peril #287 | Shyeed's Bow #8684 | Draconic Bow #7575 |
| Dual | — | — | Katana*Katana #2582 | Samurai Long Sword*Samurai Long Sword #2626 | Damascus*Damascus #5706 | Tallum Blade*Dark Legion's Edge #6580 |
| Shield | Bone Shield #625 | Brigandine Shield #2493 | Composite Shield #107<br>Full Plate Shield #2497 | Doom Shield #110<br>Zubei's Shield #633<br>Avadon Shield #673 | Dark Crystal Shield #641<br>Shield of Nightmare #2498 | Imperial Crusader Shield #6377 |
| Light | Wooden Breastplate #23 | Manticore Skin Shirt #395 | Plated Leather #398<br>Drake Leather Armor #401<br>Theca Leather Armor #400 | Blue Wolf Leather Armor #2391<br>Leather Armor of Doom #2392<br>Zubei's Leather Shirt #2384<br>Avadon Leather Armor #2390 | Dark Crystal Leather Armor #2385<br>Tallum Leather Armor #2393<br>Nightmarish Leather Armor #2394<br>Majestic Leather Armor #2395 | Draconic Leather Armor #6379 |
| Heavy | Bronze Breastplate #26 | Brigandine Tunic #352 | Composite Armor #60<br>Full Plate Armor #356 | Blue Wolf Breastplate #358<br>Doom Plate Armor #2381<br>Zubei's Breastplate #357<br>Avadon Breastplate #2376 | Dark Crystal Breastplate #365<br>Tallum Plate Armor #2382<br>Armor of Nightmare #374<br>Majestic Plate Armor #2383 | Imperial Crusader Breastplate #6373 |

## Catalog decisions

- The extracted Interlude client names are canonical for this tree. The requested names Flanged Mace and Great Spear refer to the same item IDs as Buzdygan #155 and Long Spear #16. Use the Interlude names as a scoped naming correction. The local weapon data places Buzdygan in the one-hand slot and Long Spear in the two-hand slot. Composition Bow #273 is the local client name for the requested Composite Bow. [Buzdygan name history and ID](https://la2wiki.com/high-five/item/flanged-mace) · [Flanged Mace ID in an Interlude listing](https://l2spawn.com/en/guide/interlude/item/155-flanged-mace/) · [Long Spear name history and ID](https://la2wiki.com/interlude/item/long-spear)
- Select Damascus*Damascus #5706 for A-grade dual swords and Tallum Blade*Dark Legion's Edge #6580 for S grade. Include the B-grade Doom, Zubei and Avadon shields. Doom Shield and Avadon Shield activate their named sets' shield bonuses. Zubei's Shield is a standalone shield choice. The Blue Wolf armor records specify no shield component.
- IDs, base item names and grade codes were checked against the local Itemname-e, Armorgrp and Weapongrp Interlude tables. The grade codes run from 0 for No Grade through 5 for S. The owner approved the equipment catalog in decision 114. Dark Fighter restrictions and transfer behavior are delegated design decisions. Component asset verification and numerical tuning remain implementation work.
