# Black City key feasibility — ordinary field data only

Owner scope: enable only the alternate Black City key in White 2; preserve the stock other keys, city selection menu, receipts, normal difficulty and Regi configuration. No city merger or custom keys.

The [original White 2 manual](https://csassets.nintendo.com/noaext/image/private/t_KA_PDF/DS_pokemon_white_2) documents the stock transfer mechanism and city switching. The retail field command identified as 688 (0x02B0), with city key argument 2, runs the local acquisition callback; prior source/stock script checks established that it does not enable the received alternate city.

A further independent avenue was assessed: the Black Tower/White Treehollow plugin 9 in overlay61. The [pinned command table](https://github.com/fuddlesworth/pokebw2/blob/0d9be105b563c48dbff260a1e8d2e127f91ae35b/tools/script/field_commands.json) lists 31 commands for zones 478–487 and 492–493. The two likely operations are:

- 1019 SetProgress: the [facility command](https://github.com/fuddlesworth/pokebw2/blob/0d9be105b563c48dbff260a1e8d2e127f91ae35b/src/field/script_facility/script_facility_script_command_black_tower.c) obtains the currently selected city and updates its tower progress. The [save implementation](https://github.com/fuddlesworth/pokebw2/blob/0d9be105b563c48dbff260a1e8d2e127f91ae35b/src/system/save_data/save_data_key_data.c) writes one of two progress fields only; it does not grant/enable any key or change selected city.
- 1023 GetVersion: returns the current dungeon's version, not a setter. Room/floor commands control the existing infinity dungeon; other setters affect trainer completion, challenge state and money. None supplies a city-key receipt.

All 16 plugin command name tables were checked for alternate key/city/forest/version methods; only the dungeon version getter was identified. This does not prove every unnamed command's implementation, but there is no verified ordinary data/script route here. Do not guess flags, mark progress as earned, alter existing city map transitions, or fabricate key receipt. The expected implementation remains the owner-tested city-only legitimate source-level grant and supported full engine build, neither available through the fork's ordinary data archive compiler. Native r16 is unchanged, and the withdrawn r17 multi-key grant is not a release.
