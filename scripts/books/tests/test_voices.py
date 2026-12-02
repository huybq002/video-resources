import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from voices import recommend

CATALOG=[{'id':'Hải Đăng','description':'Nam · Bắc · Phong cách tự nhiên','gender':'male','region':'Bắc','style':'tu_nhien'},
 {'id':'Adam bựa','description':'Nam · Bắc · Phong cách tự nhiên','gender':'male','region':'Bắc','style':'tu_nhien'},
 {'id':'Thiện Minh','description':'Nam · Bắc · Phong cách kể chuyện','gender':'male','region':'Bắc','style':'ke_chuyen'},
 {'id':'Ngọc Linh','description':'Nữ · Bắc · Phong cách kể chuyện','gender':'female','region':'Bắc','style':'ke_chuyen'}]


class VoiceSelectionTests(unittest.TestCase):
    def test_reflective_book_and_comedy_choose_different_available_voices(self):
        book={'title':'Một tình bạn','beats':[{'narration':'Yêu thương và chia tay.'}]}
        self.assertEqual(recommend(book,catalog=CATALOG)['voice'],'Ngọc Linh')
        comedy={'genre':'storytelling','category':'situational-comedy','beats':[]}
        self.assertEqual(recommend(comedy,catalog=CATALOG)['voice'],'Adam bựa')

    def test_explicit_owner_choice_wins_and_ascii_resolves_to_real_id(self):
        data={'voice':'Adam bựa','voice_profile':'reflective'}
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
