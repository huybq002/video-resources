# Sleep paralysis: awareness, REM atonia and perception

Owner-commissioned science episode, not a claim of current market demand.
26 beats, VI Hải Đăng (owner preference), EN Emma; one storyteller per language.
Two native portrait parts [0,13), [13,26) preserve exact narration PCM. Masters
follow measured content, not a padded duration target.

Sources: NHS; NIH/NLM MedlinePlus; Sharpless 2016; Stefani & Högl 2021; Jalal 2018.
The final paper is an explanatory hypothesis, not direct evidence that one amygdala
state causes all hallucinations. Original bedroom and diagrams are not patient
footage, fMRI, EEG, treatment or an individual diagnosis. No article illustrations
or text copied. Cached scientific files and scope are bound in source-ledger.json.

```bash
python scripts/trending/examples/sleep-paralysis/author.py
python scripts/books/video.py prepare --summary scripts/trending/examples/sleep-paralysis/summary-vi.json --project outputs/sleep-paralysis/vi/youtube/project
python scripts/books/video.py prepare --summary scripts/trending/examples/sleep-paralysis/summary-en.json --project outputs/sleep-paralysis/en/youtube/project
python scripts/trending/episodes/sleep_paralysis.py
python scripts/books/video.py render --project outputs/sleep-paralysis/vi/youtube/project
python scripts/trending/episodes/sleep_piano.py --language vi --edition youtube
python scripts/books/delivery.py --project outputs/sleep-paralysis/vi/youtube/project
python scripts/books/review_edits.py --project outputs/sleep-paralysis/vi/youtube/project
```

Render, score, deliver and review in master-then-parts order within each language.
Ordinary render restores its default music, so apply this episode's new piano after
picture export. Use a cached Salamander instrument/license at music/samples and
music/sample-license.json, and retain the CC BY 3.0 attribution. Original score has
new sleep-science notes/phrases/sections; only the instrument and mixer are reused.
Never regenerate approved speech during picture revisions.

View actual encoded direction samples before writing current-video-hash editorial
observations, then run verify.py. Decode/hashes/layout are technical checks; they do
not prove artistic quality, continuous listening or audience retention. Read the
dated director report for real rejected iterations, final status and limitations.
No schedule, posting or commits are enabled by this episode.
