# Trending pipeline review — 2026-12-01

Scope: source and regression review of the original cutout compiler and seven-axis
direction/review gates. No new visual edit, video render, speech generation, commit,
push or schedule change in this review.

## Fixed

1. Preflight could pass with missing/empty native shot lists because it iterated zero
   shots. It now requires a nonempty list of shot objects for every local beat and
   rejects unsupported framing before narration/render.
2. Final review accepted a nonempty subset of phase/transition images if hashes
   matched. Extraction and verification now share the expected sampling schedule;
   verification checks every label/requested time, exact coverage and distinct frame
   filenames, as well as existing source/image hashes. This is completeness checking,
   not visual approval. Requested timestamps are not a guarantee of exact encoded PTS.
3. Cue count alone did not reject overlapping, empty, fractional or out-of-duration
   narration ranges. Compilation now checks positive integer duration and ordered,
   nonoverlapping integer cue bounds. Pauses/gaps remain allowed.
4. Asset/video hashing loaded whole files into memory. Hashing now reads 1 MiB chunks;
   no throughput benchmark or overall render-memory claim is made.

## Verification

17 trending tests pass, including missing native plans, invalid narration boundaries,
partial review coverage, stale video and changed assets. Both vi/en example plans pass
preflight. No picture/audio output was regenerated: these changes affect validation
and file hashing, not the authored drawings or approved narration.

## Remaining priorities

- Acting: authored pose changes still switch drawings; small settling gestures do not
  provide continuous elbow/wrist motion. Add interpolated rigs and examine actual
  contact frames before claiming natural performance. Walk/seated/profile remain absent.
- Sets: room/lab/street presets are intentionally limited. Author a coherent set and
  props for a selected real episode rather than expand unrelated stock backgrounds.
- Quality: palette meaning, camera reason, causal links and source URLs remain author
  assertions. Review actual images and scientific primary sources; field completeness
  cannot establish expression, axis continuity, contrast, or causal truth.
- Production evidence: a complete 8–12 minute narrated vi/en master and its short
  parts still need an end-to-end render/review. The 34s silent fixture is not that test.
- Retention: no claim of audience improvement is possible without posting analytics.


## Reverification evidence requested by owner

Raw commands, stdout/stderr and exit codes are saved under
verification/2026-12-01-four-fixes/. manifest.json records Python version, base commit,
verification time and SHA-256 of the tested source/test files. command-01.txt contains
the actual 17-test run; command-02/03 are real vi/en preflight invocations;
command-04 checks Python syntax and command-05 checks diff whitespace.

The additional regression suite uses a hand-calculated actor/object/transition sampling
oracle, tests removal of a contact frame and middle dissolve frame, wrong requested
time and path aliases that reuse one image. It tests valid pauses and invalid duration,
and compares bounded-read hashing against hashlib.sha256 while forbidding read_bytes
and read requests larger than 1 MiB. These are validator tests with explicit synthetic
video/image bytes; they do not claim those fixtures are playable media or visually good.
