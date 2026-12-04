# Results snapshot

Internal record, not for release. Every value is copied from a stage output; the index at the end of the
full snapshot names the digest and the manifest of each source file. Floats are shown to four decimals.

## Analysed sequences

| variant | groups | events | transitions |
| --- | --- | --- | --- |
| main | 23 | 602 | 579 |
| without_longest_group | 22 | 465 | 443 |
| rapid_repeats_merged | 23 | 490 | 467 |

## Stage 4, controlled grid: ranking of procedures

| kind | rank | procedure | statistic | cells_judged | cells_valid | cells_borderline | coverage_mean | false_positive_mean | power_mean | width_median_mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| interval | 1 | T5_studentised | group | 270 | 243 | 123 | 0.9358 | 0.0683 | 0.7047 | 0.1869 |
| interval | 2 | T2_event_bootstrap | pooled | 270 | 203 | 80 | 0.9352 | 0.0966 | 0.7760 | 0.1319 |
| interval | 3 | T5_studentised | pooled | 270 | 202 | 86 | 0.9369 | 0.0876 | 0.7085 | 0.1542 |
| interval | 4 | T3_percentile | pooled | 270 | 122 | 99 | 0.9197 | 0.1010 | 0.7771 | 0.1313 |
| interval | 5 | T4_bca | pooled | 270 | 115 | 92 | 0.9156 | 0.1112 | 0.7754 | 0.1317 |
| interval | 6 | T3_percentile | group | 270 | 108 | 128 | 0.9112 | 0.0909 | 0.7702 | 0.1476 |
| interval | 7 | T4_bca | group | 270 | 49 | 110 | 0.8999 | 0.1065 | 0.7784 | 0.1505 |
| test | 1 | T6_order_permutation | group | 90 | 90 | 0 |  | 0.0504 |  |  |
| test | 2 | T6_order_permutation | pooled | 90 | 90 | 0 |  | 0.0496 |  |  |
| test | 3 | T1_adjusted_residual | pooled | 90 | 62 | 14 |  | 0.0826 |  |  |

## Stage 4, calibrated scenario

| procedure | statistic | cells_judged | cells_valid | coverage_mean | coverage_min | coverage_max |
| --- | --- | --- | --- | --- | --- | --- |
| T2_event_bootstrap | pooled | 24 | 7 | 0.8645 | 0.6320 | 0.9635 |
| T3_percentile | group | 24 | 0 | 0.6832 | 0.3160 | 0.9195 |
| T3_percentile | pooled | 24 | 6 | 0.9100 | 0.8065 | 0.9400 |
| T4_bca | group | 24 | 0 | 0.6722 | 0.2980 | 0.9000 |
| T4_bca | pooled | 24 | 3 | 0.9039 | 0.8010 | 0.9385 |
| T5_studentised | group | 24 | 1 | 0.7392 | 0.3615 | 0.9255 |
| T5_studentised | pooled | 24 | 15 | 0.9201 | 0.8180 | 0.9445 |

## Stage 4, network tests

| procedure | null_cells | null_cells_valid | false_positive_mean | false_positive_max | power_mean |
| --- | --- | --- | --- | --- | --- |
| N1_segment_label | 15 | 5 | 0.1500 | 0.2940 | 0.7690 |
| N2_group_label | 15 | 15 | 0.0472 | 0.0580 | 0.3448 |
| N3_group_studentised | 15 | 15 | 0.0464 | 0.0565 | 0.2822 |

## First extension, controlled grid on a new seed: ranking

| kind | rank | procedure | statistic | cells_judged | cells_valid | cells_borderline | coverage_mean | false_positive_mean | power_mean | width_median_mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| interval | 1 | T5_studentised | group_loo | 270 | 254 | 83 | 0.9392 | 0.0636 | 0.6660 | 0.1878 |
| interval | 2 | T5_studentised | group_split | 270 | 254 | 66 | 0.9403 | 0.0647 | 0.6273 | 0.2142 |
| interval | 3 | T5_studentised | group | 270 | 247 | 122 | 0.9366 | 0.0672 | 0.7051 | 0.1868 |
| interval | 4 | T5_studentised | pooled | 270 | 199 | 91 | 0.9369 | 0.0877 | 0.7091 | 0.1541 |
| interval | 5 | T3_percentile | group_loo | 270 | 121 | 105 | 0.9113 | 0.0902 | 0.7315 | 0.1484 |
| interval | 6 | T3_percentile | group | 270 | 120 | 129 | 0.9115 | 0.0901 | 0.7715 | 0.1475 |
| interval | 7 | T3_percentile | group_split | 270 | 120 | 95 | 0.9087 | 0.0939 | 0.6999 | 0.1616 |
| interval | 8 | T3_percentile | pooled | 270 | 118 | 91 | 0.9196 | 0.1011 | 0.7778 | 0.1312 |
| interval | 9 | T4_bca | pooled | 270 | 113 | 85 | 0.9150 | 0.1106 | 0.7761 | 0.1316 |
| interval | 10 | T4_bca | group_loo | 270 | 96 | 88 | 0.9033 | 0.1013 | 0.7395 | 0.1512 |
| interval | 11 | T4_bca | group_split | 270 | 93 | 98 | 0.9011 | 0.1070 | 0.7124 | 0.1653 |
| interval | 12 | T4_bca | group | 270 | 52 | 119 | 0.8999 | 0.1065 | 0.7784 | 0.1503 |

## First extension, calibrated scenario

| procedure | statistic | cells_judged | cells_valid | coverage_mean | coverage_min | coverage_max |
| --- | --- | --- | --- | --- | --- | --- |
| T3_percentile | group | 24 | 0 | 0.6809 | 0.3140 | 0.9170 |
| T3_percentile | group_loo | 24 | 0 | 0.8183 | 0.6355 | 0.9235 |
| T3_percentile | group_split | 24 | 0 | 0.7543 | 0.5330 | 0.9100 |
| T3_percentile | pooled | 24 | 3 | 0.9084 | 0.8145 | 0.9300 |
| T4_bca | group | 24 | 0 | 0.6693 | 0.2960 | 0.8920 |
| T4_bca | group_loo | 24 | 0 | 0.8082 | 0.6295 | 0.9105 |
| T4_bca | group_split | 24 | 0 | 0.7487 | 0.5420 | 0.8955 |
| T4_bca | pooled | 24 | 1 | 0.9042 | 0.8120 | 0.9285 |
| T5_studentised | group | 24 | 0 | 0.7358 | 0.3560 | 0.9245 |
| T5_studentised | group_loo | 24 | 4 | 0.8618 | 0.6970 | 0.9605 |
| T5_studentised | group_split | 24 | 0 | 0.8304 | 0.6450 | 0.9200 |
| T5_studentised | pooled | 24 | 17 | 0.9199 | 0.8380 | 0.9400 |

## First extension, opposing dependence

| procedure | statistic | cells_judged | cells_valid | coverage_mean | false_positive_mean | false_positive_max |
| --- | --- | --- | --- | --- | --- | --- |
| T1_adjusted_residual | pooled | 90 | 0 |  | 0.1890 | 0.4490 |
| T2_event_bootstrap | pooled | 90 | 0 | 0.8385 | 0.2104 | 0.4720 |
| T3_percentile | group | 90 | 39 | 0.9093 | 0.0908 | 0.1620 |
| T3_percentile | group_loo | 90 | 33 | 0.9053 | 0.0947 | 0.1750 |
| T3_percentile | group_split | 90 | 36 | 0.9035 | 0.0965 | 0.1785 |
| T3_percentile | pooled | 90 | 11 | 0.9142 | 0.1208 | 0.2615 |
| T4_bca | group | 90 | 24 | 0.8993 | 0.1007 | 0.1945 |
| T4_bca | group_loo | 90 | 32 | 0.9009 | 0.0991 | 0.1970 |
| T4_bca | group_split | 90 | 29 | 0.8962 | 0.1038 | 0.1940 |
| T4_bca | pooled | 90 | 17 | 0.9050 | 0.1277 | 0.2560 |
| T5_studentised | group | 90 | 72 | 0.9357 | 0.0643 | 0.0940 |
| T5_studentised | group_loo | 90 | 69 | 0.9358 | 0.0642 | 0.0985 |
| T5_studentised | group_split | 90 | 70 | 0.9348 | 0.0652 | 0.1065 |
| T5_studentised | pooled | 90 | 36 | 0.9292 | 0.1037 | 0.2510 |
| T6_order_permutation | group | 90 | 13 |  | 0.0871 | 0.1110 |
| T6_order_permutation | pooled | 90 | 0 |  | 0.1373 | 0.2590 |

## First extension, corrected estimates

| arm | procedure | statistic | cells_judged | cells_valid | coverage_mean | coverage_min | false_positive_mean | width_median_mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| calibrated_new | T3_percentile | group | 24 | 0 | 0.6809 | 0.3140 |  | 0.1637 |
| calibrated_new | T3_percentile | group_loo | 24 | 0 | 0.8183 | 0.6355 |  | 0.1655 |
| calibrated_new | T3_percentile | group_split | 24 | 0 | 0.7543 | 0.5330 |  | 0.1974 |
| calibrated_new | T4_bca | group | 24 | 0 | 0.6693 | 0.2960 |  | 0.1688 |
| calibrated_new | T4_bca | group_loo | 24 | 0 | 0.8082 | 0.6295 |  | 0.1702 |
| calibrated_new | T4_bca | group_split | 24 | 0 | 0.7487 | 0.5420 |  | 0.2028 |
| calibrated_new | T5_studentised | group | 24 | 0 | 0.7358 | 0.3560 |  | 0.2065 |
| calibrated_new | T5_studentised | group_loo | 24 | 4 | 0.8618 | 0.6970 |  | 0.2078 |
| calibrated_new | T5_studentised | group_split | 24 | 0 | 0.8304 | 0.6450 |  | 0.2747 |
| controlled_new | T3_percentile | group | 270 | 120 | 0.9115 | 0.8445 | 0.0901 | 0.1475 |
| controlled_new | T3_percentile | group_loo | 270 | 121 | 0.9113 | 0.8435 | 0.0902 | 0.1484 |
| controlled_new | T3_percentile | group_split | 270 | 120 | 0.9087 | 0.8240 | 0.0939 | 0.1616 |
| controlled_new | T4_bca | group | 270 | 52 | 0.8999 | 0.8090 | 0.1065 | 0.1503 |
| controlled_new | T4_bca | group_loo | 270 | 96 | 0.9033 | 0.8065 | 0.1013 | 0.1512 |
| controlled_new | T4_bca | group_split | 270 | 93 | 0.9011 | 0.8010 | 0.1070 | 0.1653 |
| controlled_new | T5_studentised | group | 270 | 247 | 0.9366 | 0.9120 | 0.0672 | 0.1868 |
| controlled_new | T5_studentised | group_loo | 270 | 254 | 0.9392 | 0.9115 | 0.0636 | 0.1878 |
| controlled_new | T5_studentised | group_split | 270 | 254 | 0.9403 | 0.9120 | 0.0647 | 0.2142 |
| opposing | T3_percentile | group | 90 | 39 | 0.9093 | 0.8380 | 0.0908 | 0.1419 |
| opposing | T3_percentile | group_loo | 90 | 33 | 0.9053 | 0.8250 | 0.0947 | 0.1421 |
| opposing | T3_percentile | group_split | 90 | 36 | 0.9035 | 0.8215 | 0.0965 | 0.1501 |
| opposing | T4_bca | group | 90 | 24 | 0.8993 | 0.8055 | 0.1007 | 0.1457 |
| opposing | T4_bca | group_loo | 90 | 32 | 0.9009 | 0.8030 | 0.0991 | 0.1458 |
| opposing | T4_bca | group_split | 90 | 29 | 0.8962 | 0.8060 | 0.1038 | 0.1553 |
| opposing | T5_studentised | group | 90 | 72 | 0.9357 | 0.9060 | 0.0643 | 0.1837 |
| opposing | T5_studentised | group_loo | 90 | 69 | 0.9358 | 0.9015 | 0.0642 | 0.1836 |
| opposing | T5_studentised | group_split | 90 | 70 | 0.9348 | 0.8935 | 0.0652 | 0.2052 |

## Second extension, cells with a dominant group: ranking

| kind | rank | procedure | statistic | cells_judged | cells_valid | cells_borderline | coverage_mean | false_positive_mean | power_mean | width_median_mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| interval | 1 | T7_t_interval | group | 96 | 74 | 18 | 0.9630 | 0.0451 | 0.3360 | 0.1902 |
| interval | 2 | T7_t_interval | group_loo | 96 | 72 | 14 | 0.9621 | 0.0489 | 0.2909 | 0.1916 |
| interval | 3 | T5_studentised | group | 96 | 71 | 38 | 0.9499 | 0.0676 | 0.3699 | 0.2069 |
| interval | 4 | T5_studentised | group_loo | 96 | 69 | 37 | 0.9529 | 0.0669 | 0.3224 | 0.2082 |
| interval | 5 | T3_percentile | group | 96 | 62 | 33 | 0.9263 | 0.0948 | 0.4357 | 0.1581 |
| interval | 6 | T3_percentile | group_loo | 96 | 60 | 29 | 0.9271 | 0.0971 | 0.3845 | 0.1593 |
| interval | 7 | T4_bca | group_loo | 96 | 55 | 30 | 0.9188 | 0.1134 | 0.4021 | 0.1628 |
| interval | 8 | T4_bca | group | 96 | 46 | 38 | 0.9148 | 0.1140 | 0.4558 | 0.1616 |
| interval | 9 | T3_percentile | pooled | 96 | 40 | 49 | 0.9397 | 0.0848 | 0.4578 | 0.1881 |
| interval | 10 | T2_event_bootstrap | pooled | 96 | 35 | 18 | 0.8844 | 0.1086 | 0.7919 | 0.1309 |
| interval | 11 | T7_t_interval | pooled | 96 | 21 | 39 | 0.9373 | 0.1097 | 0.4746 | 0.2122 |
| interval | 12 | T5_studentised | pooled | 96 | 18 | 27 | 0.9297 | 0.1423 | 0.3820 | 0.3722 |
| interval | 13 | T4_bca | pooled | 96 | 13 | 32 | 0.9257 | 0.1385 | 0.5657 | 0.1915 |
| test | 1 | T6_order_permutation | group | 24 | 24 | 0 |  | 0.0492 |  |  |
| test | 2 | T6_order_permutation | pooled | 24 | 24 | 0 |  | 0.0503 |  |  |
| test | 3 | T1_adjusted_residual | pooled | 24 | 1 | 8 |  | 0.1123 |  |  |

## Second extension, reference cells: ranking

| kind | rank | procedure | statistic | cells_judged | cells_valid | cells_borderline | coverage_mean | false_positive_mean | power_mean | width_median_mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| interval | 1 | T7_t_interval | group | 48 | 48 | 1 | 0.9524 | 0.0464 | 0.4584 | 0.1768 |
| interval | 2 | T7_t_interval | group_loo | 48 | 48 | 0 | 0.9490 | 0.0495 | 0.3971 | 0.1780 |
| interval | 3 | T5_studentised | group_loo | 48 | 42 | 19 | 0.9354 | 0.0668 | 0.4384 | 0.1926 |
| interval | 4 | T5_studentised | group | 48 | 41 | 21 | 0.9354 | 0.0674 | 0.5026 | 0.1916 |
| interval | 5 | T2_event_bootstrap | pooled | 48 | 32 | 7 | 0.9288 | 0.0930 | 0.6178 | 0.1220 |
| interval | 6 | T7_t_interval | pooled | 48 | 29 | 31 | 0.9318 | 0.0811 | 0.5646 | 0.1288 |
| interval | 7 | T5_studentised | pooled | 48 | 20 | 22 | 0.9232 | 0.0934 | 0.5344 | 0.1433 |
| interval | 8 | T3_percentile | pooled | 48 | 15 | 19 | 0.9127 | 0.1001 | 0.6106 | 0.1251 |
| interval | 9 | T3_percentile | group | 48 | 14 | 21 | 0.9045 | 0.0956 | 0.5787 | 0.1474 |
| interval | 10 | T3_percentile | group_loo | 48 | 12 | 19 | 0.9023 | 0.0977 | 0.5118 | 0.1486 |
| interval | 11 | T4_bca | pooled | 48 | 10 | 17 | 0.9040 | 0.1146 | 0.6111 | 0.1246 |
| interval | 12 | T4_bca | group_loo | 48 | 8 | 12 | 0.8899 | 0.1131 | 0.5321 | 0.1519 |
| interval | 13 | T4_bca | group | 48 | 4 | 18 | 0.8894 | 0.1153 | 0.5986 | 0.1509 |
| test | 1 | T6_order_permutation | group | 24 | 24 | 0 |  | 0.0493 |  |  |
| test | 2 | T6_order_permutation | pooled | 24 | 24 | 0 |  | 0.0483 |  |  |
| test | 3 | T1_adjusted_residual | pooled | 24 | 16 | 1 |  | 0.0817 |  |  |

## Second extension, calibrated scenario with a dominant group

| procedure | statistic | cells_judged | cells_valid | coverage_mean | coverage_min | coverage_max |
| --- | --- | --- | --- | --- | --- | --- |
| T2_event_bootstrap | pooled | 24 | 10 | 0.9023 | 0.8065 | 0.9520 |
| T3_percentile | group | 24 | 3 | 0.7563 | 0.4405 | 0.9600 |
| T3_percentile | group_loo | 24 | 5 | 0.8638 | 0.7100 | 0.9620 |
| T3_percentile | pooled | 24 | 6 | 0.9517 | 0.8755 | 1.0000 |
| T4_bca | group | 24 | 3 | 0.7636 | 0.4265 | 0.9410 |
| T4_bca | group_loo | 24 | 5 | 0.8670 | 0.7050 | 0.9490 |
| T4_bca | pooled | 24 | 4 | 0.9603 | 0.8865 | 1.0000 |
| T5_studentised | group | 24 | 8 | 0.8277 | 0.5085 | 0.9715 |
| T5_studentised | group_loo | 24 | 12 | 0.9146 | 0.7820 | 0.9700 |
| T5_studentised | pooled | 24 | 11 | 0.9687 | 0.9040 | 1.0000 |
| T7_t_interval | group | 24 | 5 | 0.8137 | 0.5465 | 0.9885 |
| T7_t_interval | group_loo | 24 | 7 | 0.9087 | 0.7770 | 0.9840 |
| T7_t_interval | pooled | 24 | 7 | 0.9635 | 0.8875 | 1.0000 |

## Second extension, limits outside the admissible range and interval width

| arm | dominant | procedure | statistic | out_of_range_mean | out_of_range_max | width_mean | width_median_mean |
| --- | --- | --- | --- | --- | --- | --- | --- |
| calibrated_dom | observed | T2_event_bootstrap | pooled | 0.0000 | 0.0000 | 0.1325 | 0.1319 |
| calibrated_dom | observed | T3_percentile | group | 0.0000 | 0.0000 | 0.1759 | 0.1710 |
| calibrated_dom | observed | T3_percentile | group_loo | 0.0000 | 0.0000 | 0.1769 | 0.1718 |
| calibrated_dom | observed | T3_percentile | pooled | 0.0000 | 0.0000 | 0.2456 | 0.2424 |
| calibrated_dom | observed | T4_bca | group | 0.0000 | 0.0000 | 0.1824 | 0.1761 |
| calibrated_dom | observed | T4_bca | group_loo | 0.0000 | 0.0000 | 0.1834 | 0.1773 |
| calibrated_dom | observed | T4_bca | pooled | 0.0000 | 0.0000 | 0.2478 | 0.2464 |
| calibrated_dom | observed | T5_studentised | group | 0.0222 | 0.1636 | 0.3040 | 0.2307 |
| calibrated_dom | observed | T5_studentised | group_loo | 0.0209 | 0.1591 | 0.3034 | 0.2321 |
| calibrated_dom | observed | T5_studentised | pooled | 0.1961 | 0.9790 | 0.6031 | 0.5478 |
| calibrated_dom | observed | T7_t_interval | group | 0.0034 | 0.0359 | 0.2236 | 0.2031 |
| calibrated_dom | observed | T7_t_interval | group_loo | 0.0035 | 0.0364 | 0.2250 | 0.2044 |
| calibrated_dom | observed | T7_t_interval | pooled | 0.0000 | 0.0000 | 0.2356 | 0.2319 |
| controlled_dom | none | T2_event_bootstrap | pooled | 0.0000 | 0.0000 | 0.1237 | 0.1220 |
| controlled_dom | none | T3_percentile | group | 0.0000 | 0.0000 | 0.1536 | 0.1474 |
| controlled_dom | none | T3_percentile | group_loo | 0.0000 | 0.0000 | 0.1546 | 0.1486 |
| controlled_dom | none | T3_percentile | pooled | 0.0000 | 0.0000 | 0.1293 | 0.1251 |
| controlled_dom | none | T4_bca | group | 0.0000 | 0.0000 | 0.1588 | 0.1509 |
| controlled_dom | none | T4_bca | group_loo | 0.0000 | 0.0000 | 0.1597 | 0.1519 |
| controlled_dom | none | T4_bca | pooled | 0.0000 | 0.0000 | 0.1289 | 0.1246 |
| controlled_dom | none | T5_studentised | group | 0.0057 | 0.0450 | 0.2194 | 0.1916 |
| controlled_dom | none | T5_studentised | group_loo | 0.0052 | 0.0405 | 0.2199 | 0.1926 |
| controlled_dom | none | T5_studentised | pooled | 0.0008 | 0.0080 | 0.1611 | 0.1433 |
| controlled_dom | none | T7_t_interval | group | 0.0000 | 0.0005 | 0.1855 | 0.1768 |
| controlled_dom | none | T7_t_interval | group_loo | 0.0000 | 0.0005 | 0.1866 | 0.1780 |
| controlled_dom | none | T7_t_interval | pooled | 0.0000 | 0.0000 | 0.1347 | 0.1288 |
| controlled_dom | rates | T2_event_bootstrap | pooled | 0.0000 | 0.0000 | 0.1240 | 0.1228 |
| controlled_dom | rates | T3_percentile | group | 0.0000 | 0.0000 | 0.1532 | 0.1472 |
| controlled_dom | rates | T3_percentile | group_loo | 0.0000 | 0.0000 | 0.1542 | 0.1481 |
| controlled_dom | rates | T3_percentile | pooled | 0.0000 | 0.0000 | 0.1319 | 0.1274 |
| controlled_dom | rates | T4_bca | group | 0.0000 | 0.0000 | 0.1584 | 0.1508 |
| controlled_dom | rates | T4_bca | group_loo | 0.0000 | 0.0000 | 0.1593 | 0.1518 |
| controlled_dom | rates | T4_bca | pooled | 0.0000 | 0.0000 | 0.1312 | 0.1261 |
| controlled_dom | rates | T5_studentised | group | 0.0056 | 0.0485 | 0.2180 | 0.1914 |
| controlled_dom | rates | T5_studentised | group_loo | 0.0054 | 0.0475 | 0.2172 | 0.1923 |
| controlled_dom | rates | T5_studentised | pooled | 0.0011 | 0.0115 | 0.1655 | 0.1402 |
| controlled_dom | rates | T7_t_interval | group | 0.0000 | 0.0005 | 0.1848 | 0.1765 |
| controlled_dom | rates | T7_t_interval | group_loo | 0.0000 | 0.0005 | 0.1859 | 0.1776 |
| controlled_dom | rates | T7_t_interval | pooled | 0.0000 | 0.0000 | 0.1304 | 0.1234 |
| controlled_dom | rates_dependence | T2_event_bootstrap | pooled | 0.0000 | 0.0000 | 0.1404 | 0.1390 |
| controlled_dom | rates_dependence | T3_percentile | group | 0.0000 | 0.0000 | 0.1743 | 0.1689 |
| controlled_dom | rates_dependence | T3_percentile | group_loo | 0.0000 | 0.0000 | 0.1757 | 0.1704 |
| controlled_dom | rates_dependence | T3_percentile | pooled | 0.0000 | 0.0000 | 0.2499 | 0.2489 |
| controlled_dom | rates_dependence | T4_bca | group | 0.0000 | 0.0000 | 0.1786 | 0.1724 |
| controlled_dom | rates_dependence | T4_bca | group_loo | 0.0000 | 0.0000 | 0.1800 | 0.1738 |
| controlled_dom | rates_dependence | T4_bca | pooled | 0.0000 | 0.0000 | 0.2571 | 0.2570 |
| controlled_dom | rates_dependence | T5_studentised | group | 0.0055 | 0.0560 | 0.2503 | 0.2225 |
| controlled_dom | rates_dependence | T5_studentised | group_loo | 0.0053 | 0.0525 | 0.2532 | 0.2241 |
| controlled_dom | rates_dependence | T5_studentised | pooled | 0.1364 | 0.5270 | 0.6661 | 0.6043 |
| controlled_dom | rates_dependence | T7_t_interval | group | 0.0001 | 0.0010 | 0.2116 | 0.2038 |
| controlled_dom | rates_dependence | T7_t_interval | group_loo | 0.0001 | 0.0010 | 0.2133 | 0.2055 |
| controlled_dom | rates_dependence | T7_t_interval | pooled | 0.0000 | 0.0000 | 0.3017 | 0.3010 |

## Application, focal transitions: estimates and intervals

| transition | statistic | status | estimate | se | contributing | estimable | percentile_low | percentile_high | bca_low | bca_high | studentised_low | studentised_high | event_low | event_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IDLE>IDLE | group | registered | 0.1236 | 0.0232 | 23 | yes | 0.0767 | 0.1671 | 0.0733 | 0.1646 | 0.0705 | 0.1688 |  |  |
| IDLE>IDLE | pooled | registered | 0.2512 | 0.0590 | 23 | yes | 0.1482 | 0.3406 | 0.1646 | 0.3844 | 0.1253 | 0.6036 | 0.2039 | 0.2997 |
| IDLE>IDLE | group_loo | added | 0.1236 | 0.0232 | 23 | yes | 0.0767 | 0.1671 | 0.0733 | 0.1646 | 0.0705 | 0.1688 |  |  |
| IDLE>IDLE | group_split | added | 0.1036 | 0.0359 | 22 | yes | 0.0342 | 0.1730 | 0.0319 | 0.1706 | 0.0244 | 0.1741 |  |  |
| HELP>HELP | group | registered | -0.0446 | 0.0516 | 13 | yes | -0.1300 | 0.0653 | -0.1155 | 0.1055 | -0.1261 | 0.1736 |  |  |
| HELP>HELP | pooled | registered | 0.3752 | 0.0642 | 23 | yes | -0.0849 | 0.4248 | -0.0018 | 0.5042 | 0.3054 | 1.8484 | 0.3116 | 0.4425 |
| HELP>HELP | group_loo | added | -0.0018 | 0.0515 | 13 | yes | -0.0842 | 0.1086 | -0.0704 | 0.1582 | -0.0804 | 0.2441 |  |  |
| HELP>HELP | group_split | added | -0.0692 | 0.0378 | 10 | yes | -0.1390 | 0.0066 | -0.1340 | 0.0145 | -0.1424 | 0.1066 |  |  |
| ASK>ASK | group | registered | 0.2576 | 0.0456 | 18 | yes | 0.1654 | 0.3410 | 0.1571 | 0.3346 | 0.1366 | 0.3436 |  |  |
| ASK>ASK | pooled | registered | 0.4044 | 0.0661 | 23 | yes | 0.2533 | 0.5002 | 0.3016 | 0.5484 | 0.2720 | 0.6244 | 0.3115 | 0.4987 |
| ASK>ASK | group_loo | added | 0.3091 | 0.0466 | 18 | yes | 0.2146 | 0.3934 | 0.2053 | 0.3881 | 0.1829 | 0.3963 |  |  |
| ASK>ASK | group_split | added | 0.3960 | 0.0677 | 8 | yes | 0.2715 | 0.5358 | 0.2824 | 0.5570 | 0.2467 | 0.5772 |  |  |
| NEXT>NEXT | group | registered | 0.1100 | 0.0583 | 17 | yes | 0.0063 | 0.2292 | 0.0173 | 0.2445 | 0.0074 | 0.2682 |  |  |
| NEXT>NEXT | pooled | registered | 0.2176 | 0.0425 | 23 | yes | 0.1281 | 0.2943 | 0.1461 | 0.3164 | 0.1413 | 0.3321 | 0.1142 | 0.3246 |
| NEXT>NEXT | group_loo | added | 0.1589 | 0.0586 | 17 | yes | 0.0562 | 0.2792 | 0.0686 | 0.2987 | 0.0585 | 0.3255 |  |  |
| NEXT>NEXT | group_split | added | 0.0200 | 0.0540 | 12 | yes | -0.0826 | 0.1257 | -0.0798 | 0.1286 | -0.0933 | 0.1513 |  |  |
| IDLE>HELP | group | registered | -0.0093 | 0.0240 | 23 | yes | -0.0611 | 0.0312 | -0.0752 | 0.0259 | -0.0846 | 0.0296 |  |  |
| IDLE>HELP | pooled | registered | -0.1292 | 0.1130 | 23 | yes | -0.3011 | 0.0319 | -0.3662 | 0.0219 | -1.9516 | 0.1024 | -0.1705 | -0.0880 |
| IDLE>HELP | group_loo | added | -0.0093 | 0.0240 | 23 | yes | -0.0611 | 0.0312 | -0.0752 | 0.0259 | -0.0846 | 0.0296 |  |  |
| IDLE>HELP | group_split | added | -0.0009 | 0.0297 | 22 | yes | -0.0637 | 0.0512 | -0.0755 | 0.0449 | -0.0760 | 0.0500 |  |  |
| IDLE>NEXT | group | registered | 0.0477 | 0.0240 | 23 | yes | 0.0036 | 0.0955 | 0.0066 | 0.1006 | 0.0036 | 0.1049 |  |  |
| IDLE>NEXT | pooled | registered | 0.0393 | 0.0308 | 23 | yes | -0.0208 | 0.0930 | -0.0079 | 0.1116 | -0.0241 | 0.1404 | 0.0063 | 0.0742 |
| IDLE>NEXT | group_loo | added | 0.0477 | 0.0240 | 23 | yes | 0.0036 | 0.0955 | 0.0066 | 0.1006 | 0.0036 | 0.1049 |  |  |
| IDLE>NEXT | group_split | added | 0.0494 | 0.0264 | 22 | yes | -0.0008 | 0.1004 | 0.0012 | 0.1028 | -0.0020 | 0.1094 |  |  |
| HELP>UPTAKE | group | registered | 0.0893 | 0.0723 | 13 | yes | -0.0170 | 0.2456 | -0.0100 | 0.3291 | -0.0191 | 1.5483 |  |  |
| HELP>UPTAKE | pooled | registered | 0.0395 | 0.0359 | 23 | yes | -0.0121 | 0.2274 | -0.0200 | 0.1959 | -0.0326 | 0.3463 | 0.0060 | 0.0764 |
| HELP>UPTAKE | group_loo | added | 0.0893 | 0.0723 | 13 | yes | -0.0170 | 0.2456 | -0.0100 | 0.3291 | -0.0191 | 1.5483 |  |  |
| HELP>UPTAKE | group_split | added | 0.1032 | 0.0887 | 10 | yes | -0.0208 | 0.2977 | -0.0113 | 0.4220 | -0.0283 | 1.8552 |  |  |
| UPTAKE>NEXT | group | registered | -0.0005 | 0.0644 | 4 | no | -0.1071 | 0.1454 | -0.0858 | 0.1842 | -0.1156 | 0.4183 |  |  |
| UPTAKE>NEXT | pooled | registered | -0.0440 | 0.0455 | 23 | yes | -0.1332 | 0.1571 | -0.1317 | 0.1671 | -0.1165 | 0.1568 | -0.1295 | 0.0727 |
| UPTAKE>NEXT | group_loo | added | -0.0005 | 0.0644 | 4 | no | -0.1071 | 0.1454 | -0.0858 | 0.1842 | -0.1156 | 0.4183 |  |  |
| UPTAKE>NEXT | group_split | added | 0.0058 | 0.0677 | 4 | no | -0.1016 | 0.1597 | -0.0820 | 0.2018 | -0.1105 | 0.4936 |  |  |

## Application, focal transitions: added t intervals

| transition | statistic | estimate | se | contributing | low | high |
| --- | --- | --- | --- | --- | --- | --- |
| IDLE>IDLE | group | 0.1236 | 0.0232 | 23 | 0.0756 | 0.1716 |
| IDLE>IDLE | pooled | 0.2512 | 0.0590 | 23 | 0.1288 | 0.3736 |
| IDLE>IDLE | group_loo | 0.1236 | 0.0232 | 23 | 0.0756 | 0.1716 |
| HELP>HELP | group | -0.0446 | 0.0516 | 13 | -0.1570 | 0.0679 |
| HELP>HELP | pooled | 0.3752 | 0.0642 | 23 | 0.2420 | 0.5083 |
| HELP>HELP | group_loo | -0.0018 | 0.0515 | 13 | -0.1141 | 0.1105 |
| ASK>ASK | group | 0.2576 | 0.0456 | 18 | 0.1615 | 0.3537 |
| ASK>ASK | pooled | 0.4044 | 0.0661 | 23 | 0.2673 | 0.5415 |
| ASK>ASK | group_loo | 0.3091 | 0.0466 | 18 | 0.2108 | 0.4073 |
| NEXT>NEXT | group | 0.1100 | 0.0583 | 17 | -0.0137 | 0.2336 |
| NEXT>NEXT | pooled | 0.2176 | 0.0425 | 23 | 0.1295 | 0.3056 |
| NEXT>NEXT | group_loo | 0.1589 | 0.0586 | 17 | 0.0346 | 0.2831 |
| IDLE>HELP | group | -0.0093 | 0.0240 | 23 | -0.0592 | 0.0405 |
| IDLE>HELP | pooled | -0.1292 | 0.1130 | 23 | -0.3635 | 0.1051 |
| IDLE>HELP | group_loo | -0.0093 | 0.0240 | 23 | -0.0592 | 0.0405 |
| IDLE>NEXT | group | 0.0477 | 0.0240 | 23 | -0.0021 | 0.0975 |
| IDLE>NEXT | pooled | 0.0393 | 0.0308 | 23 | -0.0245 | 0.1031 |
| IDLE>NEXT | group_loo | 0.0477 | 0.0240 | 23 | -0.0021 | 0.0975 |
| HELP>UPTAKE | group | 0.0893 | 0.0723 | 13 | -0.0682 | 0.2469 |
| HELP>UPTAKE | pooled | 0.0395 | 0.0359 | 23 | -0.0350 | 0.1141 |
| HELP>UPTAKE | group_loo | 0.0893 | 0.0723 | 13 | -0.0682 | 0.2469 |
| UPTAKE>NEXT | group | -0.0005 | 0.0644 | 4 | -0.2055 | 0.2045 |
| UPTAKE>NEXT | pooled | -0.0440 | 0.0455 | 23 | -0.1384 | 0.0505 |
| UPTAKE>NEXT | group_loo | -0.0005 | 0.0644 | 4 | -0.2055 | 0.2045 |

## Application, focal transitions: tests

| transition | test | statistic | value | p | p_holm |
| --- | --- | --- | --- | --- | --- |
| IDLE>IDLE | T1_adjusted_residual | pooled | 10.1639 | 0.0000 | 0.0000 |
| IDLE>IDLE | T6_order_permutation | group | 0.1236 | 0.0001 | 0.0008 |
| IDLE>IDLE | T6_order_permutation | pooled | 0.2512 | 0.0001 | 0.0008 |
| HELP>HELP | T1_adjusted_residual | pooled | 12.2728 | 0.0000 | 0.0000 |
| HELP>HELP | T6_order_permutation | group | -0.0446 | 0.8460 | 1.0000 |
| HELP>HELP | T6_order_permutation | pooled | 0.3752 | 0.0003 | 0.0018 |
| ASK>ASK | T1_adjusted_residual | pooled | 11.3504 | 0.0000 | 0.0000 |
| ASK>ASK | T6_order_permutation | group | 0.2576 | 0.0001 | 0.0008 |
| ASK>ASK | T6_order_permutation | pooled | 0.4044 | 0.0001 | 0.0008 |
| NEXT>NEXT | T1_adjusted_residual | pooled | 5.7105 | 0.0000 | 0.0000 |
| NEXT>NEXT | T6_order_permutation | group | 0.1100 | 0.0003 | 0.0018 |
| NEXT>NEXT | T6_order_permutation | pooled | 0.2176 | 0.0003 | 0.0018 |
| IDLE>HELP | T1_adjusted_residual | pooled | -5.7196 | 0.0000 | 0.0000 |
| IDLE>HELP | T6_order_permutation | group | -0.0093 | 0.3793 | 1.0000 |
| IDLE>HELP | T6_order_permutation | pooled | -0.1292 | 0.2898 | 0.5811 |
| IDLE>NEXT | T1_adjusted_residual | pooled | 2.3618 | 0.0182 | 0.0364 |
| IDLE>NEXT | T6_order_permutation | group | 0.0477 | 0.0957 | 0.3828 |
| IDLE>NEXT | T6_order_permutation | pooled | 0.0393 | 0.1364 | 0.5456 |
| HELP>UPTAKE | T1_adjusted_residual | pooled | 2.7634 | 0.0057 | 0.0172 |
| HELP>UPTAKE | T6_order_permutation | group | 0.0893 | 0.0005 | 0.0025 |
| HELP>UPTAKE | T6_order_permutation | pooled | 0.0395 | 0.1937 | 0.5811 |
| UPTAKE>NEXT | T1_adjusted_residual | pooled | -0.7038 | 0.4816 | 0.4816 |
| UPTAKE>NEXT | T6_order_permutation | group | -0.0005 | 0.9145 | 1.0000 |
| UPTAKE>NEXT | T6_order_permutation | pooled | -0.0440 | 0.6293 | 0.6293 |

## Application, network contrast

| test | vectors | units | statistic | p |
| --- | --- | --- | --- | --- |
| N1_segment_label | segment | 113 | 0.0961 | 0.3415 |
| N2_group_label | unit_length | 23 | 0.1164 | 0.2317 |
| N3_group_studentised | unit_length | 23 | 2.6001 | 0.2865 |
| N2_group_label | unscaled | 23 | 0.1633 | 0.1382 |
| N3_group_studentised | unscaled | 23 | 2.4866 | 0.3019 |

