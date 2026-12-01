# What's working on TrueYards (auto-updated daily)

Every reel and carousel run reads this file before choosing a topic, hook and style. The daily analytics run rewrites the "Current findings" section from real Instagram data. Rules in REEL_HOOKS_PLAYBOOK.md and learnings/VIRALITY_PLAYBOOK.md still apply; this file decides priorities within them, using our own data.

## How posts are scored (only posts at least 48 h old)
- Reels: skip rate (share of viewers who leave in the first 3 s, lower is better), average watch time as a share of reel length, shares per 1,000 reach, saves per 1,000 reach, reach from non-followers.
- Carousels: shares and saves per 1,000 reach, follows from the post, profile visits.
- Account: new followers per day, non-follower reach.
- Compare each post with the account's rolling median, not with absolute numbers. Call something a pattern only when it holds across at least 3 posts.

## Current findings
Data: learnings/data/2026-12-01-media.csv, -account.csv, -facebook.csv, -cross.csv, -platforms.csv, -series.csv (pull 05:30 UTC 1 Dec; 45 TrueYards posts on Instagram, Forteasia reel excluded). Refuge floor and wires are the growth ads since 30 Nov 02:02 IST (follow_spread, D82). Boosted posts' Instagram insights stay organic only; ad numbers live in BOOST_LOG.md. Reels return no follows or profile visits per post, so follows per 1,000 reach is measured at account level only.
- Followers: IG 450 (-1 in 24 h, first drop since 28 Nov), FB page 9 (+1), YouTube 15 subscribers (+4, best day ever), Threads 13 (+0), X not returned. Progress to 100,000: 0.45%.
- Follows per 1,000 reach (account): 29 Nov 11,301 reach for +3 new (0.27 per 1,000); 30 Nov 7,307 reach for 0 new (0.00). Target is 3 to 5 per 1,000: we are about 10 times short. Reach is not the bottleneck; turning viewers into followers is.
- FIRST AVATAR REEL (#13 metro pillars, 30 Nov 19:47 IST, Rishi's AI twin, light Hinglish, 48.8 s, look E): 611 reach in 15.7 h, skip 30.2% (best opening ever by 0.4 points over side wall), hold 41.7%, 0 sends so far. YouTube 774 views and 20 likes in 15 h (p97, best engagement per view of the top Shorts), Facebook 163 plays (p77, engagement p95). Reach breakout; sends under 1%. Early sign that the face does not cost the first 3 s (1 reel).
- Before You Sign #1 (avatar, 57.4 s, English): 103 reach at 2.3 h, skip 50.9%, hold 30.0%. Too early to judge; 57 s is over the 48 s line (L24).
- #11 no floor 13 (30 Nov midday, Hinglish Tara, X19 shares, voiced outro): 1,000 reach in 21 h, skip 41.9%, hold 27.1%, 0 sends. The best Hinglish midday reel by far (others 142 to 273), so an everyday object lifts any language; still 0 sends, like every X19 shares reel.
- Side wall (#10) is near final: 1,452 reach at 38 h (plateaued since 14 h, 1,408), skip 30.6%, hold 48.2%, 2 saves, 0 sends. YouTube now 1,241 views (p100).
- Shares are the weak link everywhere: across the 9 Why India Looks Like This reels 1.49 per 1,000 reach (target 5+), carried by wires (5.5 per 1,000) and refuge floor (2.8). Side wall, floor 13 and metro pillars, the three biggest openings of the week, have 0 sends between them on 3,063 reach.
- Best post of the last 7 days by follows per 1,000 reach: not measurable per post. By opening and hold: metro pillars (skip 30.2%, hold 41.7%, 0 sends per 1,000) at 16 h; among judged reels, side wall (skip 30.6%, hold 48.2%, 0 sends).
- Best on another platform (last 7 days): side wall on YouTube, 1,241 views (p100); metro pillars on YouTube, 774 views with 20 likes (p97), the 30 Nov day the channel gained 4 subscribers.
- Lane carousels are over (D88): mumty 7 reach on IG, 6 on Threads; the 6 lane carousels reached 7 to 17 accounts each on IG.

### Series view (D88, learnings/data/2026-12-01-series.csv; follows and profile visits per reel are not returned)
| Series | Reels | Reach | Median skip | Median hold | Shares per 1,000 | Saves per 1,000 |
|---|---|---|---|---|---|---|
| Before You Sign (avatar, morning) | 1 (2 h old) | 103 | 50.9% | 30.0% | 0 | 0 |
| India's Hidden Maps (faceless, midday) | 0 (first one 1 Dec 13:30) | | | | | |
| Why India Looks Like This (flagship) | 9 | 6,022 | 44.9% | 27.1% | 1.49 | 1.49 |
| Reels before the lane (16 to 25 Nov) | 24 | 10,794 | 56.4% | 19.4% | 1.11 | 2.78 |
Avatar 2 reels, 714 reach, median skip 40.5%, hold 35.9%, 0 shares; faceless 32 reels, median skip 52.3%, hold 21.0%, 1.30 shares per 1,000. Targets (shares 5+, follows 3 to 5, skip under 30%): no series meets any yet; metro pillars and side wall are within 1 point of the skip target. The D88 send and follow lines start with Before You Sign #1; first read on 2 Dec, judged at 72 h.

### Hook tournament standings (IG reels at least 24 h old, organic; ranked by skip because per-post follows are not returned)
| Archetype | Posts | Reach | Median skip | Median hold | Sends per 1,000 |
|---|---|---|---|---|---|
| 24 Why does X look like this (incl. side wall, Delhi colonies) | 9 | 6,014 | 47.9% | 22.5% | 1.7 |
| 1 Contradiction | 15 | 8,251 | 50.2% | 21.6% | 1.3 |
| 23 Scale awe, 10 Visual shock, 14 Story cold open, 16 Versus | 1 each | 125 to 210 | 55.9 to 73.6% | 16 to 19% | 0 |
| 2 Number slam | 2 | 159 | 82.1% | 16.0% | 0 |
Not yet counted (under 24 h): floor 13 (contradiction, 41.9%), metro pillars (contradiction, 30.2%), Before You Sign #1 (stake claim, 50.9%). Every reel under 45% skip is an everyday object or building feature; the object decides more than the hook shape.

### Story types (early sign unless marked)
- A building or street feature every urban Indian sees, plus the rule or reason behind it: Steel rods 1,695, Delhi 1,601, side wall 1,452, Noida 1,369, Bengaluru 1,202, wires 1,100, refuge floor 1,085, Chandigarh 1,049, floor 13 1,000 (21 h), Balcony grill 881, metro pillars 611 (16 h) (L17, Signal, now 11 reels).
- Myth bust on that feature: side wall, best hold ever (48.2%). Early sign, 1 reel.
- Famous place whose story people already know (Dharavi 172, skip 58.8%): underperforms.
- Real case with a loss people fear: Mumbai no-OC 159 reach, 25 sends per 1,000 (best send rate); half-built 273, Delhi colonies 142, both 0 sends.
- Family-argument money topics (X19 shares): 6 reels, 0 sends on 1,862 reach (now incl. floor 13).

### Language, voice and slot (D61 point 4): CLOSED 1 Dec
English evening (Jessa) 3 reels 3,637 reach, median skip 40.0%, hold 40.8%, 2.5 sends per 1,000; Hinglish midday (Tara) 4 reels 1,601 reach, median skip 48.0%, hold 21.6%, 0 sends. English wins (Signal, confounded with voice and slot). Rishi retired Hinglish on 30 Nov 23:14 (D89, 100% English), so the rule stands.

### Looks
Winners came in looks A, E, F, T and B: the look does not decide (X3 closed 25 Nov).

## Platform fit (compare within a platform only)
- YouTube Shorts: side wall 1,241 (p100), metro pillars 774 in 15 h (p97, 20 likes, the best like rate of any big Short), Noida 744, Steel rods 692, Aangan 563, Steinway 464, Hong Kong 449, Dharavi 239, half-built 201, refuge floor 186, floor 13 105 (21 h). Subscribers 15 (+4 on the metro pillars day, +3 on the side wall day). Rules: YouTube title is the plain question plus the surprising answer or scale number; lane myth busts, infrastructure and scale stories win; the avatar did not hurt on YouTube (early sign). Judge by subscribers (D30).
- Facebook: pols 260 (p95), Dharavi 212, metro pillars 163 in 16 h (p77, engagement p95), Chandigarh 96, refuge floor 80, side wall 43, floor 13 19, Before You Sign #1 8 at 2 h. Place and heritage stories with a year travel on Facebook; the first avatar reel did too. Rule: Facebook text names the place and the year in line one and asks a memory question; India's Hidden Maps should fit Facebook best (early sign to test).
- Threads: side wall 42 (p88), lane carousels 13 to 20, reels 3 to 18; floor 13 had 3 engagements on 3 views. Text-led lists still win Threads; with carousels stopped (D88), Threads text for each reel leads with the number and place in line one and lists the 3 facts as a numbered list.
- X: Chandigarh 25 (p98), wires 17 (p93), Balcony 14, side wall 14, metro pillars 8, floor 13 2. A famous Indian place or street object plus a puzzle in line one does best; no follows.
- Underperformed on IG but top 20% elsewhere: Ahmedabad pols (IG 117; FB p95), Steinway (IG 147; YT and X top 20%), lane carousels (IG 7 to 17; Threads p81 to p86). Reverse (IG top, weak elsewhere): wires and refuge floor (weak on Threads and FB), floor 13 (IG 1,000; YT p37, X p40).
- Same everywhere: side wall top on IG, YouTube, Threads and X; metro pillars top 20% on IG, YouTube and Facebook engagement.

## Do more
- Lane reels (Why India Looks Like This) on a wall, floor, pole or other feature every urban Indian has seen, with the rule or reason that explains it, told as a myth bust where possible (side wall skip 30.6%, hold 48.2%; metro pillars 30.2%; floor 13 41.9% even in Hinglish). Signal, 11 reels.
- Keep the avatar in the evening flagship: its first reel has the best opening ever and the best YouTube like rate (early sign, 1 reel judged).
- Give every reel a reason to send it: a concrete person to send it to AND a fact that person needs (wires and refuge floor, the only lane reels with sends, both carried a safety or cost fact a neighbour would want). The send line alone did not work in X19.
- 40 to 47 s cuts (Proven, L24): side wall 42 s, metro pillars 48.8 s. Before You Sign #1 ran 57.4 s: trim the morning series to 45 s.
- Big hook text on frame 0 (D73): every reel since 28 Nov evening; median skip of those 6 reels 43.4% against about 50% before. Early sign moving to Signal.
- For YouTube: myth busts, infrastructure and scale. For Facebook: place stories with a year (Hidden Maps). For Threads: the 3 facts as a numbered list.

## Do less
- X19 "shares" framing (family argument plus a send-to line): 0 sends on all 6 reels (1,862 reach) against 9 sends on 5 control reels. CLOSED, Signal (L23).
- The voiced like-and-follow outro beyond the exact D89 line: no follow gain in X15 (L25).
- Famous landmarks whose story people already know as lane reels (Dharavi 172 reach, hold 11.1%).
- Reels over 48 s (Proven, L24): Before You Sign #1 is 57.4 s.
- Text cards, label bars or a bare number as the first frame (median skip 80%).
- Judging growth ads on cheap profile visits (L12): about 215 paid visits on 30 Nov for about INR 122 and the account lost 1 follower in 24 h.

## Running experiments
- Series (D88, from 1 Dec): Before You Sign vs India's Hidden Maps vs Why India Looks Like This, and avatar vs faceless, on follows (account level) and shares per 1,000 reach, skip and hold. First read 2 Dec; a verdict needs 8 reels and about 3,000 reach per arm (about 8 days).
- Hook tournament (X1): archetype 24 9 reels, 6,014 reach, median skip 47.9%; contradiction 15 reels, 8,251 reach, 50.2%. Floor 13 and metro pillars join contradiction on 2 Dec. Review 14 Dec.
- Big text on frame 0 (D73): 6 reels from 28 Nov evening, median skip 43.4% against about 50% before. Moving to Signal once Before You Sign #1 and the first Hidden Maps count.
- Language (D61 point 4): CLOSED, English (see above; D89 made it a rule).
- Shares (X19, D56): CLOSED 1 Dec at 6 vs 5 reels: 0 sends against 9. Signal (L23).
- Growth ads (spread, D82): refuge floor and wires since 30 Nov 02:02 IST. 30 Nov about INR 122 of 200 (new ad sets started slowly) for about 215 profile visits; IG -1 in 24 h. Next rotation 2 Dec, when the ads reach 2 days: side wall (eligible now, best eligible reel) and metro pillars (eligible from 20:47 IST today) are next. Prepaid Meta funds are down to about INR 153 (N64), so all ads stop within hours unless topped up.
- Remixes queued (14-day rule): Steel rods, Delhi, Noida (from 2 Dec), Kerala (4 Dec), Bengaluru (6 Dec), Steinway (7 Dec, YouTube-first), Chandigarh, Mumbai no-OC, Balcony grill (8 Dec), refuge floor (11 Dec), wires (12 Dec), side wall (13 Dec), floor 13 and metro pillars (from 14 Dec, added today).

## History
- 2026-11-16: file created.
- 2026-11-17: first daily learning run. Delhi and Noida reels reached 1,545 and 1,301 (skip 44%) vs 42 to 142 before; sends are the bottleneck (0.13% and 0%); carousels stuck at 6 to 7 reach; contradiction leads the hook tournament (early sign, 2 reels); no boost (no eligible post 2 to 10 days old), campaign kept paused.
- 2026-11-18: reels plateau after 24 h (Delhi 1,560, Noida 1,326); first trial pair won by contradiction (Japan twin 363 vs main 186 reach); Burj weakest on IG (skip 63.8%) but top on Facebook (220 plays); Noida top on YouTube (633 views), stamp duty carousel top on Threads (148); followers flat at 408; first boost live (Noida, INR 200/day).
- 2026-11-19: Steel rods trial is the best reel on every metric (skip 34.8%, hold 42.5%, 1,635 reach, top on FB with 624 plays); Jakarta (first look T reel) weak on IG (skip 55.6%, 169 reach) but 203 YT and 214 FB; India median reach 5x global; first growth-ad day: 229 profile visits for INR 107 but only about 4 new followers (412), so profile conversion is the new bottleneck.
- 2026-11-20: the 19 Nov trials failed at the hook (Jaipur cold open skip 64%, 134 reach; Mumbai rent number slam skip 81.7%, 94 reach); number slam openings now 2 of 2 failures; look T 2 of 2 weakest; growth ad spent INR 200 for 446 profile visits and 0 follows (IG flat at 412), Delhi added as a third ad; every reel gets about 200 Facebook plays regardless of IG.
- 2026-11-21: four trials in a row stalled at about 100 reach (Jaipur, Mumbai, SC, Kerala; skip 64 to 82%), including two that used the L13 fix, so text-card openings and regional topics are the new suspects; contradiction median skip fell to 53.5%; look T 3 of 3 weakest; IG 415 (+3), first new YouTube subscriber; growth ad INR 176.77 for 318 visits and about +2 net followers (about INR 131 net per follower since launch); Kerala is the best recent Threads post (66).
- 2026-11-22: the two full-frame motion openings (Hong Kong, Aangan trials) kept 2.5 times more viewers past 3 s than the four text-card trials (skip 48.5 and 48.9% vs median 80.0%), and Aangan in look T matched look F, so openings, not looks, caused the slump; contradiction reaches 8 reels (median skip 48.7%); IG 420 (+5, best day), YouTube 4 subscribers (+2), Hong Kong and Aangan are the best first-day Shorts (341 and 315 views); growth ads INR 110.63 for about +4 net followers in 24 h (about INR 28 each), still above the INR 12 line, proposal to Rishi (N50).
- 2026-11-23: Bengaluru lake trial broke out (1,126 reach in 14.5 h, about 9 times the trial median, top 20% on IG, FB, Threads and X) while 0 sends and hold 16%; motion openings now 5 trials at median skip 50.0% vs 80.0% for text cards; contradiction on a famous place is the winning shape (4 reels over 1,000 reach), rules on a generic object the weakest (Carpet 157); look T ties other looks with a motion opening; hold fell to 16 to 17% on 56 to 60 s reels, so a 35 to 45 s length test (X18) starts; IG 422 (+2), growth ads INR 187 on 22 Nov for about +1 net (warm audience day 1, visits dearer); D40 rotation to Steel rods and Delhi not run (this task may not call follow_spread), Burj and Jakarta kept.
- 2026-11-24: IG 430 (+8, best day; about 1 follower per 20 paid visits vs 1 in 96 before), YouTube 6 (+2), Threads 12 (+1); motion openings Proven (X14, L18); Steinway, the first grid reel under D54, is weak on IG (126 in 14 h, skip 55.2%) but p80 on YouTube and p95 on X, so engineering and scale stories are a YouTube fit; George 5 of 5 above 52% skip; the all-India growth ads made with boost_post record 0 profile visits because they lack the Visit profile button (raised to Rishi); Delhi ad paused, Japan added.
- 2026-11-25: the three 24 Nov grid reels kept viewers better than any trial since Steel rods (Chandigarh skip 38.1% and 969 reach in 21 h, Balcony grill hold 78.1%, Mumbai no-OC 22.9 sends per 1,000, the best send rate ever), so grid publishing (D54) plus famous-place topics is the new Signal (L20); archetype 24 leads the hook tournament (3 reels, skip 41.1%); look T test closed with no look effect; George's first good reel (Chandigarh) clears the voice; IG 439 (+9, best day), FB 7, YT 6, Threads 12; growth ads about INR 695 in 24 h for +9 (about INR 87 net each), all-India ads now record visits with the button (281 by 10:45 at INR 0.64); Steel rods ad paused after 6 days, Aangan added.
- 2026-11-26: both 25 Nov grid reels are early duds (Flat or plot, X19 shares reel 1, skip 73.2%; Ahmedabad pols skip 83.6%) because a rule on a generic object and a regional heritage topic do not stop a national audience, so the grid alone does not rescue a weak topic (L20 weakens); archetype 24 passes the X1 line (11.6 points ahead of contradiction, Balcony grill hold 52.8%, L21); pols is p93 on Facebook in a day; IG 444 (+5), FB 7, YT 6, Threads 12; warm test (D55) judged: spread-only day +8 vs +9 and +5 on days with both campaigns at double the spend, so spread is kept and the all-India campaign should stop (N65); Balcony grill added, Japan paused (ages out).
- 2026-11-27: the first D61 lane reel (Dharavi, #1 of Why India looks like this) is weak at 14 h (159 reach, skip 56.1%), so inside the lane everyday objects and city puzzles beat a famous landmark (early sign); X19 shares reels 0 for 2 on sends (Flat or plot final skip 74.0%, Gold or property 61.4%); Steinway is the only Short with new subscribers (2); IG 445 (+1, weakest day since 20 Nov) on about INR 365 of growth ads in 24 h; spread kept on Balcony grill and Chandigarh (day 1 of 2); prepaid Meta funds INR 1,743.
- 2026-11-28: IG fell to 443 (-2, first drop since launch) on about INR 260 of growth ads; the refuge floor reel (#4, a building feature seen from the street, 44 s, English) is the best lane reel since Balcony grill (skip 41.8%, hold 37.1% at 15 h) while the Hinglish black tops reel stalled (54.5%); with Dharavi counted archetype 24 leads contradiction by only 5.1 points, so the object, not the hook shape, decides; the 3 X19 shares reels have 0 sends; YouTube 7 (+1), Threads 13 (+1); first lane carousel 7 reach on IG but p83 on Threads; spread kept on Balcony grill and Chandigarh, holdout N70 still open.
- 2026-11-28 (Rishi, Directive D73): test X14 compared text cards with motion openings that had NO text until 1.5 s, so it proved that a plain text card loses viewers, not that text on frame 0 does. From 28 Nov evening every reel carries its hook as big text on frame 0 over the moving picture. Judge on skip rate against the 10 lane reels of 23 to 28 Nov that delayed the text (median about 50%).
- 2026-11-29: two lane breakouts in a row, both English Jessa evening reels of 44 to 47 s on a street feature with its reason (refuge floor 1,073 reach, skip 40.1%, 2.8 sends per 1,000; wires 1,083 in 14.5 h, skip 44.7%, 5.5 sends per 1,000, the first reel with big hook text on frame 0), while the two Hinglish midday reels sit at 184 and 248; X18 closed Proven (35 to 45 s hold 27.9% vs 17.1%, L24); archetype 24 fell behind contradiction again once black tops counted, so the object decides; X19 shares reels 0 sends in 4 vs 9 sends on the last 2 controls; IG 447 (+4), YT 8 (+1); growth spread kept on Balcony grill and Chandigarh (INR 179.72 on 28 Nov), rotation to refuge floor needs follow_spread (NeedsRishi).
- 2026-11-30: the side wall reel (#10, an English myth bust on a bare brick wall every Indian has seen, 42 s, big hook text on frame 0) has the best opening ever (skip 31.3%, hold 47.7%, 1,408 reach in 14 h) and is also the best YouTube Short ever (1,046 views in 15 h), the third English lane breakout in a row while the three Hinglish midday reels sit at 138 to 272; archetype 24 leads the hook tournament again (48.1% vs 50.2%); X15 closed: the voiced outro adds no follows and holds and sends less, so the silent card is the default (L25); X19 shares reels 0 sends in 5; IG 451 (+4, new high), FB 8 (+1), YT 11 (+3); the spread was rotated to refuge floor and wires at 02:02 IST (D82), side wall is next from 20:34 IST.
- 2026-12-01: the first avatar reel (#13 metro pillars) has the best opening ever (skip 30.2%, hold 41.7%, 611 reach in 16 h) and the best YouTube like rate (774 views, 20 likes) on the day the channel gained 4 subscribers; floor 13 reached 1,000 in 21 h, the best Hinglish reel, so the everyday object decides; the three biggest openings of the week have 0 sends, so shares (1.49 per 1,000 vs a target of 5) are now the bottleneck; IG 450 (-1) on about INR 122 of spread spend on 30 Nov (under INR 170: the 02:02 rotation restarted delivery); X19 and the language test closed; prepaid Meta funds about INR 153 (N64 open); spread kept on refuge floor and wires until they reach 2 days, side wall and metro pillars next.
