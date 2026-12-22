"""Persist a media revision loop without treating a technical pass as artistic approval.

The reviewing agent performs the visual review and records findings with encoded
frame evidence. This utility never generates a semantic 'no issues' verdict.
"""
from pathlib import Path
import argparse, json, hashlib, shutil, datetime

ROOT = Path('outputs/finding-my-own-beat-v5')
SOURCE = Path('scripts/musicvideo/finding_my_own_beat_v5.py')

def digest(p):
    with open(p, 'rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def load(p):
    return json.loads(p.read_text())

def save(p, data):
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

def init():
    dest = ROOT / 'analysis/issue-ledger.json'
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        return
    issues = [
        ('I01', 'Ô phải che cả người được giúp', 'visual'),
        ('I02', 'Tư thế cúi và chuyển trọng lượng phải hợp lý', 'visual'),
        ('I03', 'Đối chiếu lyric gốc và timing âm tiết', 'external-input'),
        ('I04', 'Diễn xuất phải có hướng nhìn và phản ứng', 'visual'),
        ('I05', 'Giảm lặp cảnh; mỗi đoạn có thay đổi', 'editorial'),
        ('I06', 'Cận cốc phải thấy tiếp xúc rõ', 'visual'),
        ('I07', 'Bản dọc treo đèn không chen mặt/tay', 'visual'),
        ('I08', 'Không khởi động lại hành động treo đèn', 'continuity'),
        ('I09', 'Mở đầu tạo động lực cho việc cuối bài', 'editorial'),
        ('I10', 'Người phụ và ngoại cảnh phải có chức năng', 'editorial'),
        ('I11', 'Ánh sáng và chiều sâu phải phục vụ diễn biến', 'visual'),
        ('I12', 'Rà liên tục nhịp nhạc và chuyển động thực thời gian', 'playback-review'),
    ]
    if ROOT.name != 'finding-my-own-beat-v5':
        issues = [('R01','Tạo hình/điểm đỡ và hành động đã xem trên MP4','visual'),
                  ('R02','Cảnh lặp: preflight và encoded picture audit','editorial'),
                  ('R03','Lyric gốc và timing được xác nhận','external-input'),
                  ('R04','Nghe-xem liên tục toàn bài','playback-review')]
    save(dest, {'version': 1, 'complete': False, 'iterations': [], 'issues': [
        dict(id=i, description=d, category=c, status='open', evidence=[])
        for i, d, c in issues
    ]})

def snapshot(name):
    init()
    dest = ROOT / 'iterations' / name
    dest.mkdir(parents=True, exist_ok=False)
    shutil.copy2(SOURCE, dest / SOURCE.name)
    for p in (ROOT / 'analysis').glob('*.json'):
        shutil.copy2(p, dest / p.name)
    if (ROOT / 'verification.json').exists():
        shutil.copy2(ROOT / 'verification.json', dest / 'verification.json')
    videos = []
    for p in (ROOT / 'final').glob('*.mp4'):
        shutil.copy2(p, dest / p.name)
        videos.append(dict(file=p.name, sha256=digest(p)))
    save(dest / 'snapshot.json', dict(source_sha256=digest(SOURCE), videos=videos,
         created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat()))
    print(dest)

def check_stop():
    init()
    ledger = load(ROOT / 'analysis/issue-ledger.json')
    opened = [x for x in ledger['issues'] if x['status'] != 'closed']
    if opened:
        print(json.dumps({'can_stop_as_complete': False, 'open_issues': opened},
                         ensure_ascii=False, indent=2))
        return 2
    if (ROOT / 'analysis/visual-contract.json').exists():
        for name in ['preflight-16x9.json','preflight-9x16.json','encoded-shot-audit.json']:
            audit = load(ROOT / 'analysis' / name)
            assert audit['passed'], f'repetition gate failed: {name}'
            for entry in audit['sources'] + audit.get('videos', []):
                assert digest(Path(entry['file'])) == entry['sha256'], f'stale audit: {name}'
    verification = load(ROOT / 'verification.json')
    assert verification['render_source_sha256'] == digest(SOURCE), 'stale render source'
    for e in verification['editions']:
        assert e['audio_pcm_identical'] and e['decoded_all_streams']
        assert e['sha256'] == digest(Path(e['file'])), 'stale MP4 review'
    review = load(ROOT / 'analysis/latest-review.json')
    assert review['source_sha256'] == digest(SOURCE), 'stale editorial review'
    assert review['new_issues'] == [], 'unresolved new issues'
    for issue in ledger['issues']:
        assert issue['evidence'], f"missing evidence: {issue['id']}"
    for e in review['encoded_evidence']:
        assert digest(Path(e['file'])) == e['sha256'], 'stale encoded image'
    assert review['continuous_playback_reviewed'], 'continuous review still missing'
    assert review['lyrics_confirmed'], 'lyrics still unconfirmed'
    ledger['complete'] = True
    save(ROOT / 'analysis/issue-ledger.json', ledger)
    print('Revision loop complete within the documented review scope.')
    return 0

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('command', choices=['init', 'snapshot', 'check-stop'])
    ap.add_argument('--name')
    ap.add_argument('--project', type=Path, default=ROOT)
    ap.add_argument('--source', type=Path, default=SOURCE)
    args = ap.parse_args()
    ROOT, SOURCE = args.project, args.source
    if args.command == 'init':
        init()
    elif args.command == 'snapshot':
        if not args.name:
            ap.error('snapshot requires --name')
        snapshot(args.name)
    else:
        raise SystemExit(check_stop())
