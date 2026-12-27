# Elven Fighter

Decisions 296–297 record the delegated Elf martial baseline. Decisions 308–318 supersede it where specified and close the joint Starter / Temple Knight / Eva’s Templar review; Singer and Scout branches remain open. The [class overlay](../../Shared/elven-fighter-design.json) references the existing Fighter kits and only records changes, alternate inheritance or new class identities. Match levels refer to this MOBA. Original acquisition is available in the wiki as reference.

## Progression and controls

| Level | Class | Q | W | E | D | R |
|---:|---|---|---|---|---|---|
| 1 | Elven Fighter | Power Strike by sword, blunt or greatsword. Mortal Blow by dagger. Power Shot by bow. | Elemental Heal | | | |
| 10 | Elven Knight | Power Strike | Aggression | Entangle | Elemental Heal | |
| 20 | Temple Knight | Tribunal | Aggression / Aura of Hate | Entangle | Elemental Heal | |
| 30 | Eva's Templar | Tribunal | Aggression / Aura of Hate | Entangle / Shield Bash | Elemental Heal / Touch of Life | Vengeance / Magical Mirror |
| 20 | Swordsinger | Arrest / Poison Recovery | Entangle / Deflect Arrow¹ | Sword Symphony | Elemental Heal / Cure Bleeding | |
| 30 | Sword Muse | Arrest / Poison Recovery | Entangle / Deflect Arrow¹ | Sword Symphony / Psycho Symphony | Elemental Heal / Cure Bleeding | Song of Silence |
| 10 | Elven Scout | Mortal Blow / Bleed with dagger | Power Shot / Stun Shot with bow | Entangle | Elemental Heal | |
| 20 | Plains Walker | Deadly Blow | Backstab | Blinding Blow / Sand Bomb | Elemental Heal / Switch | |
| 30 | Wind Rider | Lethal Blow | Backstab | Blinding Blow / Sand Bomb | Elemental Heal / Bluff | Dodge |
| 20 | Silver Ranger | Stun Shot | Double Shot / Burst Shot | Entangle | Elemental Heal / Rapid Fire | |
| 30 | Moonlight Sentinel | Stun Shot | Lethal Shot / Burst Shot | Hamstring Shot | Elemental Heal / Rapid Fire | Evade Shot |

¹ Requires the Elven Knight Deflect Arrow talent.

Slash-separated skills on a single key are Tap / Hold with independent cooldowns. Polearms retain their multi-target basic attack at level 1. The first job on each route uses the shared level-15 talent tier, with tiers 25 and 35 at the next two jobs. Level 5 is Tattoos only.

### Elf-specific changes

- **Elemental Heal** is the Elf's early sustain spell. Use the original self-heal role, shared spell-shot rules, MP cost and cast commitment. It restores missing HP within its heal amount regardless of enemy availability. Retain Drain Health on Dark Fighter with its existing damage-based recovery. Both skills keep their original roles and values.
- **Entangle** is a targeted movement slow. Use it for spacing and peel. Moonlight Sentinel evolves it into the bow-based Hamstring Shot. Rapid Fire remains a timed bow stance with the original attack-speed and range trade-off. It retains its P.Atk bonus as well. Its attack-speed component suppresses the matching Rapid Shot fallback while active.
- **Knight** keeps Power Strike until Tribunal upgrades Q. Tribunal preserves its own critical-rate effect and uses its own damage, without the Shillien Judgment bleed. Heavy armor and a shield define the tank route, with Guard Stance evolving into Shield Fortress. Storm, Life and Attractive Cubics use the shared automatic lifecycle and independent proc timers. Preserve lightning damage, healing and threat roles respectively. Attractive Cubic does not automatically force targeting on player heroes. Touch of Life is the explicit third-job rescue cast, with a health cost and the established eligible ally/self targeting rules for Touch of Life.
- **Singer** uses sword or blunt, Light armor and an optional shield. Songs use keys 1–4 and the same segmented casting rules as the dancer. Each song applies and spends MP when its segment completes. Interruption preserves completed segments. Groups contain learned songs only. Song of Silence is a separate R control cast, without a group binding. The existing suppression families handle matching song and passive effects. For example, Song of Earth suppresses Defense Aura while its equivalent active defense bonus applies.
- **Wind Rider and Moonlight Sentinel** use Dodge and Evade Shot respectively. Dodge is a short defensive evasion window. Evade Shot is a bow shot with an evasion window. Preserve physical skill evasion and the existing valid-hit and equipment rules. Keep their individual source effects and weapon predicates.

### Song groups

| Key | Group | Swordsinger | Sword Muse additions |
|---|---|---|---|
| 1 | Offense | Hunter | Champion |
| 2 | Recovery | Life, Vitality | Renewal, Meditation |
| 3 | Defense | Earth, Warding, Invocation, Flame Guard, Storm Guard | |
| 4 | Mobility | Water, Wind | |

Songs and dances use the same [segmented cast policy](../../Shared/dancer-singer-design.json). One input starts one continuous animation and casts the learned members in acquisition order. At each segment’s completion, apply the original timed buff to the caster and eligible allies currently in range and charge that segment’s MP. The surcharge counts eligible active songs and dances on the caster. Inner Rhythm applies its existing ×0.8 cost multiplier. Forced or voluntary interruption preserves completed buffs and their MP charges. Stopping before a segment completes spends nothing for that segment. Completed buffs persist after leaving range or caster death. Same-group buffs use the shared replacement rules. Song of Silence and hostile dances are outside the active support-buff count. Match acquisition levels and handling insufficient MP during a sequence remain shared implementation work.

### Talent differences

- Elven Scout, Plains Walker and Silver Ranger reuse the respective Assassin, Abyss Walker and Phantom Ranger sets. Wind Rider reuses Ghost Hunter's set (Skill Mastery, Assassination, Acrobatic Move). Moonlight Sentinel retains Skill Mastery and Acrobatic Move and takes Archery in place of Fatal Counter Mastery.
- Elven Knight offers Magic Resistance, Focus Mind or Deflect Arrow, reusing the existing timed talent under decision 193. Temple Knight reuses Shillien Knight’s full Shield Mastery, Sword Blunt Mastery and Final Fortress set. Aegis remains natural. Eva's Templar offers Knighthood, Cubic Mastery (20% shorter independent cubic attempt intervals) or Touch of Life Mastery (25% lower caster HP cost, unchanged recipient effects). Fortitude is a natural third-job tank passive under decision 317.
- Swordsinger reuses Martial Discipline and Arcane Ritual and adds **Symphonic Reach**, an area-size specialization for Sword Symphony. Sword Muse offers Inner Rhythm, Sword Blunt Mastery or **Silent Verse**, which reduces the MP cost of Song of Silence. Numerical values for new specializations are pending.
- Attack Aura and Defense Aura inherit their existing zero-MP fallback magnitudes and suppression. Rapid Shot follows the existing bow fallback on the scout and archer routes. Shadow Sense and Drain Health are Dark Elf differences. Sprint and Spirit Barrier are natural passives with original ranks and exact approved Wind Walk/Magic Barrier exclusions. Holy Blade and crafting remain source-only; Ultimate Defense/Evasion remain excluded. Vengeance is restored at third job.

## Decision 297 kit audit

The audit compares each stage’s current kit against the pinned [C6 source tree and skill definitions](https://github.com/Hl4p3x/L2JServer_C6_Interlude/tree/f3d3b329657c0f031dab107e6d4ceb5ddad0bea6/dist/game/data/stats/skills). The original skill effects and the project’s existing global rules govern retained skills.

| Class | Coverage change and auxiliary keys | Reviewed exclusions |
|---|---|---|
| Elven Fighter | Starter complete. Keep Elemental Heal, the three weapon attacks, masteries and aura fallbacks. | Lucky, expertise and crafting belong to the source catalog. |
| Elven Knight | **1 Poison Recovery**, **2 Cure Bleeding**, **3 Deflect Arrow** if selected. The two cleanses remain self-only and remove their own effect types. | Charm is excluded from the Knight branch by decision 310; Scout review pending. Sprint is approved natural under 309. |
| Temple Knight | Keeps Knight utility, gains Tribunal, Aura of Hate, all three cubics, Spirit Barrier and auxiliary 4 Arrest. | Holy Aura and Holy Armor explicitly excluded under decisions 313 and 315; Entangle and Arrest remain distinct. |
| Eva’s Templar | **R Vengeance / Hold R Magical Mirror; D Elemental Heal / Hold D Touch of Life.** | Vengeance restored under 316; the original defensive window requires playtesting. Symbol of Defense is source-only. |
| Swordsinger | The four auxiliary keys remain dedicated to songs. Poison Recovery, selected Deflect Arrow and Cure Bleeding move to **Hold Q**, **Hold W** and **Hold D**. | Holy Blade is undead-specific. Spirit Barrier is natural under 312. |
| Sword Muse | Inherits both cleanses and adds Renewal, Meditation and Champion to the song groups. Keeps Song of Silence as a separate R cast. | Symbol of Noise is source-only for both Sword Muse and Spectral Dancer. |
| Elven Scout | **Hold Q Bleed** restores sustained dagger pressure. **1 Poison Recovery**, **2 Cure Bleeding** carry into both scout branches. | Ultimate Evasion remains excluded. Unlock is encounter utility with no match interaction defined. |
| Plains Walker | **Hold D Switch** restores target removal before Bluff. **Hold E Sand Bomb** applies its accuracy debuff. **3 Escape Shackle** retains the original eligible control removal and casting restrictions. | Lure, Fake Death and Silent Move retain their PvE source roles; no new PvP stealth or escape. Mortal Strike overlaps the retained dagger accuracy and positional tools. |
| Wind Rider | **4 Focus Death** restores the dagger stance and its positional trade-offs. Bluff upgrades Switch on Hold D. | Focus Chance is an alternate positional stance; Focus Skill Mastery remains source-only. Dodge keeps R. Symbol of the Assassin is source-only. |
| Silver Ranger | **3 Soul of Sagittarius** restores the original max-MP self-buff. Keeps Rapid Fire, Rapid Shot fallback, Long Shot and the existing bow attacks. | Spirit and Blessing of Sagittarius stay in the shared fallback review queue. Quiver skills are inventory utility. |
| Moonlight Sentinel | Inherits Soul of Sagittarius and adds Lethal Shot, Hamstring Shot and Evade Shot. | Evade Shot keeps R. Symbol of the Sniper is source-only for Moonlight Sentinel. |

Decision 298 excludes planted Symbols globally. All Symbol skills remain in the source catalog for reference.

## Joint review checkpoint (308–318)

See [decision history](../history/decisions.md). Source evidence, rank eligibility and scoped rules are authoritative. Singer and Scout class kits, offers and exclusions remain to be reviewed separately. No new Unity or gameplay-balance certification.
