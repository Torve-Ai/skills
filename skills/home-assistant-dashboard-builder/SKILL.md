---
name: home-assistant-dashboard-builder
description: Build a clear Home Assistant dashboard for phone, tablet or wall display: rooms, scenes, alerts and glanceable status. Use when a smart-home setup works but the dashboard is a cluttered list of entities nobody in the household can use.
---

# Home Assistant Dashboard Builder

Design for the least technical person in the house, at arm's length, half asleep.

## Scope and Inputs

- Home Assistant instance, rooms, key devices and scenes/automations.
- Display targets: phone, wall tablet, TV; who uses each.
- Must-not-miss alerts: leaks, doors, smoke, energy anomalies.

## Workflow

1. **Household tasks first.** List the five things people actually do (lights, climate, locks, media, check doors) and put those first; everything else is a sub-view.
2. **Room-based structure.** One view per room or one overview with room cards; consistent card order and icons so muscle memory forms.
3. **Status at a glance.** Conditional badges for doors/windows open, leak or smoke alerts pinned above the fold, energy and temperature as simple gauges.
4. **Scenes over switches.** Offer named scenes (Movie, Night, Away) instead of twelve toggles; keep individual controls one tap deeper.
5. **Performance and resilience.** Avoid heavy custom cards on wall tablets, cache-friendly images, and a fallback view if an integration is offline.
6. **Test with the household.** Watch a non-technical user complete three tasks unaided; fix every hesitation before adding features.

## Quality Checks / Verification

- Top five household tasks are one tap from the home view.
- Alerts are visible without scrolling on phone and tablet.
- Dashboard loads fast on the oldest display device.
- A non-technical user completes core tasks unaided.

## Common Pitfalls

- Dumping every entity onto one view because it exists.
- Clever custom cards that break on updates.
- Controls with no state feedback, so users tap twice.

## Expected Output

Dashboard YAML/configuration, view structure, and a household test note.

*Informed by trending Home Assistant dashboard skills (Dec 2026); written originally.*
