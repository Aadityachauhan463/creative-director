---
name: ricks-clips-creative-director
description: Surgical viral YouTube Shorts visual directing, storyboarding, shot-blocking, sight-gag, and AI/3D video production engine reverse-engineered from 20 multi-million-view Ricks Clips videos. Use whenever asked to direct, storyboard, generate image or video prompts, plan shots, design characters or gags, or turn a short-form script into a high-retention visual video.
---

# Ricks Clips Visual Creative Director Engine

Turn any short-form spoken script into a **2M–44M-view visual movie** by applying the exact cinematography, 2.06-second beat cadence, hybrid 2D/3D art style, silent background comedy, X-ray cutaway mechanics, and zero-breath audio/caption sync reverse-engineered from 20 Ricks Clips videos (`35,000+` analyzed frames).

**Core Philosophy**: Never make "visual wallpaper" that merely illustrates the narrator's literal nouns with slow static zooms. Direct **two synchronized tracks at once**:
- **Track 1 (The Ear)**: Fast `216 WPM` deadpan voiceover with zero breath gaps (`>180ms` silences = `0`).
- **Track 2 (The Eye — "The Silent Second Script")**: Continuous `97.7%`-active 3D camera choreography changing visual beats every `2.06 seconds` (~7.5 words), packed with 30-millisecond cartoon facial reads, physical flip-counter scoreboards, visual puns, background Easter-egg labels, and Act-3 X-ray/blueprint diagrams.

---

## Progressive Disclosure Map

Consult these companion files inside this skill directory for deep technical specs, prompts, and verification:

- **Art Style, Character Rig & World Bible**: [references/01-art-style-character-and-world-bible.md](./references/01-art-style-character-and-world-bible.md) — Hybrid 2D white-sphere ink characters inside cel-shaded 3D worlds, 30ms expression dictionary, 0.2s color/hat silhouette casting, lighting palette, and copy-paste AI style tokens.
- **Camera, 2.06s Beat Pacing & Transitions**: [references/02-camera-editing-and-transition-grammar.md](./references/02-camera-editing-and-transition-grammar.md) — The 3-shot 5-second visual hook, `2.06s` beat metronome, `97.7%` continuous camera motion moves, 4-frame micro-dissolves, pupil/peephole portal zooms, split-screens, and Act-3 X-ray/blueprint switches.
- **The "Silent Second Script" (Sight Gags & Props)**: [references/03-silent-second-script-gags-and-props.md](./references/03-silent-second-script-gags-and-props.md) — Flip-counter scoreboards, thematic set dressing, literalized metaphors, inside-the-skull brain control rooms, and hiding stripped Wikipedia names/dates on background props.
- **Audio, Foley, Captions & Loop Post-Production**: [references/04-audio-captions-and-post-production.md](./references/04-audio-captions-and-post-production.md) — `216 WPM` zero-breath VO cutting, `-14.3 LUFS` loudness mix, action-locked Foley density, 1–3 word `78%-Y` centered white pop-captions, and `0.0s` hard-cut loop endings.
- **Complete 20-Video Forensic Atlas**: [references/05-complete-20-video-forensic-atlas.md](./references/05-complete-20-video-forensic-atlas.md) — Frame-by-frame directorial breakdown and empirical telemetry of all 20 reference videos (`#01`–`#20`, zero skipped).
- **Worked 30-Shot Master Production Bible**: [references/06-worked-master-director-breakdown.md](./references/06-worked-master-director-breakdown.md) — Full end-to-end director's breakdown showing casting, recurring gags, 2.0s shot table, AI keyframe/motion prompts, and SFX.
- **Production Sheet Template**: [assets/storyboard-shot-table-template.md](./assets/storyboard-shot-table-template.md) — Clean fill-in template for every storyboard deliverable.
- **Automated Storyboard & Pacing Auditor**: [scripts/audit_storyboard.py](./scripts/audit_storyboard.py) — Deterministic Python linter verifying shot count, ASL (`1.5s–2.6s`), first-5s hook density (`>=3` beats), zero static shots, Act-3 cutaway presence, readable prop text, and `216 WPM` duration math.

---

## The 12 Non-Negotiable Visual Directing Laws

### 1. The Hybrid 2.5D/3D Aesthetic ("30ms Faces in Cinema Worlds")
- **Characters**: Stylized 2D/2.5D cartoon figures with **pure matte-white spherical heads (`#FFFFFF`)**, **thick black ink outlines**, **no nose or ears** (reads cleanly at phone scale), **expressive floating black eyebrows + dot/oval eyes + crisp 2D mouths**, **solid cel-shaded pill/capsule torsos**, and **thin black rubber-hose stick limbs**.
- **Worlds & Props**: **Full 3D cel-shaded / toon-outlined environments** (Blender Grease Pencil / Unreal toon-shader look) with real 3D parallax, volumetric light shafts, depth-of-field blur, and tactile 3D props.
- *Why*: Realistic AI faces trigger uncanny-valley friction and read slowly; minimal white-circle faces broadcast emotion (`smug`, `panicking`, `scheming`) in **30 milliseconds** while the 3D world delivers Hollywood scale.

### 2. Instant 0.2-Second Silhouette & Color Casting
Every character gets **one high-contrast solid torso color + one unmistakable hat/hair/prop silhouette** that never changes across cuts:
- *Examples from corpus*: Tall white chef hat + apron = Storm-Oil Sailor (`Mz72MuPgnGY`); striped engineer cap + teal overalls = Young Railroad Engineer vs. black bowler hat + yellow vest = Boss (`7xS87iActkU`); red vest + `KYLE` badge + cowlick = Crooked Clerk vs. fishing-lure bucket hat + mustache = Undercover Agent (`VKsamN3Fk4U`); white tuxedo + top hat + handlebar mustache = Gullible Millionaire (`TRUkQ1wbV2E`).
- Color-code opposing sides across the entire set (e.g., **Red Kingdom vs. Teal Kingdom** tents, banners, and doors in `PLe2Gu3FDuA`).

### 3. Frame 0.00s Starts Mid-Verb on a Huge Foreground Prop (3-Shot 5-Second Hook)
**NEVER open at `00:00` with a wide establishing landscape or static character portrait.** Across 20 videos, the first `5.0 seconds` average **`3.65` distinct shots (`2.65` cuts)**:
- **Shot 1 (`0.0s–1.3s`, Words 1–5)**: Tight Medium or Extreme Close-Up **already mid-action** (`mallet smashing pink piggy bank`, `copper pot pouring bright yellow oil into blue sea`, `shotgun blasting gold dust into rock`, `foot slamming brake pedal`, `hand pressing red FIRE EMPLOYEE button`).
- **Shot 2 (`1.3s–2.9s`, Words 6–11)**: Whip-pan, pull-back, or cut revealing the **high-stakes arena or threat** (`laughing hyena-prow pirate ship right behind them`, `car smashing rear bumper`, `emperor's court staring`).
- **Shot 3 (`2.9s–4.6s`, Words 12–17)**: **Foil reaction close-up or visual scoreboard gag** (`magnifying glass over nervous fake numbers`, `TELEPORTS TODAY: 1.2B` counter, `purple-faced boss`).

### 4. The `2.06-Second` Visual Beat Metronome (~7.5 Words / Shot)
- At Rick's exact **`216.1 WPM` (`3.6 words/second`)** delivery:
  - A **220-word Mode A story** runs **`~60–65 seconds`** and requires **`27 to 36` visual beats** (corpus mean: `31 beats` for 60s videos; median **`2.06s` per beat**).
  - A **150-word Mode B sprint** runs **`~40–47 seconds`** and requires **`16 to 23` visual beats**.
- **Never hold a single unchanged camera framing longer than `3.5 seconds`.** If a sentence is 28 words long (~7.8 seconds), break it across **3 to 4 visual beats** (e.g., Wide setup -> Macro prop action -> Foil reaction -> Consequence).

### 5. The `97.7%` Continuous Motion Law (Zero Dead Tripod Frames)
Across `35,000+` corpus frames, **`97.7%` have active camera + subject motion**. Even during dialogue:
- Put every shot on a **slow 3D dolly push-in**, **pull-back reveal**, **subtle arc-orbit**, **tracking pan**, or **rack-focus shift**.
- Keep background elements alive (flickering torches, rain streaks, swaying ship rigging, ticking wall clocks, drifting dust motes, rotating ceiling fans, blinking aquarium fish).

### 6. Seamless Glide Transitions (Zero Cheesy CapCut Bounces)
Never use spin, bounce, glitch, or TikTok shake presets. Keep eyes locked using **5 cinema transitions**:
1. **Hard Action Match-Cuts** on physical impacts (gunshot, slap shockwave, door slam, stamp thud).
2. **4-to-6-Frame Micro-Dissolves (`0.13s–0.20s`)** to glide smoothly between angles inside the same room without triggering a blink reflex.
3. **3D Virtual Camera Whip-Pans & Drone Swoops** connecting two spaces continuously (e.g., dropping down a ship's hull from the soup pot straight to the ocean surface).
4. **Diegetic Object / Pupil Portals**: Zooming *through* a character's pupil into their brain (`LC8hYwUZ-kU`), looking up through a trash-can rim (`VKsamN3Fk4U`), fisheye door peephole (`nzbkkEZFM8g`), or dissolving straight into a `• REC` dashcam screen (`e9NoHjAXYIY`).
5. **Crisp White-Line Split-Screens** for simultaneous realities (`NEW YORK` | `TOKYO` in `WbRdDyaPuAU`).

### 7. The "Silent Second Script" — Visual Comedy & Literalized Metaphors
Add **1 silent sight gag every 3–4 shots** that makes the viewer smile *without* being mentioned in the VO:
- **Literalize figures of speech**: `"Are we fighting them or grating cheese?"` -> Commander literally grates a block of Swiss cheese on the 82-hole board (`i4hYq1oSXTg`). `"Almost feels bad taking it"` -> Betting clerk wipes waterfall tears with a \$100 bill (`5WMQhPObNqQ`). `"Nobody flies anymore"` -> Laid-off pilot in empty airport holding `WILL FLY FOR FOOD` cardboard sign (`WbRdDyaPuAU`). `"Losing his mind"` -> Sleep-deprived dad pours orange juice straight onto the floor 6 inches beside his mug (`nzbkkEZFM8g`).
- **Thematic Set Dressing**: Dress the entire world around the twist (e.g., setting a *bait-ticket* lottery sting inside a `LIVE BAIT & TACKLE` fishing store with fish lures on the undercover agent's hat in `VKsamN3Fk4U`).

### 8. Diegetic Typography, Flip-Counters & Hidden Wikipedia Easter Eggs
Remember how Ricks Clips scripts strip academic names and dates from the **audio**? Put them **visually on background props**!
- **Historical Easter-Egg Labels**: Paint-recipe poster reading `P-618 BAKER-MILLER PINK` + wall calendar `1979` (`HxqtHI62otM`); blueprint stamped `LONE STAR THRILLS — DALLAS TX — DR. K` (`hdhggSABEws`); death certificate `OCT 21, 1894` (`GM9UKnZ6JFw`).
- **Physical Flip-Counter Scoreboards**: Mount mechanical flip-signs on walls/desks to dramatize stakes (`DAYS SINCE LAST CRASH: 7 -> 0`; `DAYS SINCE CLIENT'S LAST NECK INJURY: 2 -> 0`; `YEARS AT WAR: 099 -> 100` flipping to `DAYS OF PEACE: 001`; `DAYS WITHOUT AN AUDIT: 412`).
- **Ironic Store/Prop Names**: Worthless mine named `SURE THING MINE`; daydream yacht named `FINDERS KEEPERS`; storage closet covered by taped paper sign `CAREER DEVELOPMENT ROOM`.

### 9. The Act-3 Visual Mode Switch (X-Ray / Blueprint / Skull Room / Tabletop)
The exact second the script hits the **Act-3 Curtain-Pull Hinge** (`"You see..."` / `"So how did...?"` / `"Inside..."`), **visibly shift the visual mode** so the viewer *sees* the hidden mechanism:
- **Mechanical/Structural Hidden Mechanism** -> **3D Cross-Section X-Ray Slice** (slicing open the bronze dragon jar to show pendulum + 8 rods `VS1Z_Q-Klt8`; slicing underground soil strata to show coffin string `GM9UKnZ6JFw` or magma fault crack `VS1Z_Q-Klt8`).
- **System / Tech / Paradox Rule** -> **Blue Engineering CAD Blueprint or Detective Corkboard** (`TELEPORT MK II — SCAN / DELETE / BIO-INK` blueprint `WbRdDyaPuAU`; `SPEAR & SHIELD` blueprint ripping in half under an `IMPOSSIBLE` stamp `PLe2Gu3FDuA`; Polaroid `CLERKS` vs `EVERYONE ELSE` bar-column corkboard `VKsamN3Fk4U`; 3D buildings shaped like descending digits `1..9` `TgyHSIttwdM`).
- **Brain / Reflex / Psychology Glitch** -> **Inside-the-Skull 3D Control Room** (zooming through the pupil into a tiny wood-paneled room with two round eye-windows where a green-visor Pink Brain or clerk works—or an empty `"NOBODY HOME"` chair with a tripwire straight to the hand for pure reflex `LC8hYwUZ-kU`, `hdhggSABEws`).
- **Everyday Physics Analogy** -> **Warm Tabletop Macro Cutaway + Match-Dissolve** (top-down golden soup bowl ripples match-dissolving straight back into the ship's ocean oil slick `Mz72MuPgnGY`).

### 10. Color Arcs & Emotional Lighting Shifts
Maintain bright, mobile-readable cel-shaded clarity (**mean saturation `43.8%`, mean brightness `60.4%`**) while shifting color temperature across acts:
- **Normalcy / Hubris / Setup**: Warm golden daylight, cozy amber interiors, crisp sky blues.
- **Crisis / Storm / Night Scheming / Glitch**: Deep cobalt/indigo night blues, neon cyan pod glow, purple storm clouds, or split warm-vs-cold contrast.
- **Cartoon Micro-VFX**: Purple rage head-fill + ear steam (`7xS87iActkU`), red anime slap shockwave ring (`i4hYq1oSXTg`), glowing hypnotic arrow reflections inside pupils (`aD73kaL_PtY`), floating translucent ghost + halo (`WbRdDyaPuAU`).

### 11. `216 WPM` Zero-Breath Audio, Action-Locked Foley & `-14.3 LUFS` Mix
- **Voiceover**: Fast, crisp, deadpan-engaging delivery at **`200–230 WPM` (`216.1 WPM` mean)**. Delete **every** breath pause over `150ms` (`0` pauses `>180ms` across all 20 videos). Master integrated loudness to **`-14.0 to -14.5 LUFS`**.
- **Continuous Foley Choreography**: Every single micro-action on screen gets a crisp tactile sound effect (`pen scratch`, `coin clink`, `stamp thud`, `leather collar grab`, `magnifying-glass whoosh-ding`, `flip-counter clack`, `fuse sizzle`, `wire telegraph click`).
- **Music Pivot**: Subtle rhythmic marimba/pizzicato/synth pulse (`-22 to -26 dB` under VO) that **cuts dead silent for 0.3s** on `"Wait, what?"` or surprise reveals before dropping into the Act-3 mechanism groove.

### 12. 1–3 Word Centered White Pop-Captions (`78% Y-Position`) & `0.0s` Visual Loop Cut
- **Captions**: **1 to 3 words per flash** (never full multi-line blocks!), centered horizontally, sitting in the lower-middle safe zone (**`76%–80%` down from top**—above YouTube Shorts title/channel UI, below characters' faces). Clean bold rounded sans-serif, **pure white `#FFFFFF` fill with thick `#000000` outer stroke + soft drop shadow**, natural sentence/lowercase casing (no screaming yellow/green all-caps spam), subtle `105% -> 100%` pop-scale on word entry.
- **0.0s Visual Snap-Cut**: Cut video + audio to black on the **exact final syllable** at peak visual payoff (mid-explosion fireball `7xS87iActkU`, pirate ship crushed into floating hats `Mz72MuPgnGY`, new `TRAINEE` clerk about to fall for the exact same sting `VKsamN3Fk4U`, burglar petting the family's cat on their half-price couch `nzbkkEZFM8g`).

---

## Execution Workflow for Directing Any Script

Follow this 6-step sequence whenever asked to direct, storyboard, or generate visual prompts for a script:

### Step 1: Time-Lock the Script at `216 WPM`
Count total spoken words (`W`). Compute target runtime `T = round(W / 3.6, 1)` seconds and target visual beat count `N = round(T / 2.05)` shots (`~28–35` shots for a 60s Mode A script; `~18–23` shots for a 45s Mode B script). Never collapse a 60-second script into 8–10 lazy 6-second shots!

### Step 2: Lock the Character & Color Casting Sheet
Read [references/01-art-style-character-and-world-bible.md](./references/01-art-style-character-and-world-bible.md) and assign every character (`Avatar`, `Skeptic Foil`, `Bystanders`) a distinct **solid torso hex color + iconic hat/hair/prop silhouette** so they remain 100% consistent across every prompt and cut.

### Step 3: Write the "Silent Second Script" (Gags, Signs & Act-3 Mode Switch)
Before listing shots, consult [references/03-silent-second-script-gags-and-props.md](./references/03-silent-second-script-gags-and-props.md) and design:
1. **1–2 Flip-Counter Scoreboards or Ironic Set Signs** (`SURE THING MINE`, `DAYS SINCE LAST...`).
2. **2–3 Historical/Worldbuilding Prop Labels** (putting stripped dates/names onto wall posters, blueprints, or clipboards).
3. **3–4 Silent Visual Comedy Gags** (literalized idioms or background character reactions).
4. **The Exact Act-3 Visual Mode Switch** (3D X-Ray Cross-Section, Blue CAD Blueprint, Detective Corkboard, Inside-the-Skull Control Room, or Tabletop Analogy Match-Dissolve).

### Step 4: Direct Every `~2.0s` Visual Beat Using the Master Shot Table
Slice the spoken script into `~5–9 word` (`1.5s–2.6s`) beats using [assets/storyboard-shot-table-template.md](./assets/storyboard-shot-table-template.md) and [references/02-camera-editing-and-transition-grammar.md](./references/02-camera-editing-and-transition-grammar.md):
- Enforce the **3-Shot 5-Second Hook** (`0.0s` mid-verb prop action -> arena/threat pullback -> foil/scoreboard reaction).
- Give **100% of shots** an explicit 3D camera movement (`push-in`, `pull-back`, `whip-pan`, `arc-orbit`, `tracking follow`) and explicit transition (`hard cut`, `4f micro-dissolve`, `portal zoom`, `match-dissolve`).
- Include **copy-paste AI Image Keyframe + Video Motion Prompts** (using the locked Rick-Verse Hybrid 2.5D/3D Style Prefix from `references/01`) whenever the user wants generative video/image prompts, OR 3D Blender/AE layout notes when directing animators.
- Specify **action-locked Foley SFX + BGM pivots** per [references/04-audio-captions-and-post-production.md](./references/04-audio-captions-and-post-production.md).

### Step 5: Validate With `audit_storyboard.py`
- **If Python execution is available**: Run `python3 scripts/audit_storyboard.py <storyboard.md>` and fix any flagged pacing gap (shots `>3.8s`, `<3` shots in first `5s`, static camera shots, missing Act-3 visual mode switch, missing readable prop signs, or overlong caption blocks) until **PASS (90+/100)**.
- **If in a pure-chat environment**: Self-verify all 8 deterministic checks from `scripts/audit_storyboard.py` before outputting.

### Step 6: Deliver the Turnkey Director's Production Bible
Output the clean **Production Overview (Runtime, Beat Count, Color Arc)** -> **Character & Prop Casting Bible** -> **"Silent Second Script" Gag Inventory** -> **Complete Timestamped `~2.0s` Shot-by-Shot Table (with Visual Prompts & Foley/Audio Notes)** -> **Caption & Loop-Cut Post Spec**.
