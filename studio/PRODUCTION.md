# Plip & Friends: how an episode is made

YouTube channel: Plip & Friends (@PlipAndFriendsKids), id UC06nHLc62yH7GbU7rsw_JXA.
Original 2D cartoon Shorts for ages 2-8. On-screen English words, no voice-over.

## Files
- draw.py: characters (plip, berry, duck, frog, whale), hills, pond, flowers, word(), easing. Also episode 1.
- ep2.py: episode 2. Best template: it imports draw.py and defines its own frame(c, t).
- audio.py / audio2.py: numpy synth (marimba, bell, pluck, bass, effects) and the melodies of episodes 1 and 2.

- ep3.py / audio3.py: episode 3. Reusable: digger(), truck(), crane(), tower(), slide(), cone(), helmet(), hero() (Plip with hard hat).

- ep4.py: kitchen(), table(), oven(), cake(), chef(), party(). ep5.py: rocket(), astro(), planet(), moonie(). ep6.py: picnic scene, group slapstick.
- ep7.py: firetruck(), ladder(), station(), kitten(), tree(), house(), pal() (any friend with fire helmet), iris() (scene change). audio7.py: wee() (soft siren), meow(), engine().
- ep8.py: jungle(), palm(), fern(), volcano(), egg() (whole, top, bottom, cracks), bigd() (long neck dinosaur Bo), dot() (tiny horned dinosaur Dot), exhat(), pal8() (friends with explorer hats), heart(). audio8.py: tom() (hand drum), roar(), peep(), giggle().
- ep9.py: engine(), wagon() (bed wagons), sheep() (steam puff sheep), pillow(), quilt(), teddy(), lamp(), snowtree(), hut(), moon() (crescent), aurora(), platform(), dream() (Dream Station), key()/cam() (key framed side scrolling camera). audio9.py: 6/8 lullaby with box_() (music box), pad(), chuff(), toot(), yawn(), baa(). Sound was joined with plain volume + limiter instead of loudnorm, which made the first note too loud.
- ep10.py: plow() (snow plow, driver optional), beanie(), pal10() (friends with bobble hats), cottage(), pine(), snowball(), snowplip() (giant snow Plip), chunks() (flying snow), whiteout() (snow scene change), st() (drive table: truck, ball, size, turn). audio10.py: F major polka with pluck lead, sleigh(), motor(), scrape(), beep(), snow().
- ep11.py: pig(), cow(), rooster(), elephant() (trunk lift 0-1, bez(trunkp(up),1) is the trunk tip), elebum(), curly()/cowtail()/tinytail(), bale(), sheet(), ghost() (Plip under a sheet), tractor(), barn with swinging doors (in frame()), CAM (key framed side scrolling farm). audio11.py: G major hoedown with banjo(), voice() (formant singer), oink(), moo(), crow(), trumpet(), whistle(), hay(). Tip: never scale to exactly 0, cairo stops with an invalid matrix.
- ep12.py: octo() (little octopus, new friend), foot()/tent() (8 movable feet), sock() (striped, numbered), clamback()/clamfront() (shell bed), chest() (treasure chest), crab() (baby crab asleep in a sock), jelly() (lantern jellyfish), weed(), coral(), fish(), bigwhale() (side view). audio12.py: E flat major lullaby with kal() (kalimba), pad(), pops() (bubbles), shiver(), snore(), whalesong(). The socks climb the scale 1-7, the 8th note comes with the hug. Sound joined with alimiter (limit 0.84, level=false) instead of loudnorm: -16 LUFS.
- ep13.py: truckbody() (ice cream truck with hatch and cab), blobs() (coat of mud or foam around the truck, clipped at the wash station), lump() (mud lump with blinking eyes), brush() (spinning wash brush), tub()/shower() (whale shower), horn()/wind() (dryer), icecream(), washhall(), beach backdrop(), umbrella(), puddle(), mudwave() (mud scene change). The last picture matches the first, so the Short loops. audio13.py: funk with slap(), clav(), brass(), snare(), scrub(), water(), blow(), splat(), bpop(). Sound: volume -1.2 dB + alimiter = about -16 LUFS.
- ep14.py: bigw() (Whale from the front, puffing cheeks, moods suck/strain/joy), juiceboat() (toy boat with glass and straw), banana()/grapes()/melon(), dots()/picture() (turns any drawing into flying light dots, then reveals it), lake() (dusk lake), jetty(), lantern(), fountain(). audio14.py: steel pan calypso with pan_(), roll(), conga(), cowbell(), slurp(), gulp(), geyser(), sparkle(). Sound joined with alimiter (limit 0.84, level=false): -16 LUFS. blink() repeats every 2.6 s so a 26 s loop fits.
- ep15.py: hedgie() (baby hedgehog, eyes shut to wide open, firework reflections, yawn), cradle() (rocking walnut shell with blanket), drum()/stick(), pufflower() (giant winter dandelion), jar() (fireflies), bloom() (slow silent fireworks: 0 dandelion, 1 firefly heart, 2 snowflake, 3 daisy), snowhill() (night hill above a village), CAM (zoom camera), lids() (friends fall asleep). audio15.py: whispered waltz in D major, 100 bpm, with harp(), cel() (celesta), flute(), air(), shh(), rise(). Sound: volume -4 dB + alimiter = -16 LUFS.
- ep16.py: ship() (pirate ship with crew), hat() (pirate hat), crew() (any friend with hat, tool, squash), turtle() (island cover 0-1, head, moods, kicking flipper, also as baby), palmtree(), spade(), chest(), coin(), swell() (sea layers), cam() (follows the ship, then zooms). audio16.py: 6/8 pirate shanty in D major with accordion(), whistle6(), tomd() (frame drum), laugh()/formant() (ha ha voice), dighit(), scritch(), coins(), rumble(). Sound: alimiter (limit 0.84, level=false) = -16.7 LUFS.
- ep17.py: room() (evening living room, 4 zones: table, fireplace, bookshelf, armchair), cookie() with bites (nibble(), BIG), mouse() (mama and babies, scarf colour, hold), sleuth() (Plip with checked cap), lens() (magnifying glass: print, bite or huge eye), mprint()/fprint() (foot prints), armchair(), blanket() (wiggling lump), dark overlay with eyesd() (only eyes), messy() (crumbs on a face), crunch(). audio17.py: swing detective jazz in D minor with vib(), walk() (double bass), brush(), ride(), snap(), wah() (muted trumpet), crunch(), squeak(), click(). Sound: AF="volume=-1.4dB,alimiter=limit=0.84:level=false" ./build.sh ... = -16.1 LUFS (build.sh now takes the sound filter from AF).
- ep18.py: dragon() (big dragon Toasty, new friend: jaw 0-1, teeth clean one by one, moods, puffed cheeks, sleepy eyelids), body(), arm()/paw(), brush() (giant toothbrush, bristles up or down), tube() (toothpaste), cup(), foam(), nightcap(), pal18() (friends with nightcaps), bub() (soap bubble, friends can sit in it), castle() (tower terrace at night, lanterns, rug). audio18.py: castle dance in G with lute(), rec() (recorder), drum18(), jing(), scrubs(), ting(), blurp(). Sound: AF="volume=-2.6dB,alimiter=limit=0.84:level=false" = -15.9 LUFS.
- ep19.py: gtruck() (garbage truck: hopper, lid, tipping body, rear gate, cab with any crew), wbin() (sorting bin with lid, picture and label), bunny() (plush rabbit, dirty 0-1, new toy of Duck), peel(), bottle(), carton(), sock1()/socks(), fish() (fish bone), tub19() (foam bath), puff() (burp cloud), stink(), street19() (morning street). audio19.py: ska in B flat, 144 bpm, with organ(), skank(), bone() (trombone with slide), lid19() (metal clang), diesel(), beep19() (reversing), rumble19(), burp(), squeaky() (toy squeak). Sound: AF="volume=-1.5dB,alimiter=limit=0.84:level=false" = -15.6 LUFS.
- sheet.sh: contact sheet of stills (sheet.sh epN.py out.png t1 t2 ...).
- run.py (command line), synth.py (Song class: band, put, save) and build.sh (render, join, sound) are the tools for new episodes. See audio5.py.

## Publishing
Three episodes a day, at 18:00, 19:00 and 20:00 Europe/Berlin, produced ahead and scheduled on YouTube with publishAt.
18:00 adventure and vehicles, 19:00 learning or funny, 20:00 calm or bedtime. Correct English on screen, always.

## Franchise
Plip & Friends is one brand with many worlds. The same friends try new jobs and places, so each world can become a mini series.
Worlds: construction site (digger, dump truck, crane, road roller, cement mixer), fire station, farm and tractor, trains,
space rocket, pirate ship, airport, race day, underwater, dinosaurs, bakery, vet, bedtime meadow.
Rotate worlds. Bring vehicles and machines often, and return to a popular world with a new story. The channel is for all children.
Vehicles are invented designs without logos or faces, and must not resemble known series.

## Format
1080x1920, 30 fps, 15-30 s (episodes 1-9 were 36-42 s), H.264 + AAC, original music. Keep words above y=650 and inside 900 px width.
Keep the main action between y=650 and y=1700. Music around -16 LUFS.

## Steps
1. pip install --break-system-packages cairocffi numpy. Font: Comic Relief (check with fc-list).
2. Pick a new idea. Every episode needs its own story, setting, music and gags. Never just recolour an old one.
3. Write epN.py and audioN.py, draw 10-14 stills, look at them and fix overlaps, cut-off words and odd poses.
4. Render in two halves in parallel, join with -c copy, add the sound, look at frames from the finished file.
5. Save as videos/NNN-title.mp4, add the row below, commit, push to main.
6. Upload with Zapier (YouTube, upload_video) from the raw.githubusercontent.com link, made_for_kids true.
   A 429 error on upload can last until about 09:00 Europe/Berlin. Check the uploads playlist, wait, then try again (seen on 28 Dec 2026).
   Upload was throttled again on 28 Dec 2026 from about 12:45 Berlin, after 2 uploads that day.
   The next morning (29 Dec, about 09:00) uploads worked again.
   29 Dec 2026, 12:45 and 12:55 Berlin: "throttled without retry" after 3 uploads that day (episodes 9, 10, 11). The same upload worked on 30 Dec at 09:08.
   29 Dec 2026: 429 at 08:47 Berlin, the same upload worked at 09:05. If the upload times out, check the playlist first, then wait.
   30 Dec 2026: all Instagram reels of 28 and 29 Dec have status "error" in Buffer ("lost authorization"). The owner was told to refresh the Instagram channel in Buffer.
   31 Dec 2026: 429 at 08:46 Berlin, the same upload worked at 09:07.
   Check with Buffer read action queue (tool buffer_new_queue_item, organizationId, channelId): it lists scheduled and failed posts. Failed posts were not posted again.
   31 Dec 2026: the three reels of 30 Dec failed with the same error.
   1 Jan 2027: the three reels of 31 Dec failed too (12 failed reels since 28 Dec). A YouTube upload at 08:45 Berlin worked at once.

## What gets views (research of 28 Dec 2026, owner asked to follow trends)
Sources: YouTube API (most viewed kids Shorts, 14-28 Dec 2026) and TikTok trend sites (scrollsonar.com, yotrends.ai, sociavault.com). A sample, not proof.
- Length: 13 of the 15 most viewed kids videos in the sample were 30 s or shorter. New episodes: 15-30 s.
- Start: something happens in the first 2 seconds (a question, a surprise, a problem). No slow title intro.
- Join in: guessing, spot the mistake and counting with a twist do very well. The 19:00 episode is always a guessing game or a surprise.
- Strong topics: good habits told as a joke (stinky socks 10.2M), counting with a surprise (8.7M), guess the fruit (7.4M), what is missing (5.1M), ABC train (4.9M).
- Strong on TikTok: cute animals, funny cats, fruit as characters, baking, satisfying things, snow and little vehicles.
- The topic alone is not enough: small channels with the same topics had 10-20 views. Hook, pace and quality decide.
- Check current trends before choosing a topic (web search plus YouTube search with order=viewCount, last 14 days). Take the theme or format only, never someone's story, characters, songs or design.
- YouTube does not run ads on videos that show characters in distress for shock. Keep it kind.
- TikTok hashtags: #fyp #kids #toddler TOPIC #plipandfriends. Hashtags help only a little.
- Buffer shows 0 views for TikTok even after publishing, because it does not refresh. Do not treat that as the real number.
31 Dec 2026: YouTube search (vehicles, last 14 days) shows guess the vehicle, counting boats, construction trucks. TikTok trend searches gave nothing specific for kids.
31 Dec 2026 (second check): YouTube search "kids guess game" shows guess the juice, fruit, sound, weather and baby animals by their shadow. Guessing formats stay strong.
31 Dec 2026 (third check): YouTube search "bedtime" shows brushing teeth, good versus bad habits, tidying up toys, bath time. TikTok searches gave nothing specific for kids.
1 Jan 2027: YouTube search "kids cartoon vehicles" shows guess the vehicle, muddy tractor at the car wash, garbage truck, construction vehicles. The TikTok search gave nothing specific for kids.
Safety: never show children climbing into a garbage truck or running after a vehicle.
Next ideas ("Who is hiding?" was made as episode 11): "Count to 5... but wait!" (the kitten of episode 7 interrupts), "Stinky socks!" (Frog does not want to change his socks).

## Content rules
Original characters, melodies and stories only. No known characters, brands, songs or real people.
Nothing scary, violent, dangerous to copy, or flashing quickly. No ads and no calls to buy or subscribe.

## Episodes
| No. | Title | Theme | Setting | YouTube id |
|---|---|---|---|---|
| 1 | Plip finds colors! | colours | grey meadow turns colourful | KMFntgLxZv4 |
| 2 | Plip counts stars! | numbers 1-5, bedtime | night meadow | w-u02bY2RaE |
| 3 | Plip builds a playground! | digger, dump truck, crane, teamwork | construction site | tt1VLV8ff7A |
| 4 | Plip bakes a birthday cake! | count 1-3, baking, surprise | kitchen | htjsgZ2bssQ |
| 5 | Plip flies to the moon! | countdown 5-1, rocket, new friend Moonie | launch pad, space, moon | yV-yr1mHbZo |
| 6 | Plip has the hiccups! | funny, slapstick | picnic by the pond | t0rvZHj7cJM |
| 7 | Plip drives a fire truck! | fire truck, kitten rescue, stop and go, teamwork | fire station, town street, big tree | jqLpO23c-bE |
| 8 | Plip meets dinosaurs! | big and small, eggs, funny surprise, new friends Bo (big) and Dot (small) | dinosaur jungle with volcano | xz5bFfQCpD4 |
| 9 | Plip drives the sleepy train! | bedtime words (pillow, blanket, teddy bear), night train, good night to each friend | snowy winter night, lake bridge, Dream Station | LQeA9L9ksS4 (29 Dec 2026 20:00) |
| 10 | Plip drives a snow plow! | snow plow, big-bigger-huge, runaway snowball, friends become hat and nose of a giant snow Plip | snowy village road by day, slope, sky, village square | jk6XTbb31Lk (30 Dec 2026 18:00) |
| 11 | Who is hiding on the farm? | guessing game: animals by their tails, hide and seek, tiny tail turns out to be an elephant | farm: hay bale, clothesline, fence, red barn | bWYpBBOb9_A (30 Dec 2026 19:00) |
| 12 | Octopus has cold feet! | count to 8 with a twist, sharing, bedtime | underwater night: shell bed, treasure chest of socks, baby crab asleep in sock 8 | lByWC06pmT4 (30 Dec 2026 20:00) |
| 13 | What is under the MUD? | truck wash, guess what is hidden (duck, frog, ice cream truck), muddy again at the end (loop) | beach road, truck wash hall with brush, whale shower and dryer | cd8fsw2Zsq8 (31 Dec 2026 18:00) |
| 14 | Guess the fruit! | guessing game: juice colour, then a glitter picture (banana, grapes, not a strawberry but a watermelon, not a blueberry but Plip); loops | lake at dusk with jetties, lanterns, juice boat, big Whale | RGJcXAT7vzc (31 Dec 2026 19:00) |
| 15 | Shhh! Quiet fireworks! | New Year's Eve, being quiet and considerate, bedtime; Frog wants BOOM, the friends make silent fireworks (puff, glow, poof) | snowy hill above a village, baby hedgehog in a walnut cradle | icHIFwd0CZo (31 Dec 2026 20:00) |
| 16 | Where is the TREASURE? | pirate ship, X marks the spot; the island giggles when Plip digs, it is a giant turtle with an itchy spot; baby turtle wants a scratch too | sunny sea, pirate ship, treasure island with palm tree | guvdiGc2zcQ (1 Jan 2027 18:00) |
| 17 | Who ate the COOKIE? | detective guessing game: lights out, crunch, clues (tiny foot prints, tiny bites), Frog and Duck are too big, mice under the blanket; say sorry and share | cosy living room on a snowy evening | gPH3d2s4-NY (1 Jan 2027 19:00) |
| 18 | The dragon forgot to brush his teeth! | brushing teeth (top, bottom, tongue, rinse), stinky yawn becomes minty bubbles, new friend Toasty the dragon, bedtime | castle tower terrace at night | BYPSw4JAnIk (1 Jan 2027 20:00) |
| 19 | The garbage truck ate BUNNY! | garbage truck, sorting paper, glass and food; two pink ears are only socks (Frog wears them), the truck burps, stinky Bunny gets a bath | morning street with sorting bins | 3fFtPwYClRA (2 Jan 2027 18:00) |

## Ideas, alternate between the kinds
Learning: shapes in the sand, animal sounds, big and small, opposites, days of the week, fruit names.
Stories: the lost hat, duck learns to share, frog is afraid of rain, a birthday surprise, building a boat.
Funny, no words: hiccups, bouncing too high, the sticky honey, the shadow that dances back.
Bedtime: clouds as pillows, the moon's lullaby.
