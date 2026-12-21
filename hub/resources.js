/*
  Free files, one per X post.
  To add one: copy a block, put the post's number (the digits after /status/ in the link),
  a title, a one-line description, and where the file lives (a link, or a file in /files/).
*/
window.RESOURCES = {
  "2134635195995205944": {
    title: "The AI UGC Kit",
    desc: "Make talking AI creator videos: 9 chapters, 33 prompts, 40 hooks, a worked example and a PDF playbook.",
    url: "https://taj-ugc-kit.pages.dev/#unlocked",
    cta: "Open the kit",
    tag: "Guide · PDF",
  },
  // Waiting for its post link: replace "dossier-pending" with the post number to switch it on.
  "dossier-pending": {
    title: "Dossier — 3D documentary skill",
    desc: "Make cinematic black-and-gold 3D documentary videos in Claude for $0: globe dives, exploded 3D diagrams, evidence boards, timelines, synced captions and an original soundtrack.",
    url: "files/dossier.zip",
    download: true,
    cta: "Download dossier.zip",
    tag: "Claude skill · ZIP",
    steps: [
      "Upload <b>dossier.zip</b> to Claude as a skill (don't unzip it).",
      "Ask: <b>/dossier make a 35s documentary on how the Hoover Dam was cooled</b>",
      "Optional: send Claude your voiceover MP3 and it syncs captions and motion to your words.",
    ],
    prompt: "/dossier make a 35s documentary on how the Hoover Dam was cooled",
  },
  // Waiting for its post link: replace "cartoon-pending" with the post number to switch it on.
  "cartoon-pending": {
    title: "Cartoon Shorts Kit — Tajudeen edition",
    desc: "Make 60-second cartoon skits with Claude: 2D characters acting in a 3D world, voiceover and captions. Built on @caesarscales' open-source kit, with my setup guide, gold captions, 30 skit ideas and a hook pack.",
    url: "files/cartoon-shorts-kit-tajudeen-edition.zip",
    download: true,
    cta: "Download the kit",
    tag: "Claude kit · ZIP · 23 MB",
    steps: [
      "Unzip it and open <b>START_HERE_TAJUDEEN_EDITION.md</b>.",
      "Install the tools it lists (Python, Node, ffmpeg, Blender) — it needs a computer with a graphics card.",
      "Open the folder in <b>Claude Code</b> and say: <b>set up this kit and run a quick test render</b>",
      "Then: <b>make a 60 second cartoon short using idea #3 from packs/30_SKIT_IDEAS.md</b>",
    ],
    prompt: "make a 60 second cartoon short using idea #3 from packs/30_SKIT_IDEAS.md",
    credit: "Original kit by @caesarscales (MIT licence)",
  },
};
