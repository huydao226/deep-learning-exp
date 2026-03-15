# Phi Layer Walkthrough

## Run Setup

- Model: `microsoft/phi-1_5`
- Device: `cuda`
- Dataset: `enVent_gen_Data.csv`
- Row index: `0`
- Emotion label: `anger`
- Focus token index: `94`
- Focus token: `:`
- Prompt mode: `classification_prompt`

## Text

### Source Text

people get under my skin. Like for example if an entitled customer shows up at my work and  demands to speak to my manager for a simple issue that I can resolve. This happens on almost a daily occurrence and it really makes me ....

### Model Input

Consider this list of emotions: anger, boredom, disgust, fear, guilt, joy, pride, relief, sadness, shame, surprise, trust, neutral. What are the inferred emotions in the following contexts? Context: people get under my skin. Like for example if an entitled customer shows up at my work and  demands to speak to my manager for a simple issue that I can resolve. This happens on almost a daily occurrence and it really makes me .... Answer:

## Activation Notes

Activation here means the hidden-state vector for each token at a given layer. Each layer transforms token vectors, so the numbers below show how the chosen token's representation changes.

## Tokens

| pos | token_id | token | decoded |
| --- | ---: | --- | --- |
| 0 | 19626 | `Consider` | `Consider` |
| 1 | 428 | `<sp>this` | ` this` |
| 2 | 1351 | `<sp>list` | ` list` |
| 3 | 286 | `<sp>of` | ` of` |
| 4 | 10825 | `<sp>emotions` | ` emotions` |
| 5 | 25 | `:` | `:` |
| 6 | 8993 | `<sp>anger` | ` anger` |
| 7 | 11 | `,` | `,` |
| 8 | 43515 | `<sp>boredom` | ` boredom` |
| 9 | 11 | `,` | `,` |
| 10 | 16234 | `<sp>disgust` | ` disgust` |
| 11 | 11 | `,` | `,` |
| 12 | 3252 | `<sp>fear` | ` fear` |
| 13 | 11 | `,` | `,` |
| 14 | 14934 | `<sp>guilt` | ` guilt` |
| 15 | 11 | `,` | `,` |
| 16 | 8716 | `<sp>joy` | ` joy` |
| 17 | 11 | `,` | `,` |
| 18 | 11293 | `<sp>pride` | ` pride` |
| 19 | 11 | `,` | `,` |
| 20 | 8259 | `<sp>relief` | ` relief` |
| 21 | 11 | `,` | `,` |
| 22 | 25303 | `<sp>sadness` | ` sadness` |
| 23 | 11 | `,` | `,` |
| 24 | 10195 | `<sp>shame` | ` shame` |
| 25 | 11 | `,` | `,` |
| 26 | 5975 | `<sp>surprise` | ` surprise` |
| 27 | 11 | `,` | `,` |
| 28 | 3774 | `<sp>trust` | ` trust` |
| 29 | 11 | `,` | `,` |
| 30 | 8500 | `<sp>neutral` | ` neutral` |
| 31 | 13 | `.` | `.` |
| 32 | 1867 | `<sp>What` | ` What` |
| 33 | 389 | `<sp>are` | ` are` |
| 34 | 262 | `<sp>the` | ` the` |
| 35 | 41240 | `<sp>inferred` | ` inferred` |
| 36 | 10825 | `<sp>emotions` | ` emotions` |
| 37 | 287 | `<sp>in` | ` in` |
| 38 | 262 | `<sp>the` | ` the` |
| 39 | 1708 | `<sp>following` | ` following` |
| 40 | 26307 | `<sp>contexts` | ` contexts` |
| 41 | 30 | `?` | `?` |
| 42 | 30532 | `<sp>Context` | ` Context` |
| 43 | 25 | `:` | `:` |
| 44 | 661 | `<sp>people` | ` people` |
| 45 | 651 | `<sp>get` | ` get` |
| 46 | 739 | `<sp>under` | ` under` |
| 47 | 616 | `<sp>my` | ` my` |
| 48 | 4168 | `<sp>skin` | ` skin` |
| 49 | 13 | `.` | `.` |
| 50 | 4525 | `<sp>Like` | ` Like` |
| 51 | 329 | `<sp>for` | ` for` |
| 52 | 1672 | `<sp>example` | ` example` |
| 53 | 611 | `<sp>if` | ` if` |
| 54 | 281 | `<sp>an` | ` an` |
| 55 | 9080 | `<sp>entitled` | ` entitled` |
| 56 | 6491 | `<sp>customer` | ` customer` |
| 57 | 2523 | `<sp>shows` | ` shows` |
| 58 | 510 | `<sp>up` | ` up` |
| 59 | 379 | `<sp>at` | ` at` |
| 60 | 616 | `<sp>my` | ` my` |
| 61 | 670 | `<sp>work` | ` work` |
| 62 | 290 | `<sp>and` | ` and` |
| 63 | 50286 | `  ` | `  ` |
| 64 | 9536 | `dem` | `dem` |
| 65 | 1746 | `ands` | `ands` |
| 66 | 284 | `<sp>to` | ` to` |
| 67 | 2740 | `<sp>speak` | ` speak` |
| 68 | 284 | `<sp>to` | ` to` |
| 69 | 616 | `<sp>my` | ` my` |
| 70 | 4706 | `<sp>manager` | ` manager` |
| 71 | 329 | `<sp>for` | ` for` |
| 72 | 257 | `<sp>a` | ` a` |
| 73 | 2829 | `<sp>simple` | ` simple` |
| 74 | 2071 | `<sp>issue` | ` issue` |
| 75 | 326 | `<sp>that` | ` that` |
| 76 | 314 | `<sp>I` | ` I` |
| 77 | 460 | `<sp>can` | ` can` |
| 78 | 10568 | `<sp>resolve` | ` resolve` |
| 79 | 13 | `.` | `.` |
| 80 | 770 | `<sp>This` | ` This` |
| 81 | 4325 | `<sp>happens` | ` happens` |
| 82 | 319 | `<sp>on` | ` on` |
| 83 | 2048 | `<sp>almost` | ` almost` |
| 84 | 257 | `<sp>a` | ` a` |
| 85 | 4445 | `<sp>daily` | ` daily` |
| 86 | 19810 | `<sp>occurrence` | ` occurrence` |
| 87 | 290 | `<sp>and` | ` and` |
| 88 | 340 | `<sp>it` | ` it` |
| 89 | 1107 | `<sp>really` | ` really` |
| 90 | 1838 | `<sp>makes` | ` makes` |
| 91 | 502 | `<sp>me` | ` me` |
| 92 | 19424 | `<sp>....` | `....` |
| 93 | 23998 | `<sp>Answer` | ` Answer` |
| 94 | 25 | `:` | `:` |

## Final Next-Token Predictions

| rank | token_id | token | probability |
| --- | ---: | --- | ---: |
| 1 | 46061 | ` Anger` | 0.154249 |
| 2 | 314 | ` I` | 0.073434 |
| 3 | 8993 | ` anger` | 0.068984 |
| 4 | 383 | ` The` | 0.068448 |
| 5 | 3167 | ` Dis` | 0.035234 |
| 6 | 2644 | `...` | 0.031831 |
| 7 | 347 | ` B` | 0.024027 |
| 8 | 7954 | ` angry` | 0.022749 |
| 9 | 14285 | ` frustration` | 0.016643 |
| 10 | 1305 | ` Fr` | 0.015393 |

## Layer Summary

| layer | kind | focus_norm | delta_l2 | cosine_prev | mean_abs_delta | max_abs |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 0 | embedding | 1.9212 | NA | NA | NA | 0.4902 |
| 1 | transformer_block_output | 15.2082 | 14.6564 | 0.3452 | 0.196647 | 5.5703 |
| 2 | transformer_block_output | 19.2342 | 8.3724 | 0.9079 | 0.143684 | 6.1562 |
| 3 | transformer_block_output | 23.3063 | 9.0427 | 0.9273 | 0.156153 | 6.4844 |
| 4 | transformer_block_output | 29.7271 | 14.3647 | 0.8808 | 0.248747 | 6.8516 |
| 5 | transformer_block_output | 31.9390 | 12.4584 | 0.9208 | 0.220675 | 6.9453 |
| 6 | transformer_block_output | 36.1542 | 15.7203 | 0.9007 | 0.279935 | 6.8281 |
| 7 | transformer_block_output | 38.7405 | 17.1914 | 0.8969 | 0.304755 | 7.1328 |
| 8 | transformer_block_output | 41.5665 | 16.8237 | 0.9146 | 0.295866 | 8.7266 |
| 9 | transformer_block_output | 44.7860 | 17.6850 | 0.9188 | 0.313302 | 10.0000 |
| 10 | transformer_block_output | 45.3636 | 18.8640 | 0.9125 | 0.331604 | 9.5781 |
| 11 | transformer_block_output | 51.0565 | 23.0414 | 0.8924 | 0.406591 | 10.3750 |
| 12 | transformer_block_output | 58.6349 | 27.0078 | 0.8878 | 0.471633 | 11.6406 |
| 13 | transformer_block_output | 63.7002 | 23.8457 | 0.9273 | 0.417024 | 13.1562 |
| 14 | transformer_block_output | 71.9455 | 26.8122 | 0.9290 | 0.464510 | 17.0156 |
| 15 | transformer_block_output | 79.5232 | 25.2122 | 0.9495 | 0.423405 | 22.2031 |
| 16 | transformer_block_output | 91.3785 | 29.4683 | 0.9499 | 0.468272 | 28.6094 |
| 17 | transformer_block_output | 106.0373 | 30.5862 | 0.9628 | 0.484886 | 35.8438 |
| 18 | transformer_block_output | 120.6511 | 31.3633 | 0.9699 | 0.512749 | 43.6250 |
| 19 | transformer_block_output | 135.8488 | 35.2803 | 0.9691 | 0.609196 | 47.8125 |
| 20 | transformer_block_output | 153.7936 | 36.5844 | 0.9757 | 0.606520 | 54.3750 |
| 21 | transformer_block_output | 172.4448 | 37.6557 | 0.9798 | 0.634730 | 59.2812 |
| 22 | transformer_block_output | 195.3174 | 43.3076 | 0.9799 | 0.713138 | 67.8750 |
| 23 | transformer_block_output | 220.2440 | 46.0251 | 0.9826 | 0.636096 | 78.3125 |
| 24 | transformer_block_output | 54.1603 | 184.9216 | 0.7228 | 2.049237 | 18.8438 |

## Per-Layer Focus Token Detail

### Layer 0 - embedding

- Focus token norm: `1.9212`; mean: `0.000885`; std: `0.042453`; max abs: `0.4902`
- Top active dimensions: 478:-0.4902, 1490:-0.4019, 1829:-0.3855, 1315:-0.3669, 1986:0.3567, 484:0.3462, 1970:0.3423, 1997:-0.3152

### Layer 1 - transformer_block_output

- Focus token norm: `15.2082`; mean: `-0.009076`; std: `0.336017`; max abs: `5.5703`
- Change vs previous layer: cosine `0.3452`, delta L2 `14.6564`, mean abs delta `0.196647`
- Top active dimensions: 474:-5.5703, 869:4.1211, 956:-3.1621, 1129:-3.0898, 293:-2.8672, 575:-2.7266, 941:-2.3633, 185:-2.3438
- Top changed dimensions: 474:-5.4302, 869:4.0468, 956:-3.1374, 1129:-3.0434, 293:-2.8714, 575:-2.7186, 941:-2.3350, 185:-2.3275

### Layer 2 - transformer_block_output

- Focus token norm: `19.2342`; mean: `-0.008944`; std: `0.425031`; max abs: `6.1562`
- Change vs previous layer: cosine `0.9079`, delta L2 `8.3724`, mean abs delta `0.143684`
- Top active dimensions: 474:-6.1562, 869:4.8203, 956:-3.8008, 1129:-3.2910, 185:-3.0391, 941:-2.9062, 293:-2.4883, 353:-2.4570
- Top changed dimensions: 725:-0.8373, 353:-0.8203, 1546:0.7827, 529:0.7158, 869:0.6992, 185:-0.6953, 956:-0.6387, 474:-0.5859

### Layer 3 - transformer_block_output

- Focus token norm: `23.3063`; mean: `-0.011387`; std: `0.515001`; max abs: `6.4844`
- Change vs previous layer: cosine `0.9273`, delta L2 `9.0427`, mean abs delta `0.156153`
- Top active dimensions: 474:-6.4844, 869:5.0586, 956:-4.6133, 1129:-4.3281, 293:-3.5273, 575:-3.5156, 185:-3.3281, 941:-3.1953
- Top changed dimensions: 575:-1.0820, 293:-1.0391, 1129:-1.0371, 956:-0.8125, 353:-0.7188, 113:0.6904, 168:0.6877, 1003:0.6785

### Layer 4 - transformer_block_output

- Focus token norm: `29.7271`; mean: `-0.011988`; std: `0.656934`; max abs: `6.8516`
- Change vs previous layer: cosine `0.8808`, delta L2 `14.3647`, mean abs delta `0.248747`
- Top active dimensions: 474:-6.8516, 575:-5.8906, 293:-5.6953, 956:-5.5273, 869:5.5000, 1129:-4.9375, 353:-3.7715, 941:-3.6113
- Top changed dimensions: 575:-2.3750, 293:-2.1680, 1983:0.9946, 1131:0.9524, 956:-0.9141, 1647:0.9019, 1728:0.9016, 298:0.8993

### Layer 5 - transformer_block_output

- Focus token norm: `31.9390`; mean: `-0.011461`; std: `0.705838`; max abs: `6.9453`
- Change vs previous layer: cosine `0.9208`, delta L2 `12.4584`, mean abs delta `0.220675`
- Top active dimensions: 474:-6.9453, 575:-6.4922, 956:-6.2070, 293:-6.0156, 1129:-5.7500, 869:5.7188, 353:-4.0938, 185:-3.8965
- Top changed dimensions: 773:0.9937, 497:-0.9727, 2045:0.9453, 1413:-0.9075, 978:0.8511, 1213:0.8311, 1496:0.8179, 1129:-0.8125

### Layer 6 - transformer_block_output

- Focus token norm: `36.1542`; mean: `-0.011057`; std: `0.799021`; max abs: `6.8281`
- Change vs previous layer: cosine `0.9007`, delta L2 `15.7203`, mean abs delta `0.279935`
- Top active dimensions: 575:-6.8281, 474:-6.7383, 956:-6.5234, 293:-6.4922, 869:5.6758, 1129:-5.6484, 353:-4.4414, 497:-4.2539
- Top changed dimensions: 402:1.4060, 1417:1.1147, 1389:1.1045, 1589:1.0835, 1201:1.0500, 1034:1.0254, 32:-1.0244, 759:-1.0146

### Layer 7 - transformer_block_output

- Focus token norm: `38.7405`; mean: `-0.013053`; std: `0.856162`; max abs: `7.1328`
- Change vs previous layer: cosine `0.8969`, delta L2 `17.1914`, mean abs delta `0.304755`
- Top active dimensions: 956:-7.1328, 575:-6.9570, 474:-6.1406, 1129:-5.9727, 869:5.9727, 293:-5.3438, 497:-4.4492, 353:-4.0664
- Top changed dimensions: 1299:1.3267, 539:1.2715, 2044:1.2520, 1542:1.1758, 274:-1.1719, 293:1.1484, 601:-1.1323, 636:-1.1089

### Layer 8 - transformer_block_output

- Focus token norm: `41.5665`; mean: `-0.014130`; std: `0.918614`; max abs: `8.7266`
- Change vs previous layer: cosine `0.9146`, delta L2 `16.8237`, mean abs delta `0.295866`
- Top active dimensions: 575:-8.7266, 956:-8.0703, 293:-6.6055, 1129:-6.4531, 474:-6.2656, 869:6.1094, 497:-4.4766, 185:-3.9316
- Top changed dimensions: 575:-1.7695, 709:1.3604, 1737:1.3000, 1780:-1.2791, 293:-1.2617, 145:1.1738, 2000:1.1436, 2001:-1.1284

### Layer 9 - transformer_block_output

- Focus token norm: `44.7860`; mean: `-0.017830`; std: `0.989721`; max abs: `10.0000`
- Change vs previous layer: cosine `0.9188`, delta L2 `17.6850`, mean abs delta `0.313302`
- Top active dimensions: 575:-10.0000, 956:-8.8281, 1129:-8.1328, 293:-7.5312, 474:-6.9258, 869:6.7578, 497:-4.3906, 353:-4.1406
- Top changed dimensions: 1129:-1.6797, 1801:-1.5527, 1800:-1.4312, 868:1.4214, 575:-1.2734, 1464:-1.2227, 200:-1.1953, 2000:1.1650

### Layer 10 - transformer_block_output

- Focus token norm: `45.3636`; mean: `-0.016327`; std: `1.002514`; max abs: `9.5781`
- Change vs previous layer: cosine `0.9125`, delta L2 `18.8640`, mean abs delta `0.331604`
- Top active dimensions: 956:-9.5781, 575:-9.0781, 1129:-8.3203, 869:7.0078, 474:-6.9336, 293:-6.1562, 329:4.1250, 1614:3.9609
- Top changed dimensions: 1499:1.6079, 1119:-1.5762, 795:-1.3870, 293:1.3750, 1789:-1.3540, 117:1.3223, 354:-1.3145, 1336:1.3105

### Layer 11 - transformer_block_output

- Focus token norm: `51.0565`; mean: `-0.013494`; std: `1.128394`; max abs: `10.3750`
- Change vs previous layer: cosine `0.8924`, delta L2 `23.0414`, mean abs delta `0.406591`
- Top active dimensions: 956:-10.3750, 1129:-8.6250, 575:-8.5391, 869:7.0352, 474:-7.0352, 293:-6.4766, 1614:5.8594, 329:4.8125
- Top changed dimensions: 1614:1.8984, 245:-1.8936, 1996:-1.7347, 188:1.6392, 1546:-1.5996, 599:-1.4873, 452:1.4854, 1216:-1.4785

### Layer 12 - transformer_block_output

- Focus token norm: `58.6349`; mean: `-0.012621`; std: `1.295916`; max abs: `11.6406`
- Change vs previous layer: cosine `0.8878`, delta L2 `27.0078`, mean abs delta `0.471633`
- Top active dimensions: 956:-11.6406, 1129:-10.3984, 575:-10.1797, 293:-10.0547, 1614:7.2930, 869:6.8477, 474:-6.7227, 329:4.9883
- Top changed dimensions: 293:-3.5781, 649:-1.9663, 320:1.9639, 892:-1.8770, 1037:1.8730, 1829:-1.7988, 1129:-1.7734, 1130:-1.7598

### Layer 13 - transformer_block_output

- Focus token norm: `63.7002`; mean: `-0.016217`; std: `1.407840`; max abs: `13.1562`
- Change vs previous layer: cosine `0.9273`, delta L2 `23.8457`, mean abs delta `0.417024`
- Top active dimensions: 956:-13.1562, 293:-12.4375, 575:-11.8203, 1129:-11.4062, 1614:9.1016, 869:6.9648, 474:-6.4922, 329:5.7656
- Top changed dimensions: 293:-2.3828, 962:1.9121, 1546:-1.8320, 58:1.8223, 1614:1.8086, 1445:-1.7793, 1048:1.7754, 1454:-1.7139

### Layer 14 - transformer_block_output

- Focus token norm: `71.9455`; mean: `-0.019370`; std: `1.590056`; max abs: `17.0156`
- Change vs previous layer: cosine `0.9290`, delta L2 `26.8122`, mean abs delta `0.464510`
- Top active dimensions: 293:-17.0156, 575:-15.1406, 1129:-14.9453, 956:-14.4219, 1614:11.9766, 869:7.6758, 329:6.7930, 474:-6.2656
- Top changed dimensions: 293:-4.5781, 1129:-3.5391, 575:-3.3203, 1614:2.8750, 151:1.9285, 1583:-1.8984, 1904:-1.7324, 2044:-1.7109

### Layer 15 - transformer_block_output

- Focus token norm: `79.5232`; mean: `-0.021033`; std: `1.757534`; max abs: `22.2031`
- Change vs previous layer: cosine `0.9495`, delta L2 `25.2122`, mean abs delta `0.423405`
- Top active dimensions: 293:-22.2031, 575:-20.2500, 1129:-18.1406, 956:-15.6641, 1614:15.3203, 869:8.0078, 329:7.6758, 474:-6.3164
- Top changed dimensions: 293:-5.1875, 575:-5.1094, 1614:3.3438, 1129:-3.1953, 263:1.9375, 1832:1.8398, 392:-1.8164, 1725:-1.7090

### Layer 16 - transformer_block_output

- Focus token norm: `91.3785`; mean: `-0.023248`; std: `2.019558`; max abs: `28.6094`
- Change vs previous layer: cosine `0.9499`, delta L2 `29.4683`, mean abs delta `0.468272`
- Top active dimensions: 293:-28.6094, 575:-27.7500, 1614:23.8594, 1129:-21.7969, 956:-17.3281, 329:8.6328, 869:8.0391, 962:6.0586
- Top changed dimensions: 1614:8.5391, 575:-7.5000, 293:-6.4062, 1129:-3.6562, 600:-2.5898, 763:2.2129, 519:2.0234, 234:1.9648

### Layer 17 - transformer_block_output

- Focus token norm: `106.0373`; mean: `-0.026275`; std: `2.343540`; max abs: `35.8438`
- Change vs previous layer: cosine `0.9628`, delta L2 `30.5862`, mean abs delta `0.484886`
- Top active dimensions: 575:-35.8438, 293:-35.7500, 1614:32.0312, 1129:-25.8594, 956:-20.0938, 329:9.8828, 869:7.6523, 599:-6.8906
- Top changed dimensions: 1614:8.1719, 575:-8.0938, 293:-7.1406, 1129:-4.0625, 956:-2.7656, 1817:-2.3066, 232:-2.0117, 747:-1.9375

### Layer 18 - transformer_block_output

- Focus token norm: `120.6511`; mean: `-0.030530`; std: `2.666513`; max abs: `43.6250`
- Change vs previous layer: cosine `0.9699`, delta L2 `31.3633`, mean abs delta `0.512749`
- Top active dimensions: 575:-43.6250, 293:-40.6250, 1614:40.5312, 1129:-29.8906, 956:-22.0000, 329:10.0312, 869:7.6875, 599:-7.0664
- Top changed dimensions: 1614:8.5000, 575:-7.7812, 293:-4.8750, 1129:-4.0312, 862:3.8740, 303:2.1479, 1792:-2.1348, 1263:2.1211

### Layer 19 - transformer_block_output

- Focus token norm: `135.8488`; mean: `-0.028496`; std: `3.002461`; max abs: `47.8125`
- Change vs previous layer: cosine `0.9691`, delta L2 `35.2803`, mean abs delta `0.609196`
- Top active dimensions: 575:-47.8125, 1614:46.3750, 293:-43.0625, 1129:-33.6875, 956:-25.0000, 329:11.0938, 1263:9.4219, 263:9.2891
- Top changed dimensions: 1614:5.8438, 575:-4.1875, 263:4.0078, 1129:-3.7969, 956:-3.0000, 1263:2.9336, 133:2.9102, 896:-2.7207

### Layer 20 - transformer_block_output

- Focus token norm: `153.7936`; mean: `-0.032906`; std: `3.399062`; max abs: `54.3750`
- Change vs previous layer: cosine `0.9757`, delta L2 `36.5844`, mean abs delta `0.606520`
- Top active dimensions: 575:-54.3750, 1614:53.6250, 293:-47.7188, 1129:-38.5625, 956:-27.8125, 329:12.8750, 1263:12.7812, 862:12.5625
- Top changed dimensions: 1614:7.2500, 862:6.6914, 575:-6.5625, 1129:-4.8750, 293:-4.6562, 778:-4.5938, 1263:3.3594, 896:-2.9492

### Layer 21 - transformer_block_output

- Focus token norm: `172.4448`; mean: `-0.031524`; std: `3.811328`; max abs: `59.2812`
- Change vs previous layer: cosine `0.9798`, delta L2 `37.6557`, mean abs delta `0.634730`
- Top active dimensions: 575:-59.2812, 1614:58.7500, 293:-51.0625, 1129:-42.1875, 956:-30.8906, 1263:19.1250, 862:15.8672, 263:15.3438
- Top changed dimensions: 1263:6.3438, 1614:5.1250, 575:-4.9062, 778:-4.6953, 1129:-3.6250, 293:-3.3438, 862:3.3047, 886:-3.2930

### Layer 22 - transformer_block_output

- Focus token norm: `195.3174`; mean: `-0.042936`; std: `4.316787`; max abs: `67.8750`
- Change vs previous layer: cosine `0.9799`, delta L2 `43.3076`, mean abs delta `0.713138`
- Top active dimensions: 575:-67.8750, 1614:66.8750, 293:-53.4688, 1129:-48.0000, 956:-38.5625, 1263:24.2500, 263:20.6562, 862:15.8438
- Top changed dimensions: 575:-8.5938, 1614:8.1250, 956:-7.6719, 1129:-5.8125, 263:5.3125, 1263:5.1250, 962:-4.8047, 886:-4.4062

### Layer 23 - transformer_block_output

- Focus token norm: `220.2440`; mean: `-0.050886`; std: `4.867674`; max abs: `78.3125`
- Change vs previous layer: cosine `0.9826`, delta L2 `46.0251`, mean abs delta `0.636096`
- Top active dimensions: 575:-78.3125, 1614:78.0625, 293:-63.4375, 956:-58.8438, 1129:-52.6250, 1263:28.2031, 862:23.5781, 263:20.8594
- Top changed dimensions: 956:-20.2812, 1614:11.1875, 575:-10.4375, 293:-9.9688, 862:7.7344, 377:7.3320, 778:-6.2656, 841:-4.6719

### Layer 24 - transformer_block_output

- Focus token norm: `54.1603`; mean: `0.031020`; std: `1.196675`; max abs: `18.8438`
- Change vs previous layer: cosine `0.7228`, delta L2 `184.9216`, mean abs delta `2.049237`
- Top active dimensions: 862:18.8438, 1263:11.8672, 778:-8.1953, 263:8.1562, 1817:-6.7109, 167:-5.0039, 329:4.7188, 250:4.3594
- Top changed dimensions: 575:78.2144, 1614:-76.9766, 293:59.2148, 956:58.5796, 1129:53.2095, 1263:-16.3359, 329:-12.7969, 263:-12.7031
