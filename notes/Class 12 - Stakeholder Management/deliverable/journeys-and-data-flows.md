# Customer journeys and data-flow diagrams: Spotify, Swiggy, cercit (Class 12 practice)

For each product: the customer journey (what the person does and feels), then the data flow (what moves between systems). Spotify and Swiggy are drawn from the outside, as a user, so their internal systems are my reasonable guesses, not their real architecture. cercit's flow is the one I designed.

---

## 1. Spotify: a free user discovers a song and upgrades

### Journey

| Stage | What the user does | What they feel | Pain point | Opportunity |
|---|---|---|---|---|
| Discover | Hears a song in a reel, searches it on Spotify | Curious | Search misspelled names | Lyric-based search |
| Listen | Plays it on the free tier | Happy | Ads break the mood | — |
| Save | Adds to a playlist, plays it again | Attached | Can't play on demand on mobile free | Clear "upgrade to pick any song" prompt |
| Hit a limit | Tries to download for a trip | Annoyed | No offline on free | Trial offer at that exact moment |
| Upgrade | Starts Premium | Relieved | Payment fails on some UPI apps | One-tap UPI autopay |

### Data flow

```mermaid
flowchart LR
  U[User app] -->|search query| S[Search service]
  S -->|track IDs| U
  U -->|play request| P[Playback service]
  P -->|audio stream| U
  P -->|play event: user, track, time| E[Event pipeline]
  U -->|ad slot request| A[Ad server]
  A -->|ad audio| U
  E --> R[Recommendation engine]
  R -->|personal playlists| U
  U -->|upgrade + payment| B[Billing / payment gateway]
  B -->|Premium status| U
```

---

## 2. Swiggy: ordering dinner

### Journey

| Stage | What the user does | What they feel | Pain point | Opportunity |
|---|---|---|---|---|
| Decide | Opens the app hungry, scrolls restaurants | Indecisive | Too many choices | "Your usual" shortcut |
| Choose | Picks a restaurant, adds items | Hopeful | Surprise fees at checkout | Show total price upfront |
| Pay | Pays by UPI | Neutral | — | — |
| Wait | Tracks the rider | Anxious when it stalls | ETA jumps without a reason | Explain delays ("rider waiting at restaurant") |
| Receive | Gets the food | Relief or disappointment | Missing item | One-tap missing-item claim with a photo |

### Data flow

```mermaid
flowchart LR
  U[Customer app] -->|location| D[Discovery service]
  D -->|restaurants + ETA| U
  U -->|cart + address| O[Order service]
  O -->|payment request| PG[Payment gateway]
  PG -->|paid| O
  O -->|new order| RA[Restaurant app]
  RA -->|accepted, prep time| O
  O -->|delivery job| DA[Rider assignment]
  DA -->|rider + live location| U
  O -->|order events| AN[Analytics / support]
```

---

## 3. cercit: a car-loan file from application to decision

### Journey (credit officer)

| Stage | What the officer does | What they feel | Pain point today | What cercit changes |
|---|---|---|---|---|
| Receive file | Opens a new application in the queue | Busy | Documents in different formats | Documents already extracted into fields |
| Check | Reviews income, bureau, LTV, FOIR | Careful | Re-typing into Excel, checking rules from memory | Every policy rule run and shown as pass or fail |
| Doubt | Finds a mismatch (salary credit ≠ slip) | Worried | Phone calls to the branch | Mismatch flagged with both source documents side by side |
| Decide | Approves, rejects or escalates | Accountable | No record of why | Recommendation with reasons; officer's decision and reason saved |
| Communicate | Sanction letter to the branch | Done | Letters typed by hand | Letter generated from the decision |

### Data flow

```mermaid
flowchart LR
  B[Branch / dealer] -->|application + documents| L[Loan application]
  L -->|PDFs, images| X[Document extraction]
  X -->|fields: income, employer, IDs| F[Feature engine]
  L -->|PAN, consent| BU[Bureau]
  BU -->|score, DPD history| F
  F -->|features| M[Risk model]
  F -->|facts| PE[Policy engine]
  M -->|risk grade| PE
  PE -->|Green / Amber / Red + reasons| UI[Officer review screen]
  UI -->|decision + reason| AU[Audit log]
  UI -->|approved| SL[Sanction letter]
  SL --> B
```

---

## What drawing these three showed me

- In consumer apps (Spotify, Swiggy), the data flow mostly serves the user's next tap: recommendations, ETAs. In cercit, it mostly serves accountability: every arrow ends in a reason or an audit record.
- The worst pain points in all three are at the hand-off between systems: payment gateways, rider assignment, branch to credit. That's where to look first for product fixes.
