# Phi Layer Walkthrough

## Run Setup

- Model: `microsoft/phi-1_5`
- Device: `cuda`
- Dataset: `enVent_gen_Data.csv`
- Row index: `0`
- Emotion label: `anger`
- Focus token index: `48`
- Focus token: `<sp>....`
- Prompt mode: `raw_text`

## Text

### Source Text

people get under my skin. Like for example if an entitled customer shows up at my work and  demands to speak to my manager for a simple issue that I can resolve. This happens on almost a daily occurrence and it really makes me ....

### Model Input

people get under my skin. Like for example if an entitled customer shows up at my work and  demands to speak to my manager for a simple issue that I can resolve. This happens on almost a daily occurrence and it really makes me ....

## Activation Notes

Activation here means the hidden-state vector for each token at a given layer. Each layer transforms token vectors, so the numbers below show how the chosen token's representation changes.

## Tokens

| pos | token_id | token | decoded |
| --- | ---: | --- | --- |
| 0 | 15332 | `people` | `people` |
| 1 | 651 | `<sp>get` | ` get` |
| 2 | 739 | `<sp>under` | ` under` |
| 3 | 616 | `<sp>my` | ` my` |
| 4 | 4168 | `<sp>skin` | ` skin` |
| 5 | 13 | `.` | `.` |
| 6 | 4525 | `<sp>Like` | ` Like` |
| 7 | 329 | `<sp>for` | ` for` |
| 8 | 1672 | `<sp>example` | ` example` |
| 9 | 611 | `<sp>if` | ` if` |
| 10 | 281 | `<sp>an` | ` an` |
| 11 | 9080 | `<sp>entitled` | ` entitled` |
| 12 | 6491 | `<sp>customer` | ` customer` |
| 13 | 2523 | `<sp>shows` | ` shows` |
| 14 | 510 | `<sp>up` | ` up` |
| 15 | 379 | `<sp>at` | ` at` |
| 16 | 616 | `<sp>my` | ` my` |
| 17 | 670 | `<sp>work` | ` work` |
| 18 | 290 | `<sp>and` | ` and` |
| 19 | 50286 | `  ` | `  ` |
| 20 | 9536 | `dem` | `dem` |
| 21 | 1746 | `ands` | `ands` |
| 22 | 284 | `<sp>to` | ` to` |
| 23 | 2740 | `<sp>speak` | ` speak` |
| 24 | 284 | `<sp>to` | ` to` |
| 25 | 616 | `<sp>my` | ` my` |
| 26 | 4706 | `<sp>manager` | ` manager` |
| 27 | 329 | `<sp>for` | ` for` |
| 28 | 257 | `<sp>a` | ` a` |
| 29 | 2829 | `<sp>simple` | ` simple` |
| 30 | 2071 | `<sp>issue` | ` issue` |
| 31 | 326 | `<sp>that` | ` that` |
| 32 | 314 | `<sp>I` | ` I` |
| 33 | 460 | `<sp>can` | ` can` |
| 34 | 10568 | `<sp>resolve` | ` resolve` |
| 35 | 13 | `.` | `.` |
| 36 | 770 | `<sp>This` | ` This` |
| 37 | 4325 | `<sp>happens` | ` happens` |
| 38 | 319 | `<sp>on` | ` on` |
| 39 | 2048 | `<sp>almost` | ` almost` |
| 40 | 257 | `<sp>a` | ` a` |
| 41 | 4445 | `<sp>daily` | ` daily` |
| 42 | 19810 | `<sp>occurrence` | ` occurrence` |
| 43 | 290 | `<sp>and` | ` and` |
| 44 | 340 | `<sp>it` | ` it` |
| 45 | 1107 | `<sp>really` | ` really` |
| 46 | 1838 | `<sp>makes` | ` makes` |
| 47 | 502 | `<sp>me` | ` me` |
| 48 | 19424 | `<sp>....` | `....` |

## Final Next-Token Predictions

| rank | token_id | token | probability |
| --- | ---: | --- | ---: |
| 1 | 198 | `\n` | 0.310713 |
| 2 | 880 | ` well` | 0.093293 |
| 3 | 314 | ` I` | 0.048400 |
| 4 | 1 | `"` | 0.036534 |
| 5 | 220 | ` ` | 0.033789 |
| 6 | 4053 | `well` | 0.022508 |
| 7 | 290 | ` and` | 0.011586 |
| 8 | 14718 | ` frustrated` | 0.011496 |
| 9 | 986 | `...` | 0.011056 |
| 10 | 632 | ` It` | 0.010549 |

## Layer Summary

| layer | kind | focus_norm | delta_l2 | cosine_prev | mean_abs_delta | max_abs |
| ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 0 | embedding | 1.1977 | NA | NA | NA | 0.0865 |
| 1 | transformer_block_output | 27.1346 | 26.9471 | 0.1781 | 0.472351 | 2.3770 |
| 2 | transformer_block_output | 32.2769 | 12.1559 | 0.9307 | 0.209763 | 3.2773 |
| 3 | transformer_block_output | 34.4043 | 9.9414 | 0.9575 | 0.173751 | 4.0312 |
| 4 | transformer_block_output | 39.1957 | 14.1278 | 0.9345 | 0.245661 | 4.5820 |
| 5 | transformer_block_output | 43.0269 | 15.1614 | 0.9362 | 0.267358 | 5.0547 |
| 6 | transformer_block_output | 45.9119 | 14.4468 | 0.9493 | 0.254953 | 5.3828 |
| 7 | transformer_block_output | 50.0366 | 15.7314 | 0.9498 | 0.273874 | 5.3086 |
| 8 | transformer_block_output | 53.6772 | 16.5696 | 0.9514 | 0.289514 | 5.5156 |
| 9 | transformer_block_output | 60.8782 | 21.6990 | 0.9359 | 0.382799 | 6.0391 |
| 10 | transformer_block_output | 64.6500 | 17.4880 | 0.9630 | 0.311133 | 6.6992 |
| 11 | transformer_block_output | 69.2457 | 17.7856 | 0.9670 | 0.310602 | 7.3359 |
| 12 | transformer_block_output | 78.0169 | 23.7300 | 0.9550 | 0.418793 | 8.6406 |
| 13 | transformer_block_output | 86.1274 | 21.7545 | 0.9697 | 0.383943 | 9.6875 |
| 14 | transformer_block_output | 92.7654 | 23.0471 | 0.9695 | 0.395180 | 10.8047 |
| 15 | transformer_block_output | 98.2704 | 22.6034 | 0.9736 | 0.367156 | 16.3125 |
| 16 | transformer_block_output | 104.3181 | 24.3148 | 0.9729 | 0.409184 | 21.9375 |
| 17 | transformer_block_output | 112.7702 | 25.5900 | 0.9752 | 0.374878 | 31.5625 |
| 18 | transformer_block_output | 122.8201 | 25.6482 | 0.9799 | 0.406289 | 38.7188 |
| 19 | transformer_block_output | 132.6422 | 26.4102 | 0.9816 | 0.435913 | 44.4062 |
| 20 | transformer_block_output | 148.2345 | 32.8388 | 0.9788 | 0.509228 | 54.8125 |
| 21 | transformer_block_output | 160.8889 | 32.8590 | 0.9807 | 0.537970 | 60.7812 |
| 22 | transformer_block_output | 173.3303 | 32.5577 | 0.9838 | 0.513755 | 68.4375 |
| 23 | transformer_block_output | 194.9951 | 41.8174 | 0.9811 | 0.525787 | 79.0625 |
| 24 | transformer_block_output | 53.4152 | 159.6729 | 0.7383 | 1.728853 | 10.9766 |

## Per-Layer Focus Token Detail

### Layer 0 - embedding

- Focus token norm: `1.1977`; mean: `-0.000493`; std: `0.026468`; max abs: `0.0865`
- Top active dimensions: 1222:-0.0865, 1148:-0.0828, 1448:0.0796, 1291:-0.0786, 1279:0.0781, 1532:0.0747, 1940:0.0742, 920:-0.0740

### Layer 1 - transformer_block_output

- Focus token norm: `27.1346`; mean: `0.000840`; std: `0.599742`; max abs: `2.3770`
- Change vs previous layer: cosine `0.1781`, delta L2 `26.9471`, mean abs delta `0.472351`
- Top active dimensions: 474:-2.3770, 1753:2.2754, 1526:2.2402, 276:-2.1973, 220:2.1016, 718:-2.0586, 156:-1.9775, 1626:-1.9727
- Top changed dimensions: 474:-2.3567, 1753:2.2999, 1526:2.2692, 276:-2.1888, 718:-2.1107, 220:2.0780, 1626:-2.0233, 156:-1.9859

### Layer 2 - transformer_block_output

- Focus token norm: `32.2769`; mean: `0.002219`; std: `0.713397`; max abs: `3.2773`
- Change vs previous layer: cosine `0.9307`, delta L2 `12.1559`, mean abs delta `0.209763`
- Top active dimensions: 1753:3.2773, 474:-3.0000, 718:-2.3672, 1626:-2.3613, 276:-2.3047, 1526:2.2773, 1465:-2.1484, 1133:-2.1387
- Top changed dimensions: 799:-1.0264, 1753:1.0020, 293:0.9199, 15:0.8882, 790:0.8804, 135:-0.8779, 1129:0.8779, 134:0.8569

### Layer 3 - transformer_block_output

- Focus token norm: `34.4043`; mean: `0.002760`; std: `0.760415`; max abs: `4.0312`
- Change vs previous layer: cosine `0.9575`, delta L2 `9.9414`, mean abs delta `0.173751`
- Top active dimensions: 1753:4.0312, 474:-3.1699, 1626:-3.0859, 718:-2.7207, 35:2.5898, 754:-2.4980, 280:2.4727, 1526:2.3906
- Top changed dimensions: 2033:0.9216, 55:0.7988, 1753:0.7539, 1729:0.7295, 1626:-0.7246, 1557:-0.7202, 353:-0.6660, 1228:0.6455

### Layer 4 - transformer_block_output

- Focus token norm: `39.1957`; mean: `0.000891`; std: `0.866322`; max abs: `4.5820`
- Change vs previous layer: cosine `0.9345`, delta L2 `14.1278`, mean abs delta `0.245661`
- Top active dimensions: 1753:4.5820, 35:3.5918, 1626:-3.4316, 55:3.2500, 718:-3.1895, 474:-3.1465, 276:-2.9102, 1817:2.8906
- Top changed dimensions: 1546:-1.5664, 920:-1.1440, 1228:1.0264, 1932:1.0083, 35:1.0020, 55:0.9531, 411:-0.9370, 353:-0.9238

### Layer 5 - transformer_block_output

- Focus token norm: `43.0269`; mean: `0.002946`; std: `0.950997`; max abs: `5.0547`
- Change vs previous layer: cosine `0.9362`, delta L2 `15.1614`, mean abs delta `0.267358`
- Top active dimensions: 1753:5.0547, 1626:-4.0430, 35:3.9609, 1817:3.7754, 994:3.5703, 280:3.4434, 55:3.4082, 754:-3.2422
- Top changed dimensions: 1997:1.4275, 1742:1.1230, 996:1.0876, 432:-1.0840, 1663:-1.0020, 946:0.9824, 180:-0.9736, 994:0.9434

### Layer 6 - transformer_block_output

- Focus token norm: `45.9119`; mean: `0.002113`; std: `1.014764`; max abs: `5.3828`
- Change vs previous layer: cosine `0.9493`, delta L2 `14.4468`, mean abs delta `0.254953`
- Top active dimensions: 1753:5.3828, 1626:-4.4844, 35:4.2539, 55:3.9766, 1817:3.7637, 280:3.7520, 1526:3.5645, 994:3.5547
- Top changed dimensions: 575:-1.3281, 21:-1.0840, 166:-1.0176, 1796:0.9800, 901:-0.9727, 1280:0.9404, 23:0.9309, 293:-0.9082

### Layer 7 - transformer_block_output

- Focus token norm: `50.0366`; mean: `0.001433`; std: `1.105932`; max abs: `5.3086`
- Change vs previous layer: cosine `0.9498`, delta L2 `15.7314`, mean abs delta `0.273874`
- Top active dimensions: 1753:5.3086, 1626:-5.1562, 35:4.6562, 1817:4.3945, 55:4.2227, 353:-4.0859, 166:-4.0508, 1526:3.9746
- Top changed dimensions: 828:-1.3081, 1546:-1.1914, 293:1.1621, 1259:1.1580, 258:-1.1509, 576:-1.0479, 486:1.0068, 1426:-1.0054

### Layer 8 - transformer_block_output

- Focus token norm: `53.6772`; mean: `-0.000805`; std: `1.186400`; max abs: `5.5156`
- Change vs previous layer: cosine `0.9514`, delta L2 `16.5696`, mean abs delta `0.289514`
- Top active dimensions: 1753:5.5156, 1626:-5.4727, 35:5.1680, 55:4.9180, 1526:4.8672, 166:-4.8438, 1817:4.7539, 353:-3.9395
- Top changed dimensions: 293:-1.8125, 1057:1.4805, 575:-1.3525, 1213:-1.3115, 1082:-1.2598, 1546:1.2129, 1023:-1.1904, 1861:1.1221

### Layer 9 - transformer_block_output

- Focus token norm: `60.8782`; mean: `-0.002977`; std: `1.345557`; max abs: `6.0391`
- Change vs previous layer: cosine `0.9359`, delta L2 `21.6990`, mean abs delta `0.382799`
- Top active dimensions: 1626:-6.0391, 35:5.8125, 55:5.6484, 1817:5.5547, 1526:5.5508, 1753:5.5156, 166:-5.2539, 1087:-4.6562
- Top changed dimensions: 337:1.7764, 1409:-1.7422, 173:-1.7054, 1677:1.4561, 1691:-1.4473, 717:-1.4443, 348:1.4443, 1870:1.3926

### Layer 10 - transformer_block_output

- Focus token norm: `64.6500`; mean: `-0.000777`; std: `1.428925`; max abs: `6.6992`
- Change vs previous layer: cosine `0.9630`, delta L2 `17.4880`, mean abs delta `0.311133`
- Top active dimensions: 35:6.6992, 1626:-6.1680, 55:6.1367, 1817:5.9609, 1526:5.9102, 166:-5.3594, 1753:5.1914, 1087:-4.8047
- Top changed dimensions: 1153:1.3789, 1787:1.3408, 1104:-1.1992, 1644:-1.1768, 1313:-1.1533, 1255:1.1523, 655:1.1074, 1683:-1.0972

### Layer 11 - transformer_block_output

- Focus token norm: `69.2457`; mean: `-0.001094`; std: `1.530502`; max abs: `7.3359`
- Change vs previous layer: cosine `0.9670`, delta L2 `17.7856`, mean abs delta `0.310602`
- Top active dimensions: 55:7.3359, 35:7.1289, 1626:-6.3008, 1526:6.2500, 1817:6.0625, 166:-5.7695, 1136:-5.5352, 1924:-5.1016
- Top changed dimensions: 575:-1.8398, 1605:1.3613, 889:-1.3069, 1411:-1.2852, 450:-1.2327, 153:-1.2168, 55:1.1992, 1336:-1.1787

### Layer 12 - transformer_block_output

- Focus token norm: `78.0169`; mean: `-0.001700`; std: `1.724365`; max abs: `8.6406`
- Change vs previous layer: cosine `0.9550`, delta L2 `23.7300`, mean abs delta `0.418793`
- Top active dimensions: 55:8.6406, 1626:-7.8672, 1817:7.7500, 35:7.0625, 1526:7.0234, 1136:-6.4961, 119:-5.7344, 1614:5.5742
- Top changed dimensions: 1940:1.8142, 1817:1.6875, 1092:-1.5981, 1456:-1.5859, 1671:1.5850, 1789:-1.5840, 564:-1.5781, 1626:-1.5664

### Layer 13 - transformer_block_output

- Focus token norm: `86.1274`; mean: `-0.000573`; std: `1.903628`; max abs: `9.6875`
- Change vs previous layer: cosine `0.9697`, delta L2 `21.7545`, mean abs delta `0.383943`
- Top active dimensions: 55:9.6875, 1817:9.2969, 1626:-8.2734, 1526:8.0469, 35:7.2969, 119:-6.5000, 1924:-6.3672, 1136:-6.2656
- Top changed dimensions: 403:1.7461, 575:-1.6875, 105:1.5981, 1817:1.5469, 1932:1.4592, 1129:-1.4375, 1291:-1.4219, 1480:-1.4111

### Layer 14 - transformer_block_output

- Focus token norm: `92.7654`; mean: `-0.003993`; std: `2.050342`; max abs: `10.8047`
- Change vs previous layer: cosine `0.9695`, delta L2 `23.0471`, mean abs delta `0.395180`
- Top active dimensions: 55:10.8047, 575:-9.9688, 1817:9.8984, 1626:-8.8828, 1614:8.5391, 1526:8.3203, 35:7.5430, 778:7.0078
- Top changed dimensions: 575:-4.1406, 293:-3.1895, 1614:2.7422, 1142:1.7598, 1129:-1.6309, 645:-1.5947, 985:1.5903, 1825:1.5869

### Layer 15 - transformer_block_output

- Focus token norm: `98.2704`; mean: `-0.008607`; std: `2.172003`; max abs: `16.3125`
- Change vs previous layer: cosine `0.9736`, delta L2 `22.6034`, mean abs delta `0.367156`
- Top active dimensions: 575:-16.3125, 1614:13.5000, 55:11.0156, 293:-10.1719, 1817:9.9766, 1626:-9.4766, 1526:8.6641, 35:7.4453
- Top changed dimensions: 575:-6.3438, 1614:4.9609, 293:-4.6172, 1129:-2.8906, 823:1.7578, 347:-1.6289, 634:1.5625, 86:1.5303

### Layer 16 - transformer_block_output

- Focus token norm: `104.3181`; mean: `-0.013022`; std: `2.305652`; max abs: `21.9375`
- Change vs previous layer: cosine `0.9729`, delta L2 `24.3148`, mean abs delta `0.409184`
- Top active dimensions: 575:-21.9375, 1614:17.9062, 293:-13.5469, 55:11.2812, 1817:9.4375, 1526:9.2344, 1626:-9.2031, 1796:8.0391
- Top changed dimensions: 575:-5.6250, 1614:4.4062, 293:-3.3750, 1129:-2.6328, 862:-1.8809, 1318:-1.7070, 1796:1.6328, 1432:-1.6211

### Layer 17 - transformer_block_output

- Focus token norm: `112.7702`; mean: `-0.022045`; std: `2.492404`; max abs: `31.5625`
- Change vs previous layer: cosine `0.9752`, delta L2 `25.5900`, mean abs delta `0.374878`
- Top active dimensions: 575:-31.5625, 1614:26.4844, 293:-20.5938, 55:12.0078, 1526:9.8750, 1129:-9.3359, 1626:-9.0391, 1817:8.9531
- Top changed dimensions: 575:-9.6250, 1614:8.5781, 293:-7.0469, 1129:-3.1016, 956:-1.9922, 377:-1.7227, 1790:-1.5273, 133:-1.4980

### Layer 18 - transformer_block_output

- Focus token norm: `122.8201`; mean: `-0.026557`; std: `2.714500`; max abs: `38.7188`
- Change vs previous layer: cosine `0.9799`, delta L2 `25.6482`, mean abs delta `0.406289`
- Top active dimensions: 575:-38.7188, 1614:34.9062, 293:-24.7188, 55:12.5703, 1129:-11.4844, 1526:10.4297, 1626:-9.6484, 778:9.6172
- Top changed dimensions: 1614:8.4219, 575:-7.1562, 293:-4.1250, 263:2.3359, 1129:-2.1484, 799:-1.7754, 1432:1.7444, 167:-1.7305

### Layer 19 - transformer_block_output

- Focus token norm: `132.6422`; mean: `-0.027743`; std: `2.931591`; max abs: `44.4062`
- Change vs previous layer: cosine `0.9816`, delta L2 `26.4102`, mean abs delta `0.435913`
- Top active dimensions: 575:-44.4062, 1614:41.5000, 293:-27.8281, 1129:-14.8750, 55:11.7656, 263:11.2969, 1526:11.2500, 1626:-9.8906
- Top changed dimensions: 1614:6.5938, 575:-5.6875, 1129:-3.3906, 293:-3.1094, 263:3.0703, 640:1.8145, 862:1.7910, 1353:-1.7607

### Layer 20 - transformer_block_output

- Focus token norm: `148.2345`; mean: `-0.034886`; std: `3.276165`; max abs: `54.8125`
- Change vs previous layer: cosine `0.9788`, delta L2 `32.8388`, mean abs delta `0.509228`
- Top active dimensions: 575:-54.8125, 1614:51.0938, 293:-33.7500, 1129:-20.9688, 263:13.5234, 55:12.2344, 1526:11.6875, 1796:11.2031
- Top changed dimensions: 575:-10.4062, 1614:9.5938, 1129:-6.0938, 293:-5.9219, 1261:-4.5742, 133:-2.7480, 157:2.4785, 167:-2.3711

### Layer 21 - transformer_block_output

- Focus token norm: `160.8889`; mean: `-0.037032`; std: `3.555852`; max abs: `60.7812`
- Change vs previous layer: cosine `0.9807`, delta L2 `32.8590`, mean abs delta `0.537970`
- Top active dimensions: 575:-60.7812, 1614:57.2188, 293:-33.3125, 1129:-26.5938, 263:18.8750, 956:-14.7188, 1261:-12.8281, 55:12.8047
- Top changed dimensions: 1614:6.1250, 575:-5.9688, 1129:-5.6250, 263:5.3516, 133:-4.8125, 956:-3.7266, 1261:-3.0625, 886:-2.8750

### Layer 22 - transformer_block_output

- Focus token norm: `173.3303`; mean: `-0.046028`; std: `3.830753`; max abs: `68.4375`
- Change vs previous layer: cosine `0.9838`, delta L2 `32.5577`, mean abs delta `0.513755`
- Top active dimensions: 575:-68.4375, 1614:64.8125, 293:-34.5000, 1129:-31.2656, 263:20.5469, 956:-20.1875, 133:-17.4375, 886:-16.5469
- Top changed dimensions: 575:-7.6562, 1614:7.5938, 133:-6.6562, 956:-5.4688, 1129:-4.6719, 886:-4.6719, 577:-3.2227, 778:-3.0820

### Layer 23 - transformer_block_output

- Focus token norm: `194.9951`; mean: `-0.053610`; std: `4.309543`; max abs: `79.0625`
- Change vs previous layer: cosine `0.9811`, delta L2 `41.8174`, mean abs delta `0.525787`
- Top active dimensions: 575:-79.0625, 1614:77.1250, 956:-43.6250, 293:-38.5625, 1129:-35.2188, 133:-24.4688, 263:23.2188, 886:-18.3281
- Top changed dimensions: 956:-23.4375, 1614:12.3125, 575:-10.6250, 133:-7.0312, 725:4.3633, 293:-4.0625, 1129:-3.9531, 896:3.7891

### Layer 24 - transformer_block_output

- Focus token norm: `53.4152`; mean: `0.019923`; std: `1.180440`; max abs: `10.9766`
- Change vs previous layer: cosine `0.7383`, delta L2 `159.6729`, mean abs delta `1.728853`
- Top active dimensions: 263:10.9766, 133:-9.2891, 1261:-6.8789, 886:-5.6875, 962:-5.4922, 167:-5.0469, 862:5.0430, 1526:4.8086
- Top changed dimensions: 575:78.9859, 1614:-75.9707, 956:43.3643, 1129:35.8345, 293:35.6328, 133:15.1797, 886:12.6406, 263:-12.2422
