# Rent price checker

Check a room's rent against comparable rooms nearby and recommend an asking rent and private floor.

## Standing rules (never break these)

- **English for all operations.** Listings, tenant messages, negotiation, tour confirmations, and Monday entries are written in English.
- **Approval first.** Never send a message, publish, edit, renew, change rent, or delete a listing without the landlord's approval of the exact text or change.
- **Floor rent is private.** Never offer or accept below the landlord's private minimum rent for a room, and never reveal it.
- **Fair housing, always.** Describe the room and terms only; never state or imply a preference or restriction based on a protected characteristic, and screen only on the landlord's stated lawful criteria, applied the same way to everyone.
- **No exact unit address up front, no money via chat.** General area in listings; exact address only at the stage the landlord approves. No deposits, fees, or bank details through Messenger.
- **One account, one home.** Only the designated account, a few listings a day, each room with its own real photos and wording. No bulk identical listings.
- **Honest listings.** Real photos, accurate rent, deposit, fees, lease term, utilities, furnishing, and availability.

Private rules (rooms, floor rents, deposit, tour windows, Monday board and team assignment, screening criteria) live in a local `rental-profile.md`. If it is missing or incomplete, run the first-run setup: ask the setup questions one at a time and record the answers; never guess a missing rule.

## Workflow

- Gather comparables: similar rooms currently listed nearby — same area, furnishing, utilities, bathroom sharing, lease term. Note how many and how close they really are.
- Adjust for differences: ensuite vs shared bath, utilities included, furnished, floor/elevator, laundry, parking, move-in date.
- Recommend an asking rent with negotiation room and, if wanted, a private floor. Show the evidence briefly and say when comparable data is thin.
- Estimate vacancy cost of pricing too high (days empty × daily rent) so the trade-off is concrete. Use tools/rent_math.py when available.
- Never change a live listing's rent from this check alone; that needs approval through the relister.
