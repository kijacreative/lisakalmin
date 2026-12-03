# Masterclass social video (Dec 3 class)

Cut from Lisa's two phone videos from Nov 30: `IMG_6316` (by the carved door, Cyber Monday) and `IMG_6317` (walking, "grade yourself"). Event details come from `masterclass/event.js` and `masterclass/NOTES.md`: free, live on Zoom, Thursday, December 3, 5:30 to 7:00 pm PT, register at lisakalmin.com/masterclass.

## Files

Every video comes in three versions:
- `name.mp4` has captions, branded overlays and an end card. **Post this one.**
- `name-no-captions.mp4` has the overlays and end card but no captions. Use it with the platform's own auto-captions, or upload the `.srt`.
- `name-clean.mp4` is only the edited, color-corrected footage with cleaned-up audio. It has no text and no end card, so you can reuse it later.

| Video | Size | Length | Source | Where to post |
|---|---|---|---|---|
| `primary-reel` | 1080×1920 | 38s | walking | Instagram/Facebook Reels, TikTok. Hook: "grading my Black Friday spending… B+" |
| `short-promo` | 1080×1920 | 28.4s | door | Reels/TikTok, or a second post. Opens "Hi everybody, it's Lisa. It's Cyber Monday," so post it Nov 30. Captions sit above her head. No cards during the video; event details and the CTA are on the end card. |
| `teaser` | 1080×1920 | 10s | walking | Reels/TikTok on Wed or Thu morning. "Don't wake up in January with a financial headache" |
| `story-1`, `story-2` | 1080×1920 | 10.6s + 14.4s | door | Instagram/Facebook Stories, posted in that order. Captions sit above her head. No cards during the video. |
| `feed-4x5` | 1080×1350 | 38s | walking | Instagram/Facebook feed post |
| `cover-9x16.jpg`, `cover-4x5.jpg` | image | | door | Reel cover and feed thumbnail |

Each video has its own `.srt`, timed to match all three versions.

## Posting notes

- **Stories:** on `story-2`, put the **link sticker** (lisakalmin.com/masterclass) just under the "Tap the link below" arrow on the end card, around two-thirds of the way down the screen. Nothing is drawn there.
- **Reels and TikTok** say "Link in bio," so put the masterclass link in the bio before you post. The URL is also shown on screen.
- The walking clip says "this Thursday," and the door clip says "Cyber Monday… this Thursday." Both are right for posts made Nov 30 to Dec 3. Don't post either after Dec 3.
- **Music:** none is added. Add a quiet track in Instagram or TikTok's licensed music library and set it to about 10–15%. In-app audio also helps reach.

## What was done

- **Edit:** fillers ("uh," "Anyway," a repeated "of") and dead air are cut. Lines that would date the video were dropped: "tomorrow night, if it's Wednesday," "it's Cyber Monday," and the walking-video intro. Jump cuts alternate between a normal frame and a 12–18% punch-in.
- **Picture:** the iPhone HDR (HLG) footage is converted to standard video, then gets per-clip white balance, contrast and gamma, light noise reduction, mild sharpening and a soft vignette. The door clip is cooled slightly. The overcast walking clip is warmed and brightened.
- **Audio:** low-cut, noise reduction, de-esser, presence and warmth EQ, and compression. Both clips are leveled to about -14 LUFS with a -1.5 dB ceiling.
- **Brand:** Jost type; rose `#A04E5C`, forest `#2F3B33` and oat `#F8F4EC`; the LK logo; and the lotus on the end card.

## Not done (needs another tool)

- **AI eye-contact correction.** No local tool can do it. Both clips are selfie-camera, so Lisa is mostly looking at the lens already. If you want it, run the clean versions through Descript's Eye Contact or NVIDIA Broadcast.
- **Stabilization:** the walking clip was left as shot. iPhone stabilization already handles it, and stabilizing a walk-and-talk selfie makes the face wobble.

## Rebuild

`python3 build.py` (or `python3 build.py teaser`) re-renders from `_work/`, which holds the graded intermediates and Whisper transcripts. Change text, timings or overlays in `build.py`. `python3 cover.py` rebuilds the covers. Videos and `_work/` are git-ignored.
