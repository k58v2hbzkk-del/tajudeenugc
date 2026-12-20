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


# ───────────────────────── additions ─────────────────────────

CHAPTERS.append({
    "n": "09",
    "title": "Turn it into income",
    "sum": "Brands pay for videos that sell. Here's how to get the first one to say yes.",
    "steps": [
        ("Pick one niche first", "Skincare, apps, food, fitness or gadgets. Brands hire someone who already makes videos like theirs, not someone who makes everything."),
        ("Build a 3-video sample reel", "Make three videos for products in that niche (real products you bought, or a clearly made-up demo brand). Different hooks, same quality. This is your portfolio."),
        ("Find brands already running ads", "Search the brand on Meta's Ad Library or TikTok's Creative Center. If they're paying for ads, they need fresh videos every week — that's your opening."),
        ("Pitch with a free sample", "Send one short DM or email with a 10-second sample made for their product. Showing beats telling."),
        ("Sell packages, not single videos", "Offer 3 videos with 3 hooks each. Brands test angles, so variations are what they actually want — and they're cheap for you to make with AI."),
        ("Price the rights, not just the video", "Charge a base price per video, then add for extra hooks, for running it as a paid ad, and for how long they can use it. Check current rates on creator marketplaces before you quote."),
        ("Be upfront that it's AI", "Tell the brand the creator is AI-generated, and make sure the final ad is labelled. Brands that want AI UGC want it for speed and volume — you lose nothing by being honest."),
        ("Turn one-offs into a retainer", "After the first delivery, offer a monthly set (e.g. 8 videos a month). Steady work beats chasing new clients."),
    ],
    "prompts": [
        ("Pitch message", "Write a short DM (under 70 words) to the marketing lead at [brand], who sells [product]. I make AI UGC videos. Mention one specific thing about their current ads, say I made a 10-second sample for them (attached), and offer a 3-video test package. Friendly, confident, no hype words, end with a simple yes/no question."),
        ("Brief to scripts", "Here is a brand brief: \"[paste brief]\". Turn it into 3 different 20-second AI UGC scripts, each with a different angle (problem/solution, I tried it, 3 reasons). 45–60 words each, one spoken line per row, plus 3 alternative hooks for each script."),
    ],
})

WORKED_EXAMPLE = {
    "title": "One video, start to finish",
    "intro": "Here's the whole kit applied to one video, so you can see what each step actually produces. The product is made up for the example — swap in your own.",
    "parts": [
        ("Idea (ch. 01)", "Format: \"I tried it so you don't have to\". Viewer: people who forget to drink water at work. Promise: by the end, they'll know if a smart bottle is worth it."),
        ("Script (ch. 02)", "1. \"I tried a water bottle that nags you to drink.\"\n2. \"It glows every hour if you haven't had a sip.\"\n3. \"Week one I hated it. Week two I stopped getting 4pm headaches.\"\n4. \"Would you let a bottle boss you around?\""),
        ("Identity card (ch. 03)", "Late 20s · warm brown skin · short black twists · dark brown eyes · thin gold hoop earrings · oversized cream hoodie."),
        ("Frame for line 1 (ch. 04)", "Same person as the reference image (late 20s, warm brown skin, short black twists, thin gold hoops, oversized cream hoodie). Sitting at a home desk holding a matte black water bottle up to the camera, slightly sceptical expression. Window light from the left, late afternoon. Phone selfie framing, chest-up, eye-level, slight handheld feel. 9:16."),
        ("Voice (ch. 05)", "Warm, late 20s, neutral accent, slightly fast, dry sense of humour, sounds like a voice note to a friend."),
        ("Clip for line 1 (ch. 06)", "Handheld phone selfie video, slight shake. The person from the image lifts the bottle a little and says, in a warm, slightly fast, dry-humoured voice: \"I tried a water bottle that nags you to drink.\" Raises one eyebrow on \"nags\". Room tone only. Keep the face identical to the starting image."),
        ("B-roll (ch. 06)", "Close-up of a matte black water bottle on a wooden desk, a soft ring of light glowing around the lid, late afternoon window light, slow push-in, no people, no text, 9:16, 4 seconds."),
        ("Edit (ch. 07)", "4 talking clips in order → trim dead air → bottle B-roll over the cut between lines 2 and 3 → captions 3–4 words at a time → quiet lo-fi music under the voice → export 1080 × 1920."),
        ("Post (ch. 07)", "First line: \"I let a water bottle boss me around for 2 weeks\". Caption: two lines on what changed. Comment question: \"Would you keep it or throw it out the window?\" Labelled as AI."),
    ],
}

HOOKS = {
    "I tried it": [
        "I tried this for 7 days so you don't have to.",
        "I didn't expect this to actually work.",
        "I was wrong about this.",
        "I gave this one week. Here's what happened.",
        "Everyone told me to try this. So I did.",
        "I almost returned this. Glad I didn't.",
        "Honest review after 30 days.",
        "This cost me $12 and changed my mornings.",
    ],
    "Mistakes": [
        "Stop doing this if you want [result].",
        "You're probably using this wrong.",
        "3 mistakes I made so you don't have to.",
        "This is why your [thing] isn't working.",
        "Nobody tells you this about [topic].",
        "I wasted months doing this the hard way.",
        "If you're still doing this, read this first.",
        "The one thing I'd change if I started again.",
    ],
    "Question": [
        "Is it just me, or is [thing] overrated?",
        "Why does nobody talk about this?",
        "Would you pay [price] for this?",
        "Be honest — have you ever done this?",
        "What would you do with an extra hour a day?",
        "Can a [cheap thing] beat a [expensive thing]?",
        "Do you actually need [product]? Let's see.",
        "Which one would you pick?",
    ],
    "Product demo": [
        "Watch what happens when I [action].",
        "This is the [product] everyone's been asking about.",
        "Here's what [price] gets you.",
        "Three things this does that I didn't know I needed.",
        "Let me show you something cool.",
        "I can't believe this fits in my pocket.",
        "This replaced two things on my desk.",
        "The feature nobody mentions in the ads.",
    ],
    "Before / after": [
        "Day 1 vs day 30.",
        "This is what changed in two weeks.",
        "Same room. One change.",
        "Before I found this, I [problem].",
        "My [thing] used to look like this.",
        "What a difference one small habit makes.",
        "I tracked this for a month. Here are the numbers.",
        "Left is last month. Right is today.",
    ],
}

NICHES = [
    ("Skincare & beauty", [
        ("Scene frame", "Same person as the reference image ([identity card]). Standing at a bathroom mirror in soft morning light, holding a small [product type] bottle near their cheek, bare-faced with a natural glow, a few real skin details visible. Phone selfie framing, chest-up. 9:16."),
        ("Talking clip", "Handheld selfie video. The person taps a little [product] onto their cheek and says: \"[script line]\". Natural, relaxed, like a morning routine video. Room tone only. Keep the face identical."),
        ("B-roll", "Macro shot of a drop of [serum/cream] on a fingertip, soft bathroom light, slow rack focus, no text, 9:16, 3 seconds."),
    ]),
    ("Apps & software", [
        ("Scene frame", "Same person as the reference image ([identity card]). Sitting on a sofa holding a phone towards the camera with the screen slightly angled, curious smile, evening lamp light. Phone selfie framing. 9:16."),
        ("Talking clip", "Handheld selfie video. The person glances at their phone, then back to camera and says: \"[script line]\". Small nod on \"[word]\". Room tone only. Keep the face identical."),
        ("B-roll", "Over-the-shoulder shot of a thumb scrolling a clean, generic app screen on a phone, shallow depth of field, cosy evening light, no readable text, 9:16, 4 seconds. (Replace with a real screen recording of the app in the edit.)"),
    ]),
    ("Food & drink", [
        ("Scene frame", "Same person as the reference image ([identity card]). Standing at a kitchen counter with [dish/drink] in front of them, mid-laugh, warm daylight from a side window. Phone selfie framing, waist-up. 9:16."),
        ("Talking clip", "Handheld selfie video. The person takes a small bite/sip, pauses, then says: \"[script line]\". Genuine reaction, eyebrows up. Light kitchen ambience. Keep the face identical."),
        ("B-roll", "Close-up of [dish/drink] being [poured/plated/cut], steam or condensation visible, warm daylight, slow motion, no text, 9:16, 3 seconds."),
    ]),
    ("Fitness & wellness", [
        ("Scene frame", "Same person as the reference image ([identity card]) in simple workout clothes, sitting on a gym bench or living-room floor, slightly out of breath, natural light. Phone propped on the floor, low angle. 9:16."),
        ("Talking clip", "Phone-on-the-floor video, steady. The person wipes their forehead and says: \"[script line]\". Relaxed, honest, a little tired. Room tone only. Keep the face identical."),
        ("B-roll", "Close-up of hands [using the product, e.g. adjusting a resistance band / opening a shaker bottle], natural light, handheld, no text, 9:16, 3 seconds."),
    ]),
    ("Tech gadgets", [
        ("Scene frame", "Same person as the reference image ([identity card]) at a tidy desk, holding [gadget] up beside their face, impressed expression, soft monitor glow plus window light. Phone selfie framing. 9:16."),
        ("Talking clip", "Handheld selfie video. The person turns [gadget] in their hand and says: \"[script line]\". Points at it on \"[word]\". Room tone only. Keep the face identical."),
        ("B-roll", "Slow orbit around [gadget] on a desk mat, crisp light, shallow depth of field, no logos, no text, 9:16, 4 seconds."),
    ]),
    ("Fashion & accessories", [
        ("Scene frame", "Same person as the reference image ([identity card]), full-length mirror selfie in a bedroom, wearing [item], one hand on hip, daylight. Phone visible in the mirror. 9:16."),
        ("Talking clip", "Mirror selfie video. The person does a small turn to show [item], then says: \"[script line]\". Confident, playful. Room tone only. Keep the face identical."),
        ("B-roll", "Close-up detail of [item]'s [fabric/stitching/clasp], hand brushing over it, daylight, slow motion, no text, 9:16, 3 seconds."),
    ]),
]

NICHE_NOTE = "Don't let your AI creator make claims you can't back up — no \"cures\", \"guaranteed results\" or fake before/after for health and beauty products."

TOOLS = {
    "asof": "Prices checked December 2026 (US, monthly billing). They change often and vary by country — check before you pay.",
    "rows": [
        ("Script & prompts", "Claude, ChatGPT or Gemini (free tiers)", "Any one paid chat plan", "Free – about $20/mo"),
        ("Creator face & frames", "Gemini image (\"Nano Banana\") on the free plan, with daily limits", "Google AI Pro, or Midjourney", "Free – about $20/mo"),
        ("Talking clips with audio", "Google Flow: 50 free credits a day", "Google AI Pro: $19.99/mo, +1,000 Flow credits", "Free – $19.99/mo"),
        ("Talking clips (alternative)", "Kling free tier: daily credits, watermark, no commercial use", "Kling Standard: from $6.99 first month, then $8.80/mo", "Free – ~$9/mo"),
        ("Voice", "ElevenLabs Free: 10k credits/mo (no commercial use)", "ElevenLabs Starter $6/mo · Creator $22/mo", "Free – $22/mo"),
        ("Editing & captions", "CapCut free", "CapCut Standard $9.99/mo (mobile) · Pro $19.99/mo", "Free – $19.99/mo"),
    ],
    "tip": "Start free. The first paid upgrade worth making is the video tool, because that's where free limits run out first. If you'll sell videos to brands, pay for plans that allow commercial use.",
}

SHOWCASE = []  # e.g. {"video": "assets/showcase/1.mp4", "poster": "assets/showcase/1.jpg", "title": "Smart bottle — I tried it"}


def counts():
    steps = sum(len(c["steps"]) for c in CHAPTERS)
    prompts = sum(len(c["prompts"]) for c in CHAPTERS) + sum(len(p) for _, p in NICHES)
    hooks = sum(len(v) for v in HOOKS.values())
    return len(CHAPTERS), steps, prompts, hooks
