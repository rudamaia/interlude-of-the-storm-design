# C6 rank table evidence

The pinned C6 catalog has two active `#mpConsume` tables for skill 1048 (Bless the Soul). Its acquisition IDs and rank bounds pass the acquisition audit. Its MP consumption remains unresolved in the source lookup.

Two Interlude databases publish different MP columns. One lists 31 MP at rank 1 and another lists 39 MP. They do not establish a common convention for initial cost and cast cost. Keep the pinned XML as evidence and leave the MOBA cost open for review when the class is designed. [L2Place](https://l2place.com/en/db/interlude/skill/1048-blessed-soul/) · [LA2Wiki](https://la2wiki.com/interlude/skill/blessed-soul)

Reproduce the comparison with `python3 tools/design/skill_source.py audit --tables`. Use `python3 tools/design/skill_query.py --skill-id 1048 --rank 1` to inspect the unresolved field and its source locator.
