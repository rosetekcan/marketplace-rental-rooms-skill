# Facebook Marketplace rental rooms skill

An approval-first, fair-housing-compliant AI skill for advertising rental rooms on Facebook Marketplace: room listings written from real photos, rents checked against comparable rooms, tenant enquiries and rent negotiation drafted for the landlord's approval, tour scheduling with Monday entry and team assignment, listing renewal, cross-posting drafts, and enquiry/letting tracking.

## Safety rules built in

- Nothing is sent to a prospective tenant and no listing is published, edited, or deleted without the landlord approving the exact text or change.
- A private minimum (floor) rent per room is never crossed and never revealed to enquirers.
- Fair housing always: listings and screening describe the room and lawful criteria only, applied the same way to everyone.
- No exact unit address up front and no payments or bank details through chat; money follows the normal leasing process.
- One account on its own device/profile, a few listings a day, each room with its own real photos and wording — no bulk identical listings that get accounts locked.

## Install

Copy `skills/facebook-marketplace-rental-rooms/` into your assistant's custom skills folder (for Muse: `~/workspace/custom-skills/facebook_marketplace_rental_rooms/`, keeping `SKILL.md` and `skill.yaml`), then start a new chat and ask it to write a room listing or review tenant enquiries.

Your private rental rules (rooms, floor rents, deposit, viewing windows, application criteria) belong in a local `rental-profile.md` next to the skill. It is git-ignored here on purpose — never commit it.

## License

MIT — see [LICENSE](LICENSE).
