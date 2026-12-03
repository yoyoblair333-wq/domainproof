# DomainProof v2 live evidence: unverified claims cannot exhaust admission

Network: GenLayer studionet. Contract: [`0xafDCB5c3042bf9ff74a193bA2f4FEC730cBf04f7`](https://explorer-studio.genlayer.com/address/0xafDCB5c3042bf9ff74a193bA2f4FEC730cBf04f7). Domain: `yoyoblair333-wq.github.io`. Run on December 3, 2026 with `scripts/live_run_v2.py`; raw record in [live/v2_run.json](live/v2_run.json). All 39 transactions were accepted with MAJORITY_AGREE and executed successfully.

## What the steward asked for

> Demonstrate that after 16 unverified claims, the legitimate site controller can still obtain and verify a challenge, including after those claims expire or are revoked.

## What happened on chain

| # | Step | Who | Result | Transaction |
|---|---|---|---|---|
| 1 | Deploy the corrected contract | `0x3BC22C…` (operator) | deployed | [`0x9dd8a150…`](https://explorer-studio.genlayer.com/tx/0x9dd8a150a08ec11d43d58d5f5eb33c812c1ff26763ab97b7a125ca23903d1f31) |
| 2 | Wallet 1 that does not control the site calls `request_challenge` | `0x67a350…` (squatter_01) | PENDING, takes no slot | [`0x517b618a…`](https://explorer-studio.genlayer.com/tx/0x517b618ae2559e4bbcda873ca1afd1b7798d493614ad54136eedb32411f417b0) |
| 3 | Wallet 2 that does not control the site calls `request_challenge` | `0x87FA18…` (squatter_02) | PENDING, takes no slot | [`0x537477de…`](https://explorer-studio.genlayer.com/tx/0x537477de9aa2d9857bd7fdd11571dd15cc4e57ab2788c0c17e1e691b9a2739e1) |
| 4 | Wallet 3 that does not control the site calls `request_challenge` | `0x6CE5A4…` (squatter_03) | PENDING, takes no slot | [`0xde2e077a…`](https://explorer-studio.genlayer.com/tx/0xde2e077a8a07322ff53f783333af37154823d4131ae34e33d2c436af3c67b4e2) |
| 5 | Wallet 4 that does not control the site calls `request_challenge` | `0x88330A…` (squatter_04) | PENDING, takes no slot | [`0xb438dfd4…`](https://explorer-studio.genlayer.com/tx/0xb438dfd45eef504ede9be6deacf3cf8339ca0c6d7f55c90c05ec4fe740b2779d) |
| 6 | Wallet 5 that does not control the site calls `request_challenge` | `0x4f7c8c…` (squatter_05) | PENDING, takes no slot | [`0x42391b4f…`](https://explorer-studio.genlayer.com/tx/0x42391b4f1ff66bcd8ece43d046cb056f637d8e1fc8dde2e16ec895833f0ddee8) |
| 7 | Wallet 6 that does not control the site calls `request_challenge` | `0xF53637…` (squatter_06) | PENDING, takes no slot | [`0xe624824e…`](https://explorer-studio.genlayer.com/tx/0xe624824e7a5d80cea272c105d58ae040212511318b02a32b6387ae179d4be865) |
| 8 | Wallet 7 that does not control the site calls `request_challenge` | `0xfE7489…` (squatter_07) | PENDING, takes no slot | [`0xebef7167…`](https://explorer-studio.genlayer.com/tx/0xebef716730c88634126d69780cf1bc23f9d751dd5ee528f408c58e7a0c9617e0) |
| 9 | Wallet 8 that does not control the site calls `request_challenge` | `0x56d341…` (squatter_08) | PENDING, takes no slot | [`0x9a911fca…`](https://explorer-studio.genlayer.com/tx/0x9a911fca6be19577e65cb7c4d5b85943245dd091c93e581d05039716a0afa4bc) |
| 10 | Wallet 9 that does not control the site calls `request_challenge` | `0xEDDcaC…` (squatter_09) | PENDING, takes no slot | [`0x2957719a…`](https://explorer-studio.genlayer.com/tx/0x2957719aca4cba133b5988e4bc46e74bc8446cb7a3f652c21136a6406c90a754) |
| 11 | Wallet 10 that does not control the site calls `request_challenge` | `0x9b1AaD…` (squatter_10) | PENDING, takes no slot | [`0xe3d56dd0…`](https://explorer-studio.genlayer.com/tx/0xe3d56dd0f2d0d634dacd149a8c9dcf48903db96639780f05861cf715ee580532) |
| 12 | Wallet 11 that does not control the site calls `request_challenge` | `0x8a0810…` (squatter_11) | PENDING, takes no slot | [`0x9781d7c9…`](https://explorer-studio.genlayer.com/tx/0x9781d7c946519021d8af7b8225938aa54425b2fe1f0e20275dbca8d710176b41) |
| 13 | Wallet 12 that does not control the site calls `request_challenge` | `0xd8c4cf…` (squatter_12) | PENDING, takes no slot | [`0x93efc5f5…`](https://explorer-studio.genlayer.com/tx/0x93efc5f517efaeb2cd7e5421ea9d4eea23b26db0f8abb5c2296c96ae1acf2b46) |
| 14 | Wallet 13 that does not control the site calls `request_challenge` | `0xa0765c…` (squatter_13) | PENDING, takes no slot | [`0x3a73b878…`](https://explorer-studio.genlayer.com/tx/0x3a73b8783d7b242b6f12da02d1ae3ceffcb146062e67d3731b7806c5da3d7133) |
| 15 | Wallet 14 that does not control the site calls `request_challenge` | `0x1B4903…` (squatter_14) | PENDING, takes no slot | [`0x83837035…`](https://explorer-studio.genlayer.com/tx/0x838370359af362c0ed138873828ef2d3f88d5552ab7bec54f68e8ec11cb7d011) |
| 16 | Wallet 15 that does not control the site calls `request_challenge` | `0x57FBAD…` (squatter_15) | PENDING, takes no slot | [`0xd8121069…`](https://explorer-studio.genlayer.com/tx/0xd8121069e304826960e8bf630481518b57d7d2e6c5343fa7a8b7385d26620f91) |
| 17 | Wallet 16 that does not control the site calls `request_challenge` | `0x360816…` (squatter_16) | PENDING, takes no slot | [`0xfa3eaffd…`](https://explorer-studio.genlayer.com/tx/0xfa3eaffde466f4ba63fe95be56503d32d57575d2daf9d372ab1029db0d304798) |
| 18 | **The site operator calls `request_challenge` after 16 unverified claims** | `0x3BC22C…` (operator) | **challenge issued** (the old contract reverted here with "domain already has 16 claimants") | [`0x74b3a26d…`](https://explorer-studio.genlayer.com/tx/0x74b3a26dfa8b6506b1123c779ec58e0eda887e9af5b0d80ec5204ec55d6dafbb) |
| 19 | **Operator publishes the line and calls `verify`** | `0x3BC22C…` (operator) | **VERIFIED**, outcome `OK` | [`0xf436db42…`](https://explorer-studio.genlayer.com/tx/0xf436db4251ad2b29c95700b4b7b176e75b7cdc70b93419448c43b54ebc8de52d) |
| 20 | Wallet 1 calls `verify` without being able to publish | `0x67a350…` (squatter_01) | stays PENDING, outcome `LINE_MISSING` | [`0x4c557475…`](https://explorer-studio.genlayer.com/tx/0x4c5574750afe0686db8338f6db1c21b142b2b3727e862a4472f01369b139f731) |
| 21 | Wallet 2 calls `verify` without being able to publish | `0x87FA18…` (squatter_02) | stays PENDING, outcome `LINE_MISSING` | [`0x03d258ee…`](https://explorer-studio.genlayer.com/tx/0x03d258eead945dc12bf7e0aa15c69442e708003c5ebecee246fb017cd250989d) |
| 22 | Wallet 1 calls `revoke` | `0x67a350…` (squatter_01) | REVOKED | [`0xcae9a9e0…`](https://explorer-studio.genlayer.com/tx/0xcae9a9e0df14de8a0197541064216d319c3eb948aaf828076fcbf47aacca07b2) |
| 23 | Wallet 2 calls `revoke` | `0x87FA18…` (squatter_02) | REVOKED | [`0x1f7b5eca…`](https://explorer-studio.genlayer.com/tx/0x1f7b5ecaf43ab88cbb4f68fb706b32afc8bff47bb89f3fe91913213de2c4842b) |
| 24 | Wallet 3 calls `revoke` | `0x6CE5A4…` (squatter_03) | REVOKED | [`0x1cb3fc70…`](https://explorer-studio.genlayer.com/tx/0x1cb3fc702d5c403b941e6f65561859b0ea3deba2d5304cd3393a7e988e6f63e6) |
| 25 | Wallet 4 calls `revoke` | `0x88330A…` (squatter_04) | REVOKED | [`0xa6bb680e…`](https://explorer-studio.genlayer.com/tx/0xa6bb680e90f5cc9b5eb11acf43d216e3d2f75908f39601aaac5bb71c882b8efa) |
| 26 | Wallet 5 calls `revoke` | `0x4f7c8c…` (squatter_05) | REVOKED | [`0x776c2d5f…`](https://explorer-studio.genlayer.com/tx/0x776c2d5f559595e48edb7f448d569208a91bdc154d1ab0735042feee2fa59823) |
| 27 | Wallet 6 calls `revoke` | `0xF53637…` (squatter_06) | REVOKED | [`0x55f2e063…`](https://explorer-studio.genlayer.com/tx/0x55f2e0634a1503c8905f9b3c960c725a10c79e0cd6f930351b334746d00f7d98) |
| 28 | Wallet 7 calls `revoke` | `0xfE7489…` (squatter_07) | REVOKED | [`0x3bf8e4be…`](https://explorer-studio.genlayer.com/tx/0x3bf8e4bebd9a5f40e9b907c8b9452de25a8dfa46018c2e23214742c6a65a4aa0) |
| 29 | Wallet 8 calls `revoke` | `0x56d341…` (squatter_08) | REVOKED | [`0xf055b64e…`](https://explorer-studio.genlayer.com/tx/0xf055b64e2ae14af6dbc0671f04aed39b8231aa773f332b406ed8fee943ec4761) |
| 30 | Wallet 9 calls `revoke` | `0xEDDcaC…` (squatter_09) | REVOKED | [`0xc03fb65a…`](https://explorer-studio.genlayer.com/tx/0xc03fb65a09f7b13ccc729c8642c77bce16187327bd1bf92778e641a9d0393519) |
| 31 | Wallet 10 calls `revoke` | `0x9b1AaD…` (squatter_10) | REVOKED | [`0xbd392e0e…`](https://explorer-studio.genlayer.com/tx/0xbd392e0eaeabe78c9c29d58bcf4ebadd989a9063f92223504dcc45e8d8ef91c0) |
| 32 | Wallet 11 calls `revoke` | `0x8a0810…` (squatter_11) | REVOKED | [`0xabd406f4…`](https://explorer-studio.genlayer.com/tx/0xabd406f4db3ff40d3fc1d97891e966276462f416d9f849d44eea71b057640d0f) |
| 33 | Wallet 12 calls `revoke` | `0xd8c4cf…` (squatter_12) | REVOKED | [`0xc289e05d…`](https://explorer-studio.genlayer.com/tx/0xc289e05d22af1ab997b5c06a85dede7bad1d77383b4f94c26d49c934c5e461b7) |
| 34 | Wallet 13 calls `revoke` | `0xa0765c…` (squatter_13) | REVOKED | [`0x146036d7…`](https://explorer-studio.genlayer.com/tx/0x146036d76e1705b12d993f5b2efd2961efd5edb1dad5c0c1401df28f1a12ea57) |
| 35 | Wallet 14 calls `revoke` | `0x1B4903…` (squatter_14) | REVOKED | [`0xc9e5583c…`](https://explorer-studio.genlayer.com/tx/0xc9e5583c83a9c80aaa1873d0b561d403274ad0f617d6ab92a4ba5cb70121af76) |
| 36 | Wallet 15 calls `revoke` | `0x57FBAD…` (squatter_15) | REVOKED | [`0x4b594a89…`](https://explorer-studio.genlayer.com/tx/0x4b594a896bfd47b150e9012776add7d69459c246cff20db7a0ab4fb6eaa5eb72) |
| 37 | Wallet 16 calls `revoke` | `0x360816…` (squatter_16) | REVOKED | [`0x47c48da9…`](https://explorer-studio.genlayer.com/tx/0x47c48da9164557239a62d60744e4f5d613f5b53e6bf9d4d921116bef5c102406) |
| 38 | **A second operator wallet calls `request_challenge` after the 16 claims were revoked** | `0x8CA658…` (operator2) | **challenge issued** | [`0xd9008ce7…`](https://explorer-studio.genlayer.com/tx/0xd9008ce7270dcc848982c297dc1d56af9dfd01aecb61b713fc55c3f7de117f3d) |
| 39 | **Second operator publishes its line and calls `verify`** | `0x8CA658…` (operator2) | **VERIFIED**, outcome `OK` | [`0x8b95178c…`](https://explorer-studio.genlayer.com/tx/0x8b95178c48489868035a501a3c475a3a76da8c5d76cc2e617c2343bbb4dc091c) |

## Reads

- `get_config` after the 16 unverified claims: `{"challenges_issued": 16, "max_verified_per_domain": 16}`
- `get_proof` for the operator: `{"checks": 1, "last_outcome": "OK", "status": "VERIFIED", "valid_until": "2027-03-03T22:02:27Z", "verified_now": true}`
- `is_verified` for the operator: `true`
- `get_proof` for wallet 1 after its failed verify: `{"checks": 1, "last_outcome": "LINE_MISSING", "status": "PENDING", "valid_until": "", "verified_now": false}`
- `verified_addresses` while all 16 unverified claims were still pending (only the operator is listed): `["0x3BC22C2B1926e6CA7e1C491116564D5c647Ee0e1"]`
- `get_proof` for the second operator: `{"checks": 1, "last_outcome": "OK", "status": "VERIFIED", "valid_until": "2027-03-03T22:09:11Z", "verified_now": true}`
- `verified_addresses` at the end: `["0x3BC22C2B1926e6CA7e1C491116564D5c647Ee0e1", "0x8CA65898290B282602825126e4f28Deac63A7A1A"]`
- `get_config` at the end: `{"challenges_issued": 18, "max_verified_per_domain": 16}`

## The expiry case

A challenge expires 72 hours after it is issued, which a same-day live run cannot wait for. It is covered in direct mode with the clock moved forward: `test_owner_verifies_after_the_unverified_claims_expire` (16 claims, 96 hours later an expired claim's `verify` returns FAILED and the operator still obtains and verifies a challenge) and `test_expired_verified_proofs_free_their_slots` (16 verified proofs lapse after 90 days and a new address verifies). Because an unverified claim never occupies a slot in the corrected contract, its expiry changes nothing for anyone else; the live run above shows the operator verifying while all 16 were still pending.

## Why it cannot happen again

The only bounded list is the domain's VERIFIED addresses (`max_verified_per_domain`: 16). A wallet enters it only when `verify` returns `OK`, which requires publishing a line on the site, and leaves it when its proof is revoked, fails a recheck, is replaced by a new challenge or has expired when the list is next used. `request_challenge` has no admission limit. See `TestAdmissionCannotBeSquatted` in `tests/direct/test_domain_proof.py` (8 tests; 50 in total).
