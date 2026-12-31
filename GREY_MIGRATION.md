# Grey migration status (source data only)

Target: the 649 original national species and their stock alternate forms, existing move IDs 1–559. No extra species or move IDs. The existing White2Upgrade fork starts with an expanded species/form namespace; this branch does **not** claim the native roster has been reduced or the ROM built.

## Verified changes

- 55 existing species balance records checked; 26 YAML files changed, 36 fields updated, the remaining 29 records already matched.
- 82 existing move records checked; 15 YAML files changed, 16 power/accuracy/PP fields updated, the remaining 67 records already matched.
- All 137 source records verified after editing, including all 157 target field values. No unrelated fields or IDs changed. Read-only regression checker: `python tools/grey_balance_audit.py`.
- No executable/loader, audio, art, original game files, raw ROM, or patch files added or changed.

## Remaining integration requirements

The ordinary data rules in data/Makefile.mk use per-record YAML for personal, evolution, learnset, move, item and encounter data. Existing fork form offsets are not the stock ones (e.g. Pikachu points at 815), and the personal archive generation uses a regional-dex table at index826. Therefore simply deleting files above 649 or overwriting the whole archive would also remove stock alternate forms and break references. A legitimate compatible source build needs to map every stock form explicitly, remove only the extra species and guard every reference, keep regional-dex table semantics, and verify original move IDs remain stable. No form/pokedex/index truncation was attempted.

Existing Grey owner data additionally includes learnsets, evolutions/items, encounters, eggs, event/text scripts, Pokédex areas, shops and approved title assets. These require record-by-record semantic mapping and linked IDs, not a blind archive copy. Fairy conversions, Pixie Plate/Fairy Arceus and existing Judgment, all five stock Key System effects with original earned/sendable receipts, and runtime/learnset fixes remain separate source-level integration work. No city merge and no additional moves. Existing White2Upgrade architecture depends on prepatched executable/loader and does not provide a verified ordinary native source build; do not use that as a shortcut. A complete legitimate native source build and full resource, save, battle/UI and structural regression checks are necessary before calling this a runnable 649-species release.

The private owner migration inventory is held separately from this public source branch. Only plain numeric balance and independent audit logic are included here.
