import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from voices import recommend

CATALOG=[{'id':'Hải Đăng','description':'Nam · Bắc · Phong cách tự nhiên','gender':'male','region':'Bắc','style':'tu_nhien'},
 {'id':'Adam bựa','description':'Nam · Bắc · Phong cách tự nhiên','gender':'male','region':'Bắc','style':'tu_nhien'},
 {'id':'Thiện Minh','description':'Nam · Bắc · Phong cách kể chuyện','gender':'male','region':'Bắc','style':'ke_chuyen'},
 {'id':'Ngọc Linh','description':'Nữ · Bắc · Phong cách kể chuyện','gender':'female','region':'Bắc','style':'ke_chuyen'},
 {'id':'Đức Trí','gender':'male','region':'Nam','style':'doc_truyen'},
 {'id':'Thanh Bình','gender':'male','region':'Bắc','style':'doc_truyen'},
 {'id':'Mai Anh','gender':'female','region':'Bắc','style':'tin_tuc'}]


class VoiceSelectionTests(unittest.TestCase):
    def test_reflective_book_and_comedy_choose_different_available_voices(self):
        book={'genre':'book-summary','title':'Một tình bạn','beats':[{'narration':'Yêu thương và chia tay.'}]}
        self.assertEqual(recommend(book,catalog=CATALOG)['voice'],'Đức Trí')
        comedy={'genre':'storytelling','category':'situational-comedy','beats':[]}
        self.assertEqual(recommend(comedy,catalog=CATALOG)['voice'],'Mai Anh')

    def test_explicit_owner_choice_wins_and_ascii_resolves_to_real_id(self):
        data={'voice':'Đức Trí','voice_profile':'reflective'}
        result=recommend(data,explicit='Hai Dang',catalog=CATALOG)
        self.assertEqual(result['voice'],'Hải Đăng');self.assertEqual(result['selection'],'explicit-cli')

    def test_unavailable_cloud_voice_never_silently_falls_back(self):
        with self.assertRaisesRegex(ValueError,'no voice was substituted'):
            recommend({},explicit='Nhat Phong',catalog=CATALOG)

    def test_gender_preference_restricts_auto_candidates(self):
        data={'voice_profile':'reflective','voice_preferences':{'gender':'female'}}
        self.assertEqual(recommend(data,catalog=CATALOG)['voice'],'Ngọc Linh')
        data['voice_preferences']['region']='Trung'
        with self.assertRaisesRegex(ValueError,'No installed voice'):
            recommend(data,catalog=CATALOG)

    def test_space_science_topic_prefers_duc_tri_then_thanh_binh(self):
        cat=CATALOG+[{'id':'Đức Trí','description':'Nam · Nam · Phong cách đọc truyện','gender':'male','region':'Nam','style':'doc_truyen'},
                     {'id':'Thanh Bình','description':'Nam · Bắc · Phong cách kể chuyện','gender':'male','region':'Bắc','style':'doc_truyen'}]
        data={'title':'Hố đen quay','beats':[{'narration':'Hố đen xoắn không-thời gian; sóng hấp dẫn và quỹ đạo bị kéo.'}]}
        r=recommend(data,catalog=cat);self.assertEqual((r['voice'],r['profile']),('Đức Trí','cosmic'))
        self.assertEqual(recommend({'voice_profile':'cosmic','voice_preferences':{'region':'Bắc'}},catalog=cat)['voice'],'Thanh Bình')

    def test_unknown_profile_is_an_error(self):
        with self.assertRaisesRegex(ValueError,'Unknown voice_profile'):
            recommend({'voice_profile':'imagined'},catalog=CATALOG)

    def test_cloud_catalog_cannot_be_used_for_local_synthesis(self):
        with self.assertRaisesRegex(ValueError,'Cloud v4 IDs'):
            recommend({},catalog=[{'id':'Nhật Phong','engine':'v4'}])

    def test_blacklist_blocks_explicit_normalized_names_and_aliases(self):
        catalog=[dict(CATALOG[2],aliases=['Anh Khôi'])]
        for requested in ('Thiện Minh','Thien Minh','Anh Khôi','Anh Khoi'):
            with self.subTest(requested=requested):
                with self.assertRaisesRegex(ValueError,'blacklisted'):
                    recommend({},explicit=requested,catalog=catalog)
        with self.assertRaisesRegex(ValueError,'No installed voice'):
            recommend({'voice_profile':'reflective'},catalog=catalog)

    def test_direct_tts_adapter_blocks_before_sdk_load(self):
        sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'tools/code2video/src'))
        from code2video.tts import VieNeuAdapter
        for name in ('Thien Minh','Anh Khôi','Anh Khoi'):
            with self.assertRaisesRegex(ValueError,'blacklisted'):
                VieNeuAdapter(voice=name)

    def test_owner_topic_choices_and_flexible_extra(self):
        cases=[({'genre':'explainer','title':'Giải thích khoa học về lực nổi'},'Hải Đăng'),
               ({'genre':'explainer','title':'Tâm lý hành vi sau chia tay'},'Thanh Bình'),
               ({'genre':'explainer','title':'Giải mã bí ẩn Voynich'},'Đức Trí'),
               ({'genre':'storytelling','title':'Chuyến đi của người giữ đèn'},'Đức Trí'),
               ({'genre':'book-summary','voice_preferences':{'gender':'female'}},'Ngọc Linh'),
               ({'title':'Một chủ đề mới chưa có quy tắc'},'Mai Anh')]
        for data,expected in cases:
            with self.subTest(data=data):
                self.assertEqual(recommend(data,catalog=CATALOG)['voice'],expected)

    def test_unselected_voice_cannot_bypass_allowlist_with_explicit_choice(self):
        with self.assertRaisesRegex(ValueError,'allowlist'):
            recommend({},explicit='Adam bựa',catalog=CATALOG)
        with self.assertRaisesRegex(ValueError,'No installed voice'):
            recommend({},catalog=[CATALOG[1]])

    def test_direct_synthesis_has_no_unselected_or_implicit_default_bypass(self):
        sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'tools/code2video/src'))
        from code2video.voice_policy import require_allowed
        from code2video.tts import VieNeuAdapter
        for voice in (None,'Adam','Quỳnh Anh','My Duyen'):
            with self.subTest(voice=voice):
                with self.assertRaisesRegex(ValueError,'allowlist'):
                    VieNeuAdapter(voice=voice)
        for voice in ('Duc Tri','Ngoc Linh','Hai Dang','Thanh Binh','Mai Anh','Minh Quan Pro'):
            require_allowed(voice)
