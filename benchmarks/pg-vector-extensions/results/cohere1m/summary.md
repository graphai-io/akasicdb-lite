Dataset cohere-768-euclidean.hdf5: 1,000,000 x 768, 1,000 queries, 3 runs of 20 s per point

## Build
| config | status | extension | build s | index MiB | added memory GiB | avg cores | load s |
|---|---|---|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | ok | 2026.12.0, 2.1.2 | 97.0 | 3,629 | 6.40 | 10.2 | 68 |
| akasicdb-hnsw-sq | ok | 2026.12.0, 2.1.2 | 41.1 | 4,173 | 7.31 | 7.3 | 50 |
| akasicdb-hnsw | ok | 2026.12.0, 2.1.2 | 38.3 | 3,441 | 6.53 | 7.3 | 90 |
| akasicdb-vamana-pq | ok | 2026.12.0, 2.1.2 | 81.0 | 3,316 | 6.82 | 9.8 | 44 |
| akasicdb-vamana-sq | ok | 2026.12.0, 2.1.2 | 40.9 | 3,358 | 6.63 | 7.1 | 49 |
| akasicdb-vamana | ok | 2026.12.0, 2.1.2 | 38.1 | 3,189 | 6.39 | 7.3 | 53 |
| pg_pinecone-native-r99 | ok | 0.15.0 | 17.7 | 130 | 6.94 | 5.1 | 67 |
| pg_pinecone-native | ok | 0.15.0 | 16.8 | 130 | 5.75 | 5.3 | 68 |
| pg_vectorsearch-prism | ok | 0.2.0 | 48.4 | 241 | 6.77 | 5.7 | 75 |
| pgvector-hnsw-halfvec | ok | 1.0.0 | 281.2 | 2,025 | 21.70 | 11.8 | 73 |
| pgvector-hnsw | ok | 1.0.0 | 343.3 | 3,906 | 22.60 | 11.6 | 70 |
| pgvectorscale-diskann | ok | 0.9.1 | 778.1 | 710 | 23.54 | 6.0 | 69 |
| vectorchord-vchordrq | ok | 1.1.1 | 28.3 | 4,114 | 7.84 | 9.8 | 72 |

## Recall@10 >= 0.9
| config | width | recall | QPS c=1 | QPS c=8 | QPS c=32 [min-max] | P95 c=1 ms | P95 c=32 ms | P99 c=32 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | 14 | 0.9003 | 3,430 | 20,122 | 24,369 [24,233-24,382] | 0.37 | 2.17 | 2.65 |
| akasicdb-hnsw-sq | 14 | 0.9069 | 3,826 | 21,851 | 26,798 [26,798-26,825] | 0.34 | 1.96 | 2.39 |
| akasicdb-hnsw | 14 | 0.9048 | 3,785 | 15,422 | 14,874 [14,870-14,874] | 0.35 | 3.70 | 4.60 |
| akasicdb-vamana-pq | 19 | 0.9053 | 3,342 | 20,391 | 25,072 [25,057-25,147] | 0.38 | 2.11 | 2.56 |
| akasicdb-vamana-sq | 20 | 0.9001 | 5,008 | 26,210 | 29,992 [29,915-30,054] | 0.24 | 1.72 | 2.09 |
| akasicdb-vamana | 14 | 0.9027 | 3,812 | 15,570 | 15,249 [15,243-15,259] | 0.34 | 3.58 | 4.45 |
| pg_pinecone-native-r99 | 0.0175 | 0.9003 | 1,563 | 8,157 | 7,728 [7,724-7,736] | 0.74 | 7.89 | 9.42 |
| pg_pinecone-native | 0.0163 | 0.9046 | 1,606 | 8,378 | 7,908 [7,907-7,912] | 0.72 | 7.70 | 9.23 |
| pg_vectorsearch-prism | 17 | 0.9009 | 3,059 | 18,213 | 23,414 [23,398-23,431] | 0.38 | 2.29 | 2.98 |
| pgvector-hnsw-halfvec | 11 | 0.9005 | 1,338 | 8,476 | 10,457 [10,450-10,508] | 1.07 | 6.22 | 8.00 |
| pgvector-hnsw | 12 | 0.9073 | 1,365 | 8,142 | 9,327 [9,324-9,338] | 1.08 | 7.04 | 8.99 |
| pgvectorscale-diskann | 25 | 0.9015 | 527 | 3,524 | 4,408 [4,406-4,409] | 2.46 | 12.58 | 16.09 |
| vectorchord-vchordrq | 26 | 0.9023 | 1,246 | 7,265 | 8,308 [8,288-8,314] | 0.96 | 7.26 | 8.68 |

## Recall@10 >= 0.95
| config | width | recall | QPS c=1 | QPS c=8 | QPS c=32 [min-max] | P95 c=1 ms | P95 c=32 ms | P99 c=32 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | 24 | 0.9513 | 2,738 | 16,200 | 19,484 [19,388-19,511] | 0.47 | 2.80 | 3.46 |
| akasicdb-hnsw-sq | 26 | 0.9520 | 2,927 | 16,825 | 20,354 [20,323-20,369] | 0.44 | 2.66 | 3.28 |
| akasicdb-hnsw | 26 | 0.9508 | 2,857 | 10,917 | 10,467 [10,450-10,471] | 0.45 | 5.30 | 6.59 |
| akasicdb-vamana-pq | 29 | 0.9506 | 2,741 | 16,986 | 21,035 [21,011-21,079] | 0.46 | 2.59 | 3.21 |
| akasicdb-vamana-sq | 33 | 0.9500 | 4,046 | 21,248 | 23,941 [23,912-23,966] | 0.30 | 2.21 | 2.69 |
| akasicdb-vamana | 26 | 0.9507 | 2,896 | 10,955 | 10,665 [10,661-10,665] | 0.45 | 5.16 | 6.41 |
| pg_pinecone-native-r99 | 0.0357 | 0.9513 | 1,047 | 5,321 | 5,540 [5,539-5,541] | 1.12 | 10.69 | 11.88 |
| pg_pinecone-native | 0.0344 | 0.9516 | 1,070 | 5,412 | 5,582 [5,574-5,586] | 1.09 | 10.69 | 12.09 |
| pg_vectorsearch-prism | 39 | 0.9507 | 1,835 | 10,728 | 13,081 [13,036-13,184] | 0.63 | 4.47 | 5.50 |
| pgvector-hnsw-halfvec | 24 | 0.9517 | 925 | 5,793 | 7,094 [7,088-7,095] | 1.50 | 9.28 | 11.21 |
| pgvector-hnsw | 24 | 0.9520 | 955 | 5,625 | 6,444 [6,442-6,445] | 1.51 | 10.06 | 12.02 |
| pgvectorscale-diskann | 70 | 0.9503 | 255 | 1,674 | 2,063 [2,057-2,063] | 5.07 | 24.33 | 28.31 |
| vectorchord-vchordrq | 56 | 0.9506 | 683 | 3,876 | 4,394 [4,391-4,399] | 1.73 | 12.14 | 14.16 |

## Recall@10 >= 0.99
| config | width | recall | QPS c=1 | QPS c=8 | QPS c=32 [min-max] | P95 c=1 ms | P95 c=32 ms | P99 c=32 ms |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| akasicdb-hnsw-pq | 104 | 0.9903 | 1,084 | 6,363 | 7,620 [7,618-7,636] | 1.18 | 7.90 | 10.59 |
| akasicdb-hnsw-sq | 110 | 0.9900 | 1,134 | 6,431 | 7,716 [7,709-7,717] | 1.11 | 7.73 | 10.29 |
| akasicdb-hnsw | 97 | 0.9900 | 1,224 | 3,934 | 3,968 [3,965-3,969] | 1.04 | 14.40 | 18.17 |
| akasicdb-vamana-pq | 95 | 0.9900 | 1,267 | 8,124 | 10,178 [10,162-10,181] | 1.00 | 5.74 | 7.51 |
| akasicdb-vamana-sq | 110 | 0.9900 | 1,983 | 10,102 | 10,977 [10,922-10,980] | 0.61 | 5.35 | 7.03 |
| akasicdb-vamana | 112 | 0.9904 | 1,090 | 3,435 | 3,569 [3,565-3,571] | 1.16 | 15.47 | 19.13 |
| pg_pinecone-native-r99 | 0.1086 | 0.9902 | 460 | 2,360 | 2,671 [2,667-2,672] | 2.49 | 18.82 | 21.15 |
| pg_pinecone-native | 0.1086 | 0.9901 | 464 | 2,356 | 2,644 [2,642-2,644] | 2.43 | 18.94 | 21.19 |
| pg_vectorsearch-prism | 133 | 0.9901 | 757 | 4,310 | 5,030 [5,011-5,032] | 1.48 | 11.37 | 12.52 |
| pgvector-hnsw-halfvec | 85 | 0.9902 | 375 | 2,268 | 2,770 [2,767-2,772] | 3.66 | 19.93 | 22.86 |
| pgvector-hnsw | 89 | 0.9902 | 357 | 2,045 | 2,367 [2,366-2,372] | 3.87 | 22.55 | 27.20 |
| pgvectorscale-diskann | 930 | 0.9900 | 29 | 174 | 199 [199-199] | 45.68 | 225.42 | 246.47 |
| vectorchord-vchordrq | 229 | 0.9902 | 182 | 992 | 1,154 [1,153-1,155] | 6.16 | 36.66 | 39.01 |

## Highest recall with c=32 QPS above 4,500 (curve, one run per width)
- akasicdb-hnsw-pq: recall 0.9973 at width 192 (4,711 QPS)
- akasicdb-hnsw-sq: recall 0.9954 at width 192 (4,973 QPS)
- akasicdb-hnsw: recall 0.9825 at width 64 (5,599 QPS)
- akasicdb-vamana-pq: recall 0.9970 at width 192 (5,892 QPS)
- akasicdb-vamana-sq: recall 0.9960 at width 256 (5,756 QPS)
- akasicdb-vamana: recall 0.9813 at width 64 (5,658 QPS)
- pg_pinecone-native-r99: recall 0.9672 at width 0.05 (4,606 QPS)
- pg_pinecone-native: recall 0.9680 at width 0.05 (4,552 QPS)
- pg_vectorsearch-prism: recall 0.9915 at width 144 (4,732 QPS)
- pgvector-hnsw-halfvec: recall 0.9618 at width 32 (5,876 QPS)
- pgvector-hnsw: recall 0.9633 at width 32 (5,312 QPS)
- pgvectorscale-diskann: recall 0.8989 at width 24 (4,516 QPS)
- vectorchord-vchordrq: recall 0.9488 at width 54 (4,537 QPS)

## Spread of the runs (max/min - 1), c=1 and c=32
- akasicdb-hnsw-pq: 0.9: 0.7% / 0.6%; 0.95: 0.4% / 0.6%; 0.99: 0.6% / 0.2%
- akasicdb-hnsw-sq: 0.9: 0.3% / 0.1%; 0.95: 0.3% / 0.2%; 0.99: 0.3% / 0.1%
- akasicdb-hnsw: 0.9: 0.7% / 0.0%; 0.95: 2.1% / 0.2%; 0.99: 0.3% / 0.1%
- akasicdb-vamana-pq: 0.9: 0.9% / 0.4%; 0.95: 0.7% / 0.3%; 0.99: 0.6% / 0.2%
- akasicdb-vamana-sq: 0.9: 0.1% / 0.5%; 0.95: 1.2% / 0.2%; 0.99: 0.8% / 0.5%
- akasicdb-vamana: 0.9: 1.3% / 0.1%; 0.95: 0.4% / 0.0%; 0.99: 0.7% / 0.2%
- pg_pinecone-native-r99: 0.9: 0.6% / 0.2%; 0.95: 0.2% / 0.0%; 0.99: 0.3% / 0.2%
- pg_pinecone-native: 0.9: 0.8% / 0.1%; 0.95: 1.2% / 0.2%; 0.99: 0.5% / 0.1%
- pg_vectorsearch-prism: 0.9: 0.4% / 0.1%; 0.95: 1.1% / 1.1%; 0.99: 1.9% / 0.4%
- pgvector-hnsw-halfvec: 0.9: 0.2% / 0.6%; 0.95: 0.4% / 0.1%; 0.99: 0.3% / 0.2%
- pgvector-hnsw: 0.9: 0.3% / 0.1%; 0.95: 0.3% / 0.0%; 0.99: 0.2% / 0.3%
- pgvectorscale-diskann: 0.9: 1.4% / 0.1%; 0.95: 1.1% / 0.3%; 0.99: 0.5% / 0.1%
- vectorchord-vchordrq: 0.9: 0.5% / 0.3%; 0.95: 0.8% / 0.2%; 0.99: 0.2% / 0.1%
