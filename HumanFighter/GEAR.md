# Human Fighter equipment

Decisions 61–73 and 114 in the [decision log](../docs/history/decisions.md) govern equipment. Both fighter trees share [77 approved entries](../fighter-gear.tsv) across six grades. Class and weapon restrictions still apply.

## Interlude item matrix

| Family | NG (1) | D (10) | C (20) | B (30) | A (35) | S (40) |
|---|---|---|---|---|---|---|
| Sword | Falchion #68 | Elven Long Sword #2499 | Samurai Longsword #135 | Sword of Damascus #79 | Dark Legion's Edge #2500 | Forgotten Blade #6364 |
| Blunt | Buzdygan #155 | Bonebreaker #159 | Yaksa Mace #2503 | Deadman's Glory #171 | Barakiel's Axe #8680 | Basalt Battlehammer #6365 |
| Greatsword | Zweihander #5284 | Claymore #70 | Berserker Blade #5286 | Guardian Sword #7883 | Sword of Ipos #8679 | Heaven's Divider #6372 |
| Polearm | Long Spear #16 | Glaive #297 | Orcish Poleaxe #299 | Lance #97 | Tiphon's Spear #8683 | Saint Spear #6370 |
| Dagger | Shining Knife #217 | Mithril Dagger #225 | Crystal Dagger #228 | Demon Dagger #234 | Naga Storm #8682 | Angel Slayer #6367 |
| Bow | Composition Bow #273 | Light Crossbow #280 | Eminence Bow #286 | Bow of Peril #287 | Shyeed's Bow #8684 | Draconic Bow #7575 |
| Shield | Bone Shield #625 | Brigandine Shield #2493 | Composite Shield #107<br>Full Plate Shield #2497 | Doom Shield #110<br>Zubei's Shield #633<br>Avadon Shield #673 | Dark Crystal Shield #641<br>Shield of Nightmare #2498 | Imperial Crusader Shield #6377 |
| Light | Wooden Breastplate #23 | Manticore Skin Shirt #395 | Plated Leather #398<br>Drake Leather Armor #401<br>Theca Leather Armor #400 | Blue Wolf Leather Armor #2391<br>Leather Armor of Doom #2392<br>Zubei's Leather Shirt #2384<br>Avadon Leather Armor #2390 | Dark Crystal Leather Armor #2385<br>Tallum Leather Armor #2393<br>Nightmarish Leather Armor #2394<br>Majestic Leather Armor #2395 | Draconic Leather Armor #6379 |
| Heavy | Bronze Breastplate #26 | Brigandine Tunic #352 | Composite Armor #60<br>Full Plate Armor #356 | Blue Wolf Breastplate #358<br>Doom Plate Armor #2381<br>Zubei's Breastplate #357<br>Avadon Breastplate #2376 | Dark Crystal Breastplate #365<br>Tallum Plate Armor #2382<br>Armor of Nightmare #374<br>Majestic Plate Armor #2383 | Imperial Crusader Breastplate #6373 |
| Dual | — | — | Katana*Katana #2582 | Samurai Long Sword*Samurai Long Sword #2626 | Damascus*Damascus #5706 | Tallum Blade*Dark Legion's Edge #6580 |

## Equipment behavior

- Select a weapon configuration and an armor set per grade. A shield belongs to the weapon configuration and needs a compatible one-handed sword or blunt. Class legality filters the catalog.
- Set selection uses the original chest icon and equips the chest, legs, gloves and boots together. Full-body pieces cover chest and legs. Use dedicated gloves and boots where available and same-grade generic pieces where needed. Helmets are excluded from visuals, stats and set completion. The associated shield activates its separate set bonus.
- A grade unlock leaves current gear, stats, visuals and set bonuses active until replacement. Weapon and armor can progress independently through manual choices or templates. Future template choices can be edited. Each category can skip pending intermediate grades and applied choices stay locked until the next grade.

## Item identity

IDs, base names and grade codes were checked against the local Interlude Itemname-e, Weapongrp and Armorgrp records. The No Grade picks requested as Flanged Mace, Great Spear and Composite Bow appear in those tables as Buzdygan #155, Long Spear #16 and Composition Bow #273. Armor IDs identify the chest or full-body item. Fighter sessions resolve the loadout and pass the resulting equipment bonuses to the resource calculation. The workshop shows the imported outfit and its contributions to the six primary attributes, HP, MP and physical attack.

## Workshop outfit components

The workshop resolves the chest's Itemname-e set members and includes dedicated gloves and boots omitted from the bonus requirements. This adds Manticore Skin Gloves #2448, Brigandine Gauntlets #2449 and Brigandine Boots #2425, Plated Leather Gloves #2455, Drake Leather Gloves #2461, Theca Leather Gloves #2460, Composite Boots #64, Full Plate Gauntlets #2462 and Full Plate Boots #2438. Bronze Breastplate uses Bronze Gaiters #34.

The prototype uses same-grade Gloves #49 and Leather Shoes #37 for Wooden, Leather Gloves #50 and Boots #39 for Bronze, and Mithril Gauntlets #608 for Composite. The selected Wooden gloves and Composite gauntlets share the corresponding outfit's Interlude texture family. These are workshop accessory selections under the approved same-grade rule.

Workshop stats use the Armorgrp component totals and Weapongrp weapon and shield values. The set effect text and matching-shield requirements come from Itemname-e. The shared catalog exposes typed set modifiers, including shield and bow conditions. The two Doom sets mention a larger breath gauge without specifying a magnitude. Match combat still needs to apply the secondary modifiers to the corresponding events.
