# meringo.app: decision log

Why the site is the way it is, so that a deliberate choice is not mistaken for an oversight.

**What belongs here:** choices made against a real alternative, with a cost that is still being paid. Routine edits do not belong
here. Rules shared by all the Meringo sites are kept elsewhere; this log covers this site only.

**Every entry has a revisit trigger.** "Never" is a valid trigger. Vagueness is not.

**Status words:** `DECIDED` (settled) · `HELD` (not yet, with a condition to resume) · `PARKED` (put off to a named date) ·
`DEFERRED` (open, and knowingly unanswered) · `SUPERSEDED` (replaced by a later entry; link forward, never delete).

Newest first.

---

## 2026-12-29: Home says why the app exists, before the first chapter

**Status: DECIDED, 2026-12-29, by Adam.**

**The question.** Meringo began as a way to get more interesting playlists out of a big collection. Home mentioned playlists in one
line near the top and one paragraph in the fourth chapter. Say it early, and push the Library and the proof further down?

**What is decided.** A section called "It started with the playlists." sits between the "What it does" list and Ch. 01. It is in the
first person and signed, which the rest of the page is not. It has no chapter number, so the old chapters and their links keep
theirs. The headline and the receipt on the first screen stay as they were.

**Why.** It is the true reason the app was made. The page also never mentioned the daily mood mixes, or that they save about a fifth
of their spots for songs not played in 90 days.

**The counter-argument, accepted.** The proof section is now one section further down, for the readers who came for it.

**Keep true.** Up to 30 songs a mix (20 for Slow Drip), a fifth saved, 90 days, the last three mixes sitting out, and Deep Cuts at
75 songs from track 4 on: all read from the app's code at 1.37.0 and 1.38.0. If the app changes one, this section changes.

**Revisit trigger.** The same as the December 26 entry on how Home opens.

---

## 2026-12-26: The site says "tab" where the app says "lens"

**Status: DECIDED, 2026-12-26, by Adam.** Shipped in #64 (53b4621).

**The question.** The Library has two halves, On device and Server. The app's word for them is "lens". The site could keep that
word and explain it, as #62 did for ten minutes, or use a word that needs no explaining.

**Why.** All four simulated readers of the new home page stumbled on the heading "Two lenses. One library." What the word names on
screen is a pair of tabs.

**The counter-argument, accepted.** The site and the app now disagree. In 1.37.0 the app still says "Switch lens to play this
album." and "Cross-lens match", and the site no longer explains the word.

**Revisit trigger.** The app changes its word, or someone writes in confused by the difference.

---

## 2026-12-26: Home opens with the music, and the receipt stays on the first screen

**Status: DECIDED, 2026-12-26, by Adam.** Shipped in #62 (fd601c5).

**The question.** Home used to open with a problem: "Android can resample your music before your DAC hears it." Lead with that, or
with what the app is for? And if the music leads, does the receipt move further down?

**What is decided.**
1. The headline is "For the music you own." The library section comes before the proof.
2. The receipt stays on the first screen, beside a picture of Now Playing.
3. "Your music. Exactly as recorded." is retired from the closing banner and the share picture.
4. The search title and description stay as they were, on purpose, so that search has one less change to react to.

**Why.** The old headline spoke only to people with a USB DAC, and no page showed the player. A simulated reader with earbuds and a
Jellyfin server took the old headline to mean "you need a DAC". On the receipt, the readers without a DAC would have moved it down,
and the readers with one said it was the only thing on the screen that could convince them. "Exactly as recorded" went because two
of the readers said, separately, that it promises too much.

**How far to trust that.** The readers were simulated. No real person was watched, and none of them saw the final wording.

**The counter-argument, accepted.** The old headline named the exact problem some visitors arrive with, and the new one does not.
The picture also costs time: on a simulated slow phone, the largest paint went from 2.6 to 2.9 seconds.

**Revisit trigger.** Home's Google clicks over 28 days fall below half of the December 11, 2026 reading, in two weekly readings
running. Or real visitors say they cannot tell what the app is.

---

## 2026-12-26: The Now Playing picture is a stand-in

**Status: HELD.** Adam merged #62 with this stated. It ends when the capture below exists.

**The question.** Wait for a picture taken on a player with a USB DAC attached, or publish now with one taken without?

**Why.** The new first screen was meant to be live before the giveaway opens on January 5, 2027. The picture is the real 1.37.0 app
playing the real recording, but in Android's emulator. Its caption says that no DAC was plugged in.

**The counter-argument, accepted.** The receipt beside it is from 1.28.5, so the picture and the receipt come from different
versions and different set-ups. Both simulated readers with a DAC asked why.

**Resumes when** there is one run of the same recording through a USB DAC, giving both the picture and the receipt. They are swapped
together, and the recording is linked so that anyone can check the receipt.

---

## 2026-12-26: Home is not shortened, and keeps its legal text, until January 14, 2027

**Status: PARKED to 2027-01-14.** Part of the December 26 plan. Adam has not ruled on it separately.

**The question.** Home is long, and about half its words are legal text that also has its own pages. Cut it now, or after the
giveaway?

**Why.** The giveaway runs from January 5 to 13, and home should hold still while its visitors arrive. The legal text also could not
leave earlier: until Google Play listed `/privacy/` as the policy's address, home had to carry it. Play's listing showed the new
address on December 26.

**What the move must keep.** The released app, 1.37.0, still opens `/#privacy`, `/#terms` and `/#verify`. The first two must
forward to their pages. `/#verify` stays on home for good, because the app writes that address into receipts.

**The counter-argument, accepted.** Until then home stays long, and the privacy policy and Terms exist in two copies that have to be
changed together, as #61 and #63 both had to.

**Revisit trigger.** January 14, 2027.
