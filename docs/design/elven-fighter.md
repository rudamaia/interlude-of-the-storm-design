# Elven Fighter

Decision 296 records the owner-delegated Elf martial design. The [class overlay](../../Shared/elven-fighter-design.json) references the existing Fighter kits and only records changes, alternate inheritance or new class identities. Match levels refer to this MOBA. Original acquisition is available in the wiki as reference.

## Progression and controls

| Level | Class | Q | W | E | D | R |
|---:|---|---|---|---|---|---|
| 1 | Elven Fighter | Power Strike by sword, blunt or greatsword. Mortal Blow by dagger. Power Shot by bow. | Elemental Heal | | | |
| 10 | Elven Knight | Power Strike | Aggression | Entangle | Elemental Heal | |
| 20 | Temple Knight | Tribunal | Aggression / Aura of Hate | Entangle | Elemental Heal | |
| 30 | Eva's Templar | Tribunal | Aggression / Aura of Hate | Entangle / Shield Bash | Elemental Heal | Touch of Life |
| 20 | Swordsinger | Arrest | Entangle | Sword Symphony | Elemental Heal | |
| 30 | Sword Muse | Arrest | Entangle | Sword Symphony / Psycho Symphony | Elemental Heal | Song of Silence |
| 10 | Elven Scout | Mortal Blow with dagger | Power Shot / Stun Shot with bow | Entangle | Elemental Heal | |
| 20 | Plains Walker | Deadly Blow | Backstab | Blinding Blow | Elemental Heal | |
| 30 | Wind Rider | Lethal Blow | Backstab | Blinding Blow | Elemental Heal / Bluff | Dodge |
| 20 | Silver Ranger | Stun Shot | Double Shot / Burst Shot | Entangle | Elemental Heal / Rapid Fire | |
| 30 | Moonlight Sentinel | Stun Shot | Lethal Shot / Burst Shot | Hamstring Shot | Elemental Heal / Rapid Fire | Evade Shot |

Slash-separated skills on a single key are Tap / Hold with independent cooldowns. Polearms retain their multi-target basic attack at level 1. The first job on each route uses the shared level-15 talent tier, with tiers 25 and 35 at the next two jobs. Level 5 is Tattoos only.

### Elf-specific changes

- **Elemental Heal** is the Elf's early sustain spell. Use the original self-heal role, shared spell-shot rules, MP cost and cast commitment. It restores missing HP within its heal amount regardless of enemy availability. Compare its lane uptime to Drain Health, which requires a valid enemy and damage dealt.
- **Entangle** is a targeted movement slow. Use it for spacing and peel. Moonlight Sentinel evolves it into the bow-based Hamstring Shot. Rapid Fire remains a timed bow stance with the original attack-speed and range trade-off. Its attack-speed component suppresses the matching Rapid Shot fallback while active.
- **Knight** keeps Power Strike until Tribunal upgrades Q. Tribunal preserves its own critical-rate effect and uses its own damage, without the Shillien Judgment bleed. Heavy armor and a shield define the tank route, with Guard Stance evolving into Shield Fortress. Storm, Life and Attractive Cubics use the shared automatic lifecycle and independent proc timers. Preserve lightning damage, healing and threat roles respectively. Attractive Cubic does not automatically force targeting on player heroes. Touch of Life is the explicit third-job rescue cast, with a health cost and the established eligible ally/self targeting rules for Touch of Life.
- **Singer** uses sword or blunt, Light armor and an optional shield. Songs use keys 1–4 and the same segmented casting rules as the dancer. Each song applies and spends MP when its segment completes. Interruption preserves completed segments. Groups contain learned songs only. Song of Silence is a separate R control cast, without a group binding. The existing suppression families handle matching song and passive effects. For example, Song of Earth suppresses Defense Aura while its equivalent active defense bonus applies.
- **Wind Rider and Moonlight Sentinel** use Dodge and Evade Shot respectively. Dodge is a short defensive evasion window. Evade Shot is a bow shot with an evasion window. Preserve physical skill evasion and the existing valid-hit and equipment rules. Their values and coverage require tuning alongside the existing Ghost Hunter and Ghost Sentinel defensive skills.

### Song groups

| Key | Group | Swordsinger | Sword Muse additions |
|---|---|---|---|
| 1 | Offense | Hunter | Champion |
| 2 | Recovery | Life, Vitality | Renewal, Meditation |
| 3 | Defense | Earth, Warding, Invocation, Flame Guard, Storm Guard | |
| 4 | Mobility | Water, Wind | |

Songs unlock individually. The table records group membership. Match unlock levels and exact per-song numbers still need tuning.

### Talent differences

- Elven Scout, Plains Walker and Silver Ranger reuse the respective Assassin, Abyss Walker and Phantom Ranger sets. Wind Rider reuses Ghost Hunter's set (Skill Mastery, Assassination, Acrobatic Move). Moonlight Sentinel retains Skill Mastery and Acrobatic Move and takes Archery in place of Fatal Counter Mastery.
- Elven Knight offers Magic Resistance, Focus Mind or Shield Mastery. Temple Knight reuses Shillien Knight’s Sword Blunt Mastery and Final Fortress, with Aegis in place of the Shield Mastery already offered at level 15. Eva's Templar offers Knighthood, Fortitude or Cubic Mastery.
- Swordsinger reuses Martial Discipline and Arcane Ritual and adds **Symphonic Reach**, an area-size specialization for Sword Symphony. Sword Muse offers Inner Rhythm, Sword Blunt Mastery or **Silent Verse**, which reduces the MP cost of Song of Silence. Numerical values for new specializations are pending.
- Attack Aura and Defense Aura inherit their existing zero-MP fallback magnitudes and suppression. Rapid Shot follows the existing bow fallback on the scout and archer routes. Shadow Sense and Drain Health are Dark Elf differences. Source-only Sprint, Spirit Barrier, Holy Blade, crafting, and excluded defensive ultimates grant no new action here.
