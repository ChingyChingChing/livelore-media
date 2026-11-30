# Live Lore content strategy

The daily Short task reads this file before every run and follows it.
The weekly analytics task rewrites it every Monday from the data in analytics_log.csv.
OWNER INSTRUCTION (2026-11-24): the pipeline runs on its own. The daily task schedules each Short without waiting
for approval, and the weekly task may change anything the data supports: topics, hooks, length, titles, on-screen
text, graphics/animation (render.py house style), music, voice and speed. It can never override the core rules in
the task instructions (2-source fact checks, no criminal-allegation stories, original visuals and music only, privacy).

Data source: python3 pipeline/yt_analytics.py (YouTube Analytics API: per-video views, engaged views, avg view
duration, retention curves). Metricool stats are no longer needed.

Last updated: 2026-11-30 (weekly review; YouTube data runs to Nov 27, ~2-3 days lag; 19 Shorts with data)

## What our data says (YouTube Analytics, pulled 2026-11-30, data to Nov 27)
- Channel: Nov 21-27 had 3,493 views (~500/day), up 47% on Nov 14-20 (2,381). Engaged views 1,341 (38%). Subs 5
  (+1 this week). Watch time 619 min.
- Voice is settled: bm_george (5 Shorts: #3, #5, #7, #21, #22) averages 61% retention vs 38% for am_puck at 1.3
  (6 Shorts: #13-16, #19, #20) and 41% for the other voices. Median views 591 vs 439.
- Best this week: #21 Miss Universe (39 s, bm_george, lofi): 81% retention, 92% still watching at 11 s, 418 views.
  Its sentence 2 raised the stakes ("And get this... she reportedly walked her first runway in February!").
- Worst: #19 Golden Horse (38 s, am_puck 1.3): 82 views, 32% retention, 32% engaged. The curve fell from 96% at
  5 s to 31% at 11 s, the steepest drop we have measured, while sentence 2 ("On Sunday in Taipei, We Are Born Good
  took the top prize...") was playing: a day, a city and an award name. Niche HK story too.
- The 5-11 s drop is still on every curve, and it starts exactly where the script turns into background:
  #20 "He debuted it live on October 24th..." (-24 pts in 2 s at 5 s), #22 "First up: a five-member boy group..."
  (-16 at 5.4 s), #14 "...opens this Friday, November 20th" (-15 at 6 s), #21 "Meet Jennifer Barreto..." (-19 at 7 s).
  The visuals already change scene at ~5 s, so this is a script problem, not a render problem.
- Hooks (15 Shorts with data): contradiction median 568 views / 47% retention, surprising_number 485 / 51%,
  direct_question 343 / 40% (3 Shorts), nobody_talking_about 114 / 45%. #20 still used nobody_talking_about.
- Length test (from #17): short arm #19 34%, #21 81%; long arm #20 47%, #22 45%. Only 2 per arm, and voice differs
  inside the arms. No call yet.
- Music test (from #21): lofi #21 81%, #22 45%; no-music arm has no data (#23 failed to publish, #24 goes out Dec 1).
- Projection: at ~500 views/day we would reach ~45,000 Shorts views per 90 days (YPP needs 10M) and ~1-2 subs/week
  (YPP needs 1,000). We are nowhere near YPP; the only lever that compounds is retention in the first 12 s, which
  decides whether YouTube pushes a Short past its test audience.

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
- The render keeps the hard scene change at ~5 s (new colour/scene, gold pill, punch-in). No change to render.py.

## Length
- TEST (from Short 17, keep running until ~5 Shorts per arm on bm_george): odd-numbered Shorts ~35-40 s of
  narration, even-numbered ~48-52 s. Hard limit 58 s. Log the real length_s. Judge by retention % AND average view
  seconds (short arm so far 12 s / 31 s, long arm 24 s / 24 s).
- For a ~35-40 s Short: one hook line, 3-4 fact beats, one payoff, one short CTA. Cut context, not facts or sourcing.

## Tone
- OWNER INSTRUCTION (2026-11-10): scripts should be more casual, with Gen Z / Gen Alpha slang (e.g. "no cap", "lowkey", "it's giving", "cooked", "locked in", "rizz", "the vibes", "W / L", "bet", "ate", "fr"). Sound like a friend telling the story, not a news anchor.
- Keep it natural: 2-4 slang terms per Short, never forced, and don't use slang that mocks people or sits awkwardly on serious stories (e.g. deaths, tragedies). Facts, "reportedly" wording and the fact-check rules stay exactly as strict as before.
- No ALL CAPS in spoken text; spell slang the way Kokoro can pronounce it (test odd words like "rizz", "skibidi" before rendering).
- The weekly analytics task must not remove this without the owner's say.

## Voice
- bm_george, LANG en-gb, speed 1.18, energetic FX as usual. CONFIRMED WINNER 2026-11-30: 61% mean retention over
  5 Shorts vs 38% for am_puck 1.3. No voice test this week (two tests already running).

## Voice speed
- 1.18. Allowed band 1.10-1.32; the weekly task picks within it by data only.
- Hit the length target by adding or cutting a sentence, not by changing speed.

## Music
- TEST from Short 21 (keep running): original lofi from music.py under the voice on Shorts where (number mod 4) is
  1 or 2 (21, 22, 25, 26, 29, 30, ...); no music on the others (23, 24, 27, 28, ...). Log the music column.
  Run: python3 music.py lofi in/vo.wav in/vo.wav after voice.py. Judge by retention %. Data so far: lofi 2 Shorts,
  none 0 Shorts.

## Post time
- 07:00 Asia/Hong_Kong daily. Allowed range for changes: 06:00-22:00 HKT, one daily slot.

## Publishing check (not a strategy change)
- 2026-11-30: Short 23 FAILED to publish. Metricool status ERROR: "You have reached your Metricool account limit."
  The daily task must check the YouTube status of the last 3 posts with getScheduledPosts. If any shows ERROR,
  say so at the top of its report and don't assume later posts will go out. Do not delete or duplicate posts.
- Short 17 (BTS MAMA) is still a Metricool draft (Pending) and never went live; it is now stale, leave it.
  Short 18 went live late, on Nov 29.

## Changelog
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
