# Reading two demo dashboards, and four traps

I used the free practice accounts of Mixpanel and Google Analytics. Claude ran the reports in my browser on 23 December 2026. The page that shows where users go is a separate file, with made-up numbers.

## 1. Mixpanel: a practice AI company

Data from 20 April to 19 May 2025.

| Question | Answer |
|---|---|
| How many people send a prompt in a day? | About 430 |
| Where do most people drop out? | 2,479 start and 1,671 open the AI (67%). After that, 98% send a prompt |
| What happens after the AI answers? | 76% get another AI answer next. Under 1% leave |

### Trap 1: a daily peak that isn't real

![People sending prompts, by hour](mixpanel-by-hour.jpg)

On the days I checked, the peak was at exactly 5 PM Pacific. In May that's midnight UTC. Systems often store an event as midnight when the time is missing. So this is probably missing data, not a rush. I'd ask the data team before planning anything around 5 PM.

### Trap 2: every part is better than the whole

![The funnel, split by device](mixpanel-funnel-by-device.jpg)

Overall, 66% finish. But each of the 19 devices shows 88% to 92%. That can't happen if each person is counted once. The devices add up to 13,349 people, though only 2,479 started. So each person is counted about five times.

## 2. Google Analytics: the Google Merchandise Store

From 25 November to 22 December 2026.

| Step | All | Phone | Laptop |
|---|---|---|---|
| Came to the shop | 103,440 | 63,149 | 39,137 |
| Opened a product | 20,734 | 6,116 | 14,245 |
| Added to basket | 6,376 | 1,260 | 5,016 |
| Began to pay | 3,486 | 601 | 2,873 |
| Bought | 1,872 | 182 | 1,684 |

### Trap 3: phones look 15 times worse

0.3% of phone visitors buy, against 4.3% on a laptop. But 38% of all visitors have no country, and almost none of them opened a product. They may be bots, or people who refused cookies.

A fairer look starts from people who opened a product: 3.0% buy on a phone and 11.8% on a laptop. Still four times worse, but not fifteen.

### Trap 4: the report can't say why

Some people look on a phone and buy later on a laptop. This report doesn't show that.

## What I'd fix first

- **The AI company:** get more people to open the AI. Almost everyone who opens it uses it.
- **The shop:** find out what the visitors without a country are. Then watch five people try to buy on a phone, before changing anything.

*Made with Claude's help, December 2026.*
