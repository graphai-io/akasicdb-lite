Dataset sift-128-euclidean.hdf5: 1,000,000 x 128, 10,000 queries, 3 runs of 10 s per point

## Build
| config | status | extension | build s | index MiB | added memory GiB | avg cores | load s |
|---|---|---|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | ok | 2026.12.0, 2.1.2 | 18.6 | 1,031 | 2.19 | 9.3 | 4 |
| akasicdb-hnsw-sq | ok | 2026.12.0, 2.1.2 | 9.6 | 1,122 | 2.17 | 6.3 | 4 |
| akasicdb-hnsw | ok | 2026.12.0, 2.1.2 | 8.6 | 1,000 | 2.16 | 6.5 | 4 |
| akasicdb-vamana-pq | ok | 2026.12.0, 2.1.2 | 15.6 | 769 | 2.04 | 8.9 | 4 |
| akasicdb-vamana-sq | ok | 2026.12.0, 2.1.2 | 8.7 | 870 | 1.99 | 6.5 | 4 |
| akasicdb-vamana | ok | 2026.12.0, 2.1.2 | 8.6 | 748 | 2.00 | 6.3 | 4 |
| pg_pinecone-native-r99 | ok | 0.15.0 | 4.2 | 56 | 1.09 | 4.9 | 5 |
| pg_pinecone-native | ok | 0.15.0 | 4.2 | 57 | 1.09 | 4.9 | 5 |
| pg_vectorsearch-prism | ok | 0.2.0 | 6.6 | 70 | 0.73 | 4.0 | 5 |
| pgvector-hnsw-halfvec | ok | 1.0.0 | 120.4 | 720 | 17.22 | 11.5 | 5 |
| pgvector-hnsw | ok | 1.0.0 | 134.1 | 966 | 17.47 | 11.5 | 5 |
| pgvectorscale-diskann | ok | 0.9.1 | 869.8 | 558 | 19.03 | 3.9 | 5 |
| vectorchord-vchordrq | ok | 1.1.1 | 11.9 | 643 | 1.19 | 10.7 | 5 |

## Recall@10 >= 0.9
| config | width | recall | QPS c=1 | QPS c=8 | QPS c=32 [min-max] | P95 c=1 ms | P95 c=32 ms | P99 c=32 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | 22 | 0.9028 | 7,481 | 42,161 | 48,657 [48,395-48,668] | 0.16 | 1.06 | 1.30 |
| akasicdb-hnsw-sq | 17 | 0.9060 | 9,292 | 50,074 | 57,572 [57,344-57,616] | 0.13 | 0.88 | 1.06 |
| akasicdb-hnsw | 16 | 0.9000 | 8,505 | 39,183 | 44,010 [43,723-44,061] | 0.15 | 1.19 | 1.46 |
| akasicdb-vamana-pq | 36 | 0.9010 | 6,810 | 35,630 | 37,760 [37,742-37,788] | 0.18 | 1.41 | 1.72 |
| akasicdb-vamana-sq | 17 | 0.9017 | 4,401 | 27,454 | 33,142 [33,124-33,146] | 0.28 | 1.61 | 1.98 |
| akasicdb-vamana | 17 | 0.9016 | 9,049 | 40,973 | 46,013 [45,952-46,072] | 0.13 | 1.12 | 1.37 |
| pg_pinecone-native-r99 | 0.0125 | 0.9073 | 2,641 | 16,723 | 20,950 [20,823-21,063] | 0.42 | 2.44 | 3.09 |
| pg_pinecone-native | 0.0125 | 0.9050 | 3,370 | 21,302 | 26,300 [26,212-26,436] | 0.34 | 2.00 | 2.50 |
| pg_vectorsearch-prism | 10 | 0.9049 | 4,100 | 26,486 | 36,740 [36,732-36,789] | 0.34 | 1.52 | 1.94 |
| pgvector-hnsw-halfvec | 14 | 0.9018 | 2,229 | 13,516 | 17,132 [17,077-17,133] | 0.61 | 3.40 | 4.47 |
| pgvector-hnsw | 14 | 0.9006 | 2,050 | 12,456 | 15,829 [15,759-15,833] | 0.66 | 3.73 | 4.88 |
| pgvectorscale-diskann | target miss (best 0.8230) | | | | | | | |
| vectorchord-vchordrq | 18 | 0.9017 | 2,468 | 15,124 | 17,458 [17,402-17,466] | 0.50 | 3.28 | 4.23 |

## Recall@10 >= 0.95
| config | width | recall | QPS c=1 | QPS c=8 | QPS c=32 [min-max] | P95 c=1 ms | P95 c=32 ms | P99 c=32 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | 33 | 0.9500 | 6,336 | 36,671 | 41,857 [41,852-41,966] | 0.19 | 1.25 | 1.53 |
| akasicdb-hnsw-sq | 27 | 0.9519 | 7,868 | 43,986 | 50,278 [50,232-50,374] | 0.15 | 1.03 | 1.24 |
| akasicdb-hnsw | 28 | 0.9531 | 6,842 | 31,239 | 34,116 [34,090-34,153] | 0.18 | 1.56 | 1.93 |
| akasicdb-vamana-pq | 55 | 0.9512 | 5,568 | 29,536 | 31,011 [30,331-31,182] | 0.22 | 1.74 | 2.16 |
| akasicdb-vamana-sq | 28 | 0.9501 | 3,446 | 22,058 | 26,908 [26,882-26,921] | 0.35 | 2.04 | 2.52 |
| akasicdb-vamana | 28 | 0.9502 | 7,460 | 33,633 | 36,956 [36,936-36,961] | 0.16 | 1.42 | 1.75 |
| pg_pinecone-native-r99 | 0.0194 | 0.9512 | 2,270 | 14,316 | 17,581 [17,576-17,724] | 0.50 | 3.14 | 3.95 |
| pg_pinecone-native | 0.0206 | 0.9511 | 2,763 | 17,334 | 21,220 [21,038-21,224] | 0.42 | 2.47 | 3.17 |
| pg_vectorsearch-prism | 16 | 0.9516 | 3,272 | 21,282 | 28,344 [28,251-28,363] | 0.43 | 2.02 | 2.61 |
| pgvector-hnsw-halfvec | 25 | 0.9524 | 1,578 | 9,501 | 11,816 [11,806-11,830] | 0.83 | 5.36 | 6.86 |
| pgvector-hnsw | 25 | 0.9520 | 1,436 | 8,697 | 10,843 [10,836-10,858] | 0.91 | 5.99 | 7.44 |
| pgvectorscale-diskann | target miss (best 0.8230) | | | | | | | |
| vectorchord-vchordrq | 31 | 0.9517 | 1,773 | 10,544 | 11,516 [11,449-11,524] | 0.69 | 5.31 | 6.75 |

## Recall@10 >= 0.99
| config | width | recall | QPS c=1 | QPS c=8 | QPS c=32 [min-max] | P95 c=1 ms | P95 c=32 ms | P99 c=32 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | 74 | 0.9903 | 4,067 | 24,567 | 27,805 [27,788-27,853] | 0.30 | 1.97 | 2.43 |
| akasicdb-hnsw-sq | 64 | 0.9902 | 5,098 | 30,489 | 34,432 [34,413-34,526] | 0.23 | 1.55 | 1.90 |
| akasicdb-hnsw | 67 | 0.9903 | 4,295 | 19,053 | 19,801 [19,769-19,815] | 0.29 | 2.79 | 3.47 |
| akasicdb-vamana-pq | 119 | 0.9901 | 3,557 | 19,372 | 20,314 [20,225-20,364] | 0.35 | 2.78 | 3.54 |
| akasicdb-vamana-sq | 66 | 0.9903 | 2,050 | 13,493 | 16,897 [16,869-16,901] | 0.60 | 3.26 | 4.17 |
| akasicdb-vamana | 66 | 0.9902 | 4,830 | 21,088 | 21,470 [21,404-21,485] | 0.25 | 2.54 | 3.14 |
| pg_pinecone-native-r99 | 0.0456 | 0.9904 | 1,538 | 9,572 | 11,747 [11,661-11,752] | 0.75 | 5.04 | 6.32 |
| pg_pinecone-native | 0.0665 | 0.9901 | 1,419 | 8,608 | 10,532 [10,498-10,557] | 0.83 | 5.88 | 7.16 |
| pg_vectorsearch-prism | 40 | 0.9905 | 2,056 | 13,118 | 16,650 [16,612-16,654] | 0.70 | 3.56 | 4.70 |
| pgvector-hnsw-halfvec | 65 | 0.9902 | 797 | 4,719 | 5,740 [5,728-5,742] | 1.67 | 10.73 | 12.30 |
| pgvector-hnsw | 65 | 0.9901 | 714 | 4,284 | 5,254 [5,244-5,262] | 1.85 | 11.24 | 12.95 |
| pgvectorscale-diskann | target miss (best 0.8230) | | | | | | | |
| vectorchord-vchordrq | 86 | 0.9900 | 863 | 4,748 | 5,236 [5,228-5,301] | 1.38 | 11.09 | 12.18 |

## Highest recall with c=32 QPS above 4,500 (curve, one run per width)
- akasicdb-hnsw-pq: recall 0.9973 at width 128 (19,884 QPS)
- akasicdb-hnsw-sq: recall 0.9982 at width 128 (22,733 QPS)
- akasicdb-hnsw: recall 0.9978 at width 128 (12,470 QPS)
- akasicdb-vamana-pq: recall 0.9986 at width 256 (12,276 QPS)
- akasicdb-vamana-sq: recall 0.9981 at width 128 (10,828 QPS)
- akasicdb-vamana: recall 0.9981 at width 128 (13,427 QPS)
- pg_pinecone-native-r99: recall 0.9983 at width 0.1 (7,237 QPS)
- pg_pinecone-native: recall 0.9930 at width 0.2 (4,585 QPS)
- pg_vectorsearch-prism: recall 0.9973 at width 96 (9,700 QPS)
- pgvector-hnsw-halfvec: recall 0.9937 at width 80 (4,907 QPS)
- pgvector-hnsw: recall 0.9920 at width 72 (4,885 QPS)
- pgvectorscale-diskann: recall 0.2872 at width 24 (5,049 QPS)
- vectorchord-vchordrq: recall 0.9914 at width 96 (4,834 QPS)

## Spread of the runs (max/min - 1), c=1 and c=32
- akasicdb-hnsw-pq: 0.9: 2.3% / 0.6%; 0.95: 1.4% / 0.3%; 0.99: 0.4% / 0.2%
- akasicdb-hnsw-sq: 0.9: 0.1% / 0.5%; 0.95: 0.2% / 0.3%; 0.99: 0.3% / 0.3%
- akasicdb-hnsw: 0.9: 0.2% / 0.8%; 0.95: 1.3% / 0.2%; 0.99: 1.2% / 0.2%
- akasicdb-vamana-pq: 0.9: 2.1% / 0.1%; 0.95: 0.7% / 2.8%; 0.99: 0.9% / 0.7%
- akasicdb-vamana-sq: 0.9: 0.5% / 0.1%; 0.95: 0.4% / 0.1%; 0.99: 0.3% / 0.2%
- akasicdb-vamana: 0.9: 0.9% / 0.3%; 0.95: 1.6% / 0.1%; 0.99: 0.5% / 0.4%
- pg_pinecone-native-r99: 0.9: 0.5% / 1.2%; 0.95: 1.3% / 0.8%; 0.99: 0.6% / 0.8%
- pg_pinecone-native: 0.9: 0.6% / 0.9%; 0.95: 0.3% / 0.9%; 0.99: 0.2% / 0.6%
- pg_vectorsearch-prism: 0.9: 0.4% / 0.2%; 0.95: 0.2% / 0.4%; 0.99: 0.2% / 0.3%
- pgvector-hnsw-halfvec: 0.9: 0.2% / 0.3%; 0.95: 0.2% / 0.2%; 0.99: 1.3% / 0.2%
- pgvector-hnsw: 0.9: 0.3% / 0.5%; 0.95: 0.3% / 0.2%; 0.99: 0.8% / 0.3%
- pgvectorscale-diskann: n/a
- vectorchord-vchordrq: 0.9: 0.3% / 0.4%; 0.95: 0.6% / 0.7%; 0.99: 0.6% / 1.4%
