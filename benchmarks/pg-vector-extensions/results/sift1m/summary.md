Dataset sift-128-euclidean.hdf5: 1,000,000 x 128, 10,000 queries, 3 runs of 10 s per point

## Build
| config | status | extension | build s | index MiB | added memory GiB | avg cores | load s |
|---|---|---|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | ok | 2026.12.0, 2.1.2 | 18.6 | 1,031 | 2.22 | 9.3 | 4 |
| akasicdb-hnsw-sq | ok | 2026.12.0, 2.1.2 | 9.6 | 1,122 | 2.19 | 6.3 | 4 |
| akasicdb-hnsw | ok | 2026.12.0, 2.1.2 | 8.6 | 1,000 | 2.15 | 6.4 | 13 |
| akasicdb-vamana-pq | ok | 2026.12.0, 2.1.2 | 16.5 | 769 | 2.04 | 8.5 | 4 |
| akasicdb-vamana-sq | ok | 2026.12.0, 2.1.2 | 8.7 | 870 | 2.00 | 6.5 | 4 |
| akasicdb-vamana | ok | 2026.12.0, 2.1.2 | 8.5 | 748 | 1.98 | 6.4 | 4 |
| pg_pinecone-native-r99 | ok | 0.15.0 | 4.1 | 57 | 1.12 | 5.0 | 5 |
| pg_pinecone-native | ok | 0.15.0 | 4.3 | 56 | 1.13 | 4.8 | 5 |
| pg_vectorsearch-prism | ok | 0.2.0 | 6.7 | 70 | 0.73 | 4.0 | 5 |
| pgvector-hnsw-halfvec | ok | 1.0.0 | 120.3 | 720 | 17.22 | 11.5 | 5 |
| pgvector-hnsw | ok | 1.0.0 | 134.6 | 966 | 17.47 | 11.6 | 5 |
| pgvectorscale-diskann | ok | 0.9.1 | 855.3 | 558 | 19.03 | 3.9 | 5 |
| vectorchord-vchordrq | ok | 1.1.1 | 11.8 | 643 | 1.18 | 10.8 | 5 |

## Recall@10 >= 0.9
| config | width | recall | QPS c=1 | QPS c=8 | QPS c=32 [min-max] | P95 c=1 ms | P95 c=32 ms | P99 c=32 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | 22 | 0.9026 | 7,509 | 42,280 | 48,618 [48,491-48,659] | 0.16 | 1.07 | 1.30 |
| akasicdb-hnsw-sq | 17 | 0.9062 | 9,284 | 50,303 | 57,362 [57,350-57,371] | 0.13 | 0.88 | 1.07 |
| akasicdb-hnsw | 17 | 0.9075 | 8,414 | 38,471 | 43,116 [43,001-43,127] | 0.15 | 1.22 | 1.49 |
| akasicdb-vamana-pq | 36 | 0.9011 | 6,819 | 35,623 | 37,795 [37,768-37,859] | 0.18 | 1.41 | 1.72 |
| akasicdb-vamana-sq | 17 | 0.9017 | 4,383 | 27,330 | 33,122 [33,059-33,163] | 0.28 | 1.62 | 1.99 |
| akasicdb-vamana | 17 | 0.9016 | 9,034 | 40,948 | 45,898 [45,778-45,934] | 0.13 | 1.12 | 1.37 |
| pg_pinecone-native-r99 | 0.0125 | 0.9083 | 2,638 | 16,794 | 21,391 [21,384-21,436] | 0.42 | 2.41 | 3.04 |
| pg_pinecone-native | 0.0125 | 0.9063 | 3,365 | 21,323 | 26,357 [26,346-26,767] | 0.34 | 1.99 | 2.49 |
| pg_vectorsearch-prism | 10 | 0.9061 | 4,089 | 26,264 | 36,428 [36,306-36,462] | 0.34 | 1.55 | 1.97 |
| pgvector-hnsw-halfvec | 14 | 0.9010 | 2,250 | 13,572 | 17,155 [17,130-17,198] | 0.60 | 3.40 | 4.49 |
| pgvector-hnsw | 14 | 0.9003 | 2,060 | 12,445 | 15,798 [15,772-15,826] | 0.66 | 3.75 | 4.94 |
| pgvectorscale-diskann | target miss (best 0.8197) | | | | | | | |
| vectorchord-vchordrq | 18 | 0.9024 | 2,454 | 15,156 | 17,472 [17,466-17,517] | 0.51 | 3.26 | 4.19 |

## Recall@10 >= 0.95
| config | width | recall | QPS c=1 | QPS c=8 | QPS c=32 [min-max] | P95 c=1 ms | P95 c=32 ms | P99 c=32 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | 33 | 0.9506 | 6,326 | 36,848 | 42,043 [41,948-42,051] | 0.19 | 1.25 | 1.53 |
| akasicdb-hnsw-sq | 27 | 0.9521 | 7,872 | 44,053 | 50,294 [50,284-50,362] | 0.15 | 1.03 | 1.24 |
| akasicdb-hnsw | 27 | 0.9502 | 6,914 | 31,790 | 35,086 [35,073-35,147] | 0.18 | 1.52 | 1.87 |
| akasicdb-vamana-pq | 55 | 0.9510 | 5,592 | 29,653 | 31,241 [31,114-31,249] | 0.22 | 1.73 | 2.13 |
| akasicdb-vamana-sq | 28 | 0.9502 | 3,457 | 22,028 | 26,884 [26,878-26,892] | 0.35 | 2.04 | 2.53 |
| akasicdb-vamana | 28 | 0.9503 | 7,511 | 33,606 | 36,846 [36,845-36,848] | 0.16 | 1.43 | 1.76 |
| pg_pinecone-native-r99 | 0.0206 | 0.9535 | 2,212 | 14,103 | 17,630 [17,622-17,660] | 0.51 | 3.14 | 3.92 |
| pg_pinecone-native | 0.0206 | 0.9527 | 2,754 | 17,313 | 20,969 [20,903-21,077] | 0.42 | 2.53 | 3.26 |
| pg_vectorsearch-prism | 16 | 0.9514 | 3,271 | 21,160 | 28,088 [28,048-28,100] | 0.43 | 2.05 | 2.68 |
| pgvector-hnsw-halfvec | 24 | 0.9500 | 1,635 | 9,782 | 12,174 [12,119-12,190] | 0.80 | 5.13 | 6.57 |
| pgvector-hnsw | 25 | 0.9524 | 1,433 | 8,643 | 10,806 [10,792-10,833] | 0.92 | 6.00 | 7.45 |
| pgvectorscale-diskann | target miss (best 0.8197) | | | | | | | |
| vectorchord-vchordrq | 31 | 0.9518 | 1,754 | 10,533 | 11,553 [11,531-11,564] | 0.70 | 5.29 | 6.71 |

## Recall@10 >= 0.99
| config | width | recall | QPS c=1 | QPS c=8 | QPS c=32 [min-max] | P95 c=1 ms | P95 c=32 ms | P99 c=32 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | 74 | 0.9901 | 4,107 | 24,540 | 27,919 [27,826-27,925] | 0.30 | 1.96 | 2.43 |
| akasicdb-hnsw-sq | 64 | 0.9902 | 5,115 | 30,473 | 34,492 [34,439-34,518] | 0.23 | 1.55 | 1.91 |
| akasicdb-hnsw | 66 | 0.9900 | 4,356 | 19,245 | 20,022 [20,005-20,047] | 0.28 | 2.75 | 3.42 |
| akasicdb-vamana-pq | 120 | 0.9901 | 3,542 | 19,361 | 20,311 [20,310-20,390] | 0.35 | 2.75 | 3.51 |
| akasicdb-vamana-sq | 66 | 0.9903 | 2,041 | 13,458 | 16,851 [16,730-16,883] | 0.61 | 3.28 | 4.20 |
| akasicdb-vamana | 66 | 0.9902 | 4,840 | 21,080 | 21,533 [21,520-21,565] | 0.24 | 2.54 | 3.15 |
| pg_pinecone-native-r99 | 0.0475 | 0.9905 | 1,498 | 9,334 | 11,577 [11,555-11,587] | 0.77 | 5.16 | 6.36 |
| pg_pinecone-native | 0.0625 | 0.9900 | 1,460 | 8,932 | 10,906 [10,902-10,920] | 0.81 | 5.59 | 6.94 |
| pg_vectorsearch-prism | 39 | 0.9900 | 2,241 | 13,578 | 16,891 [16,860-16,936] | 0.64 | 3.50 | 4.62 |
| pgvector-hnsw-halfvec | 65 | 0.9902 | 795 | 4,726 | 5,735 [5,726-5,739] | 1.66 | 10.78 | 12.37 |
| pgvector-hnsw | 64 | 0.9900 | 724 | 4,325 | 5,306 [5,296-5,311] | 1.83 | 11.18 | 12.94 |
| pgvectorscale-diskann | target miss (best 0.8197) | | | | | | | |
| vectorchord-vchordrq | 86 | 0.9900 | 857 | 4,716 | 5,182 [5,176-5,191] | 1.39 | 11.19 | 12.35 |

## Highest recall with c=32 QPS above 4,500 (curve, one run per width)
- akasicdb-hnsw-pq: recall 0.9974 at width 128 (19,899 QPS)
- akasicdb-hnsw-sq: recall 0.9982 at width 128 (22,946 QPS)
- akasicdb-hnsw: recall 0.9979 at width 128 (12,570 QPS)
- akasicdb-vamana-pq: recall 0.9988 at width 256 (12,292 QPS)
- akasicdb-vamana-sq: recall 0.9981 at width 128 (10,832 QPS)
- akasicdb-vamana: recall 0.9981 at width 128 (13,579 QPS)
- pg_pinecone-native-r99: recall 0.9981 at width 0.1 (7,299 QPS)
- pg_pinecone-native: recall 0.9933 at width 0.2 (4,579 QPS)
- pg_vectorsearch-prism: recall 0.9959 at width 64 (12,523 QPS)
- pgvector-hnsw-halfvec: recall 0.9937 at width 80 (4,908 QPS)
- pgvector-hnsw: recall 0.9900 at width 64 (5,302 QPS)
- pgvectorscale-diskann: recall 0.2809 at width 24 (5,109 QPS)
- vectorchord-vchordrq: recall 0.9914 at width 96 (4,765 QPS)

## Spread of the runs (max/min - 1), c=1 and c=32
- akasicdb-hnsw-pq: 0.9: 0.8% / 0.3%; 0.95: 1.0% / 0.2%; 0.99: 1.1% / 0.4%
- akasicdb-hnsw-sq: 0.9: 0.8% / 0.0%; 0.95: 1.2% / 0.2%; 0.99: 1.0% / 0.2%
- akasicdb-hnsw: 0.9: 0.9% / 0.3%; 0.95: 0.4% / 0.2%; 0.99: 0.5% / 0.2%
- akasicdb-vamana-pq: 0.9: 1.0% / 0.2%; 0.95: 1.6% / 0.4%; 0.99: 2.6% / 0.4%
- akasicdb-vamana-sq: 0.9: 0.6% / 0.3%; 0.95: 0.3% / 0.1%; 0.99: 0.6% / 0.9%
- akasicdb-vamana: 0.9: 1.9% / 0.3%; 0.95: 0.9% / 0.0%; 0.99: 0.2% / 0.2%
- pg_pinecone-native-r99: 0.9: 0.8% / 0.2%; 0.95: 1.0% / 0.2%; 0.99: 0.9% / 0.3%
- pg_pinecone-native: 0.9: 0.9% / 1.6%; 0.95: 1.1% / 0.8%; 0.99: 0.7% / 0.2%
- pg_vectorsearch-prism: 0.9: 0.5% / 0.4%; 0.95: 0.2% / 0.2%; 0.99: 0.7% / 0.4%
- pgvector-hnsw-halfvec: 0.9: 0.8% / 0.4%; 0.95: 0.3% / 0.6%; 0.99: 0.7% / 0.2%
- pgvector-hnsw: 0.9: 0.7% / 0.3%; 0.95: 0.2% / 0.4%; 0.99: 0.5% / 0.3%
- pgvectorscale-diskann: n/a
- vectorchord-vchordrq: 0.9: 0.8% / 0.3%; 0.95: 0.7% / 0.3%; 0.99: 1.1% / 0.3%
