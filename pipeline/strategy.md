# Live Lore content strategy

The daily Short task reads this file before every run and follows it.
The weekly analytics task rewrites it every Monday from the data in analytics_log.csv.
OWNER INSTRUCTION (2026-11-24): the pipeline runs on its own. The daily task schedules each Short without waiting
for approval, and the weekly task may change anything the data supports: topics, hooks, length, titles, on-screen
text, graphics/animation (render.py house style), music, voice and speed. It can never override the core rules in
the task instructions (2-source fact checks, no criminal-allegation stories, original visuals and music only, privacy).

Data source: python3 pipeline/yt_analytics.py (YouTube Analytics API: per-video views, engaged views, avg view
duration, retention curves). Metricool stats are no longer needed.

Last updated: 2026-12-14 (Monday review; YouTube channel data runs to Dec 11, per-video to ~Dec 12, ~2-3 days lag;
#38-#41 have no per-video data yet). TikTok / Facebook / Instagram numbers come from Metricool brand 7924744 and
are saved in platform_log.csv.

## Latest numbers (Monday review 2026-12-14, YouTube data to Dec 11)
- YouTube: Dec 8-11 had 3,878 views (Dec 10 1,271, Dec 11 2,486 = best day ever, first full two-a-day days).
  Dec 5-11 5,619 views (~800/day). Public lifetime 19,317 (was ~13,100 on Dec 10). Subs 7 (+1 since Dec 10).
- TikTok (new account, 8 videos Dec 10-13): 4,073 views, 3 followers. Facebook: 1,745 views, ~200 per reel
  whatever the topic, but avg watch only ~3 s. Instagram: 644 views, 0 followers gained; 3 of 7 reels show 0 views.
- Best: #35 Spider-Man trailer record (39 s, direct_question, 1.18, no music, morning): YouTube 1,210 views, 56%
  stayed, 1 sub; TikTok 1,152; Instagram lowest skip rate (49%). Huge franchise + record number vs a famous rival.
  #36 BTS (1,176, 46% stayed, 56% retention) and #37 Harry Potter / Peeves (1,140, 55% stayed) close behind.
- Worst: #34 Nolan Golden Globes (52 s, contradiction, lofi): YouTube 104 views, 10% stayed (lowest ever), drop
  starts inside sentence 1 ("Nolan didn't get nominated for writing..."): the award-category twist needs thinking.
  Same Short got 859 on TikTok, so the topic is fine; the YouTube opener was not. #33 Brad Bird / Ray Gunn: 123.
- Curves: the steepest drop is still at 4.5-5.5 s on 11 of 12 curves (#24-#37), at the first cut into sentence 2.
  Tease bar (#34-#37) 3-11 s loss 60, 53, 36, 37 (median 45) vs #24-#33 median 43: no gain yet. Keep to ~7.
- Slots (YouTube, Shorts with 2+ days of data): evening #36 1,176 / #37 1,140 vs morning #33 123 / #34 104 /
  #35 1,210. Public counts for younger ones: evening #38 401, #40 289; morning #39 345, #41 64 (12 h). Topic
  strength explains most of it. No change yet; re-check Thursday with ~5 per slot.
- Hooks (#21-#37 with data): contradiction median 686 views (6), direct_question 673 (4), surprising_number 273
  (6). Not dropping it yet, but a surprising_number hook must name the franchise first (#35, #36 did).
- Projection: ~800/day = ~72,000 Shorts views per 90 days (0.7% of 10M); if the two-a-day pace of Dec 10-11
  (~1,900/day) holds, ~170,000 (1.7%). Subs ~1-2/week. YPP via Shorts is still far off; TikTok is now adding
  as many views per Short as YouTube on the big-franchise stories.

## Previous numbers (Thursday review 2026-12-10, YouTube data to Dec 7)
- Channel: Dec 1-7 had 3,397 views (+36% on Nov 24-30, 2,499), engaged 46%, watch time 741 min. Dec 5-7 alone
  1,742 views (~580/day, best 3 days yet, mostly #29). Subs still 6 (+1 in 7 days). Lifetime ~13,100 views (API).
- Best: #29 Spotify Wrapped / Djo (36 s, direct_question, lofi): 1,099 views, 52% stayed, 52% retention.
  One huge brand (Spotify Wrapped) + a twist in line 1 ("came out in 2022") + "And get this..." second fact.
- Worst: #30 PlayStation / Guinness (52 s, surprising_number, lofi): 13 views, 6 engaged. YouTube barely tested it
  (no curve). Likely the "more consoles than the US + Japan have people" stat confused viewers in the first
  second, or a distribution miss. One Short: no rule, but keep line-1 numbers instantly readable.
- Every curve (#24-#31) drops hardest at 4.5-5.5 s, on sentence 2, right at the hard scene change. 3-11 s loss:
  #29 36 pts and #31 28 pts (both sentence 2 = "And get this..." + a concrete second fact) vs 40-62 pts on
  #24-#28. Tease bar (#34+) has no data yet.
- Length test DECIDED (5 Shorts per arm): short arm (#21 #25 #27 #29 #31) median 52% retention, 422 views, 45%
  stayed; long arm (#22 #24 #26 #28 #30) median ~47% retention (excl. #26/#28, whose >100% figures are loop
  noise), 378 views, 46% stayed. 2 of the top 3 Shorts are short. Winner: 35-40 s (small edge, see Length).
- Music test: lofi 6 Shorts (median views ~700, retention ~49%) vs none 4 Shorts (median 374, ~52%). Mixed, and
  the none arm needs #32. Decide 2026-12-14 as planned.
- Cross-posting: #33 was the first Short on TikTok / Facebook / Instagram (07:00 today). No platform numbers yet;
  pipeline/platform_log.csv holds the URLs. Morning vs evening: #36 (19:00 today) is the first evening Short.
- Projection: ~485/day (Dec 1-7) = ~44,000 Shorts views per 90 days (0.4% of the 10M YPP target), ~1 sub/week.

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
- Avoid: stories older than ~3 days unless there is a fresh angle; any topic or franchise covered in the last 21 days.

## Hooks (first 3 seconds)
- Lead with the most surprising number or claim, as a statement or a question.
- Rotate three hook types: contradiction, surprising_number, direct_question. nobody_talking_about is DROPPED
  (4 Shorts: median 114 views vs 343-568). Do not use it, and do not use the phrase "nobody's talking about".
  Log hook_type every time.
- First spoken sentence: one line, ~12-15 words max.
- Make the first on-screen text carry the hook on its own (works on mute).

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
- No empty teases. Every tension line must carry a concrete fact. "But not how you think!" (#27) lost 25 pts in 2 s.
- The render keeps the hard scene change at ~5 s (new colour/scene, gold pill, punch-in).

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
- Check one still at ~6 s and one at ~15 s before uploading (bar readable, not covering the bug or scene text).

## Length
- DECIDED 2026-12-10: every Short is ~35-40 s of narration (hard limit 45 s). The 17-#31 parity test (odd ~35-40 s,
  even ~48-52 s) ended with 5 Shorts per arm: short arm median 52% retention / 422 views vs long arm ~47% / 378;
  #29 (36 s) and #25 (39 s) are 2 of our top 3. Small edge, so the 2026-12-14+ reviews re-check: if 35-40 s Shorts
  fall below the old long-arm median (378 views, 47%) over the next ~8, reopen the test.
  Shorts already made (#34, #36 long) stay as they are. Log the real length_s.
- For a ~35-40 s Short: one hook line, 3-4 fact beats, one payoff, one short CTA. Cut context, not facts or sourcing.

## Tone
- OWNER INSTRUCTION (2026-11-10): scripts should be more casual, with Gen Z / Gen Alpha slang (e.g. "no cap", "lowkey", "it's giving", "cooked", "locked in", "rizz", "the vibes", "W / L", "bet", "ate", "fr"). Sound like a friend telling the story, not a news anchor.
- Keep it natural: 2-4 slang terms per Short, never forced, and don't use slang that mocks people or sits awkwardly on serious stories (e.g. deaths, tragedies). Facts, "reportedly" wording and the fact-check rules stay exactly as strict as before.
- No ALL CAPS in spoken text; spell slang the way Kokoro can pronounce it (test odd words like "rizz", "skibidi" before rendering).
- The weekly analytics task must not remove this without the owner's say.

## Voice
- bm_george, LANG en-gb, speed per the test below (1.18 or 1.26), energetic FX as usual. CONFIRMED WINNER 2026-11-30: 61% mean retention over
  5 Shorts vs 38% for am_puck 1.3. Speed is under test (see Voice speed); voice itself is fixed.

## Voice speed
- TEST from Short 38 (new 2026-12-10): ODD-numbered Shorts speed 1.26, EVEN-numbered 1.18 (bm_george, en-gb either
  way). Log the speed column. Why: on every curve (#24-#31) the steepest drop is at 4.5-5.5 s, during sentence 2;
  a faster read gets to the second fact and the payoff sooner. Judge by the 3-11 s loss, retention % and stayed %
  at ~5 Shorts per arm. Parity crosses the music test (mod 4) evenly, so both stay fair.
- Allowed band 1.10-1.32; the weekly task picks within it by data only.
- Hit the length target by adding or cutting a sentence, not by changing speed (a 1.26 Short needs ~1 more
  sentence to reach 35-40 s).

## Music
- DECIDED 2026-12-14: NO music from Short 46 on (do not run music.py). The mod-4 test (#21-#37) ended with
  lofi 9 Shorts: median 422 views, 45% stayed, 47% retention; none 7 Shorts: 400 views, 46% stayed, 52%
  retention (loop figures >100% excluded). Views tie, retention leans none by ~5 pts; TikTok and Instagram tie
  too (Instagram skip rate lofi 59-62% vs none 49-66%). Log music = none. Already-made #42 and #45 stay as they are.
- music.py stays in the repo; a later test may try a different style (e.g. a percussive bed under the hook only).

## Opening cut (NEW test from Short 46, 2026-12-14)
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

## Post time
- Two slots a day (owner, 2026-12-09): 07:00 and 19:00 Asia/Hong_Kong. Allowed range for changes: 06:00-22:00 HKT, two slots at least 8 hours apart. Analytics compares morning vs evening.

## Publishing check (not a strategy change)
- 2026-11-30: Short 23 FAILED to publish. Metricool status ERROR: "You have reached your Metricool account limit."
  The daily task must check the YouTube status of the last 3 posts with getScheduledPosts. If any shows ERROR,
  say so at the top of its report and don't assume later posts will go out. Do not delete or duplicate posts.
- Short 17 (BTS MAMA) is still a Metricool draft (Pending) and never went live; it is now stale, leave it.
  Short 18 went live late, on Nov 29.

## Changelog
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
