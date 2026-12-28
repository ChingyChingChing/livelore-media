# Live Lore content strategy

The daily Short task reads this file before every run and follows it.
The weekly analytics task rewrites it every Monday from the data in analytics_log.csv.
OWNER INSTRUCTION (2026-11-24): the pipeline runs on its own. The daily task schedules each Short without waiting
for approval, and the weekly task may change anything the data supports: topics, hooks, length, titles, on-screen
text, graphics/animation (render.py house style), music, voice and speed. It can never override the core rules in
the task instructions (2-source fact checks, no criminal-allegation stories, original visuals and music only, privacy).

Data source: python3 pipeline/yt_analytics.py (YouTube Analytics API: per-video views, engaged views, avg view
duration, retention curves). Metricool stats are no longer needed.

Last updated: 2026-12-28 (Monday review; YouTube data runs to Dec 25, ~3 days lag; #66-#69 have public counts only;
#59, #61 and #63 are NOT on YouTube, see Publishing check). TikTok / Facebook / Instagram numbers come from Metricool
brand 7924744 and are saved in platform_log.csv.

## Latest numbers (Monday review 2026-12-28, YouTube data to Dec 25)
- YouTube: Dec 22-25 had 5,101 views (1,817, 264, 1,574, 1,446). Dec 19-25 9,504 views (+33% on Dec 12-18's 7,152),
  engaged views 5,034 (+51%). Public lifetime ~38,650 (+~6,970 since Thursday). Subs 13 (was 8 on Thursday; the daily
  report explains only +1 of that so far, the rest falls in the lag, so we can't say which Short earned them yet).
- Cross-posts #34-#68: TikTok 34,773 views (+8,862 since Thursday), 6 followers (+2); Facebook 7,465 (+1,924),
  0 followers; Instagram 3,932 (+969), 0 followers.
- Best: #62 My Hero Academia (contradiction, 1.26, continuous, 19:00): 1,522 public views = most-viewed Short so far,
  60% stayed, 51% retention, +1 sub, Instagram skip 48%. Known franchise + "ended twice... coming back" in line 1.
- Worst with data: #60 Megabonk (contradiction, 1.18, cut, 19:00): 174 views, 25% stayed, 37% retention; loses 24 pts at
  4.5 s, on the last words of sentence 1, which already gave the whole answer ("...who hid it on purpose!") about a
  person and game most people don't know. Both existing topic/open-loop rules apply; no new rule needed.
- Speed so far (from #52): 1.18 7 Shorts, 51% stayed, 53% retention, 3-11 s loss 47; 1.26 4 Shorts, 56%, 51%, 48. A tie.
- Slot (public views, from #48): 07:00 #49 1,213, #51 576, #67 1,035, #69 55 after half a day; 10:00 median 810 (4);
  19:00 median 1,048 (11). Evening still leads, the gap is smaller than in mid-December.
- Asia-angle vs global (from #34): 6 Shorts median 1,097 public views vs 27 Shorts 686. Those 6 are big names (BTS, Zelda,
  My Hero Academia...). The owner's quota stays; use the 3 Asia places on franchises known worldwide.
- Instagram skip rate #59-#68: 36-67%, median 57%. Best #61 Emily in Paris 36%, worst #64 Tarantino 67%.
- Projection: Dec 19-25 pace (~1,358/day) = ~122,000 Shorts views per 90 days (1.2% of 10M). Subs 13 of 1,000.

## Topics
OWNER INSTRUCTION (2026-11-27): this is a WORLDWIDE pop culture channel. The Asia angle is a flavour, not the default.
Recent runs drifted: 12 of the last 14 Shorts were logged Asia-angle and 2 of the last 3 were Hong Kong stories.
- Hard quota per rolling 7 days (count from shorts_log.csv before picking): at least 4 GLOBAL stories (US/UK/Europe/
  worldwide: Hollywood and box office, streaming hits, music charts, gaming, celebrities, viral internet moments);
  at most 3 Asia-angle stories; at most 1 Hong Kong story. If a quota is full, pick a global story even if an Asia
  story looks stronger.
- Global stories stay global: do not bolt an "Asia watch" line onto a global story to make it count as Asia-angle.
  Log asia_angle = yes only when the story itself is about Asia or an Asian artist/company.
- Story discovery order: Google Trends US first, then worldwide WebSearch, then KR and JP, and HK last (HK only as a
  tie-breaker). Prefer stories that are trending in more than one country.
- Favour: big names people already know (major films/box office, GTA, BTS, Nintendo, Netflix hits, Taylor Swift-level
  music news, dictionaries/internet culture) with a surprising number or twist (data: these got 880-1,180 views;
  niche local stories got 32-104).
- Name the famous person/brand/franchise in the FIRST spoken line and first on-screen text (Brad Pitt, Spotify,
  PlayStation, GTA). Don't hide it behind "a game", "this movie", "a singer" (#27 hid it: 60 views, 27% stayed).
  If the story's main person is not widely known outside one country (#26 Ella Langley), only pick it when the
  hook can be carried by a name people know AND that name stays central to the story. (new 2026-12-07, 2 Shorts of evidence: soft rule)
- The franchise or star should BE the story, not a person behind it (soft rule, 2026-12-14): #33 (Incredibles
  director's new film, 123 views) and #34 (Nolan's song nomination, 104) vs #35 Spider-Man, #36 BTS, #37 Harry
  Potter (1,140-1,210). Directors, authors and award categories need a famous franchise in the first 3 words.
- 2026-12-17: rule confirmed by a 3rd Short: #41 (an author's complaint about Penn Badgley's movie) got 64 views,
  8% stayed, 97% Instagram skip rate. Treat it as firm: if the person in line 1 is not a household name, the
  franchise/star must be the subject of the sentence.
- Avoid: stories older than ~3 days unless there is a fresh angle; any topic or franchise covered in the last 21 days.

## Hooks (first 3 seconds)
- Lead with the most surprising number or claim, as a statement or a question.
- CONTRADICTION IS THE DEFAULT HOOK (2026-12-17): use it on at least 2 of every 3 Shorts (e.g. "X did Y... but Z").
  Why: contradiction median 686 views over 8 Shorts vs direct_question 323 (6) and surprising_number 233 (8), and
  the order is the same before and after two-a-day. Use surprising_number or direct_question only when the story
  has no real twist; a surprising_number hook must still name the franchise first (#35, #36 did).
  Check the last 2 rows of shorts_log.csv: if neither is contradiction, this one must be.
- Hook types allowed: contradiction, surprising_number, direct_question. nobody_talking_about is DROPPED
  (4 Shorts: median 114 views vs 343-568). Do not use it, and do not use the phrase "nobody's talking about".
  Log hook_type every time.
- First spoken sentence: one line, ~12-15 words max.
- End sentence 1 on an open loop, not on the full answer (soft rule, 2026-12-17). On #38, #39, #40 and #43 the
  steepest drop (20-25 pts in 1 s) is on the last words of sentence 1, where the hook had already been fully
  answered ("...Rotten Tomatoes scores in the 20s?", "...lowest score of the trilogy: 77%!"). #42 ended on
  "...and now he's drawing the anime art too!" and held 100% at 5 s. Keep the punchline number or the "why" for
  sentence 2 or 3: e.g. "Dune Part Three just got the worst score of the trilogy... and it's not even close."
- Make the first on-screen text carry the hook on its own (works on mute).
- Soft note (2026-12-21, 1 Short): keep the first 3 s readable for an English-speaking viewer. #50 opened on the
  kanji itself: Instagram skip rate 76% (worst of the week) even though YouTube was fine (1,043). Show non-Latin
  script after the English hook line, not instead of it.

## The first 12 seconds (MANDATORY, updated 2026-11-30)
- Everything spoken before ~12 s must be hook, stakes or payoff tease. No dates, weekdays, venues, "first up",
  "meet X", "it's the X", "on Sunday in Taipei". Those go after ~12 s, in one sentence.
- Sentence 2 = a second surprising number, a twist ("but...", "and get this..."), or a promise of the payoff
  ("and the reason is wild"). Copy the #21/#23/#24 pattern: "And it doesn't even open for three weeks!"
- Sentence 3 too, if sentences 1+2 are short (under ~28 words): keep the tension going one more beat before the
  explainer starts.
- Run `python3 hook_check.py scriptNNN.json HOOK_TYPE` after writing the script and before voice.py. Fix every
  WARN. (It flags #14, #19, #20, #22 and #25 openings; it passes #23 and #24.)
- Sentence 2 (soft rule, 2026-12-10): open with "And get this..." + a concrete second fact, as on #29 and #31
  (3-11 s loss 36 and 28 pts vs 40-62 on #24-#28). Only 2 Shorts of evidence: a default, not a ban on others.
- QUEUED TEST (starts when the speed test closes, never more than two tests at once): every Short from #29 to #73
  (45 of 45) opens sentence 2 with "And get this...", and on 14 of the 15 Shorts with a curve since #48 the steepest
  1-second drop (8-21 pts) is inside that sentence. The phrase itself carries no fact. Arms: keep it vs start
  sentence 2 straight on the fact ("It's a brand new movie, with a story that was never in the manga!"). Until then keep it.
- No empty teases. Every tension line must carry a concrete fact. "But not how you think!" (#27) lost 25 pts in 2 s.
- From Short 66 there is NO scene change at ~5 s: sentence 2 stays in the hook scene and gets its gold pill (and an
  optional slow push-in). The first cut is at ST[2] (see Opening cut).

## Tease bar (NEW house style from Short 034, 2026-12-07)
- Why: the 5-7 s drop stayed the same after the script fix (3-11 s loss median ~40 pts before, 40-56 after), so we
  add a visual open loop: a small gold-outlined bar at the top that asks the question the Short answers later.
- How: in renderNNN.py set r.TEASE = (ST[1], ST[k], "TEXT") where ST[k] is the start of the sentence that gives the
  answer (end it there; never longer than ~25 s). render.py draws it; callout pills move down to sit under it, so
  keep scene art/text below ~y=480 while the bar is on.
- Text: a question or "wait for..." line, max ~26 characters, plain text (no emoji: the font can't draw them),
  e.g. "WHAT DO CRITICS SAY?", "WHO'S THE REAL MVP?", "WHY DID 2 CHAINS SAY NO?". It must be answered in the video
  (no clickbait). Log it in the shorts_log.csv topic text as "tease: ...".
- Applies to every Short, both length arms and both music arms, so the running tests stay fair. Next review compares
  the 3-11 s loss of #34+ against #24-#33 (baseline median ~45 pts). Remove it if it does not help after ~7 Shorts.
- 2026-12-17 review (10 Shorts, #34-#43): evening 3-11 s loss median 40 vs 43 baseline = neutral. Kept because it
  costs nothing and removing it now would shift the baseline in the middle of the opening-cut test. No more reviews.
- Check one still at ~6 s and one at ~15 s before uploading (bar readable, not covering the bug or scene text).

## Length
- DECIDED 2026-12-10: every Short is ~35-40 s of narration (hard limit 45 s). The 17-#31 parity test (odd ~35-40 s,
  even ~48-52 s) ended with 5 Shorts per arm: short arm median 52% retention / 422 views vs long arm ~47% / 378;
  #29 (36 s) and #25 (39 s) are 2 of our top 3. Small edge, so the 2026-12-14+ reviews re-check: if 35-40 s Shorts
  fall below the old long-arm median (378 views, 47%) over the next ~8, reopen the test.
  Shorts already made (#34, #36 long) stay as they are. Log the real length_s.
- For a ~35-40 s Short: one hook line, 3-4 fact beats, one payoff, one short CTA. Cut context, not facts or sourcing.

- REMINDER 2026-12-28: lengths have crept up: #58-#60 38.7-39.6 s, #65-#69 43.1-44.1 s, #73 45.2 s (over the hard limit).
  Aim for 38-42 s: if the voice file is over 42 s, cut one fact sentence and re-voice before rendering.

## Tone
- OWNER INSTRUCTION (2026-11-10): scripts should be more casual, with Gen Z / Gen Alpha slang (e.g. "no cap", "lowkey", "it's giving", "cooked", "locked in", "rizz", "the vibes", "W / L", "bet", "ate", "fr"). Sound like a friend telling the story, not a news anchor.
- Keep it natural: 2-4 slang terms per Short, never forced, and don't use slang that mocks people or sits awkwardly on serious stories (e.g. deaths, tragedies). Facts, "reportedly" wording and the fact-check rules stay exactly as strict as before.
- No ALL CAPS in spoken text; spell slang the way Kokoro can pronounce it (test odd words like "rizz", "skibidi" before rendering).
- The weekly analytics task must not remove this without the owner's say.

## Voice
- bm_george, LANG en-gb, speed per the test below (1.18 or 1.26), energetic FX as usual. CONFIRMED WINNER 2026-11-30: 61% mean retention over
  5 Shorts vs 38% for am_puck 1.3. Speed is under test (see Voice speed); voice itself is fixed.

## Voice speed
- TEST (re-assigned 2026-12-17, from Short 52): Short number mod 4 = 0 or 1 (52, 53, 56, 57, ...) speed 1.18;
  mod 4 = 2 or 3 (54, 55, 58, 59, ...) speed 1.26. bm_george, en-gb either way. Log the speed column.
  Why re-assigned: the old odd/even split put every 1.26 Short in the 07:00 slot from #39 on, and the 07:00 slot
  gets ~1/9 the YouTube views, so speed and slot could not be told apart (1.26: #39 345, #41 64, #43 100; 1.18:
  #38 404, #40 326, #42 1,042). The new split gives each speed one morning and one evening Short, and one
  continuous and one cut opening, every 4 Shorts. Judge on #52+ only (plus evening Shorts #44, #46, #48, #50 as a
  side check) by the 3-11 s loss, retention % and stayed %, at ~5 Shorts per arm. Original reason: on every curve
  the steepest drop is at 4-5.5 s; a faster read gets to the second fact sooner.
- 2026-12-28: still open. 7 Shorts at 1.18, only 4 at 1.26 (#59 and #63 were 1.26 and never reached YouTube). All
  measures tie so far. #66 and #67 (both 1.26) should have data on Thursday: close it then; if it is still a tie, pick
  1.18 (clearer speech, one sentence less to write).
- Allowed band 1.10-1.32; the weekly task picks within it by data only.
- Hit the length target by adding or cutting a sentence, not by changing speed (a 1.26 Short needs ~1 more
  sentence to reach 35-40 s).

## Music
- DECIDED 2026-12-14: NO music from Short 46 on (do not run music.py). The mod-4 test (#21-#37) ended with
  lofi 9 Shorts: median 422 views, 45% stayed, 47% retention; none 7 Shorts: 400 views, 46% stayed, 52%
  retention (loop figures >100% excluded). Views tie, retention leans none by ~5 pts; TikTok and Instagram tie
  too (Instagram skip rate lofi 59-62% vs none 49-66%). Log music = none. Already-made #42 and #45 stay as they are.
- music.py stays in the repo; a later test may try a different style (e.g. a percussive bed under the hook only).

## Opening cut: CONTINUOUS for every Short from 66 (test closed 2026-12-24; arms below are history)
- Why: on 11 of 12 curves (#24-#37) the steepest drop is at 4.5-5.5 s, exactly where the render cuts to a new
  scene for sentence 2. We don't know if the cut or the words cause it.
- Arms (by number mod 4, the slot the music test used, so it crosses the odd/even speed test evenly):
  mod 4 = 1 or 2 (46, 49, 50, 53, 54, ...): CONTINUOUS opening. In renderNNN.py, no scene boundary at ST[1]:
  sentences 1 and 2 share one scene (same background and main art); sentence 2 still gets its gold callout
  pill and words, and you may add a slow push-in, but no new background or hard cut. First cut at ST[2].
  mod 4 = 0 or 3 (47, 48, 51, 52, ...): CUT at ST[1] as now (house style).
- Log it in shorts_log.csv column open_cut (cut / continuous). Judge on the 3-11 s loss, stayed % and
  retention % at ~5 Shorts per arm (about Dec 21-24, after the data lag).
- Check a still at ST[1] + 0.5 s before uploading: on continuous Shorts it must look like the hook scene.
- CLOSED 2026-12-24, 5 per arm: CONTINUOUS is the house style from Short 66 (no scene boundary at ST[1]; first cut at
  ST[2]). Continuous #46, #49, #50, #53, #54: median 1,040 views, 57% stayed. Cut #47, #48, #51, #52, #55: median 574,
  50% stayed. Be honest about what this shows: the thing the test was built for did NOT improve (3-11 s loss median 50
  continuous vs 51 cut; average view % 46 vs 53), and continuous had 3 evening Shorts of 5 vs 2 of 5 for cut. So this
  is a small views-based preference, not proof. Go back to cut if the next ~8 continuous Shorts fall under a median
  of ~600 views. Log open_cut = continuous.

## Ending (NEW test from Short 66, 2026-12-24)
- Why: 31,680 lifetime YouTube views but 8 subs; every Short ends "Full breakdown in Sunday's recap." with no reason
  to follow.
- Arms (Short number mod 4, crosses slot and speed evenly):
  mod 4 = 1 or 2 (66, 69, 70, 73, ...): FOLLOW ending. Keep the question line, then replace the recap line with
  "Follow, I break down one of these every morning and night." (max ~3 s spoken, no begging, same wording every time).
  mod 4 = 0 or 3 (67, 68, 71, 72, ...): RECAP ending as now.
- CHANGED 2026-12-28, first Short not yet scripted (#74) onward: the mod 4 = 0 or 3 arm drops the recap line and ends on the
  question ("ending: question"). Why: the channel has 63 uploads and none is a Sunday recap (longest is 57 s), so "Full
  breakdown in Sunday's recap" promises something viewers can't find. Do not say or show the recap line again until
  weekly recaps are really published. #67, #68, #71, #72 (already made) stay as "recap" and are read separately.
  #66 and #69 (follow) have no curve data yet.
- Log it in the shorts_log.csv topic text as "ending: follow" or "ending: question".
- Judge on net subs per 1,000 views and on retention over the last 4 s. Subs are so rare (~1 per 4,000 views) that 5
  Shorts per arm cannot settle it: read the end-of-curve loss at 5 per arm (drop the follow line if it clearly costs
  viewers), and judge subs only at ~10+ per arm.

## Post time
- Two slots a day (owner, 2026-12-09). Allowed range for changes: 06:00-22:00 HKT, two slots at least 8 hours apart.
- CHANGED 2026-12-17: morning slot 07:00 -> 10:00 HKT; evening stays 19:00 HKT (9 hours apart). Applies to every
  morning Short not yet scheduled (first one: Short 53 on Dec 20 at 10:00; #49 and #51 were already booked for
  07:00 and stay). Why: on YouTube the 07:00 Shorts got a median ~111 views and 15% stayed (6 Shorts) vs 1,042 and
  46% for 19:00 (5 Shorts); TikTok shows no such gap, so the topics are not the cause. Metricool's YouTube
  best-time index for this account (HKT) peaks at 10:00 (10,537) vs 07:00 (7,349). Judge after ~5 Shorts at 10:00.
- CHANGED 2026-12-24: morning slot 10:00 -> 07:00 HKT for every morning Short not yet scheduled (first one: Short 67,
  Dec 27). Evening stays 19:00. Already-booked #63 and #65 stay at 10:00. Why: reliability, not views. The 10:00
  YouTube uploads failed on Dec 23 and Dec 24 (see Publishing check), while 07:00 had no failure from Dec 11 to 19 and
  its last 3 Shorts had a median of 574 views vs 645 for 10:00. Our reading (not confirmed): the quota resets at
  midnight Pacific = 16:00 HKT, so 10:00 HKT is late in the quota day and 07:00 is 3 hours safer. If 07:00 fails too,
  the slot is not the cause. Retest 10:00 once uploads are stable.
- Order of the day stays: the morning Short has the odd number, the evening Short the even number.

- 2026-12-28: 07:00 kept. All four uploads since #66 worked (07:00 #67 and #69, 19:00 #66 and #68); #67 has 1,035 views.

## Publishing check (not a strategy change)
- 2026-12-28: Short 63 (Clint Eastwood, Dec 25 10:00) also FAILED on YouTube with the same quota error: 3 of the 4 uploads
  at 10:00 from Dec 23 to 26 failed (#59, #61, #63; #65 worked). No failure since. The three are live elsewhere and not
  re-posted: owner to decide (#61 did best: 1,130 on TikTok, 36% Instagram skip rate).
- 2026-12-24: Shorts 59 (James Bond, Dec 23 10:00) and 61 (Emily in Paris, Dec 24 10:00) FAILED on YouTube only.
  Metricool error: "Quota exceeded for quota metric 'Video Uploads' and limit 'Video Uploads per day'". The quota
  belongs to a Google project that is not our analytics one (probably Metricool's own). TikTok, Facebook and Instagram
  went out. The evening Short 60 uploaded fine. Not re-posted: owner to decide. The daily task must check the YouTube
  status of the last 3 posts and put any ERROR at the top of its report.
- 2026-11-30: Short 23 FAILED to publish. Metricool status ERROR: "You have reached your Metricool account limit."
  The daily task must check the YouTube status of the last 3 posts with getScheduledPosts. If any shows ERROR,
  say so at the top of its report and don't assume later posts will go out. Do not delete or duplicate posts.
- Short 17 (BTS MAMA) is still a Metricool draft (Pending) and never went live; it is now stale, leave it.
  Short 18 went live late, on Nov 29.

## Changelog
- 2026-12-28: Monday review (YouTube to Dec 25; TikTok/FB/IG to Dec 27). YouTube Dec 19-25 9,504 views (+33%), subs 13 (+5
  since Thursday). (1) Recap ending line dropped from #74 (no recap exists on the channel); that test arm now ends on
  the question. (2) Length reminder: aim 38-42 s (#73 hit 45.2 s). (3) Queued test: "And get this..." vs straight to the
  fact (45 of 45 Shorts use it, steepest drop is inside that sentence on 14 of 15). Speed test stays open (7 vs 4 Shorts,
  tie). Continuous opening confirmed for now (from #46: median 1,048 views and 57% stayed over 9 Shorts vs 630 and 48% over 8
  cut; 3-11 s loss still tied). Topics, hooks, voice, no-music, slots and render/music/voice code unchanged.
- 2026-12-24: Thursday review (YouTube to Dec 21; TikTok/FB/IG to Dec 23). YouTube Dec 15-21 9,047 views (+42%), subs 8
  (net 0). (1) Opening-cut test closed: continuous from #66 (median 1,040 vs 574 views, 5 per arm; 3-11 s loss tied, so
  weak evidence). (2) New ending test from #66 (follow line vs recap line, mod 4) because 31,680 views gave 8 subs.
  (3) Morning slot 10:00 -> 07:00 from #67 because two 10:00 YouTube uploads failed on a quota error. Speed test
  continues (2-3 per arm). Topics, hooks, length, voice, no-music and render/music/voice code unchanged.
- 2026-12-21: Monday review (YouTube to Dec 18; TikTok/FB/IG to Dec 20). YouTube Dec 12-18 7,165 views (+12%),
  subs 8 (+1). TikTok 20,804 views since Dec 10 (+~13,200; #48 Narnia 5,328), FB 4,451, IG 2,156; followers: TikTok
  4 (+1), FB 0, IG 0. No rule flipped: opening-cut test leads continuous (1,037 vs 356 median views, 63% vs 47%
  stayed, 3 per arm) but closes Thursday at 5 per arm; speed test (#52+) has no data; 10:00 slot has no data and the
  07:00 Shorts had recovered (median 454). Queued the next test (subscribe ending: 8 subs from 28k views). Research
  added to playbook.md. No render/music/voice code change: curves point at the cut, which the running test covers.
- 2026-12-17: Thursday review (YouTube to Dec 14; TikTok/FB/IG to Dec 17). YouTube Dec 8-14 6,397 views (+14%),
  subs 7 (+0). TikTok 7,639 views since Dec 10 (+3,566 since Monday), FB ~2,800, IG 1,093; followers flat everywhere.
  (1) Morning slot 07:00 -> 10:00 HKT from #53: 07:00 YouTube median ~111 views / 15% stayed vs 19:00 1,042 / 46%
  (6 vs 5 Shorts), no gap on TikTok; Metricool best-time peaks at 10:00. (2) Speed test re-assigned by mod 4 from
  #52 because odd = 1.26 = morning made it unreadable. (3) Contradiction is the default hook (686 median views,
  8 Shorts, vs 323 and 233). (4) Soft rule: end sentence 1 on an open loop (4 of 5 new curves drop 20-25 pts on the
  last words of an already-answered hook). (5) Franchise/star rule made firm (#41: 64 views). Tease bar kept
  (neutral). Opening-cut test, length, voice, no-music, render/music/voice code unchanged.
- 2026-12-14: Monday review (YouTube to Dec 11; TikTok/FB/IG via Metricool to Dec 13). YouTube 3,878 views Dec 8-11
  (Dec 11 best day ever, 2,486); subs 7. TikTok 4,073 views / 3 followers, Facebook 1,745, Instagram 644.
  (1) Music test closed: no music from #46 (lofi 47% vs none 52% retention, views tie, 9 vs 7 Shorts).
  (2) New opening-cut test from #46 (mod 4): continuous scene through sentence 2 vs cut at ST[1], because 11 of 12
  curves drop hardest at the 4.5-5.5 s cut. (3) Soft topic rule: the franchise/star is the story, not the person
  behind it (#33/#34 104-123 views vs #35-#37 1,140-1,210). Speed test, tease bar, slots, voice and code unchanged.
- 2026-12-10: Thursday review (YouTube data to Dec 7). Views Dec 1-7 3,397 (+36% w/w); subs 6 (+1/7 days).
  (1) Length test closed: 35-40 s wins (52% vs ~47% retention, 422 vs 378 median views, 5 per arm). (2) New speed
  test from #38: odd 1.26 vs even 1.18, because every curve drops hardest at 4.5-5.5 s. (3) Soft rule: sentence 2
  = "And get this..." + concrete fact (#29/#31 lost 28-36 pts at 3-11 s vs 40-62). (4) platform_log.csv started;
  no TikTok/FB/IG numbers yet (#33 first cross-post today). Music test, tease bar, slots, render/music code unchanged.
- 2026-12-07: weekly review (data to Dec 4). Views -23% week on week (2,693 vs 3,485); engaged share up 38% -> 43%;
  subs 5 -> 6. (1) NEW tease bar in render.py (r.TEASE) as house style from #34, because the 3-11 s loss did not
  shrink after the script rule (#24-#27: 40-56 pts vs ~40 before). Previewed on #33 stills before commit.
  (2) Name the famous name in line 1 (#27 hid it: 60 views, 27% stayed; #25 named 3 stars: 966 views) - soft rule.
  (3) No empty tease lines (#27 "But not how you think!": -25 pts in 2 s). (4) Length and music tests continue
  (3 and 4/2 Shorts per arm); both get decided next week. Voice, speed, music code, post time unchanged.
- 2026-11-30: weekly review (data to Nov 27). Views +47% week on week (3,493 vs 2,381); subs 4 -> 5.
  (1) Voice bm_george 1.18 confirmed (61% vs 38% retention, 5 vs 6 Shorts). (2) First-12-seconds rule made
  mandatory and extended to sentence 3, with new hook_check.py lint, because the steepest drop on every curve
  starts where background begins (#19: -65 pts between 5 s and 11 s on "On Sunday in Taipei..."; #21 with a
  stakes line kept 92% at 11 s). (3) nobody_talking_about re-banned (still used on #20; median 114 views).
  (4) Length and music tests continue (2 and 0-2 Shorts per arm). (5) Publishing check for the Metricool
  account-limit error that stopped #23. No render/music/voice code change: the curves point at the script.
- 2026-11-24: first real per-video data (YouTube Analytics API). Owner made the pipeline autonomous (no approval
  step; weekly may change voice/visuals/music). Changes: voice bm_george en-gb 1.18 (58-61% vs 26-46% retention);
  dropped nobody_talking_about hook (87-104 views); new 5-11 s rule (biggest drop on every curve); 21-day repeat
  ban (#13 repeat was worst); favour big known names; music A/B test from Short 21.
- 2026-11-07: starting defaults.
- 2026-11-08: voice speed restored to ~1.27 after files were reverted to old values.
- 2026-11-09: weekly review. Only 2 subs and no per-video stats available (YouTube lag, 2 Shorts live). No change made.
- 2026-11-10: owner asked for faster narration; 2.0 was too fast, settled on speed 1.3 for future Shorts.
- 2026-11-10: owner asked for casual Gen Z / Gen Alpha slang in scripts.
- 2026-11-20: weekly review. Metricool still gives no per-video stats (only Shorts 1–3 listed, all blank), so
  hooks, voice, topics and post time are unchanged. One change: length A/B test (odd Shorts ~35–40 s, even ~48–52 s)
  from Short 17, because 15 of 16 Shorts were 45–55 s and there was nothing to compare. Voice: no data-backed
  winner; keep am_puck 1.3 (current default since Short 13).
  Speed band clarified to 1.22–1.32 (accent voices 1.25 if ever used again).
- 2026-11-23: weekly review. Metricool still gives no per-video stats (video list stops at Shorts 1-3), so topics,
  hooks, length test, voice, speed and post time are unchanged. Only 4 days of channel data this week (Nov 16-19:
  1,103 views, ~276/day vs ~367/day the week before); subs 2 -> 4. Added a note to keep hooks mute-proof (already
  our practice) and a publishing check after finding Short 6 never published.
- 2026-11-27 (owner): worldwide focus restored: per-7-day quota of 4+ global, max 3 Asia-angle, max 1 Hong Kong; Trends US first, HK last. Reason: 12/14 recent Shorts were Asia-angle; global big-name stories got the most views.
- 2026-12-09 (owner): two Shorts a day (07:00 + 19:00 HKT), cross-posted to YouTube, TikTok and Facebook; analytics now runs Mon + Thu.
