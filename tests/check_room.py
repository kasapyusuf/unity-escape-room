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
    def test_editor_and_offline_defaults(self):
        settings = ROOT / 'ProjectSettings'
        editor = (settings / 'ProjectVersion.txt').read_text().splitlines()
        # The last public 2021.3 patch fixes CVE-2025-59489. Review on migration.
        self.assertEqual(editor, [
            'm_EditorVersion: 2021.3.45f2',
            'm_EditorVersionWithRevision: 2021.3.45f2 (88f88f591b2e)',
        ])
        player = (settings / 'ProjectSettings.asset').read_text()
        for flag in ['submitAnalytics', 'ForceInternetPermission', 'allowUnsafeCode']:
            self.assertRegex(player, rf'(?m)^  {flag}: 0$')
        for field in ['cloudProjectId', 'organizationId', 'AndroidKeystoreName', 'AndroidKeyaliasName']:
            self.assertRegex(player, rf'(?m)^  {field}: *$')
        connect = (settings / 'UnityConnectSettings.asset').read_text()
        self.assertNotRegex(connect, r'm_(?:Enabled|InitializeOnStartup|CaptureEditorExceptions): 1')

    def test_asset_credits_do_not_expose_editor_identity(self):
        from xml.etree import ElementTree
        from zipfile import ZipFile
        with ZipFile(ROOT / "Assets' Links.docx") as document:
            props = ElementTree.fromstring(document.read('docProps/core.xml'))
            for field in props:
                if field.tag.endswith(('}creator', '}lastModifiedBy')):
                    self.assertFalse((field.text or '').strip())
            links = ElementTree.fromstring(document.read('word/_rels/document.xml.rels'))
            external = [r.get('Target') for r in links if r.get('TargetMode') == 'External']
            self.assertGreaterEqual(len(external), 17)
            self.assertTrue(all(url.startswith('https://') for url in external))

    def test_asset_export_metadata(self):
        for path in (ROOT / 'Assets').rglob('*'):
            if path.suffix.lower() == '.fbx':
                self.assertNotRegex(path.read_bytes(), rb'(?i)(?:[a-z]:[\\/]|/)Users[\\/][^\\/\x00]+[\\/]', str(path))
            elif path.suffix.lower() == '.png':
                # Read only the PNG text chunks, not compressed pixel data.
                with path.open('rb') as stream:
                    self.assertEqual(stream.read(8), b'\x89PNG\r\n\x1a\n')
                    while True:
                        header = stream.read(8)
                        self.assertEqual(len(header), 8)
                        size = int.from_bytes(header[:4], 'big')
                        kind = header[4:]
                        if kind == b'IEND':
                            break
                        if kind in (b'iTXt', b'tEXt'):
                            self.assertNotRegex(stream.read(size), rb'(?i)(?:^Author\x00|:Author\b)', str(path))
                        else:
                            stream.seek(size, 1)
                        stream.seek(4, 1)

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
