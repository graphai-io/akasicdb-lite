Dataset cohere-768-euclidean.hdf5: 1,000,000 x 768, 1,000 queries, 3 runs of 20 s per point

## Build
| config | status | extension | build s | index MiB | added memory GiB | avg cores | load s |
|---|---|---|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | ok | 2026.12.0, 2.1.2 | 100.0 | 3,629 | 6.69 | 10.2 | 41 |
| akasicdb-hnsw-sq | ok | 2026.12.0, 2.1.2 | 41.0 | 4,173 | 7.36 | 7.3 | 42 |
| akasicdb-hnsw | ok | 2026.12.0, 2.1.2 | 38.1 | 3,441 | 6.73 | 7.4 | 42 |
| akasicdb-vamana-pq | ok | 2026.12.0, 2.1.2 | 82.0 | 3,316 | 7.03 | 9.7 | 41 |
| akasicdb-vamana-sq | ok | 2026.12.0, 2.1.2 | 41.7 | 3,358 | 7.90 | 7.0 | 41 |
| akasicdb-vamana | ok | 2026.12.0, 2.1.2 | 38.1 | 3,189 | 6.54 | 7.4 | 42 |
| pg_pinecone-native-r99 | ok | 0.15.0 | 17.8 | 130 | 6.94 | 5.2 | 67 |
| pg_pinecone-native | ok | 0.15.0 | 17.6 | 130 | 6.93 | 5.2 | 68 |
| pg_vectorsearch-prism | ok | 0.2.0 | 48.4 | 241 | 6.78 | 5.7 | 70 |
| pgvector-hnsw-halfvec | ok | 1.0.0 | 278.1 | 2,026 | 21.70 | 11.8 | 73 |
| pgvector-hnsw | ok | 1.0.0 | 341.2 | 3,906 | 23.52 | 11.7 | 68 |
| pgvectorscale-diskann | ok | 0.9.1 | 794.4 | 710 | 22.82 | 5.9 | 69 |
| vectorchord-vchordrq | ok | 1.1.1 | 27.7 | 4,114 | 7.86 | 10.1 | 73 |

## Recall@10 >= 0.9
| config | width | recall | QPS c=1 | QPS c=8 | QPS c=32 [min-max] | P95 c=1 ms | P95 c=32 ms | P99 c=32 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | 14 | 0.9028 | 3,409 | 20,054 | 24,295 [24,275-24,312] | 0.38 | 2.18 | 2.66 |
| akasicdb-hnsw-sq | 14 | 0.9051 | 3,801 | 21,857 | 26,611 [26,601-26,684] | 0.34 | 1.97 | 2.41 |
| akasicdb-hnsw | 14 | 0.9036 | 3,752 | 15,392 | 14,920 [14,858-14,924] | 0.35 | 3.67 | 4.57 |
| akasicdb-vamana-pq | 20 | 0.9089 | 3,279 | 20,008 | 24,604 [24,529-24,642] | 0.39 | 2.15 | 2.63 |
| akasicdb-vamana-sq | 21 | 0.9051 | 4,888 | 25,804 | 29,418 [29,364-29,484] | 0.25 | 1.75 | 2.12 |
| akasicdb-vamana | 14 | 0.9011 | 3,825 | 15,556 | 15,176 [15,168-15,177] | 0.34 | 3.57 | 4.44 |
| pg_pinecone-native-r99 | 0.0175 | 0.9012 | 1,565 | 8,070 | 7,657 [7,652-7,659] | 0.73 | 7.97 | 9.42 |
| pg_pinecone-native | 0.0175 | 0.9016 | 1,548 | 8,076 | 7,753 [7,737-7,777] | 0.74 | 7.87 | 9.38 |
| pg_vectorsearch-prism | 17 | 0.9036 | 3,017 | 18,057 | 23,281 [23,146-23,427] | 0.39 | 2.32 | 2.98 |
| pgvector-hnsw-halfvec | 12 | 0.9010 | 1,287 | 8,193 | 10,176 [10,167-10,220] | 1.14 | 6.41 | 8.30 |
| pgvector-hnsw | 11 | 0.9038 | 1,403 | 8,433 | 9,699 [9,674-9,717] | 1.05 | 6.75 | 8.66 |
| pgvectorscale-diskann | 26 | 0.9013 | 524 | 3,498 | 4,377 [4,364-4,378] | 2.48 | 12.71 | 16.15 |
| vectorchord-vchordrq | 24 | 0.9022 | 1,306 | 7,693 | 8,780 [8,765-8,781] | 0.94 | 6.97 | 8.33 |

## Recall@10 >= 0.95
| config | width | recall | QPS c=1 | QPS c=8 | QPS c=32 [min-max] | P95 c=1 ms | P95 c=32 ms | P99 c=32 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | 26 | 0.9524 | 2,638 | 15,547 | 18,750 [18,599-18,780] | 0.48 | 2.93 | 3.64 |
| akasicdb-hnsw-sq | 26 | 0.9503 | 2,902 | 16,825 | 20,299 [20,279-20,313] | 0.44 | 2.67 | 3.28 |
| akasicdb-hnsw | 27 | 0.9508 | 2,820 | 10,645 | 10,203 [10,198-10,209] | 0.46 | 5.43 | 6.77 |
| akasicdb-vamana-pq | 30 | 0.9514 | 2,704 | 16,708 | 20,702 [20,541-20,758] | 0.47 | 2.66 | 3.31 |
| akasicdb-vamana-sq | 34 | 0.9504 | 3,990 | 21,056 | 23,530 [23,522-23,582] | 0.30 | 2.24 | 2.74 |
| akasicdb-vamana | 27 | 0.9522 | 2,845 | 10,691 | 10,351 [10,344-10,352] | 0.45 | 5.32 | 6.63 |
| pg_pinecone-native-r99 | 0.0375 | 0.9500 | 1,021 | 5,082 | 5,332 [5,328-5,332] | 1.11 | 10.98 | 12.05 |
| pg_pinecone-native | 0.0375 | 0.9513 | 1,004 | 5,088 | 5,410 [5,407-5,420] | 1.15 | 10.90 | 12.31 |
| pg_vectorsearch-prism | 40 | 0.9511 | 1,784 | 10,487 | 12,638 [12,622-12,695] | 0.65 | 4.62 | 5.80 |
| pgvector-hnsw-halfvec | 24 | 0.9504 | 916 | 5,805 | 7,141 [7,139-7,145] | 1.56 | 9.26 | 11.18 |
| pgvector-hnsw | 24 | 0.9505 | 947 | 5,585 | 6,417 [6,410-6,421] | 1.48 | 10.05 | 11.92 |
| pgvectorscale-diskann | 67 | 0.9501 | 268 | 1,759 | 2,170 [2,170-2,170] | 4.82 | 22.94 | 27.23 |
| vectorchord-vchordrq | 56 | 0.9504 | 674 | 3,823 | 4,325 [4,310-4,326] | 1.78 | 12.33 | 14.72 |

## Recall@10 >= 0.99
| config | width | recall | QPS c=1 | QPS c=8 | QPS c=32 [min-max] | P95 c=1 ms | P95 c=32 ms | P99 c=32 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | 101 | 0.9902 | 1,108 | 6,526 | 7,833 [7,831-7,835] | 1.14 | 7.66 | 10.19 |
| akasicdb-hnsw-sq | 111 | 0.9902 | 1,124 | 6,396 | 7,659 [7,655-7,660] | 1.11 | 7.78 | 10.38 |
| akasicdb-hnsw | 99 | 0.9900 | 1,206 | 3,865 | 3,895 [3,895-3,898] | 1.06 | 14.69 | 18.44 |
| akasicdb-vamana-pq | 89 | 0.9900 | 1,338 | 8,543 | 10,680 [10,671-10,681] | 0.95 | 5.44 | 7.14 |
| akasicdb-vamana-sq | 115 | 0.9900 | 1,921 | 9,783 | 10,578 [10,568-10,588] | 0.63 | 5.55 | 7.29 |
| akasicdb-vamana | 112 | 0.9903 | 1,089 | 3,426 | 3,555 [3,553-3,555] | 1.16 | 15.48 | 19.19 |
| pg_pinecone-native-r99 | 0.1273 | 0.9900 | 402 | 2,072 | 2,343 [2,342-2,343] | 2.76 | 20.55 | 22.88 |
| pg_pinecone-native | 0.1187 | 0.9900 | 421 | 2,193 | 2,484 [2,474-2,485] | 2.68 | 19.82 | 22.03 |
| pg_vectorsearch-prism | 134 | 0.9901 | 738 | 4,194 | 4,889 [4,885-4,891] | 1.54 | 11.48 | 12.73 |
| pgvector-hnsw-halfvec | 87 | 0.9900 | 369 | 2,237 | 2,740 [2,731-2,741] | 3.72 | 20.06 | 22.88 |
| pgvector-hnsw | 85 | 0.9902 | 368 | 2,112 | 2,450 [2,450-2,451] | 3.73 | 21.85 | 26.44 |
| pgvectorscale-diskann | 813 | 0.9900 | 32 | 206 | 236 [236-236] | 40.30 | 192.84 | 216.68 |
| vectorchord-vchordrq | 221 | 0.9901 | 188 | 997 | 1,160 [1,160-1,162] | 6.05 | 36.88 | 40.16 |

## Highest recall with c=32 QPS above 4,500 (curve, one run per width)
- akasicdb-hnsw-pq: recall 0.9968 at width 192 (4,704 QPS)
- akasicdb-hnsw-sq: recall 0.9954 at width 192 (4,942 QPS)
- akasicdb-hnsw: recall 0.9819 at width 64 (5,532 QPS)
- akasicdb-vamana-pq: recall 0.9969 at width 192 (5,876 QPS)
- akasicdb-vamana-sq: recall 0.9960 at width 256 (5,712 QPS)
- akasicdb-vamana: recall 0.9810 at width 64 (5,614 QPS)
- pg_pinecone-native-r99: recall 0.9664 at width 0.05 (4,535 QPS)
- pg_pinecone-native: recall 0.9644 at width 0.05 (4,611 QPS)
- pg_vectorsearch-prism: recall 0.9913 at width 144 (4,582 QPS)
- pgvector-hnsw-halfvec: recall 0.9636 at width 32 (5,873 QPS)
- pgvector-hnsw: recall 0.9634 at width 32 (5,266 QPS)
- pgvectorscale-diskann: recall 0.8934 at width 24 (4,585 QPS)
- vectorchord-vchordrq: recall 0.9470 at width 52 (4,588 QPS)

## Spread of the runs (max/min - 1), c=1 and c=32
- akasicdb-hnsw-pq: 0.9: 0.9% / 0.2%; 0.95: 0.7% / 1.0%; 0.99: 0.3% / 0.1%
- akasicdb-hnsw-sq: 0.9: 0.5% / 0.3%; 0.95: 0.4% / 0.2%; 0.99: 0.1% / 0.1%
- akasicdb-hnsw: 0.9: 0.1% / 0.4%; 0.95: 0.8% / 0.1%; 0.99: 1.3% / 0.1%
- akasicdb-vamana-pq: 0.9: 0.8% / 0.5%; 0.95: 0.4% / 1.1%; 0.99: 1.5% / 0.1%
- akasicdb-vamana-sq: 0.9: 1.7% / 0.4%; 0.95: 0.2% / 0.3%; 0.99: 0.0% / 0.2%
- akasicdb-vamana: 0.9: 0.8% / 0.1%; 0.95: 0.4% / 0.1%; 0.99: 0.2% / 0.1%
- pg_pinecone-native-r99: 0.9: 0.5% / 0.1%; 0.95: 0.6% / 0.1%; 0.99: 0.5% / 0.0%
- pg_pinecone-native: 0.9: 1.0% / 0.5%; 0.95: 0.7% / 0.3%; 0.99: 1.7% / 0.4%
- pg_vectorsearch-prism: 0.9: 0.9% / 1.2%; 0.95: 0.5% / 0.6%; 0.99: 1.3% / 0.1%
- pgvector-hnsw-halfvec: 0.9: 0.1% / 0.5%; 0.95: 0.3% / 0.1%; 0.99: 0.2% / 0.4%
- pgvector-hnsw: 0.9: 0.5% / 0.4%; 0.95: 1.0% / 0.2%; 0.99: 0.2% / 0.1%
- pgvectorscale-diskann: 0.9: 0.1% / 0.3%; 0.95: 1.0% / 0.0%; 0.99: 0.6% / 0.1%
- vectorchord-vchordrq: 0.9: 0.8% / 0.2%; 0.95: 0.2% / 0.4%; 0.99: 0.6% / 0.2%
