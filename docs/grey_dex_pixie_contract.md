# Origin Grey : independent National Dex / Pixie integration contract

This is original standalone C source and a host regression, **not a native engine installer**. It does not change the fork's build paths, executable, ROM, save data, or game assets.

## National Dex

Pin the ordinary source build to the original species namespace 1–649, while retaining separate internal resource indices for eggs, alternate forms, and existing Pokéstar assets. Do not lower physical archive counts or delete relocated original form rows. The stock source already distinguishes these domains:

- [Pokédex search engine](https://github.com/fuddlesworth/pokebw2/blob/0d9be105b563c48dbff260a1e8d2e127f91ae35b/src/app/pokedex/pokedex_search_engine.c): the National list contains 649 entries; packed entry uses 10 low bits for base species and 6 high bits for form. Every loaded ordering and filter should be bounded by base species, not by physical personal/graphics file number. Filter capacity must be checked before writing. Regional metadata already excludes all 72 inherited extra species.
- [Pokédex save](https://github.com/fuddlesworth/pokebw2/blob/0d9be105b563c48dbff260a1e8d2e127f91ae35b/src/system/save_data/save_data_pokedex.c): caught/seen count through Genesect649; 636 for stock completion because 13 mythicals are optional. Maintain that stock criterion, never count 650+ or alternate physical record IDs. This does not change mythical availability.
- [Personal resolution](https://github.com/fuddlesworth/pokebw2/blob/0d9be105b563c48dbff260a1e8d2e127f91ae35b/src/pml/pml_pokemon_personal.c): form personal file is recorded separately in metadata. All 14 original alternate-record families' known stock and relocated fork addresses are tested. No bound of 649 is applied to the resolved archive index.
- The stock form count remains valid for all species, except the separately approved Fairy form of Arceus (compact form17 / 18 total forms). Do not enable inherited Mega/primal forms via the domain guard.

For the inherited fork, the separate National search/list bounds are in its executable patch path. The contract is not inserted there. Full legitimate source linkage is required before it affects the actual game.

## Fairy, Pixie Plate, Judgment

The inherited fork has 18 typed values, with Fairy17. The owner's complete separate core preserves stock typeless17 and uses Fairy18; approved Arceus compact form remains17. The translation API only maps 17 from an explicitly typed fork record to Fairy18. Stock raw17 remains typeless; never translate raw IDs from ambiguous contexts. The 18x18 chart is expanded with neutral typeless row/column only in the explicit owner domain.

Item slot639 is the next unused ID in both clean retail and fork; Linking Cord stays113 and Prism Scale stays537. The earlier owner source kit's proposed hold-effect147 is **not a free dedicated effect**. Exact native retail item archive and all 639 fork item records independently show 27 existing items (IDs538–564, including Eviolite, Float Stone, Air Balloon and all original Gems) use 147. The private kit's battle event table is item-ID dispatched, so collision does not establish those items are broken; however all shared-effect consumers must be audited before treating 147 as a common generic tag. Do not silently declare it Fairy-specific or replace any existing dispatch.

The contract rejects a claimed dedicated effect that is already occupied or absent from the linked table, or has no registered handler. Test effect148 is purely synthetic, not a claimed available native ID. A future legitimate full source build may select either a genuinely unused, registered dedicated effect or a proven shared generic tag with exact item-ID-specific handling and no conflicting generic consumers. Keep effect147 and all 27 stock items intact.

Existing Judgment stays move449, Normal fallback and old plate mapping, with matching battler and usable-held-item gates; Pixie item639 resolves to owner raw Fairy18, separate compact Arceus form17. The independently tested owner native-source callback uses the existing move event, not a new move. Old source kit shop labels must be reconciled to current owner item IDs before integration.

## Reproduce

```sh
cc -std=c99 -Wall -Wextra -Werror -fsanitize=address,undefined -O1 \
  tools/grey_dex_pixie_contract.c tools/grey_dex_pixie_contract_test.c -o grey_contract_test
./grey_contract_test
```

Actual host run: **853,286 assertions passed**, with ASan and UBSan active (leak detector disabled because the sandbox cannot support it; the module allocates no memory). Exhaustive 16-bit packed search entry and item IDs, 4 Judgment gate combinations, stock 636/649 counting, invalid and relocated form IDs, typed/typeless domains, chart mapping and occupied/unlinked effect rejection. The code is standalone: the full game build, resource linkage, actual battle and Pokédex runtime, and save compatibility remain unverified.
