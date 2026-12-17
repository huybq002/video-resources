# The Pharaoh’s Curse: who counted the survivors?

Commissioned documentary, not market-selected trend evidence. Twenty-four authored
bilingual beats; one narrator each: VI Đức Trí (VieNeu local v3turbo), EN Emma (Edge).
Content-led native 1920×1080 masters and two 1080×1920 chapters, ranges [0,12),
[12,24), each with the corresponding master narration as an exact PCM excerpt.

The BMJ historical cohort covers 44 recorded Westerners, not all excavation workers.
25 were potentially exposed, 19 were in the comparison pool; death dates were available
for 25 and 11. Mean documented ages at death, 70 and 75, are not survival durations
since excavation. Non-significant associations do not prove equivalence. Missing data,
small samples and selection limit conclusions. CDC establishes general Aspergillus
hazards, not fungal diagnosis in 1923 or millennia-long viability of implicated spores.

Sources were retrieved directly by HTTPS because the web tool failed. Cached primary
pages, supported scopes and SHA256 hashes are under outputs/pharaoh/research/.
The Griffith archive supplied historical context only; its reserved imagery was not
copied. Every doorway, register, respiratory model and evidence icon is an original
schematic, not an archaeological reconstruction, clinical image or measured data series.

```bash
python scripts/trending/examples/pharaoh/author.py
python scripts/books/video.py prepare --summary scripts/trending/examples/pharaoh/summary-vi.json --project outputs/pharaoh/vi/youtube/project
python scripts/books/video.py prepare --summary scripts/trending/examples/pharaoh/summary-en.json --project outputs/pharaoh/en/youtube/project
python scripts/trending/episodes/pharaoh.py
python scripts/books/video.py render --project outputs/pharaoh/vi/youtube/project
python scripts/trending/episodes/pharaoh_piano.py --language vi --edition youtube
python scripts/books/delivery.py --project outputs/pharaoh/vi/youtube/project
python scripts/trending/review_direction.py --project outputs/pharaoh/vi/youtube/project
```

Render master before its parts; repeat rendering/piano/delivery/review for all six.
Ordinary render reinstates its default score, so apply the new five-section piano
AFTER rendering. Instrument: Alexander Holm’s Salamander Grand Piano, CC BY 3.0;
cache/hash/credits under outputs/pharaoh/music/. The authored low register also uses
Fs2.mp3 from the same instrument; it is included in the checked sample ledger. Only the generic instrument/mixing
and motion utilities are reused; the narration, artwork, shot intent and composition
are authored for this episode. Picture revisions preserve production-plan voice hashes.

Inspect structured preflight reports, including warnings even when ok=true. View the
encoded direction samples, record concrete observations bound to the current video hash,
then run verify.py for independent source/audio/video/picture/delivery/excerpt checks.
No claim of continuous listening, acoustic approval, perfect art or measured retention.
Final paths, rejected iterations and limitations belong in the dated director report.
No posting, commit or workflow changes are part of this commission.
