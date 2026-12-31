"""Source and scene checks for the escape room. No Unity runtime required."""

import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / 'Assets' / 'Scripts'
ROOM = (ROOT / 'Assets' / 'Scenes' / 'Room.unity').read_text(encoding='utf-8')
BLOCKS = dict(re.findall(r'^--- !u!\d+ &(\d+).*?\n(.*?)(?=^--- !u!|\Z)', ROOM, re.M | re.S))


def ref(block, name):
    match = re.search(r'(?m)^  ' + name + r': \{fileID: (\d+)\}', block)
    if match is None or match[1] == '0':
        raise AssertionError('Missing reference to ' + name)
    return match[1]


class RoomChecks(unittest.TestCase):
    def test_safe_field_and_collision_target(self):
        safe = next(block for block in BLOCKS.values() if '  sifreGirdisi:' in block)
        target = ref(safe, 'm_GameObject')
        self.assertIn('m_IsActive: 0', BLOCKS[target])
        self.assertRegex(ROOM, r'propertyPath: kasa\s+value:\s+objectReference: \{fileID: ' + target + r'\}')
        field = BLOCKS[ref(safe, 'sifreGirdisi')]
        self.assertEqual(ref(field, 'm_GameObject'), target)
        for name in ['m_TextComponent', 'm_Placeholder']:
            self.assertIn('m_FontData:', BLOCKS[ref(field, name)])
        self.assertIn('m_Name: EventSystem', ROOM)

    def test_clues_match_serialized_code(self):
        # Two half-hour gaps, uneaten pizza slices, gaps between adjacent trees.
        self.assertIn('one pill every\n    half hour', ROOM)
        self.assertIn('Two friends eat 2 each. I eat one.', ROOM)
        self.assertIn('Ten apple trees stand in a row.', ROOM)
        digits = ((3 - 1) * 30 // 60, 8 - 2 * 2 - 1, 10 - 1)
        code = re.search(r'(?m)^  dogruSifre: (\d+)$', ROOM)[1]
        self.assertEqual(''.join(map(str, digits)), code)

    def test_only_checked_input_can_win(self):
        movement = (SCRIPTS / 'MoveSoundManager.cs').read_text(encoding='utf-8')
        safe = (SCRIPTS / 'Kasa.cs').read_text(encoding='utf-8')
        self.assertNotRegex(movement, r'LoadScene|\bInvoke\s*\(')
        self.assertIn('SetSafeOpen(true)', movement)
        self.assertIn('SetSafeOpen(false)', movement)
        for token in ['ActivateInputField()', 'KeyCode.Return', 'KeyCode.KeypadEnter']:
            self.assertIn(token, safe)
        win = safe.index('SceneManager.LoadScene("GameOver")')
        self.assertLess(safe.index('sifreGirdisi.text != dogruSifre'), win)
        self.assertLess(safe.index('!countdown.TryFinish()'), win)

    def test_zero_is_terminal(self):
        timer = (SCRIPTS / 'CountDown.cs').read_text(encoding='utf-8')
        self.assertNotRegex(timer, r'\bInvoke\s*\(')
        self.assertIn('timeValue <= 0f', timer)
        self.assertIn('if (finished) return false;', timer)
        self.assertLess(timer.index('if (!TryFinish()) return;'), timer.index('SceneManager.LoadScene("Start")'))


if __name__ == '__main__':
    unittest.main()
