# Supercooled water: a nucleus starts it, heat limits it

Commissioned science explainer, not a claim of measured market demand. One narrator
per language: VI Hải Đăng (local VieNeu v3turbo), EN Emma (Edge). Thirty-two original
beats form two self-contained chapters. Native 1920×1080 masters and 1080×1920 parts
use the measured narration; portrait ranges [0,16) and [16,32) are exact PCM excerpts.

The hook is resolved in the script, including why rapid freezing stops. Supercooling
is distinct from inverse Mpemba (anomalous heating). A disturbance can initiate
nucleation, not manufacture cold or guarantee complete solidification. Latent heat
warms the liquid; complete freezing needs continued heat removal. The idealized
−5°C, 1 kg, approximately 6% **mass** calculation ignores container/environment heat
exchange; it is not an experimental result, a volume scan or a freezer recipe.

Sources are university-authored Physics Van explanations, OpenStax University Physics,
and Lu/Raz's author-deposited PNAS abstract. Cached page hashes and claim scopes live
in outputs/supercooling/research/source-ledger.json. Reader anecdotes on Physics Van
are not used as controlled experiment evidence. No source illustrations copied.

```bash
python scripts/trending/examples/supercooling/author.py
python scripts/books/video.py prepare --summary scripts/trending/examples/supercooling/summary-vi.json --project outputs/supercooling/vi/youtube/project
python scripts/books/video.py prepare --summary scripts/trending/examples/supercooling/summary-en.json --project outputs/supercooling/en/youtube/project
python scripts/trending/episodes/supercooling.py
python scripts/books/video.py render --project outputs/supercooling/vi/youtube/project
python scripts/trending/episodes/supercooling_piano.py --language vi --edition youtube
python scripts/books/delivery.py --project outputs/supercooling/vi/youtube/project
python scripts/books/review_edits.py --project outputs/supercooling/vi/youtube/project
```

Render masters before their portrait parts; apply the episode piano AFTER picture
render because ordinary render reinstates the default score. Instrument/license cache
is at outputs/supercooling/music/. A new melody uses Alexander Holm's Salamander Grand
Piano (CC BY 3.0); the instrument/mixer are reused, not a prior episode's composition.

The compiler reuses only the generic motion slicing utility from sleep_paralysis;
all narration, bottle/freezer/scientific artwork, shot purposes and piano are new.
Animated clip rectangles are direct clipPath children. IDs are scoped per shot because
all SVGs coexist in one DOM; a hidden shot must not supply another shot's animated mask.
Picture changes preserve initial narration hashes in production-plan.json.

After viewing the actual encoded samples, write editorial observations bound to that
video hash and run verify.py. It independently rechecks all six media files, full
decoding, scientific/instrument source hashes, PCM excerpt bounds and delivery/review
receipts. Verification is not continuous listening, artistic approval or retention data.
The dated director report records actual failures, fixes and remaining limitations.
No posting, schedule changes or commits are part of this production.

Final six-edition verification and checked ZIP are recorded in
`reports/2026-12-02-supercooling-director-review.md`. The reusable commissioning
workflow is `.github/prompts/create-reviewed-video.md`. Preflight exit 0 / ok=true
does not imply zero layout warnings: inspect structured reports before rendering.
