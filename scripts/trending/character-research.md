# Research characters before producing a new video

Owner rule (2026-12-04): before designing/drawing/selecting people for **any new
video that uses characters**, research suitable characters on the Internet. This
applies to book, fiction and explainer videos, animated or still. Do not start with
the old stock rig and add links after rendering. An existing cached collection can
be reused after reviewing it for the new story; an Internet request is not required
again merely to download identical licensed bytes. Record honestly when research
corrects a rejected draft rather than preceding its first draft.

1. List actual cast, age/identity, clothing, needed poses and interactions. The owner
   prefers simple distinguishable woman/man illustrations; do not overdesign.
2. Find and **view** suitable source images/pose sheets. Compare appearance, standing
   posture, seated support, head/body proportions, face, clothes and fit with the
   video's settings. Record concrete observations and why each design fits the story.
3. For reused illustrations, verify actual reuse rights from the original collection,
   cache the license evidence and source bytes, record creator, source URL and SHA256.
   Search results, an image URL or a third-party repost alone are not reuse permission.
   A reference-only image is not permission to copy it into the production.
4. Keep consistent head/hair and a coherent clothing/pose family. For stationary
   figures the pinned Open Peeps (Pablo Stanley, CC0) library is available under
   `assets/people/open-peeps`; see `licensed_people.py` and its manifest. Use the
   original upright pose; do not deform its legs or fake articulated acting.
5. Write `PROJECT/character-research.json` **before composing the picture**. For a
   new authored summary/plan set `character_research_version=1` (all new character
   productions, not a retroactive change to approved narration). Its references
   must be cached files inside the project, not links alone. Follow the validator
   fields in `character_research.py`: version/content_id/language/summary_sha256,
   story_fit, references, cast; every cast member binds to references and records
   identity, silhouette, clothing, pose_support and scene_fit. Reused-art references
   also bind license_file/license_sha256/license_url/license/creator.
6. Compose native landscape/portrait previews. Actually view person/seat/table/floor,
   close-ups and face/object occlusion. Add `native_preview_review` with local image
   paths, hashes, specific observations and honest sampling limits. Reject and fix
   bad poses or support geometry. A note or hash cannot prove somebody viewed it.
7. Validate before render:

   `python scripts/trending/character_research.py PROJECT --require-preview`

   `python scripts/trending/compose.py ...` checks source research for opted plans
   and licensed-person scenes. Normal `video.py render/verify` checks research plus
   previews for opted summaries/receipts and licensed people. Static character
   source/placement and browser tests are separate. Existing approved legacy
   productions are not rewritten or retroactively blocked by a new optional marker.
8. Review actual encoded chronological frames and character close-ups after render.
   Keep attribution in the publishing pack. Do not claim beauty, acting, emotional
   delivery or retention from the checks alone.

The code gate validates local evidence, bindings and declared design decisions. It
cannot verify the author's attention, infer arbitrary hand-drawn characters in
unmarked legacy HTML, or replace visual judgement. The mandatory authoring rule
applies beyond the opted-in technical detection path. Never drop the marker or
research receipt to bypass it.

## Color variants (2026-12-07)

The owner wants colored people to be available. For future videos prefer suitable
colored characters; monochrome may be an intentional editorial choice, not a tool
limitation. `licensed_people.py` accepts `adult-woman-standing-color`,
`adult-man-standing-color`, `older-adult-standing-color` and the corresponding
`*-seated-color` IDs. The six reviewed derivatives live in
`assets/people/open-peeps-color/` with their own pinned manifest and source credits.
The original monochrome catalogue/receipts remain stable.

Keep skin, hair and costume palette consistent for each cast identity. Select a
palette for the specific setting and lighting; do not paste the same grade into
both day and night. View the actual native preview and a phone-sized reduction:
check that hair/trousers separate from the background, hands keep skin colors,
face features read, and the hero differs from extras. In dark scenes first adjust
motivated light/background separation or choose another researched asset; do not
use saturation alone or arbitrary global hue changes. Color does not add poses,
walking, lip sync or emotional acting to static artwork. Research and final encoded
review still apply. A pose sheet is not a finished scene or a seated-support check.
