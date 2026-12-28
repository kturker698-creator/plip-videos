# Pro oder Contra (TikTok @ragebait12000)
German pro/contra videos for adults. Separate from Plip & Friends: never mix the two.
- Format: a divisive question, 3 arguments for each side with equal time and the source on screen, then "Entscheide du! Und teile es in den Kommentaren."
- Rules: check every fact, no real politicians as characters, nothing against groups, no made-up claims.
- Voice: Emily (ElevenLabs). The owner makes the audio file and sends it. Mark it as an AI voice in the caption.
- studio/: tl.py (cuts the voice, writes tl.json), pcv.py (picture), pcva.py (music). They need draw.py, run.py, synth.py and audio.py from the main studio folder and pizza.py. pizza.py and tier.py are unused food videos.
- Video 1 Böller verbieten? published 28 Dec 2026. Video 2 Wehrpflicht zurück? planned 29 Dec 2026 15:18 (first without voice, swap when Emily's audio arrives).
- wehr.py shows how to make a new topic: override Q, HEAD, ARG, SHORT and bg of pcv.py. Set TL to the timing file. Owner does not want Tempolimit.
- Sources video 2: bmvg.de (190,900 soldiers on 30 Nov 2026, target 260,000), ifo.de 10 July 2024 (almost 70 bn euros for a full age group), bpb.de (Bundeswehrverband doubts), Forsa for Stern and RTL, 9-10 Oct 2025 (54 % for, 63 % of ages 18-29 against).
- Posting checklist: first frame is the full title (TikTok cover), thumbnailOffset 0, isAiGenerated true, exactly 5 hashtags, voice credit in the caption, pinned comment "PRO oder CONTRA? Und warum?".
- Buffer channel: 6b326046ff36e1dda2115a7b. The Zapier code action edit_tiktok_video_post swaps the video, sets the cover frame and the AI label.
