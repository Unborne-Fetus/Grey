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

## Follow-on verified data changes

- All 135 encounter YAML tables now exactly match the previous Grey ordinary encounter data: 174 seasonal containers, 9,744 slots, all rates/forms/levels. Restored 12 original Route 6 grass slots replacing Xerneas, including Plusle and three missing seasons. No wild encounter species beyond 649. 
- Eevee's eighth evolution slot no longer points to Sylveon; the seven original routes are unchanged.
- Audited all 649 existing-species level-up YAMLs; removed 195 inherited move references above existing ID559 from 142 files, preserving every other move and level. All edited records read back exactly. The inherited extra move definitions and other distribution sources are not claimed removed.
- All 22 previously planned existing-species Fairy conversions and three existing moves already match the symbolic Fairy type in this fork. This fork uses Fairy enum17; the previous alternate source approach used Fairy18 to preserve the stock typeless slot. Do not copy numeric type IDs blindly.

## Owner-local title and early Key Bearer data stages

The title and script resources are not in the fork's normal data-archive target list. **These tools operate on private, extracted ordinary ROMFS data only, not on executable code or a ROM file.** No copyrighted archives or art are shipped in this repository.

- Run `python tools/grey_title_stage.py --source-romfs <approved-owner-title-romfs> --destination-romfs <local-clean-romfs>` to verify both title archives. Supply `--apply` only to replace the exact clean-compatible title archives outside a Git checkout; idempotent and hash-checked. No native playback result.
- Run `python tools/grey_key_bearer_stage.py --source-romfs <owner-r16-romfs> --stage-dir <empty-local-folder-outside-Git>` with ndspy installed. Existing Aspertia Pokemon Center advice NPC, after original advice, offers four settings once. Save before accepting; after grant, save and reboot to Unova Link. Difficulty and Regi keys use original stock script command 688 with legal IDs 0,1,3,4; original city key command cannot enable the opposite city, so it is not offered. The original NPC advice, stock key receipts, all other script/text members and existing selections remain intact. Four isolated VM cases verified, not gameplay.

A native build still requires a legitimate full source linkage. Fork Key System initialization source paths are absent and known key symbols exist only in a map; all-five pre-title availability cannot be claimed. The optional early four-key event above is the supported ordinary data alternative. No executable/injector build or source protection change has been made. 
