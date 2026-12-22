import json
import unittest
from pathlib import Path

from semantic_impact import OUTPUT, render_report

ROOT = Path(__file__).resolve().parents[2]


class SemanticImpactTests(unittest.TestCase):
    def test_generated_reverse_map_is_current_and_scoped(self):
        rendered = render_report(ROOT)
        self.assertEqual(rendered, (ROOT / OUTPUT).read_text(encoding='utf-8'))
        report = json.loads(rendered)
        self.assertEqual(report['summary']['clauses'], 109)
        self.assertEqual(report['summary']['affectedClasses'], 89)
        by_id = {clause['clauseId']: clause for clause in report['clauses']}
        focus_mind = by_id['decision:173:knight-focus-mind-talent']
        self.assertEqual(focus_mind['affectedClasses'], [{
            'classId': 4,
            'resolvedFieldPointers': ['/talents/1'],
        }])
        dark_avenger_lionheart = by_id['decision:180:dark-avenger-lionheart-talent']
        self.assertEqual(dark_avenger_lionheart['affectedClasses'], [{
            'classId': 6,
            'resolvedFieldPointers': ['/talents/2'],
        }])
        sanctuary = by_id['decision:131:sanctuary-paladin-talent']
        self.assertEqual(sanctuary['affectedClasses'], [{
            'classId': 5,
            'resolvedFieldPointers': ['/talents/2'],
        }])
        adventurer_esprit = by_id['decision:195:esprit-adventurer-inherited-offer']
        self.assertEqual(adventurer_esprit['affectedClasses'], [{
            'classId': 93,
            'resolvedFieldPointers': ['/talentOffers/0/sourceSkillId'],
        }])
        shillien_final_fortress = by_id['decision:208:shillien-knight-final-fortress']
        self.assertEqual(shillien_final_fortress['affectedClasses'], [{
            'classId': 33,
            'resolvedFieldPointers': ['/talents/2'],
        }])
        for clause_id, class_id in (
            ('decision:291:abyss-walker-light-armor-mastery-offer', 36),
            ('decision:291:phantom-ranger-light-armor-mastery-offer', 37),
        ):
            self.assertEqual(by_id[clause_id]['affectedClasses'], [{
                'classId': class_id,
                'resolvedFieldPointers': ['/talents/2'],
            }])
        elf_songs = by_id['decision:297:elven-song-sequence']
        self.assertTrue(all(item['classId'] in (21, 100) for item in elf_songs['affectedClasses']))
        for clause_id, class_id, expected_count in (
            ('decision:5:warrior-active-kit', 1, 3),
            ('decision:6:gladiator-active-kit', 2, 5),
            ('decision:7:warlord-active-kit', 3, 3),
            ('decision:9:dark-avenger-active-kit', 6, 4),
            ('decision:10:treasure-hunter-active-kit', 8, 4),
            ('decision:14:duelist-riposte-stance-slot', 88, 8),
            ('decision:17:phoenix-knight-active-kit', 90, 7),
            ('decision:18:hell-knight-active-kit', 91, 6),
            ('decision:19:adventurer-active-kit', 93, 5),
        ):
            self.assertEqual(by_id[clause_id]['affectedClasses'], [{
                'classId': class_id,
                'resolvedFieldPointers': [f'/slots/{index}/id' for index in range(expected_count)],
            }])
        self.assertEqual(by_id['decision:25:rogue-level10-dash-binding']['affectedClasses'], [{
            'classId': 7,
            'resolvedFieldPointers': ['/slots/0/id'],
        }])
        dark_natural = by_id['decision:94:dark-fighter-descendant-natural-passives']
        self.assertEqual([item['classId'] for item in dark_natural['affectedClasses']],
                         [32, 33, 34, 35, 36, 37, 106, 107, 108, 109])
        self.assertNotIn(31, [item['classId'] for item in dark_natural['affectedClasses']])
        self.assertEqual([item['classId'] for item in
                          by_id['decision:94:dark-fighter-descendant-active-kits']['affectedClasses']],
                         [33, 34, 35, 36, 37, 106, 107, 108, 109])
        human_starter = by_id['decision:2:human-fighter-contextual-weapon-attacks']
        self.assertEqual(human_starter['affectedClasses'], [{
            'classId': 0,
            'resolvedFieldPointers': ['/slots/0/id', '/slots/1/id', '/slots/2/id'],
        }])
        self.assertEqual(by_id['decision:268:phantom-ranger-critical-power']['projectionStatus'], 'superseded')
        self.assertEqual(by_id['decision:303:exact-aura-provider-pairs']['projectionStatus'], 'policy_only')
        self.assertEqual(by_id['decision:195:esprit-adventurer-inherited-offer']['projectionStatus'], 'projected')
        self.assertEqual(report['summary']['unprojectedClauses'], 0)
        self.assertEqual(report['summary']['policyOnlyClauses'], 2)
        self.assertIn('navigational evidence', report['meaning'])


if __name__ == '__main__':
    unittest.main()
