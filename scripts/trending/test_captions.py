"""Caption readability regression checks; no voice or video fixtures are fabricated."""
import unittest
from PIL import ImageFont
from captions import layout


class CaptionReadabilityTests(unittest.TestCase):
    def render_caption(self,text,width=724):
        return layout({'beats':[{'narration':text}]},
                      {'cues':[{'startMs':500,'endMs':10500}]},width)

    def test_wrapped_sentence_does_not_flash_its_last_word(self):
        text='Gọi tên một khả năng chưa biến nó thành lời giải.'
        caps=self.render_caption(text)
        self.assertEqual(' '.join(c['text'] for c in caps),text)
        self.assertTrue(all(len(c['text'].split())>=4 for c in caps))
        self.assertEqual(caps[0]['startMs'],500)
        self.assertEqual(caps[-1]['endMs'],10500)
        self.assertTrue(all(a['endMs']==b['startMs'] for a,b in zip(caps,caps[1:])))

    def test_intentional_short_sentence_keeps_its_boundary(self):
        text='Đây là một câu hoàn chỉnh. Đúng.'
        caps=self.render_caption(text)
        self.assertEqual(caps[-1]['text'],'Đúng.')
        self.assertEqual(' '.join(c['text'] for c in caps),text)

    def test_seven_word_continuation_does_not_flash_final_weight(self):
        text=('To answer, start beneath the hull. A vessel displaces water, '
              'producing an upward buoyant force. A floating object is in '
              'equilibrium when that support balances its downward weight.')
        caps=self.render_caption(text)
        self.assertEqual(' '.join(c['text'] for c in caps),text)
        self.assertFalse(any(c['text']=='weight.' for c in caps))
        self.assertTrue(all(len(c['text'].split())>=3 for c in caps))

    def test_bilingual_rebalancing_preserves_native_two_line_width(self):
        texts=['Một đoạn văn giải thích bằng chứng và giả thuyết có thể rất thuyết phục nhưng vẫn cần kiểm chứng riêng.',
               'A persuasive sentence is only the beginning of an explanation that other researchers should be able to test.']
        font=ImageFont.truetype('DejaVuSans-Bold.ttf',48)
        for width in (724,1324):
            for text in texts:
                with self.subTest(width=width,text=text):
                    caps=self.render_caption(text,width)
                    self.assertEqual(' '.join(c['text'] for c in caps),text)
                    self.assertTrue(all(len(c['lines'])<=2 and all(font.getlength(line)<=width for line in c['lines']) for c in caps))
                    self.assertTrue(all(c['startMs']<c['endMs'] for c in caps))


if __name__=='__main__':unittest.main()
