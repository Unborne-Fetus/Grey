# Grey migration status (source data only)

Target: the 649 original national species and their stock alternate forms, existing move IDs 1–559. No extra species or move IDs. The existing White2Upgrade fork starts with an expanded species/form namespace; this branch does **not** claim the native roster has been reduced or the ROM built.

## Verified changes

- 55 existing species balance records checked; 26 YAML files changed, 36 fields updated, the remaining 29 records already matched.
- 82 existing move records checked; 15 YAML files changed, 16 power/accuracy/PP fields updated, the remaining 67 records already matched.
- All 137 source records verified after editing, including all 157 target field values. No unrelated fields or IDs changed. Read-only regression checker: `python tools/grey_balance_audit.py`.
- No executable/loader, audio, art, original game files, raw ROM, or patch files added or changed.

## Remaining integration requirements

The ordinary data rules in data/Makefile.mk use per-record YAML for personal, evolution, learnset, move, item and encounter data. Existing fork form offsets are not the stock ones (e.g. Pikachu points at 815), and the personal archive generation uses a regional-dex table at index826. Therefore simply deleting files above 649 or overwriting the whole archive would also remove stock alternate forms and break references. A legitimate compatible source build needs to map every stock form explicitly, remove only the extra species and guard every reference, keep regional-dex table semantics, and verify original move IDs remain stable. No form/pokedex/index truncation was attempted.

Existing Grey owner data additionally includes learnsets, evolutions/items, encounters, eggs, event/text scripts, Pokédex areas, shops and approved title assets. These require record-by-record semantic mapping and linked IDs, not a blind archive copy. Fairy conversions, Pixie Plate/Fairy Arceus and existing Judgment, the alternate Black City key only, preserving original stock keys and receipts, and runtime/learnset fixes remain separate source-level integration work. No city merge and no additional moves. Existing White2Upgrade architecture depends on prepatched executable/loader and does not provide a verified ordinary native source build; do not use that as a shortcut. A complete legitimate native source build and full resource, save, battle/UI and structural regression checks are necessary before calling this a runnable 649-species release.

The private owner migration inventory is held separately from this public source branch. Only plain numeric balance and independent audit logic are included here.

## Follow-on verified data changes

- All 135 encounter YAML tables now exactly match the previous Grey ordinary encounter data: 174 seasonal containers, 9,744 slots, all rates/forms/levels. Restored 12 original Route 6 grass slots replacing Xerneas, including Plusle and three missing seasons. No wild encounter species beyond 649. 
- Eevee's eighth evolution slot no longer points to Sylveon; the seven original routes are unchanged.
- Audited all 649 existing-species level-up YAMLs; removed 195 inherited move references above existing ID559 from 142 files, preserving every other move and level. All edited records read back exactly. The inherited extra move definitions and other distribution sources are not claimed removed.
- All 22 previously planned existing-species Fairy conversions and three existing moves already match the symbolic Fairy type in this fork. This fork uses Fairy enum17; the previous alternate source approach used Fairy18 to preserve the stock typeless slot. Do not copy numeric type IDs blindly.

## Owner-local title stage and Black City key scope

The title resources are not in the fork's ordinary data-archive target list. Run `python tools/grey_title_stage.py --source-romfs <approved-owner-title-romfs> --destination-romfs <local-clean-romfs>` to verify both title archives; `--apply` replaces only exact clean-compatible archives outside Git, with checked hashes. No native playback result.

The previously staged early four-key event is withdrawn. Latest scope is only the alternate Black City key, with all other original stock keys unchanged. The ordinary retail command 0x02B0 with city argument2 grants the local sendable key, but the stock Key System receipt handler explicitly skips enabling the alternate city. No ordinary field-script command for enabling the received city key has been verified. The previous four-key r17 candidate is superseded; use the unmodified r16 native checkpoint instead. Do not use executable patches or injectors to force the alternate city. No native build or playback claimed.

## Latest ordinary data migration and scope audit

- Existing moves only: 2,052 approved additional level-up rows migrated across 373 existing-species YAMLs, 2 exact rows already present, 3 same moves at other existing levels retained, 77 deferred to preserve the safe existing 25-row-plus-sentinel capacity. Three deferred moves also have owner-r16 egg paths. Every prior fork existing-ID row retained. No new IDs, no forced engine expansion.
- Solo trade/evolution: 22 exact additional item-use paths across 21 evolution YAMLs, preserving all original trade paths. All 43 approved data fields in 13 item YAMLs migrated, including Link Cord slot113 and held evolution items.
- Actual ordinary source audits after migration: 135 encounter files/174 seasonal containers/9,744 slots, all byte-level field equivalents match owner r16, no extra species. All 814 trainer YAMLs/1,809 party slots/2,400 explicit move tokens: no extra species, moves or forms outside original stock counts. All 649 evolution YAMLs/5,192 slots: no target beyond649. All 649 old species and 24 relocated original alternate-form learnset/evolution sources checked: no move above559 or evolution target above649. All 649 personal form counts checked, no stock form count loss or overlapping form pointers, but inherited 55 extra non-Arceus form definitions across 48 old species remain in framework; no wild/trainer source reachability for them established.
- All 25 approved symbolic Fairy conversions already match source defaults; native runtime remains unverified. All six approved existing TM compatibility changes are now resolved: one already exact, five individual bits migrated after unique cross-species signature matching (649/649 for Flash, Dream Eater and Swords Dance; 648/649 for Thunder Wave, inherited Tynamo enablement preserved). Exact native delta and every unrelated fork bit retained. `docs/grey_tm_compatibility_audit.json` records proof; no native runtime claim.
- `python tools/grey_scope_audit.py` is a read-only scope regression checker for ordinary source files, not proof of engine runtime. Actual source was separately checked via indexed complete file reads; checker positive/negative synthetic fixtures pass.
- `python tools/grey_solo_data_stage.py --owner-r16-romfs <owner-r16-romfs> --destination-romfs <clean-local-romfs> --stage-dir <empty-non-Git-folder>` optionally stages nine exact owner-local ordinary data archives, 216 changed members: original solo scripts/text, eggs, NPC data, dex areas, Hidden Grotto, and marts. All exact owner-r16/clean preconditions checked, conflict refuses all stage output. Existing stock keys only, no withdrawn key event. Exact stage/idempotence tests passed with owner data. No assets included in the public repository.

Runtime / 649 ceiling still unresolved: upstream `src/Expansion_LimitAdjust.s` declares 721 species, regional count302 and regional table index826. It is part of the executable injection path, not ordinary source data. No executable changes, no full native build, no stock form deletion or renumbering. The private native r16 checkpoint remains unchanged and separately verified. All new-key experiments other than the desired alternate City effect are withdrawn.

## Deferred level-up disposition and Pokédex metadata

All 45 affected species have exactly 25 existing level-up entries plus sentinel. The 77 deferred direct rows are resolved as 42 existing pre-evolution routes, 3 owner-r16 egg alternatives requiring the owner-local archive stage, and 32 omitted direct rows to preserve capacity. None can be directly added without deleting an existing row or changing the engine capacity. `docs/grey_deferred_learnsets.json` records exact per-row alternatives and 82 exact readback checks. No new species or moves are added. Ordinary regional-dex metadata maps 301 unique original species to numbers 0–300 (Victini 0); all 650–721 entries are unlisted sentinel 999. The separately hard-coded National Dex ceiling remains 721 in the inherited executable path, not an ordinary editable metadata field.
