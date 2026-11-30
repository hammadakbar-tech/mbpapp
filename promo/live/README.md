# GeoBall Wars LIVE kit: Philippines vs Indonesia "YOU Decide" battle

| File | What it is |
|---|---|
| `starting-soon-3min.mp4` | 3:00 countdown with logo, "Tonight: Philippines vs Indonesia" and a ball parade. Play it at the start. |
| `be-right-back-loop.mp4` | 20 s loop (set *Loop* in OBS) for breaks. |
| `live-battle-philippines-vs-indonesia.mp4` | **The show:** 6 rounds, ~3:15. Each round = question → **20 s VOTE NOW countdown** → reveal. Round 6 (food) is decided by the live poll. |
| `obs-overlay-1920x1080.png` | Transparent overlay: logo, LIVE tag, chat box frame, sub-goal bar. |
| `obs-scoreboard-1920x1080.png` | Separate scoreboard frame, for talking segments. Hide it while the battle video plays (the video has its own scoreboard). |
| `obs-subgoal-fill-930x40.png` | Gradient fill for the sub-goal bar (crop its width as subs grow). |
| `thumb-live-philippines-vs-indonesia.png` | Live stream thumbnail (16:9). |
| `thumb-premiere-philippines-vs-indonesia.png` | Thumbnail if you run it as a Premiere instead. |

---

## 1. One-time setup
1. **Enable live streaming:** YouTube Studio → **Create → Go live**. Verify your phone, then **wait 24 hours** for it to switch on.
2. **Install OBS Studio** (free): obsproject.com.
3. In YouTube Studio → **Go live → Stream**, copy the **stream key** → OBS → *Settings → Stream → Service: YouTube → Use stream key* → paste it.
4. OBS *Settings → Output*: video bitrate **4500–6000 Kbps**. OBS *Settings → Video*: **1920×1080, 30 fps**.

## 2. OBS scenes (build these once)
| Scene | Sources (top to bottom) |
|---|---|
| **1 · Starting Soon** | Media Source `starting-soon-3min.mp4` (full screen, untick *Loop*) |
| **2 · Talk** | Image `obs-overlay-1920x1080.png` · Image `obs-scoreboard-1920x1080.png` · Text sources for the two scores (inside the blue/red boxes) and the sub goal (e.g. `48 / 100`) · Browser source for chat in the chat box (YouTube Studio → live chat → *pop-out* URL) · your webcam/mic or a background image (the `thumb-premiere` PNG works well) |
| **3 · Battle** | Image `obs-overlay-1920x1080.png` (scoreboard hidden) · Media Source `live-battle-philippines-vs-indonesia.mp4` (full screen, untick *Loop*, tick *Restart when scene becomes active*) |
| **4 · BRB** | Media Source `be-right-back-loop.mp4` (tick *Loop*) |

Tip: in **Battle**, the chat box frame covers the right edge of the video. Either hide the chat frame in that scene, or move the chat browser source to a small box in the bottom-right corner.

## 3. Polls (prepare before going live)
Live polls are created from the live chat (the 📊 icon), from YouTube Studio's live control room, or from the YouTube app. Write all 6 in a notes file so you can paste them quickly:

| Round | Poll question | Options |
|---|---|---|
| 1 | Who has more islands? | Philippines / Indonesia |
| 2 | Who has the longest Christmas season? | Philippines / Indonesia |
| 3 | Who has more active volcanoes? | Philippines / Indonesia |
| 4 | Where is English an official language? | Philippines / Indonesia |
| 5 | Who has more people? | Philippines / Indonesia |
| 6 | BEST FOOD: chat decides! | Adobo 🍗 / Rendang 🍛 |

**Timing:** launch each poll as soon as the narrator says **"Vote now!"**. The video then counts down 20 s. End the poll when the countdown hits 0; the reveal follows straight away. If the poll needs more time, **pause the video** in OBS (right-click the media source → Pause) and resume after.

---

## 4. Host script (what to say)
Pause the video whenever you need to. The battle video is built so you can talk over it, or pause it between rounds.

**Before (Starting Soon, 3 min):**
> "Hey everyone, welcome to GeoBall Wars LIVE! We start in a few minutes. Tell me in the chat where you're watching from. 🇵🇭 Philippines? 🇮🇩 Indonesia? 🇦🇺 Australia?"
- Read out countries as people type them. Shout-outs are the #1 reason people stay.

**Switch to Talk:**
> "Tonight it's the Philippines versus Indonesia. Six rounds. You vote in the poll, then the video reveals the answer. Hit LIKE if you're ready, it helps the stream reach more people!"
- Ask: "Who do you think wins overall? Type PH or ID in the chat!"

**Switch to Battle.** For each round:
1. Narrator asks → **launch the poll** at "Vote now!".
2. During the 20 s: "Poll is open! Who's got this one? I'm saying… [your guess]."
3. Reveal → react! "Did you get it? If you voted [winner], type GG in chat!"
4. Between rounds (pause if you like): update your Talk scoreboard if you use it, and shout out new subscribers. "Welcome [name]! Sub goal: [x / y]!"

**Round 6 (food):** the video says "Host, read the poll!" → **pause**, read the result out loud:
- Adobo wins → "It's a **3–3 TIE**! Chat, you saved the Philippines!"
- Rendang wins → "**Indonesia wins 4–2!** Rendang takes it!"
- Then unpause for the outro.

**After the video (Talk scene):**
> "That was GeoBall Wars LIVE! Next battle: what should it be? Drop it in the chat and I'll pick one for next week. Subscribe and turn on the bell so you don't miss it!"
- Pin a chat message: **"🔔 Next LIVE: comment your battle! Subscribe for weekly countryball wars."**
- End with **BRB** or end screen, then stop the stream.

**Moderation:** in the live chat settings turn on **Hold potentially inappropriate messages**, and set **slow mode (5–10 s)** if chat gets fast. Ask a friend to be a moderator.

---

## 5. Titles and description
**Live stream title** (≤ 70 characters):
```
🔴 LIVE: Philippines vs Indonesia | YOU Vote the Winner! #countryballs
```
Alternatives:
```
🔴 YOU DECIDE: Philippines 🇵🇭 vs Indonesia 🇮🇩 Countryballs LIVE Battle
```
```
Countryballs LIVE 🔴 Vote in the Poll: Philippines vs Indonesia!
```

**Premiere title** (if you upload it as a Premiere instead):
```
Philippines vs Indonesia 🇵🇭🇮🇩 Vote LIVE in the Premiere! #countryballs
```

**Description:**
```
🔴 GeoBall Wars LIVE! The Philippines 🇵🇭 vs Indonesia 🇮🇩, 6 rounds: islands, Christmas, volcanoes, English, people… and the FINAL round is decided by YOU in the live poll: adobo or rendang? 🍗🍛

🗳️ Vote in every poll, shout out where you're watching from, and comment the next battle!
▶️ Watch next: Philippines vs Europe https://youtu.be/mAyze0aKG9s
🔔 Subscribe to GeoBall Wars: countries battle, YOU pick the winner.

#countryballs #philippines #indonesia #live #geography
```

**Tags:**
```
countryballs live, philippines vs indonesia, countryballs, live poll, geography quiz live, philippines countryball, indonesia countryball, pinoy, geoball wars
```

## 6. When
**Saturday, 7 pm Manila / Jakarta 6 pm** (11:00 UTC), which is 10 pm Sydney. Schedule it in YouTube Studio 1–2 days ahead so a reminder page exists, and post the link in a Community post plus on Facebook and TikTok.
Live and Premiere **watch time counts towards the 4,000 hours**, so keep the stream public after it ends.

## Facts used
- **Islands:** Indonesia 17,000+ (official figures ~17,000–17,500); Philippines 7,641.
- **Christmas season:** the Philippines celebrates from September to December.
- **Active volcanoes:** Indonesia ~127; Philippines 24 (PHIVOLCS).
- **English:** an official language of the Philippines (with Filipino).
- **People:** Indonesia ~280M; Philippines ~113M (2024–25 estimates).
