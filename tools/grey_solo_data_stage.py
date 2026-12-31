#!/usr/bin/env python3
"""Read-only check or private staging of verified owner r16 ordinary ROMFS data.
Requires local ndspy; no build, executable modification, game download or public assets.
"""
from pathlib import Path
import argparse
import hashlib
import json
from ndspy.narc import NARC

ARCHIVES = [
  {
    "path": "a/0/0/2",
    "clean_sha": "7510c6af4588f5f02491fd1e9b9180acf95f30d869b240953fda8f0e0e873953",
    "target_sha": "0a8c442fb7881ab3078d7088b0e6270764d9e04b8bf354a97d493a51879350c8",
    "count": 495,
    "changed": [
      {
        "id": 63,
        "clean_sha": "fc5ee410934f66a94ac8dc1c1f0d59713ddb295dc355b1cfbd915a589eec3781",
        "target_sha": "4d1fa79843fa020a49f0bad7250e0d8420c0f697f994777f83aea344cfb79645"
      },
      {
        "id": 64,
        "clean_sha": "5fe582ad075ba3179c6c5a2540cd2b1e3b2f1f03eabd65d358f2385abe856205",
        "target_sha": "0440fc95d0bfbb8a2389dfcb85b212f1b8b664ce7c484eeb488bca83c4f865f5"
      },
      {
        "id": 481,
        "clean_sha": "f737cd4e0859c7868f024ca1ee34773e375a2611214cd794baeb72ce868a9c02",
        "target_sha": "94386373170561b6ea88deb4d0289c13d2412c0d89449a2f20e44178e6811ab6"
      },
      {
        "id": 482,
        "clean_sha": "763c10e6f7bc485e22d8bbc246942ee5dd07b8b533403cdb4e0e1570fef75c0a",
        "target_sha": "d99314a8be62de965111462c88bf39c967460f9c7d9cd285a442ae249696ae39"
      }
    ]
  },
  {
    "path": "a/0/0/3",
    "clean_sha": "3de1f56213758006131091bd76d0aefafc18c762cb1c1c0de1ff7a2cbeedc0ed",
    "target_sha": "9b11abf02b2b05cc19460bf3332bc34a589f3cddf88c52a541ad55c8f1c93d68",
    "count": 676,
    "changed": [
      {
        "id": 23,
        "clean_sha": "a7f75260fa14fc7f119f22708b1599e6ad14fda8f5074ec7d44bdc8ecabf6692",
        "target_sha": "e428d5a403e8508c7d9208e734875a96a8ee16c110a03dd792af8b416307c2a2"
      },
      {
        "id": 300,
        "clean_sha": "f8e787b8d9aa8c2935b2c0e1464f8d04faf41c1397e09cae85bab36fd3270cce",
        "target_sha": "fa4a813914e0a774c04c955cdb7c43c997d8685a7cf14c023f8ec3ad6a7cac91"
      },
      {
        "id": 670,
        "clean_sha": "7c09c6823cbe6b903e18a8bc42f4e36bc73878ec50ec88b285a3fa2ac47b8fd6",
        "target_sha": "319318d25cb99e03be4e429facc8a401470fcaa9fc9e7528e0d9615ab63cf9a5"
      }
    ]
  },
  {
    "path": "a/0/5/6",
    "clean_sha": "059f51ebca903e73a6c2d3251dde1bd83c3bbc0f590d3ce1b9533f0156abe024",
    "target_sha": "cc66bba9d15d9e4c88a9f8efb51b88f35d2f482f3d0fdb0eb7307ed1b3488e59",
    "count": 1289,
    "changed": [
      {
        "id": 34,
        "clean_sha": "dfb5fbdf2ed6a6a884450f813a125d847083a45c3efdfdc3f82471a663094b8b",
        "target_sha": "45f1fe255078a9eb82b397bb1a32567f083dd68eeca26ad5132140c01ebfb5cb"
      },
      {
        "id": 38,
        "clean_sha": "f511b6f6cfdbf028348be3bddea9cfca5dccf74d68be9b40be95215a934a99e4",
        "target_sha": "ec46d46ad9a5166e135967787684dd239feb0310c84bf37e4621adbd39c688fc"
      },
      {
        "id": 106,
        "clean_sha": "e2ec503d9dd11f3d2d1c4dab0782196e10e2bb4f5418b0239c4a92846124696f",
        "target_sha": "283acaf3092ea5d207d1dab7ea8332f8fe6050e698862ef87dc369d8443d3d5a"
      },
      {
        "id": 304,
        "clean_sha": "c9034f3c72d8c21037cc38d9fc0b50b5524221e4e00c76a06a2629e3d588d3a2",
        "target_sha": "df5a6c1bc9a962aaf64bf916dd829457dead80edcdffb0f73c116fc42d961ffb"
      },
      {
        "id": 404,
        "clean_sha": "d7b0b9e27a500a762652c88e336b74a9ef7045239ce238a8d48d23062722060e",
        "target_sha": "fe2452ca766953fdb5090fb71ad8418756416c9b8055a6842d09a8c5325c1096"
      },
      {
        "id": 426,
        "clean_sha": "823cc9051142a3c8dd8ec0fc0fdfc964e3fa508bcc7fa574fa25d092ec68add7",
        "target_sha": "2d424c92a40d478684bcdf0afc2e6769b1d91de450d5f11be5c95c3c42231d43"
      },
      {
        "id": 470,
        "clean_sha": "17f8eb1b78d6724fbfacc2260002aecb59a790dbbc57c026a633ea8cc6bec1d1",
        "target_sha": "85e59c9ca6b4fd3420be108a256d699059a157e2600da848f48d5cc1b3acd4ee"
      },
      {
        "id": 476,
        "clean_sha": "0b805e66bf48b3eff4cbcd99aac2d9dfd389ecc841d835f7c39c49a0aebaa9ab",
        "target_sha": "ec2040ea9b8a9408e22658a1422d56688554124af976a34349b79d4e3a241322"
      },
      {
        "id": 478,
        "clean_sha": "e89d5b72587d09a5ee9ec20d81c9afdd363f6ae909e1c37fe6fabe9d3610dc6d",
        "target_sha": "ee409897a02260bd0b6ee278d10306b3fc0f3dbb2865e02ae3ab945f0d5638aa"
      },
      {
        "id": 480,
        "clean_sha": "cecfba714af47d315a52c4926a566afb611e0e7f711a429964169173bb3c2d0c",
        "target_sha": "a3f61bcfd1153076df77311990296c9e9c28834202cb47114b3b99e2085210a3"
      },
      {
        "id": 690,
        "clean_sha": "b4fe86e25f0b6e133c8d90dcec24aa74ef55239dd50ae01366755fe050ccac92",
        "target_sha": "9a951e267cc78c29ea7060cdc9086fdf36bdcadf8371d1c38d17361c006200e6"
      },
      {
        "id": 700,
        "clean_sha": "c23d884226dfef39bdf0c65ba46e3f275daaffc0c486cb288650fe4195981bc0",
        "target_sha": "43270f5e1cf625dcff96eed4369eb22285e852b7456b201431cceec0b0107887"
      },
      {
        "id": 740,
        "clean_sha": "98a6f731089e8921c58d4dfe8b772cb44e1e9f631bc272038d25847214f5fea9",
        "target_sha": "6f057d3da4291487b64b8eba489c8c0de36ad474260623dd5cd7f2dbecf38acb"
      },
      {
        "id": 742,
        "clean_sha": "729af26cda95919b06b86b5ba14494c021e5196f681eef1f97ce2ad4426f4542",
        "target_sha": "3d274d6df62d2a98f65b1b2f13c4d8323972611a3313ed5db7f842dda02e27d4"
      },
      {
        "id": 752,
        "clean_sha": "d56e4b0fb16c253cc362819c72c60d4c0d470847e61c3720499d7eeaa696cfdd",
        "target_sha": "3f98b7a07dfd55b5eabe571f06c7a74c7bb9c417ef8f582a81ea493d21745ae3"
      },
      {
        "id": 792,
        "clean_sha": "800d566ebd085ac17e7922b9fe7c83cd6cc5da69959bfd694494a3f691b0798f",
        "target_sha": "7ccbf37795379bc4c935dc7b2ce287ffb6e3c0a64d1b49dc0de0d154df80a829"
      },
      {
        "id": 848,
        "clean_sha": "288a9f28cdaa6449ea289502109340bf036ed7ab17cd0c432f2470487fdab762",
        "target_sha": "3e3b1b46b64d09fb84501943d15d01ed65538a51362aee54bf91c8fe37b800fa"
      },
      {
        "id": 880,
        "clean_sha": "238981f8562ea06706ed3d4facaad40308903d6f44d28f51a8b73ad0ad0d207c",
        "target_sha": "f3aa7ea9d342da81d9d590203063797bdb363b17a781ec721d3e6f670a66a8d1"
      },
      {
        "id": 996,
        "clean_sha": "f8c3de42535d391d440cd8e1435e51190b313741682b3b6f48b32a81e05d94ab",
        "target_sha": "4f164e0da0ef1e0ad103f1dd480b6888f1472ca55f3f6d47a0e9e583ce61e9ab"
      },
      {
        "id": 998,
        "clean_sha": "5663fec3b9bf0b54152daf137044288f40f78d611a8f76cc8c324f42f442d042",
        "target_sha": "622957477d7b92272a656cd95a43480519a2eceee15db785be2e25d94d764ebd"
      },
      {
        "id": 1056,
        "clean_sha": "50e383ba92d78978f88ea46bf15c5fdff80ba354c6d6b0c8c385cde8fa6add70",
        "target_sha": "8ba03940de113b56f23b248d606b37b548afa4b145b96b009422e97646ebbf2a"
      },
      {
        "id": 1058,
        "clean_sha": "1fc9223fc4b617133e05397e042e9adfee9afe39407f97f2a1afb54b42b8f812",
        "target_sha": "93ca38a5a0faf035c6977f9bb3dd3325282f7b8333062796b4d39f3d9190fb55"
      },
      {
        "id": 1102,
        "clean_sha": "80541aedaa8a707607641d3d039d6cec014a71b57069f92abc37afdd601341af",
        "target_sha": "628a55ddda147a5a843f2b062f57e0e93a1fbd6df34459abdf4c04d4c951dc38"
      },
      {
        "id": 1222,
        "clean_sha": "706bc57a6247a58a52bde67ebfd44d4eafdf16ac76da65854606de5d170ba731",
        "target_sha": "e00ae04538337b0f7cc71615422e617740dff481f85800054387d932f6983e43"
      },
      {
        "id": 1228,
        "clean_sha": "eb2fb410d7fd974e30ec1d0e0e1f09b4a0cddc07cf8240c6fb409fab0147c0fc",
        "target_sha": "41c09845d49f62b97881a016a8581f1edb00268c8424339cbd12f369ed8704e0"
      },
      {
        "id": 1281,
        "clean_sha": "e7f6dfd5af7939da17d8104fa80cc5fef0effc6f14ad18f240ce2b83501d1016",
        "target_sha": "11b01c84919ba74ad8f212ec102860b345cdf4c8491d314c08f0b570cdade4de"
      }
    ]
  },
  {
    "path": "a/1/2/4",
    "clean_sha": "a84ea85d18523baccf853a48b3ef58373390da10c9b46ee629aedcf475d0cc93",
    "target_sha": "babfa9936a020e2f3192b1a6fd9b044bd6d0e2d3470c3ac3e627e14ed637d357",
    "count": 650,
    "changed": [
      {
        "id": 1,
        "clean_sha": "7c1b9b3520758ea6664990221f7557b1995d18dfe460da727bf84f939eaea894",
        "target_sha": "f04ce5f3cd83631bca0e067a21e924a357633adf6844828186e67065b2c2c66e"
      },
      {
        "id": 4,
        "clean_sha": "ea983acd09855f9949202cd7d02d6c6f6eebdfc3349942302821efd8f451b436",
        "target_sha": "0e59dd2ed9c94d01554e66b82d94c523cf798d71dfd54e9105cb97b0a47335f3"
      },
      {
        "id": 19,
        "clean_sha": "c7c41ae2998c28a8f189b6268dc09b572c18d088057dc4a088fdf5cdac98e1f5",
        "target_sha": "1f09da2b7425eb2296314db6a5deae0b91db487c3ac0bd84dc461b51a6ca7f6c"
      },
      {
        "id": 21,
        "clean_sha": "581e784f89b71455d0f10b9b348d3d75683d49d61264f6ed4e5b4f8109cf316e",
        "target_sha": "21513f5f4619559ee19f8ef688ba09cb9a9eb38c5d8d0282df8b54763701d7c0"
      },
      {
        "id": 27,
        "clean_sha": "70c4b10f0cbe9113acbb08884eb203b2e5c194557e72641f707b69e76a0772bf",
        "target_sha": "9309bc0fa9ffa52eda1003ee7dcb463d34eaf4c91e49c407b973ee12ef18d3a1"
      },
      {
        "id": 37,
        "clean_sha": "22710d08b9bd55cc14ab02e5b98dcba950850e6ead25edd8b8b70a3ba9832408",
        "target_sha": "1ecc78460d5ffd9ae5e3cbc90c8e1f22c40b713f492b0a0a264df761e117ede9"
      },
      {
        "id": 43,
        "clean_sha": "912a23cfcece8f58db6028ff5ae1cde477fe4618ee7c641aa012dde96d8142db",
        "target_sha": "04327d75619a254e0a7cb38534e22777adde6eac09a69d99cd58778ff69cc9c1"
      },
      {
        "id": 46,
        "clean_sha": "1bb275be1688bb95dc3f3ebc0254754fe278b4f81a6194a5b4bd5ad172b2a1a0",
        "target_sha": "4ef022a40dddfb5d3c687db9a5cf338609eb775e3ec08799513503f66d9bc3ca"
      },
      {
        "id": 50,
        "clean_sha": "544c658e0b8265e290405be7924c17a6159486f9ecc2e76f6f7123a0d51f4c4c",
        "target_sha": "4ed55b459f683c46b472f49532243ba93a0ad1c5eb7e19f988148ba63e321876"
      },
      {
        "id": 52,
        "clean_sha": "836b85cbf0795d11f25314376f5cf93d044716035a746cc0a0d9e9ede873990f",
        "target_sha": "960f31280f6ae080e05aeca1819c993a5992d2669119d0885447707924393500"
      },
      {
        "id": 54,
        "clean_sha": "1e79f2e7f2c70703d88b6ea691ca6772bcfd8d91f9c4239a58f303d0e7a1dfe1",
        "target_sha": "09e74bdb6098fb602d28024ea79e65165aff0ac18b58869f54098bb792e9e0ff"
      },
      {
        "id": 56,
        "clean_sha": "f1ad28c11427e21b9375fbfaf5bcb74c2df402acb8a553914a07c919c8c0028b",
        "target_sha": "9af513f59833c4eebaf8d3795d9017261168a6e90004f3e653ffaa060bc9e063"
      },
      {
        "id": 58,
        "clean_sha": "ae43d6a4712899722af6de4c9bcf33afbaf41c4ff10fa01c2fc3782da4a2227b",
        "target_sha": "03734f29792de7e2e7e1ac6b607fd6c62b823ce44a985a248983f7a4ed6ad8ee"
      },
      {
        "id": 66,
        "clean_sha": "9e13f60340bbf8b864fb947f923a4bac6018bede01382480610ad8a310e395d9",
        "target_sha": "9c910ac2fe30ca419f27d2711fcfadbc4bb064a5b37ad3db8929ea90e913b607"
      },
      {
        "id": 69,
        "clean_sha": "1b1ba74c4c74a2932828b45acc952e7dbccec09b474bd72d3da9f6b14cbea1cc",
        "target_sha": "72b1e9c70ff8b683d4a65351895fabd5efcb015f599e8491ff667c3c23aa903a"
      },
      {
        "id": 72,
        "clean_sha": "3adb84352fc538c6eb6f90b27e9a52bf8f4071cc0a9b91ea1ddfe8cab6e52738",
        "target_sha": "853a5b30c38e3300876b818d2d49017f92f06bfeaad8073dba982fb3f946d764"
      },
      {
        "id": 74,
        "clean_sha": "2e93ea886dd4fdb2d7aad7530d9a00a5adfe59c4ecb3fa86835efb775d887452",
        "target_sha": "8e1491969f7226b77f154fc109bb6bfe9d8a6f3aad82eb02fced3a035448bc35"
      },
      {
        "id": 79,
        "clean_sha": "804ad9f6f1057e09cfd222b81b7a56eadbabc339aa7e1b127d4f8f542eb6124a",
        "target_sha": "ac757a669e57e4e96f239d23f3ce3002256e5862ab37db4c8433e8ba4755ac9e"
      },
      {
        "id": 88,
        "clean_sha": "062717ca12666a00b87191aa87a7cf68d91b38745db4ff297a8e7d9457049df9",
        "target_sha": "6bbbecb9c09d2bd37918acd80114db9818fb892c31222ffe4923d89e01f42f79"
      },
      {
        "id": 92,
        "clean_sha": "5c9df684881d6b0b328bd209a1ed6abc9898e98ca2db3ee11f2b248a7969b9d1",
        "target_sha": "233b56f46d010840da1bf8df648c8313b7ae7660dfdcded22ffddbe6861540c5"
      },
      {
        "id": 95,
        "clean_sha": "3ab4e385bd82de2352ca0ae9304d76c296a4a2c38b6ce2eec85ae1aa279bd395",
        "target_sha": "625ca2b740acacb9d040da18e5660510d6a09d805f3a18dfad272d1b12bec57d"
      },
      {
        "id": 96,
        "clean_sha": "b39c4ea335ffbdd4e3ca615f7ddb817e58277d35774b47c4056fea717420db4c",
        "target_sha": "f77ca88ea68989c716b4878e443436330cc747b7269c026d7d762df6f0b064a9"
      },
      {
        "id": 98,
        "clean_sha": "6cae723909cbc5809153da248ecc8df120ab25d805fd5addc202ae9fdb54ef1e",
        "target_sha": "eac0a5e2939e36cc8606889aa4c89eefd695af727bc1855cb27cd93721b53973"
      },
      {
        "id": 102,
        "clean_sha": "b73e0a30d297cbc0cf886725852d1094e1cc93f24a9b1d569048e23788f28e91",
        "target_sha": "a6c9339912c2e9e55132540cbe3ab251895d2bdc55f206b7f2450af960113d8e"
      },
      {
        "id": 104,
        "clean_sha": "d4a5ca236c77b17fc1e3258d1fad1e5b317ef7eb254df546bf66cfd4dc46b03e",
        "target_sha": "e9e3b357a64fe6cdc045cded0eee05233b56b631f6479889c91806f50c3434ef"
      },
      {
        "id": 108,
        "clean_sha": "2703a9ccaab2dcb93f52468c84797d74577457fdf219459f0a7e709e17e9fa8d",
        "target_sha": "c4766329777509227e96a3ef563c0e1b1d223e88bfd97ce61af6de6e22907a40"
      },
      {
        "id": 109,
        "clean_sha": "b12edeb4d5aa2dd3d466739425ecf7bae08da21e22df2d110fcdcdbba23c96be",
        "target_sha": "78d74a433cda0812a38fa2004fc47aef4850787646b961d624ff3f6fa8031aad"
      },
      {
        "id": 111,
        "clean_sha": "232126b835fba23526acbb10254b43a4accaa8dd9c9939bfa5b1c7f9006834c8",
        "target_sha": "b949e567ff421b5a09f7c41ea4b0b7324545e38524f784aab58710754088fc98"
      },
      {
        "id": 113,
        "clean_sha": "814331737d836a2bc0255456453c17007680ff04c01d64f8d50db90c2c7ad269",
        "target_sha": "bf37a980fce1aa37675d311f0418978df1311372ad29639bc8746d98d4b9cf21"
      },
      {
        "id": 114,
        "clean_sha": "9ae789b0f50c504bc860324ff7eb124cc3162b634b255a96ef3b50b26916620a",
        "target_sha": "ceb0bd44c999be215ce81d35f68af4e46407ce9e2538b61eb2ae549fe6d7160f"
      },
      {
        "id": 115,
        "clean_sha": "bdaa58020bcdceb90264446282251ad576e2adfb1943da4e019f336433e21708",
        "target_sha": "5340456948b46022aab8e9631ca573c8c45a541c8b9a3ec4ddbb85c3716525ba"
      },
      {
        "id": 122,
        "clean_sha": "7641105dd9a63d9b96f5ad1fb0d11a24f8f985378f36be87210a4b74345d33ad",
        "target_sha": "8cd5ed27d4b1460b3d46ea4a9356672e1977247fabc93b8bf2ea0a3139b65e4e"
      },
      {
        "id": 123,
        "clean_sha": "cd399efaf7fd0f27870b0f1b806747c1af8939a3ce7265376badf9030f95862e",
        "target_sha": "56427be2b7b6b156ebd3b82a9818d24d9edb110454b24c93948b1394ca312f68"
      },
      {
        "id": 127,
        "clean_sha": "5d448397286592a3fda19d5619655081ed3c14a8442f1ac07340a47a11d815a8",
        "target_sha": "0bd10f22d762f52c52d27920166b9b35bdb5bc604155d79fa73baddab077ba57"
      },
      {
        "id": 131,
        "clean_sha": "67094c6753d4e61b4f26dfc4c24c0c86c8f71a75fe4be7cba4075ebfd3c5eb36",
        "target_sha": "b50c6fe610b7b96e97a4bbe6aba6b615dd336095cc570fcebdcfce018b1c2abe"
      },
      {
        "id": 138,
        "clean_sha": "4f96437c8167e0a9b9982d1c898e7ad3e8232b4d089d1f1a3d687b24cedfa161",
        "target_sha": "d126d2576e88175456e9b9cc8dab389887606b8f45e8ece3ed08a8ee5ac955a7"
      },
      {
        "id": 140,
        "clean_sha": "c871704e0d4d25de07c635825ee5fca4753e61c57208a25ff04b5d7920fb5f37",
        "target_sha": "c1124d7fba580a1cfdc8d7a76368feeb71de3cb64fb36559fac869158a517ad0"
      },
      {
        "id": 143,
        "clean_sha": "f0ed96c259dd3e6a86994f0267d468e1a8372c3f9a8f71b96110744ab85af99c",
        "target_sha": "fbf8a0af3b9c6cfaa3a2282a30b56ecd6b66851897edd7e394ae0186ab79733e"
      },
      {
        "id": 147,
        "clean_sha": "0b59bb44ec85e93088d218136b587319e94409b6f8cce69f9092f3cc17255341",
        "target_sha": "b16f18de3b49a68151180d1c24014d002f9f4a0a889f5f76e64b469eff9a83df"
      },
      {
        "id": 158,
        "clean_sha": "b8818d94e119718ded46ee6dfe68bcc5053605d4b7a548a2062c73ec83369498",
        "target_sha": "cbffca65818250f373d9bc121a3c600b425d9ed12d11e1dc79c2e5c38420d188"
      },
      {
        "id": 161,
        "clean_sha": "a0b08031b95730d994647ca2f2e4d57fe0e651000d7f3a526a323696be3a7ab7",
        "target_sha": "3f6fe1d7f3088fe035f34a35b9ddc3b1658beda08cde2363e5c1093688b50c17"
      },
      {
        "id": 173,
        "clean_sha": "ccc27c458516298f3a6ad613e092a0e4fa89cd8089cba8e48785cb12b9c37902",
        "target_sha": "d973dd03a61f04f6040ef5335bbd4e28fac9807b4817b2c0a1c5584351eeec39"
      },
      {
        "id": 175,
        "clean_sha": "b783e80beb2b43e4d5381ed4f3c21165868bea4077f3a9d2db9252672afeb4fc",
        "target_sha": "1590c202e983ec3d09098a09a73ee7f71ee716a75a51a3579b7cf8c7d6668f04"
      },
      {
        "id": 177,
        "clean_sha": "732773f52cf6ed03434d3285916eda6a1dd6c4069cdfbc6ebe48b49fc53a816d",
        "target_sha": "2fc9ac5e621fcaa99b1ac2d0030f54ae8af9e13a7c02403ab72cca5161a2e4c2"
      },
      {
        "id": 179,
        "clean_sha": "d7c2bb1ea11b86a6a706cf0d1dfa2dfbf1f04fd2640d7adf2d52155cd0ec4322",
        "target_sha": "c50fa7ebdba25ff1723bd4ef957e2923d9e33d40043248a783aa34417273b0da"
      },
      {
        "id": 183,
        "clean_sha": "24fcbbd85f9765d960d7b49dcf5dfd06f3732ce417435f6ffc5a95f2d2912469",
        "target_sha": "ad9d4540ddfe16426043b4a86df4f898968961a5ef17c10c4ee2346f0f6b0b7a"
      },
      {
        "id": 187,
        "clean_sha": "0e6d3c44e1f73aa9f9c82dc0011106eb66504abb88506e837016011e67d37e90",
        "target_sha": "9b7e93fcad839adfc636df4deefd7a6b909f7f93b66bce1dbfb4b38608ec1042"
      },
      {
        "id": 194,
        "clean_sha": "4ac61c6ace262acd3af5466c399f0c71f4898b44e35a89697dc78c5f1dd08dce",
        "target_sha": "f69debce7b47d981fea7ff558c996907d3c2abb934e69ff3f90e55ebef83b972"
      },
      {
        "id": 200,
        "clean_sha": "82b1e0b0ebe4f699baa6c3e84f9fc260644737da3f01de0922f86df17c2e709e",
        "target_sha": "30470bd1a52de60066e2b8829bc220ff340b1e257493482d29d2ec639a2d0a85"
      },
      {
        "id": 203,
        "clean_sha": "9c4ccb03ccbb3ab388b609e29d950374fd012098e654e438c320d7e480be71eb",
        "target_sha": "5e38713f43a4d5272b52fe0acf5f68384fe4237dfe3882a777afb0b3b9b4f4cb"
      },
      {
        "id": 204,
        "clean_sha": "c6ffe1be7c007ec8c40e8df2eb161735b0d65a7a7b2034f4a0b4325b32ffcbbd",
        "target_sha": "df580bd425b12d28e344e369340bdf312796354c947b0b5202f01eecc868b452"
      },
      {
        "id": 206,
        "clean_sha": "9cd8009f3880f2240452732628314608d735a2a6ed9ecf7e2543a355b8476b87",
        "target_sha": "76b5a3dcc9da493462b4a15a02269f624f4fa81134c000126164becfcb3f4093"
      },
      {
        "id": 209,
        "clean_sha": "ba83c9fddabec2d963f072bfb2ba231028a9c07de603f84e37a8bbef63a5611b",
        "target_sha": "4f97bf00930dfbafa2adab04fcc0e4e1cf34b2b49e1c06a0c2b05124607cd245"
      },
      {
        "id": 214,
        "clean_sha": "76221af80be79850ec6183c84f579c79ab980864ed390a0e5a362087f95aae58",
        "target_sha": "92d196598ae2aeb825dfefdb569d27b31b7f06a55606e21b65db221e5502029b"
      },
      {
        "id": 215,
        "clean_sha": "561033c242821ddcb099758a9afe0c166f6f25e6b295a495c07908ace2c17efb",
        "target_sha": "bd1023cb2bcef85b520759629a4c4474da74519d677839a2ab545aaecc4a3483"
      },
      {
        "id": 220,
        "clean_sha": "9e3abf4cf3ffb4a5bffcbbdf27faeb7fd5db6e97889371fb39d6e89e7da6c555",
        "target_sha": "e9737eac9b90876dd08dc44c9eb004da6f3a5e69eaa346ddd3ee77d8e4df833b"
      },
      {
        "id": 222,
        "clean_sha": "6d89903ab136ab0973868592e2d3bfebe0d189ec167f61a4366c6501c69a9359",
        "target_sha": "6be65307ee29d23258be8fad78b9e9bdb1aab5ef109da40a4c3d529318c72b78"
      },
      {
        "id": 223,
        "clean_sha": "4d51980cee4dcf8760869cd869319cd9ec1a37cd79a018b09d8d1a5ea61f14cd",
        "target_sha": "5c91e7db37a6c97edabc6f277e278fb286386a96bbb4e8b716ba569cd0eaf8b9"
      },
      {
        "id": 226,
        "clean_sha": "e29f40186cb96c94acd4b737816c03af1a196dab64208b2cb00f9cddf9813e73",
        "target_sha": "4b82566bcbec9cb009264ebc766b6e5b037969f374a4a2602faee8f66a6e05db"
      },
      {
        "id": 228,
        "clean_sha": "f96f9ffab7daffc4654a5b818a4b7a4f00b78a73a2f94745485e27de25e8837d",
        "target_sha": "59dd3fd6ba5dcea04d7078dd14ccaa47ccfea0216e2407d5f9d8c9c920feaff7"
      },
      {
        "id": 234,
        "clean_sha": "674fba21150e27446593af1e659ece80004a122b70c4e3644019655161479c49",
        "target_sha": "73c30f1a5157410cc6aca75224f0ab5c6b840a2dea0a9ac45b64101ec13c0a90"
      },
      {
        "id": 238,
        "clean_sha": "7a0805126b7bcdc482d86e73798addadc2bd1be62c9fdd3dfb862f1a205388d2",
        "target_sha": "0a440e5957d42453238d319ff49f794d020220b3eed4e01a974d6143884b29eb"
      },
      {
        "id": 241,
        "clean_sha": "db687b2b40b9457006013527447562c4a98fbfb38af7570d0971c1de61ecf1b1",
        "target_sha": "bd15e9fa167fef52249818230826fe864f9b7cf4fd4a85620dd2eef112fcafdb"
      },
      {
        "id": 255,
        "clean_sha": "b1177ee384987a19a713c0c01a8251987ec5a8f6f2cc21f38f7315881422dcbe",
        "target_sha": "e678273443f8cceaf4451b411c2c83676bd3900cc1394f1d4dd1fdf8561b2862"
      },
      {
        "id": 263,
        "clean_sha": "b48098a005c77decd232031d378041d8a90b2e8ad890de9fb92a8e88ee6d1f93",
        "target_sha": "e0a9f551d84be9500732449f0b67d9ba0487957afcac286485a87938c834d8eb"
      },
      {
        "id": 273,
        "clean_sha": "1470c8e090a26f133fee72cadc3d6a54bac5c1cfd1e41e778a6c9759d7e783eb",
        "target_sha": "e77755487e2e0f052b4e9b3cbeea838042c5e085801d41be176a3a8ce8afeced"
      },
      {
        "id": 280,
        "clean_sha": "12d71a7c04cba3fe7d51a7818eb2562619a66a95a80d7dd71a0dd89fa32f6f0f",
        "target_sha": "3bbd54f60a5c8e248e04bdb5fcdb141b5641da7d77fde84068d28a1fed919bb1"
      },
      {
        "id": 285,
        "clean_sha": "04a3ad216c4379b2c97e322758665c091f19ee4f410dfd2c78fbca43da586c80",
        "target_sha": "cffadc111a2e1fe72e9f71cf767751ab0ee495612866870ae207802611e84538"
      },
      {
        "id": 293,
        "clean_sha": "288d59da97059327e4c87bae248f9745614d3a60b9d7e38588c0da8cd80daecb",
        "target_sha": "7f6f10380c4207d3ad2d760d3e719dc49444a372fd1d2df8baa89ce0882c670c"
      },
      {
        "id": 299,
        "clean_sha": "875b04448152f88ef98b244fe72e7101f3bfc7cebd4f3fcc044f46c54244688b",
        "target_sha": "0662a7734e5cfa5e7f24d94beeabafe89cc82798171c026b444ac2a1fb0ceab8"
      },
      {
        "id": 300,
        "clean_sha": "3be0771fa5a5f595d349e299d6979c21e58074069378e7085bce3ada25bce0dc",
        "target_sha": "6cb75a3e08e8c747890080edf5af227e4f723a374622868a3ef85702aaa3ae0e"
      },
      {
        "id": 302,
        "clean_sha": "bab5a684c25589e72126681f1735424a1ba4aa287c4b75a3752973a05cef4938",
        "target_sha": "76f0ce2bfe3d5870c4003234d8d6ed2249a1d1f9450b6fb26b90a921e5924430"
      },
      {
        "id": 303,
        "clean_sha": "dd3f2259753a0e85b49841e9a33dd400405911f60f39c70780c43743d0619e4f",
        "target_sha": "6c4d7034df64a5e4838a4275ad02c500dfcc8792dd60a114fe62db57ca362ec3"
      },
      {
        "id": 311,
        "clean_sha": "7a4b3a2059aa6ce9323c6cd4e2c1728df403e5d74bc95d6977cce8cf3852db07",
        "target_sha": "a68592814ecc6763fc02012c5c973281982f9a8272065f14ddbc0679b99ae8cd"
      },
      {
        "id": 312,
        "clean_sha": "7a4b3a2059aa6ce9323c6cd4e2c1728df403e5d74bc95d6977cce8cf3852db07",
        "target_sha": "a68592814ecc6763fc02012c5c973281982f9a8272065f14ddbc0679b99ae8cd"
      },
      {
        "id": 316,
        "clean_sha": "838526fe87f8680cc648407d4509194c1642edcb681442df5d5d31087bd58b21",
        "target_sha": "93e57890cdb64ebd3ae7e40bbb082b45f1e9501a1611ff370c342cb6dd062cef"
      },
      {
        "id": 320,
        "clean_sha": "00a4a7b89ac999c955c8141bcfd00c40147341a5cdd018aefa17e31e7b48ac43",
        "target_sha": "e9785c955f1b478a8136893b392e2fd2bf314fd2c819343815a2ce1dfa0a7f28"
      },
      {
        "id": 325,
        "clean_sha": "9e38f5f16746608434ba5eec10af590d4c7c4b41a865c0a28f479a78cee07f25",
        "target_sha": "441f2c494b6ed5c342bf2ddb551637a4f5d58e605752b44d74f8ac1a4d92fb49"
      },
      {
        "id": 327,
        "clean_sha": "835f1c5a689832f2b34e4f872d600c3f296d25fc74b0c8f6b14a766910c55be1",
        "target_sha": "43e63843d2006608a8ab38c36d421ede4a8c9c987904b910e64805648d89319b"
      },
      {
        "id": 335,
        "clean_sha": "d8ab175f6d90bfb40cbf72b897f1ee23ab6b17f83be81cf7004654ceea923126",
        "target_sha": "f258da99674a56e6a5fb8494410753a09eaf6b827f78e825bceca96fdb1bb4e5"
      },
      {
        "id": 345,
        "clean_sha": "6f4f0e85c88d44dc4e002864362df133d5e7a81d65d73766a26e5e11547447df",
        "target_sha": "6b1ea0d8310da020f8b4cf7931f7d8f058238273cb4e768885d89d36ef6828bc"
      },
      {
        "id": 347,
        "clean_sha": "5c010a9b6a6db2ffcc5b02e15f1c9b471eb15a5db02885fb6e3b3c012eac1900",
        "target_sha": "e17f2cdc1c3b3bc69ee475ec74028deb1fc56d397f613e5645ac901373d08431"
      },
      {
        "id": 349,
        "clean_sha": "ac4acf44a0fe2dea582d581735026f6e18bc20fa6c9a8aecd033b340ccb82459",
        "target_sha": "0fdcb1dfc87b4e07896473bfc688cc2ddb9df8950e192fd8241cbc711ec36e36"
      },
      {
        "id": 351,
        "clean_sha": "c90d29bbb5add0b0110d2e86f04f31365ae23a36491809088baf8343c2340e02",
        "target_sha": "452030cae6cd34a91c02d7a7f8b96c78ce75be4a5e0024f7a6c2c8162b3d47ac"
      },
      {
        "id": 352,
        "clean_sha": "c991059a2c0d31f9b99f4c0d17104391660db1aca7567289f893c65719aa8fce",
        "target_sha": "4b263c07f22e2151b2746ca1a7475b9e0eed06532f784b35dfb6e7a451fc9a29"
      },
      {
        "id": 358,
        "clean_sha": "0af33b3dd88caf0f9db2ca1025d03c1d219899684fc52c70b96d3f22cfb88cd0",
        "target_sha": "47579735efea64e0686323de5cde40e2844d2e1caba604948ca81eb026a5aad6"
      },
      {
        "id": 359,
        "clean_sha": "431b7294ddeb0d220654f91b707f168074a06a6f233c7c444488b24feec80e37",
        "target_sha": "334763497debdc2dc92c896213d97d32620df4fe95a76567a769464bd048ac26"
      },
      {
        "id": 363,
        "clean_sha": "05a96d197dd590def62fdea24d11c04f29143c497bfd9c520490ea52b196b703",
        "target_sha": "4af44d7557062e012f7e6316e2bbf2fe992f0e619a6b10f6db1ab7f0c69ff298"
      },
      {
        "id": 369,
        "clean_sha": "98863c4b857136f640767cb4bcf2783549e279d90fe93624efc540dc5bdade86",
        "target_sha": "32c682c6ab6ce81b8e42691869f33318890b415a1957f209db8782eaa06926c3"
      }
    ]
  },
  {
    "path": "a/1/2/6",
    "clean_sha": "cd2633e74610dbf89b3a9910c21457a9ce956fdf3e5eac6e82085a5951e4a321",
    "target_sha": "e9325453549b04b5fda78bdb235ddef4df1c9345986b6ea1c51049c71c23d0ae",
    "count": 616,
    "changed": [
      {
        "id": 201,
        "clean_sha": "691a096d1af259c3f9f5973b21a219ee485735bcfc6508c3af786c2271b3583c",
        "target_sha": "cffdcfd6cfad36f146bf127cbfdddbd9115ba81057c68f5486118463a64116ac"
      },
      {
        "id": 497,
        "clean_sha": "a1ff6e370440995401931731dcab9bfd05fa085300623f71a9d8b63df98df099",
        "target_sha": "7786e725bd911680945a2989e062cd56315907d15c6cf49768d24623b5085cf5"
      }
    ]
  },
  {
    "path": "a/1/7/6",
    "clean_sha": "dbf05c1a4a7ddd6374094d7b92d0d6808620bd19c4252d29847fd4a4980673bd",
    "target_sha": "6eafc0e06ce8cf73cb5ccb2ec745a679757108d0526782df7cd58d7e2264c75e",
    "count": 684,
    "changed": [
      {
        "id": 14,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "7466521f56220260b14638a002a9ea276cd91d49c3d5a79785827a2c7743be95"
      },
      {
        "id": 15,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "a489375534d707702270b6611f3e38c17d8b9a2d2cf264abba43a014c1a34263"
      },
      {
        "id": 20,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "ddb85bf8903230d207175221edcdf39ed7020ce065bdcbc012f7ba0ab531af0b"
      },
      {
        "id": 22,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "72391f5d0514079daba4f7e63800f2cf6d1f5a10cbea98004574dbf9a017a478"
      },
      {
        "id": 24,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "a489375534d707702270b6611f3e38c17d8b9a2d2cf264abba43a014c1a34263"
      },
      {
        "id": 42,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "253388f7cfb4114644ed50963fecaa577a84ee55a9fe8d864e0c704cfe93ab7e"
      },
      {
        "id": 45,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "35e6873ba9897e5133b0165d5814e788802089b4a48c50377fe7b65b2073bcd0"
      },
      {
        "id": 49,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "72391f5d0514079daba4f7e63800f2cf6d1f5a10cbea98004574dbf9a017a478"
      },
      {
        "id": 51,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "d5ccfcba82a7bbff0766ce9d4dba13d223589cb3e08aa2142aba072db64543d6"
      },
      {
        "id": 55,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "435c2cc3441011e90b8844675665bead3f6b7165711a257f1847f25c4270b802"
      },
      {
        "id": 62,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "d5ccfcba82a7bbff0766ce9d4dba13d223589cb3e08aa2142aba072db64543d6"
      },
      {
        "id": 65,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "6bf2850696a8ffdd3a0f070b40b62932fb854cbbec8cc67b6bb97d0833ed7c2d"
      },
      {
        "id": 68,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "9454e342508d570f15b625e74e4928f84218d91471256f1891e2063f5596f3e8"
      },
      {
        "id": 71,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "f01461ceeff5e257a835286e6163b0c0e2b1830377c0407ff11bc8be6396889b"
      },
      {
        "id": 73,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "6bf2850696a8ffdd3a0f070b40b62932fb854cbbec8cc67b6bb97d0833ed7c2d"
      },
      {
        "id": 76,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "02222f80ccd350342d1f98c09926fdf142497e4e1b1edb1f6434c98d8d7b6afd"
      },
      {
        "id": 78,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "541c0ceee64ae565f1e308ed13977a5f46e7b0401f571f59debb6410996b453c"
      },
      {
        "id": 82,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "fc3730210d4ebb0790c6fc92421da4c019573459feb85fb6c0c3ff0ba0d92ee1"
      },
      {
        "id": 83,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "9daa6f0dabc935e14c3baadb70f9465af36aca2553fd5ea567a32d9734d3af8b"
      },
      {
        "id": 91,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "e728f9e416eea7620b8cd9d97c446565c966fceaa0e10235311439b9fe4eb753"
      },
      {
        "id": 95,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "d5ccfcba82a7bbff0766ce9d4dba13d223589cb3e08aa2142aba072db64543d6"
      },
      {
        "id": 99,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "bde50259a108afa38fbd13be34b41145266a4bb3cf9b46cdf0bb43ab4a2f5202"
      },
      {
        "id": 101,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "7c0a6873d98944178a5a3f5c580807a9d4e8762cf1f410736cdb82b28604a978"
      },
      {
        "id": 103,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "72391f5d0514079daba4f7e63800f2cf6d1f5a10cbea98004574dbf9a017a478"
      },
      {
        "id": 105,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "a64bd84b29a3579b75b1befee0a83391d9f441f835de622792df2f8f2ee678a0"
      },
      {
        "id": 106,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "e728f9e416eea7620b8cd9d97c446565c966fceaa0e10235311439b9fe4eb753"
      },
      {
        "id": 114,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "fc3730210d4ebb0790c6fc92421da4c019573459feb85fb6c0c3ff0ba0d92ee1"
      },
      {
        "id": 121,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "0137c7f013d3ab63c4557bdfe93061dcf4f3e2589123df937d487887164f6eba"
      },
      {
        "id": 122,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "25daf3558a9058aab4f7e194807d57f7c447a5bb5ba5600ce31b69e29dfdcf7b"
      },
      {
        "id": 123,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "9c91df1973534e126e798b28b227a135d574b743e740b308a2e5cac95ce0630d"
      },
      {
        "id": 127,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "5cd4aa196c76f08ee5dfbe19e4869753d102ec9285d7231ec3f0dbaa0cc7475b"
      },
      {
        "id": 136,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "4b11c8b8ac36f65ac9853d412a041f9b5fc5c3c4118d9f0c77658bc9accc9df1"
      },
      {
        "id": 160,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "4ffca3dedf4aed810b805a554cf0304380f347a449ca8a7b5bd469900d5d76b1"
      },
      {
        "id": 164,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "27c38bc5948dc88a28ababea4b9b598b4e2fcb903426f55d54663fa58930ae36"
      },
      {
        "id": 167,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "a489375534d707702270b6611f3e38c17d8b9a2d2cf264abba43a014c1a34263"
      },
      {
        "id": 176,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "27c38bc5948dc88a28ababea4b9b598b4e2fcb903426f55d54663fa58930ae36"
      },
      {
        "id": 184,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "a489375534d707702270b6611f3e38c17d8b9a2d2cf264abba43a014c1a34263"
      },
      {
        "id": 186,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "0137c7f013d3ab63c4557bdfe93061dcf4f3e2589123df937d487887164f6eba"
      },
      {
        "id": 193,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "dcaab45fe52a11fc489dcd7c79d80cb046f35ef886083df1cd84f70ea8da7b6d"
      },
      {
        "id": 199,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "5cae9202b6468b464e9e17cbcd6352c290cf3ba10dd4662fa2bd9a75cbd08741"
      },
      {
        "id": 200,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "5cae9202b6468b464e9e17cbcd6352c290cf3ba10dd4662fa2bd9a75cbd08741"
      },
      {
        "id": 203,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "383b1051002850d9e640543437cb716edd20e27b07f39b58c5c16b288fc982d8"
      },
      {
        "id": 213,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "4080cf14e510dff092e1f5f7e2ccff10d3e57c20c390e6fca716a5bbc83eb0ff"
      },
      {
        "id": 215,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "4ffca3dedf4aed810b805a554cf0304380f347a449ca8a7b5bd469900d5d76b1"
      },
      {
        "id": 217,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "c5de3af3d05579361d8e417e5bebaf562bfed3cace6355feeced6afb098fc8c6"
      },
      {
        "id": 227,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "d5ccfcba82a7bbff0766ce9d4dba13d223589cb3e08aa2142aba072db64543d6"
      },
      {
        "id": 230,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "067a2fed2bfb1fe67f8cdb5e26dd2173fa0340dcc6f6ae69026d8f5c48250e36"
      },
      {
        "id": 233,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "4f7570713d1ca6472e27724f57c5be1185de7b82cc1228a3bb020f296dfbd621"
      },
      {
        "id": 234,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "15133f1300631366d5522fc68f973c4e646efe9ca0a3b892aed1f0510c5dd5e4"
      },
      {
        "id": 235,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "9daa6f0dabc935e14c3baadb70f9465af36aca2553fd5ea567a32d9734d3af8b"
      },
      {
        "id": 239,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "fa1e82f99bf4f3114971a246a0e9d1b5ba7f7700f8e4a7e931b50afd6eea788c"
      },
      {
        "id": 240,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "8630c104defdd74cec394356f84c21d01b38cd836604e9e8812e92224288296e"
      },
      {
        "id": 260,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "a95651902bc55c455435252abc4274db17d9a246ba267827b70e3d618b36257d"
      },
      {
        "id": 262,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "35c6e6a4c84878067f6c4317e8292decb68ed8d0559db54a5bc283922acd4023"
      },
      {
        "id": 264,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "a95651902bc55c455435252abc4274db17d9a246ba267827b70e3d618b36257d"
      },
      {
        "id": 275,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "435c2cc3441011e90b8844675665bead3f6b7165711a257f1847f25c4270b802"
      },
      {
        "id": 282,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "c8fedc060602979da7dc88ef8a3f81640c64313e2bcb144e7bb2d8276472bd89"
      },
      {
        "id": 289,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "d22298283e5a5f5dc4799b51c51e3599faaa46b21bd2f205dff62fe825bf2d54"
      },
      {
        "id": 292,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "6bf2850696a8ffdd3a0f070b40b62932fb854cbbec8cc67b6bb97d0833ed7c2d"
      },
      {
        "id": 301,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "6bf2850696a8ffdd3a0f070b40b62932fb854cbbec8cc67b6bb97d0833ed7c2d"
      },
      {
        "id": 302,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "9f2397e451216fd3e007b3680e9184fd3cf67a0cc8c2d8e92c2d625cbb07fe27"
      },
      {
        "id": 310,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "fdc545ecfb877ed639ef44131892595f18ecab62255d84d9b0701f7098473e91"
      },
      {
        "id": 311,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "4b11c8b8ac36f65ac9853d412a041f9b5fc5c3c4118d9f0c77658bc9accc9df1"
      },
      {
        "id": 312,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "25daf3558a9058aab4f7e194807d57f7c447a5bb5ba5600ce31b69e29dfdcf7b"
      },
      {
        "id": 313,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "7466521f56220260b14638a002a9ea276cd91d49c3d5a79785827a2c7743be95"
      },
      {
        "id": 315,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "383b1051002850d9e640543437cb716edd20e27b07f39b58c5c16b288fc982d8"
      },
      {
        "id": 323,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "c5de3af3d05579361d8e417e5bebaf562bfed3cace6355feeced6afb098fc8c6"
      },
      {
        "id": 324,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "02222f80ccd350342d1f98c09926fdf142497e4e1b1edb1f6434c98d8d7b6afd"
      },
      {
        "id": 325,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "c0debcd55e0084286b8ff4ca78c94df75ca134c4bbb61b32805fcaf1cb6ed204"
      },
      {
        "id": 330,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "72391f5d0514079daba4f7e63800f2cf6d1f5a10cbea98004574dbf9a017a478"
      },
      {
        "id": 354,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "5cae9202b6468b464e9e17cbcd6352c290cf3ba10dd4662fa2bd9a75cbd08741"
      },
      {
        "id": 357,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "9f2397e451216fd3e007b3680e9184fd3cf67a0cc8c2d8e92c2d625cbb07fe27"
      },
      {
        "id": 360,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "9c91df1973534e126e798b28b227a135d574b743e740b308a2e5cac95ce0630d"
      },
      {
        "id": 395,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "ddb85bf8903230d207175221edcdf39ed7020ce065bdcbc012f7ba0ab531af0b"
      },
      {
        "id": 400,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "9454e342508d570f15b625e74e4928f84218d91471256f1891e2063f5596f3e8"
      },
      {
        "id": 402,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "35e6873ba9897e5133b0165d5814e788802089b4a48c50377fe7b65b2073bcd0"
      },
      {
        "id": 411,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "7466521f56220260b14638a002a9ea276cd91d49c3d5a79785827a2c7743be95"
      },
      {
        "id": 419,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "95bf6bbccf722a2283f2c0147372cba6d379fe82ef05781ff61ce34c85d154bd"
      },
      {
        "id": 426,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "9f6d45e3f7983b6c3c19c9eeb3fa83132bd9c9923efe9edfcc3885530e958662"
      },
      {
        "id": 433,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "e9a5a85a5150ecf2b1410a86788ab50bfce61c77d2e5864790205664ec081277"
      },
      {
        "id": 448,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "7c0a6873d98944178a5a3f5c580807a9d4e8762cf1f410736cdb82b28604a978"
      },
      {
        "id": 458,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "9c91df1973534e126e798b28b227a135d574b743e740b308a2e5cac95ce0630d"
      },
      {
        "id": 545,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "5676689f11b7d5ca2936b88546a98996599b92a99c1a1f3c3a27ccf8eb85933d"
      },
      {
        "id": 573,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "a522ed35afdd2b5b45ce0bceb9eb905666d31cee5e20193592529cba038b6012"
      },
      {
        "id": 574,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "8d596e95cf1fbc577fd7fca20ac3f327b047d6067604175ec7aa25af0a68d9a1"
      },
      {
        "id": 575,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "3b363b92ca6d8ba4df0e169f35203d9da4840945ae13964d1b8137f4cd766d86"
      },
      {
        "id": 628,
        "clean_sha": "02b1b0f560182d4b7badf0a4b347bbdb0d0fc62e7940e8088c3933b50740e9c3",
        "target_sha": "eb551e6c26639689a62c442669c97ac278b043fcc081822e87c2b53d43666fd2"
      }
    ]
  },
  {
    "path": "a/2/7/3",
    "clean_sha": "f4d5eef5647f4e423d27b77d781620860d5bd0c113596c1b5f63c0022ef7a652",
    "target_sha": "efe59907c08680bbc41faba7d5e30a9894aa8e3e615a1194ed7fd1d1339fde10",
    "count": 20,
    "changed": [
      {
        "id": 8,
        "clean_sha": "92381057f46d02c576660fb0d7caf73a0ad2ab9aa3b0be45a6764a5177d153c1",
        "target_sha": "cf8fd4872613cddef524d233402f123ad0768c0c831a16495ee519bd574de780"
      },
      {
        "id": 14,
        "clean_sha": "7ad44f2436d7c32c319705e6f4da249803939853c0ac2c2eda792d79fc4f7bb6",
        "target_sha": "9b36719b97eb330fb8ec154ee144f465beeb2b27cdae9ff7e9b50cd7818dfb38"
      }
    ]
  },
  {
    "path": "a/2/8/2",
    "clean_sha": "8bd728ccd11f549a9e5518b23f411cfd5f76047fb50b4140acc0f58bf0ce4a15",
    "target_sha": "5c8fa53025c47aa1f2d1597a106fdfcb22d1fce823121c1b3ce1139c1edecccc",
    "count": 80,
    "changed": [
      {
        "id": 11,
        "clean_sha": "3dd83dc88a4ad7f4bb64a4d747c11f326bd67aea711b0ad1bd05984ad260f205",
        "target_sha": "3e263dad58de0d8c30c64bccd1d5e78af4cd195dad17896f73594b72ca5807e3"
      },
      {
        "id": 28,
        "clean_sha": "1fef2bf7894d9f122ac319b7d6ead1b94049e945a68652cb1ebfdacbc924b9c2",
        "target_sha": "bddf7f4cd2cd805908eeff6c181e2e7dcb9e9196a2003c91e5c0eb86921c5781"
      }
    ]
  },
  {
    "path": "a/2/8/3",
    "clean_sha": "920987112b802ef125826f6852bd9f4c7bb0affbc5927c37d3285c6d492dba45",
    "target_sha": "1ae007aed848ac7284d570e563441d02003140bd41ccd72f4cf3fc81015966be",
    "count": 1,
    "changed": [
      {
        "id": 0,
        "clean_sha": "f2e4576b2b4816490e85e68a1a77fb0c9d8dc7d7acf416fe0a9a114f9c24c624",
        "target_sha": "a3c6f0eb1202c7a8978c948a4d7148cd929ee89d07b48d6730ad03bc119dbd2d"
      }
    ]
  }
]

def sha(data):
    return hashlib.sha256(data).hexdigest()

def verify_member(archive, spec, target):
    narc = NARC(archive)
    if len(narc.files) != spec["count"]:
        raise ValueError("member count conflict")
    key = "target_sha" if target else "clean_sha"
    for member in spec["changed"]:
        if sha(narc.files[member["id"]]) != member[key]:
            raise ValueError(f"member {member['id']} mismatch")
    return narc

def audit(source, destination):
    changes, conflicts, ready = [], [], []
    for spec in ARCHIVES:
        path = spec["path"]
        old = destination / path
        approved = source / path
        if not approved.is_file() or not old.is_file():
            conflicts.append({"path": path, "reason": "missing approved/source or destination archive"})
            continue
        source_data, old_data = approved.read_bytes(), old.read_bytes()
        if sha(source_data) != spec["target_sha"]:
            conflicts.append({"path": path, "reason": "not the exact owner r16 archive"})
            continue
        current = sha(old_data)
        if current not in (spec["clean_sha"], spec["target_sha"]):
            # Diagnose without writing. Never blindly replace a differently expanded/mapped archive.
            try:
                narc = NARC(old_data)
                collisions = [m["id"] for m in spec["changed"] if m["id"] >= len(narc.files)
                    or sha(narc.files[m["id"]]) not in (m["clean_sha"], m["target_sha"])]
                conflicts.append({"path": path, "reason": "different destination archive requires semantic reconciliation",
                    "member_count": len(narc.files), "conflicting_known_members": collisions})
            except Exception as e:
                conflicts.append({"path": path, "reason": f"invalid destination NARC: {e}"})
            continue
        src_narc = verify_member(source_data,spec,True)
        dst_narc = verify_member(old_data,spec,current==spec["target_sha"])
        changed = {m["id"] for m in spec["changed"]}
        if any(x!=y for i,(x,y) in enumerate(zip(src_narc.files,dst_narc.files)) if i not in changed):
            conflicts.append({"path":path,"reason":"unrelated member diff"})
            continue
        if current == spec["target_sha"]:
            ready.append(path)
        else:
            changes.append((path,source_data))
    return changes,conflicts,ready

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--owner-r16-romfs",type=Path,required=True)
    p.add_argument("--destination-romfs",type=Path,required=True)
    p.add_argument("--stage-dir",type=Path,help="new empty private folder outside Git; omit for read-only")
    a=p.parse_args()
    changes,conflicts,ready=audit(a.owner_r16_romfs.resolve(),a.destination_romfs.resolve())
    result={"eligible": [path for path,_ in changes], "already_exact":ready, "conflicts":conflicts,
      "native_build_verified":False, "key_override":"r16 stock keys only", "staged":0}
    if a.stage_dir and not conflicts:
        root=a.stage_dir.resolve()
        if root in (a.destination_romfs.resolve(),a.owner_r16_romfs.resolve()) or any((d/".git").exists() for d in (root,*root.parents)) or (root.exists() and any(root.iterdir())):
            p.error("stage to new empty private folder outside Git")
        for path,data in changes:
            f=root/path;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(data)
            if sha(f.read_bytes())!=sha(data):
                raise IOError("staged verification failed")
            result["staged"]+=1
    print(json.dumps(result,indent=2))
    return bool(conflicts)
if __name__=="__main__":
    raise SystemExit(main())
