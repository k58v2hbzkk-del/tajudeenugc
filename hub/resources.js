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
};
