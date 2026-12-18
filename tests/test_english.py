"""Synthetic checks; a flag is a request for review, not a verdict."""
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import verify_revision as vr


class English(unittest.TestCase):
    pass


def fixture(a, b, risky):
    def check(self):
        for mode in ('strict', 'synthesis'):
            with self.subTest(mode=mode):
                self.assertEqual(bool(vr.audit(a, b, mode=mode)), risky)
                self.assertFalse(vr.audit(a, a, mode=mode))
    return check


risks = [
    ('Fatigue was associated with readmission.', 'Fatigue caused readmission.'),
    ('Pain was lower in the exercise group than in the control group.', 'Pain was lower in the control group than in the exercise group.'),
    ('Drug X 5 mg and Drug Y 10 mg', 'Drug Y 5 mg and Drug X 10 mg'),
    ('The adjusted odds ratio was 0.82.', 'The unadjusted odds ratio was 0.82.'),
    ('The mean score was 2.5.', 'The median score was 2.5.'),
    ('BDNF expression increased.', 'BDNF activity increased.'),
    ('The risk fell by 3 percentage points.', 'The risk fell by 3 percent.'),
    ('The trial tested noninferiority.', 'The trial tested equivalence.'),
    ('The odds ratio was 2.0.', 'The hazard ratio was 2.0.'),
    ('X may protect neurons.', 'X protects neurons.'),
    ('The groups differed significantly.', 'The groups differed.'),
    ('Melatonin (5 mg), caffeine (20 mg)', 'Caffeine (5 mg), melatonin (20 mg)'),
    ('Compound A at 3 mg/kg', 'Compound B at 3 mg/kg'),
    ('The score in arm A exceeded that in arm B.', 'The score in arm B exceeded that in arm A.'),
    ('Pain scores: placebo 8; exercise 5.', 'Pain scores: exercise 8; placebo 5.'),
    ('A nonsignificant difference', 'A difference'),
    ('Activity was measured without adjustment.', 'Activity was measured with adjustment.'),
    ('Receptor binding was measured.', 'Receptor localization was measured.'),
]
stable = [
    ('We assessed pain in the exercise group.', 'We measured pain in the exercise group.'),
    ('The adjusted odds ratio was 0.82.', 'We estimated an adjusted odds ratio of 0.82.'),
    ('The patient received melatonin 5 mg.', 'The patient received melatonin (5 mg).'),
    ('The treatment group improved.', 'Participants in the treatment group improved.'),
    ('The association persisted.', 'This association persisted.'),
    ('At week 4, mean fatigue scores fell.', 'Mean fatigue scores fell at week 4.'),
    ('有医家认为，脾失健运。', '有医家认为脾失健运。'),
    ('We analysed the samples.', 'We analyzed the samples.'),
]
for i, (a,b) in enumerate(risks + stable):
    setattr(English, f'test_pair_{i:02d}', fixture(a,b,i < len(risks)))
