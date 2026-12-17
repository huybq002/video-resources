import json
import math
from pathlib import Path
import struct
import sys
import tempfile
import unittest
import wave

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from delivery import delivery, inspect


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def audio(self, silent=False):
        path = self.root / 'sample.wav'
        with wave.open(str(path), 'wb') as wav:
            wav.setparams((1, 2, 16000, 0, 'NONE', 'not compressed'))
            wav.writeframes(b''.join(struct.pack('<h', 0 if silent else int(8000 * math.sin(i * math.tau * 440 / 16000))) for i in range(16000)))
        return path

    def test_decodes_audible_audio(self):
        report = inspect(self.audio(), 1, audio_codec='pcm_s16le')
        self.assertGreater(report['mean_volume_db'], -30)

    def test_rejects_silent_track_even_when_stream_exists(self):
        with self.assertRaisesRegex(ValueError, 'silent audio'):
            inspect(self.audio(silent=True), 1)

    def test_rejects_truncated_audio(self):
        with self.assertRaisesRegex(ValueError, 'incomplete duration'):
            inspect(self.audio(), 5)

    def test_rejects_exports_from_a_different_source(self):
        (self.root / 'timeline.json').write_text(json.dumps({'durationMs': 30000}))
        (self.root / 'voiceover.wav').write_bytes(b'changed voice')
        (self.root / 'output.mp4').write_bytes(b'changed picture')
        (self.root / 'delivery.json').write_text(json.dumps({'source': {}}))
        with self.assertRaisesRegex(ValueError, 'stale'):
            delivery(self.root, check_only=True)


if __name__ == '__main__':
    unittest.main()
