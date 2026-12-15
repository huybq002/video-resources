# Reference: YouTube @MoneyChoices1 (Shorts) - partial analysis

STATUS: PARTIAL. Video files cannot be downloaded (YouTube sign-in check). Frame analysis below uses YouTube's
public storyboard images: 1 frame/s, 101x180 px, for ONE video (C2dtSuATsvg, 39 frames). Other videos and the
audio were not analysed. Details at 1 fps can be missed (cuts between frames).

## What was obtained (public page + one transcript)
- Channel name "Money Choices", Shorts only. Sampled video C2dtSuATsvg: 39 s, 608x1080, 30 fps,
  1,558 views, 23 likes, uploaded 2026-12-01. Channel follower count reported as 29 (very small
  channel: use as a style reference only, not as proof the format earns money).
- Latest 12 titles (all: named/anonymous person or friends + dollar amount + ellipsis + emoji):
  "$5,000 Watch or $200 Watch?", "He Had Only $20... Then Tried This!", "He Found $100... Then Everything
  Changed", "He Got a Raise... So Why Is He Still Broke?", "$10 Every Day vs $300 Every Month...",
  "Two Friends Bought $50,000 Sports Cars...", "He Lost $300 Overnight...", "Two Friends Got $500...
  One Ended Up With $900!", "He Bought an $800 Phone... His Friend Got Rich!", "He Spent $1,000 to
  Look Rich...", "3 Friends Got $100... Who Became Richest?", "$1 Million or 1 Penny That Doubles Every Day?"
- Description pattern: one hook sentence, 1-2 line story, question to the viewer, hashtags
  (#MoneyChoices #Money #SavingMoney #FinancialLiteracy #Shorts).

## Script structure (transcript of C2dtSuATsvg, 96 words, about 2.5 words/s)
0-3 s   hook = the paradox as a question ("He got a $5,000 raise. So why was he still broke?")
3-6 s   name the character ("Meet Ethan.") and the starting number ($3,000 a month)
6-9 s   the change (raise to $4,000)
9-20 s  three concrete upgrades in a row (phone, apartment, fancy dinners), about one every 3-4 s
20-30 s the consequence check ("checked his bank account", saving almost the same as before)
30-39 s one-line moral with the numbers, then a comment question ("spend more or save more?")
Noted flaw to avoid: title says $5,000 raise, narration says $1,000 (numbers must match).

## Frame-by-frame (C2dtSuATsvg, 1 frame/s, from storyboards)
| t (s) | Scene | On screen |
|---|---|---|
| 0-4 | Living room, cream striped wall, grey sofa, round rug | Character in green jacket with floating banknotes; yellow rounded pill title "MORE MONEY... STILL BROKE?" appears at 1 s; question marks pop over his head (3-4 s) |
| 5-13 | Office, blue-white wall, city window, wall clock, growth-chart picture, plant, boss (grey hair, navy suit) behind a brown desk | Boss hands over cash (8-9 s); character cheers arms up (10-13 s); green label "MONTHLY INCOME $3,000/$4,000", floating "+$1,000" at 12 s |
| 14 | Transition: dark navy wipe panel with gold edge sliding across | one frame |
| 15 | Phone shop, shelves of phones, navy sign "NEW PHONE" | character holds a big phone |
| 16-17 | Apartment, teal sofa, framed picture, lamp, sign "NEW APARTMENT" | character carries a shopping bag |
| 18-19 | Restaurant, burgundy wall, chandelier, table, sign "FANCY RESTAURANT", "PAID" tag | character pays by card |
| 20-23 | Same living room, character arms wide; small red tags (payment names) pop left and right | spending piles up |
| 24-29 | Same room, camera pushes in on him; he checks phone, face goes from neutral to shocked (27-29 s) | bank-account reveal |
| 30-33 | Flat infographic: split green/red background, INCOME bars (2) up arrow, EXPENSES bars (2) up arrow, jar between, label "SAVINGS BARELY MORE", top pill "HIGHER INCOME != MORE SAVINGS" | bars grow one by one |
| 34-38 | Back in living room; pill "SPEND MORE OR SAVE MORE?" at 35 s stays to the end; character holds a card, gestures | CTA question |

## Findings
- ONE continuous character (same face, green jacket) in 7 different themed sets: a new place every 1-4 s (about 9 sets in 39 s), each
  with a big sign naming the place or thing ("NEW PHONE", "NEW APARTMENT", "FANCY RESTAURANT"). Place changes = the story beats.
- Expression is the emotion: happy, arms up, wide arms, shocked open mouth. Pose changes about every second.
- Karaoke-style captions: ONE word at a time, big white bold text with black outline and yellow underline, lower third,
  over the floor/rug. Exactly one new word per 0.3-0.4 s.
- Title pill (yellow, rounded, black outline, bold caps) in the first seconds; the same style pill returns for the closing question.
- Palette: warm cream/orange wood floor, light blue walls, saturated green (hero and "good"), red (spend), navy/burgundy accents.
  Bright, flat vector with thick outlines. Similar family to the bright `dio`/`nol` looks already in the repo.
- Mid-video infographic (bars income vs expenses + jar) is the "proof" frame, 4 s. Numbers appear small; the key claim is in the pill.
- Camera: slow zoom-in during the reveal (24-29 s); scenes otherwise static plus small element pops.
- Transitions: hard cuts plus one sliding navy panel (1 frame at 1 fps).
- Voice: continuous male-style narration, about 2.5 words/s (from transcript); audio, music and SFX NOT analysed.

## Not known yet (needs the video files)
Exact cut times (1 fps only), audio loudness/music/SFX, other videos' formats (two-friends comparison, price comparison).

## Character style (from the 12 thumbnails at 1280x720, zoomed 9:16 frame backgrounds show faces large)
- Shapes: thick near-black outline (about 4-5 px at 1080 wide) on everything; flat fills, no gradients.
- Head: large circle (about 1/3 of body height), tan skin, round ears, NO nose. Eyes: big white ovals with black outline,
  black pupil with a white highlight (this is what makes them lively), small eyebrows above, pink blush ovals on cheeks,
  small mouth (smile / open with pink tongue / frown / flat / "o").
- Hair: simple solid shapes: black spiky, blond or brown flat top with straight fringe, bowl cut.
- Body: hoodie (or sweater) in a saturated colour per character (green, red, blue, purple, yellow, teal), darker kangaroo pocket,
  white drawstrings with round ends, darker hem band; dark navy trousers; white shoes. Arms are tapered tubes with round skin hands.
- Casting trick: same body, different hoodie colour + hair = a different person (compare two friends at a glance).
- Emotion carried by eyebrows + mouth + arm pose (cheer arms up, shrug, shock hands on face, sad droop).
- On-screen money UI: white cards with a coloured name header (name in tiny caps, big $ amount, "CASH" caption),
  "DAY 07 / 30" navy pill, calendar page, progress bars; coin/bill piles as small isometric stacks.
## Implemented in the tool
`scripts/trending/scenegen/kid.py` = original `figure` style "kid" (9 poses/expressions, 7 hoodies, 3 hair styles);
preview `data/kid-character-sheet.png`. Not yet wired into the nolledge look or the room sets.
