"""The AI UGC Kit by Tajudeen — single source for the web guide and the PDF playbook."""

TITLE = "The AI UGC Kit"
TAGLINE = "Make a talking AI creator video from a blank page — script, face, voice, edit — in one afternoon."

CHAPTERS = [
    {
        "n": "01",
        "title": "Pick the video before the tools",
        "sum": "Decide the one thing your video says. Tools come after.",
        "steps": [
            ("Choose one format", "Start with a shape people already watch: a question and an answer, \"I tried X so you don't have to\", or \"3 mistakes people make with X\". One format per video."),
            ("Name the viewer", "Write one line: who is watching and what they want. \"Small shop owners who want more sales from TikTok\" beats \"everyone\"."),
            ("Write the promise", "Finish this sentence: \"By the end, they'll know ___.\" If you can't, the video isn't ready."),
        ],
        "prompts": [
            ("Idea finder", "I make short vertical videos for [who the viewer is]. List 10 video ideas they would stop scrolling for. For each, give: the one question it answers, the format (Q&A / I tried it / 3 mistakes), and why this viewer cares. Plain words, no hype."),
        ],
    },
    {
        "n": "02",
        "title": "Write a 20-second script",
        "sum": "Hook, proof, payoff, ask. Around 50 words, written for the ear.",
        "steps": [
            ("Use four beats", "Hook (first 2 seconds) → proof (why trust this) → payoff (the answer) → ask (what to do next)."),
            ("Keep it short", "45–60 words is about 20 seconds of speech. Every clip you generate later is about 8 seconds, so one beat per clip."),
            ("Read it out loud", "If you run out of breath or stumble, the AI voice will too. Cut long words and stacked clauses."),
            ("Split into lines", "Put each spoken line on its own row. Each row becomes one clip in chapter 06."),
        ],
        "prompts": [
            ("Script writer", "Write a 20-second vertical video script (45–60 words) for [viewer] about [topic]. Structure: hook in under 8 words, one line of proof, the answer, then a one-line ask. Write it the way a real person talks to a friend — contractions, short sentences, no buzzwords. Put each spoken line on its own row, max 8 seconds per row."),
            ("Hook sharpener", "Here is my opening line: \"[your hook]\". Give me 8 rewrites under 8 words each. Use different angles: a surprising number, a mistake, a question, a bold claim, a \"you\" statement. No emojis, no clickbait words like \"insane\" or \"secret\"."),
        ],
    },
    {
        "n": "03",
        "title": "Create your creator",
        "sum": "One face you can use again and again. This is the asset that matters most.",
        "steps": [
            ("Write an identity card", "Before you generate anything, write 6 fixed details: age range, skin tone, hair, eyes, one signature item (glasses, earrings, a cap), and outfit. You'll paste this into every image prompt."),
            ("Generate the portrait", "Use any strong image model (Gemini image / \"Nano Banana\", Midjourney, Ideogram or similar). Make 8–12 options, pick the one that looks most like a real phone photo, not a model shoot."),
            ("Make a character sheet", "Feed the chosen portrait back in and ask for the same person from front, three-quarter and side, with neutral light. Save it — this is your reference for everything else."),
            ("Save it properly", "Keep one folder: portrait, character sheet, identity card text, and the exact prompts that worked."),
        ],
        "prompts": [
            ("Portrait", "Candid smartphone selfie of [identity card details], natural window light, slight grain, relaxed real expression mid-sentence, plain background slightly out of focus, shot on a phone front camera at arm's length, no makeup glam, no studio lighting, realistic skin texture, 9:16."),
            ("Character sheet", "Using the attached photo as the only reference, create a character sheet of the exact same person: front view, three-quarter view, side profile, and a waist-up shot. Same face, same hair, same [signature item], same outfit. Neutral grey background, even soft light, labelled panels. Do not change their features."),
        ],
    },
    {
        "n": "04",
        "title": "Build the scenes",
        "sum": "Starting frames for each clip — same face, same light, same place.",
        "steps": [
            ("Pick one location", "Bedroom desk, car front seat, kitchen counter, walking outside. Real places look like real UGC; one location keeps the video believable."),
            ("Make one frame per clip", "From your character sheet, generate a starting image for every line of your script. Change the pose and expression, never the face, light or room."),
            ("Check before you animate", "Put the frames side by side. If the face drifts in any of them, regenerate that one now — fixing it later costs far more credits."),
        ],
        "prompts": [
            ("Scene frame", "Same person as the reference image ([identity card details]). They are [action, e.g. sitting at a desk holding their phone up, mid-explanation]. Location: [location], [time of day] light coming from [direction]. Phone camera framing, chest-up, eye-level, slight handheld feel. Keep the face, hair and outfit identical to the reference. 9:16."),
            ("Consistency fix", "This image drifted from my reference. Keep the pose and background of this image, but restore the face to exactly match the reference photo: [list what changed, e.g. jaw shape, eye colour, hairline]. Change nothing else."),
        ],
    },
    {
        "n": "05",
        "title": "Give them a voice",
        "sum": "One voice, locked, used for every clip.",
        "steps": [
            ("Choose how you'll do audio", "Option A: a video model that speaks natively (e.g. Veo in Google Flow) — dialogue comes out with the clip. Option B: make the voice first in a voice tool (ElevenLabs or similar), then lip-sync it."),
            ("Lock the voice", "Whichever you pick, write down the exact voice name or settings and a one-line description (\"warm, mid-20s, slightly fast, a little amused\"). Reuse it word for word."),
            ("Direct the delivery", "Real creators speed up, pause and laugh. Mark pauses with \"...\" and emphasis with a short note in brackets."),
        ],
        "prompts": [
            ("Voice direction", "Voice: [age], [accent], conversational, slightly fast, a smile in the voice, sounds like someone recording on their phone in a quiet room — not a narrator, not an ad read. Line: \"[script line]\". Pause briefly after \"[word]\". Emphasise \"[word]\"."),
        ],
    },
    {
        "n": "06",
        "title": "Animate the talk",
        "sum": "Turn each frame into an ~8-second talking clip. One line per clip.",
        "steps": [
            ("Image to video", "Upload a scene frame into your video tool (Google Flow, Kling, Hailuo, or similar) and use image-to-video, not text-to-video — that's what keeps the face."),
            ("Write the clip prompt in 3 parts", "Camera (how it moves) → action (what the body does) → dialogue (the exact line in quotes)."),
            ("Generate 2–3 takes", "Pick the take where the mouth matches the words and the hands stay normal. Don't chase perfect; chase believable."),
            ("Add B-roll", "Make 2–3 short clips that show the thing being talked about — the product, the screen, the result. These hide cuts later."),
            ("Same settings, every clip", "Keep the voice description, aspect ratio and model the same across all clips, or the video will feel stitched together."),
        ],
        "prompts": [
            ("Talking clip", "Handheld phone selfie video, slight natural shake. The person from the image looks into the camera and says, in a [voice description] voice: \"[script line]\". Natural head movement, small hand gesture on \"[word]\", blinks normally. Room tone only, no music. Keep the face identical to the starting image."),
            ("B-roll", "Close-up phone footage of [object or screen] on [surface], [light], slow push-in, shallow depth of field, realistic, no people, no text on screen, 9:16, 4 seconds."),
            ("Reaction cutaway", "Same person, same location. They stop, raise their eyebrows and give a short laugh, then nod, as if reacting to a comment. No dialogue. 3 seconds."),
        ],
    },
    {
        "n": "07",
        "title": "Cut it like a real creator",
        "sum": "The edit is where AI footage starts to feel human.",
        "steps": [
            ("Lay the clips in script order", "Open CapCut (or any editor), new 9:16 project, drop the talking clips in order."),
            ("Cut on the words", "Trim the dead air at the start and end of every clip. Jump cuts between lines are normal in UGC — viewers expect them."),
            ("Cover every cut", "Drop B-roll or a reaction over the joins, and about every 3–4 seconds, so the face is never on screen too long."),
            ("Add captions", "Auto-captions, then fix every wrong word by hand. Big, centred in the lower third, 3–5 words at a time."),
            ("Sound last", "Background music very low — the voice must always be clearly louder. One small sound only where something changes."),
            ("Export", "1080 × 1920, 30 fps. Watch it once on your phone with the sound off, once with it on."),
        ],
        "prompts": [
            ("Caption and post copy", "Here is my video script: \"[script]\". Write: (1) a first line for the post under 12 words that makes people want to watch, (2) a 2-line caption in plain words, (3) one question for the comments that people will actually have an opinion on. No hashtags walls, no emojis except at most one."),
        ],
    },
    {
        "n": "08",
        "title": "Fix what breaks",
        "sum": "Find the first thing that went wrong and fix that — not everything at once.",
        "steps": [
            ("The face changes between clips", "Your frames drifted, not the video. Go back to chapter 04, regenerate the bad frame from the character sheet, then re-animate."),
            ("The mouth is out of sync", "Shorten the line. Lines over 8 seconds break lip-sync. Split it into two clips."),
            ("Hands look wrong", "Ask for \"hands resting out of frame\" or \"holding a phone\". Or cover the moment with B-roll."),
            ("The voice changes", "You changed the voice description or model. Paste the exact same one into every clip."),
            ("It looks too glossy / too AI", "Add \"phone front camera, slight grain, imperfect lighting, realistic skin\" to the frame prompt, and avoid perfect symmetry and studio light."),
        ],
        "prompts": [
            ("Debugger", "I'm making an AI UGC video. My problem: [describe what looks wrong and in which clip]. Here is the prompt I used: \"[prompt]\". Tell me the single most likely cause and give me one revised prompt that fixes only that."),
        ],
    },
]

RULES = {
    "title": "Before you post",
    "items": [
        "Label it as AI. Most platforms require it for realistic AI people, and your audience trusts you more when you say so.",
        "Never make your character look or sound like a real person, and never use someone's face or voice without permission.",
        "No fake reviews or testimonials. An AI creator can explain or demo — it can't pretend to be a customer who bought something.",
        "If it's a paid post, disclose it the same way you would for any ad.",
    ],
}

CHECKLIST = [
    "One clear promise for the video",
    "Script is 45–60 words, one line per clip",
    "Identity card written and saved",
    "Character sheet made from the chosen portrait",
    "One starting frame per line, faces checked side by side",
    "One locked voice description",
    "2–3 takes per line, best one picked",
    "2–3 B-roll clips",
    "Cuts covered, captions fixed by hand",
    "Music clearly quieter than the voice",
    "Exported 1080 × 1920",
    "Labelled as AI before posting",
]


def counts():
    steps = sum(len(c["steps"]) for c in CHAPTERS)
    prompts = sum(len(c["prompts"]) for c in CHAPTERS)
    return len(CHAPTERS), steps, prompts
