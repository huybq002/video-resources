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

# Round 2: 9 Shorts from the channel (storyboards 1 fps + transcripts + stats; video files not downloadable)
Coverage: 9 of the 12 newest Shorts have stats; 6 have transcripts. Frame detail is low (101x180 px), so layout and scene structure
are reliable, fine detail is not. Channel is small (about 700-9,800 views per Short), so this is a style reference, not proof of income.

| Short (title shortened) | s | views | words | format |
|---|---|---|---|---|
| Two Friends Bought $50,000 Sports Cars | 49 | 9,769 | 126 | two friends, same buy, one rents it out |
| $10 Every Day vs $300 Every Month | 44 | 9,527 | n/a | two people, two saving strategies, calendar |
| Two Friends Got $500... One Ended Up With $900 | 50 | 4,108 | n/a | two friends, same money, different use |
| He Found $100... Then Everything Changed | 38 | 1,225 | 97 | one person: spends, then phone breaks |
| He Had Only $20... Then Tried This | 37 | 1,390 | 94 | one person: $20 into a car-wash business ($125) |
| $5,000 Watch or $200 Watch? | 40 | 1,430 | 107 | one person, choice |
| He Bought an $800 Phone... His Friend Got Rich | 45 | 1,244 | 113 | two friends: show-off vs resale business |
| He Lost $300 Overnight | 40 | 714 | 104 | one person, scam |
| He Got a Raise... Still Broke | 39 | 1,558 | 96 | one person, lifestyle creep |

## What the data suggests (small sample, treat as hypothesis)
- The two best Shorts (about 9.5-9.8K) are TWO-PERSON COMPARISONS with the same starting money and a different choice. One-person
  stories (spend, scam, raise) get about 0.7-1.6K. Title formula: "Two Friends ... / A vs B" + exact dollar amounts + ellipsis + emoji.
- Length 37-50 s, 94-126 words, about 2.5 words/s; the longer comparison Shorts do best.

## Script formula (all 6 transcripts)
1. Hook line = the whole twist with a number ("Two friends bought the exact same $50,000 car, but one decision changed everything").
2. Name + starting amount ("Alex had $70,000"). Exact numbers every time, simple arithmetic only.
3. Action A, then the contrast character/action B ("Meanwhile, his friend Mike...").
4. Time jump marker ("One month later", "Day 7", "Day 30", "By the end of the day").
5. Result in numbers for both, a one-line lesson, then a question to the viewer with the two options ("Spend it or save it?").
Weaknesses to beat: some numbers are inconsistent or unrealistic (raise $1,000 vs title $5,000; car "earns $4,000 in a month before
expenses"; a $200 watch "looks almost identical"); no disclaimer; advice implied without risk.

## Graphics structure (from storyboards)
- Two-person Shorts keep ONE persistent set with a split: both characters side by side the whole time (garage with two cars; room with
  green/purple columns for the two strategies), plus a header row of two white money cards (name, amount, small sub-values:
  START / SENT / LEFT in coloured boxes) that update as the story moves.
- Set changes only for story beats (street, phone-app screen on purple background, calendar "DAY 01 / 14" or "DAY 20 / 30" over a street scene).
- Bottom third: one-word karaoke. Top: yellow pill (hook/final question), navy pill with day counter.
- Numbers shown on bar/line charts at the end (log-scale note in one video), progress bars with name and amount.
- Characters recur across Shorts with the same names/colours (green hoodie, purple hoodie, orange hoodie, red hoodie): a cast.
- A mid-video phone-app screen (rental app) = good "device UI" beat. Small series tag "MONEY CHOICES #7" at the top of the card.

## How to beat it (plan for our tool)
1. Always compare two people on a persistent SPLIT set with two live money cards (needs: `split` set, cards that update with `count`).
2. Day/month counter pill and a calendar page that flips as time passes ("DAY 07 / 30").
3. Final beat: both outcomes side by side as cards/bars, with the difference highlighted, then the A-or-B question.
4. Make numbers correct and realistic with a model script (like rent_vs_buy_model.py) and keep the disclaimer; list assumptions in a pinned comment.
5. Cast: recurring characters, but more variety than the reference (women, different skin tones, ages, glasses) for the US/UK audience.
6. Richer motion: characters walk to objects, hold props, coins fly between cards, screen shake on loss, confetti on win (reference is mostly pose swaps).
7. Sound: original bed + typed SFX (reference audio not measured; ours is already designed in sound.py).
8. Title formula for our own ideas (not copies): "Two friends, same $X... one choice" with a different scenario every time (do not reuse their scenarios).
