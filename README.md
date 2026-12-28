# Facebook Marketplace rental rooms skill pack

Twenty-one approval-first, fair-housing-compliant AI skills for advertising rental rooms on Facebook Marketplace and handling tenant enquiries, tours, Monday entry, and team assignment. All operations are in English.

## Install in 30 seconds

Paste this into your agent and say **install this skill**:

```
https://github.com/rosetekcan/marketplace-rental-rooms-skill
install this skill
```

Or copy the folders under `skills/` into your assistant's custom skills folder (for Muse: `~/workspace/custom-skills/<skill_name>/`, keeping each `SKILL.md` and `skill.yaml`), then start a new chat.

On first run the agent asks the setup questions itself — rooms and rents, private minimum rent, deposit and lease term, utilities/furnishing, move-in date, tour windows, Monday board and team assignment, application criteria, house rules — and records the answers in a local `rental-profile.md`. That file is git-ignored on purpose: never commit it.

## The 21 skills

| Skill | What it does |
| --- | --- |
| `room_listing_writer` | Whole room listing from photos and facts: searchable title, honest description, photo order |
| `rent_price_checker` | Rent checked against comparable rooms nearby, asking rent and private floor |
| `room_photo_studio` | Honest photo improvement: light, straightening, crop — never hiding condition |
| `availability_responder` | Answers "is this still available?" in the inbox and message requests, drafts approved first |
| `rent_negotiator` | Tenant enquiries and rent negotiation in steps, never below the private floor |
| `tour_scheduler_monday` | Books tours, enters each confirmed tour in Monday, assigns the relevant team member |
| `posting_timing` | Best time to publish or renew listings, staggered posting calendar |
| `room_relister` | Renews stale listings, one approved change at a time, planned rent steps |
| `room_cross_poster` | Matching listing drafts for Furnished Finder, LeaseBreak, Craigslist, Kijiji |
| `lead_follow_up` | Polite follow-up cadence, waitlist, reviving cold leads |
| `applicant_screening` | Fair screening on stated lawful criteria, application checklist |
| `vacancy_scanner` | Which rooms to list first, packaging rooms with parking/storage |
| `letting_tracker` | Enquiries, tours, applications, lettings, days-to-let and rent achieved |

| `lead_scoring_optimization` | Scores and prioritises enquiries on rental criteria only, hot leads first |
| `response_time_tracker` | Measures first-response time and flags enquiries waiting too long |
| `no_show_reduction` | Tour confirmations, reminders, waitlist backfill, no-show reporting |
| `listing_ab_testing` | Sequential title/photo tests measured by serious enquiries and tours |
| `occupancy_forecasting` | Vacancy, days-to-let, and next-month occupancy forecast |
| `team_workload_balancing` | Fair tour distribution by building, availability, and current load |
| `fraud_detection` | Fake applicants, payment scams, and copycat listings |

| `boost_listing` | Marketplace boost and Meta Housing ads: approved budget only, targeting limits, cost per tour/application |

Plus `facebook-marketplace-rental-rooms`, the combined skill that ties the pack together, example templates in `examples/`, and a small rent-maths helper in `tools/rent_math.py` (vacancy loss, discount size, net effective rent).

## Safety rules built in

- Nothing is sent to a prospective tenant and no listing is published, edited, or deleted without the landlord approving the exact text or change.
- A private minimum (floor) rent per room is never crossed and never revealed to enquirers.
- Fair housing always: listings and screening describe the room and lawful criteria only, applied the same way to everyone.
- Messenger message requests (including spam/filtered) are checked for room enquiries, not only the main inbox.
- No exact unit address up front and no payments or bank details through chat; money follows the normal leasing process.
- One account on its own device/profile, a few listings a day, each room with its own real photos and wording — no bulk identical listings that get accounts locked.
- A confirmed tour is not done until its Monday item exists, is assigned to the relevant team member, and is read back verified.

## License

MIT — see [LICENSE](LICENSE).
