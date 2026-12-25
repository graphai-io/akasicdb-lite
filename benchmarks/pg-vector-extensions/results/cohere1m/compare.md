
### Recall@10 >= 0.9, c=1
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9001 | 5,008 | 0.27 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9009 | 3,059 | 0.41 | 1.6x |
| pg_pinecone | pg_pinecone-native | 0.9046 | 1,606 | 0.77 | 3.1x |
| pgvector | pgvector-hnsw | 0.9073 | 1,365 | 1.30 | 3.7x |
| VectorChord | vectorchord-vchordrq | 0.9023 | 1,246 | 1.06 | 4.0x |
| pgvectorscale | pgvectorscale-diskann | 0.9015 | 527 | 2.77 | 9.5x |

### Recall@10 >= 0.95, c=1
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9500 | 4,046 | 0.33 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9507 | 1,835 | 0.68 | 2.2x |
| pg_pinecone | pg_pinecone-native | 0.9516 | 1,070 | 1.17 | 3.8x |
| pgvector | pgvector-hnsw | 0.9520 | 955 | 1.77 | 4.2x |
| VectorChord | vectorchord-vchordrq | 0.9506 | 683 | 1.92 | 5.9x |
| pgvectorscale | pgvectorscale-diskann | 0.9503 | 255 | 5.54 | 15.8x |

### Recall@10 >= 0.99, c=1
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9900 | 1,983 | 0.66 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9901 | 757 | 1.57 | 2.6x |
| pg_pinecone | pg_pinecone-native | 0.9901 | 464 | 2.60 | 4.3x |
| pgvector | pgvector-hnsw-halfvec | 0.9902 | 375 | 3.96 | 5.3x |
| VectorChord | vectorchord-vchordrq | 0.9902 | 182 | 6.50 | 10.9x |
| pgvectorscale | pgvectorscale-diskann | 0.9900 | 29 | 49.23 | 69.3x |

### Recall@10 >= 0.9, c=8
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9001 | 26,210 | 0.45 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9009 | 18,213 | 0.57 | 1.4x |
| pgvector | pgvector-hnsw-halfvec | 0.9005 | 8,476 | 1.62 | 3.1x |
| pg_pinecone | pg_pinecone-native | 0.9046 | 8,378 | 1.29 | 3.1x |
| VectorChord | vectorchord-vchordrq | 0.9023 | 7,265 | 1.51 | 3.6x |
| pgvectorscale | pgvectorscale-diskann | 0.9015 | 3,524 | 3.34 | 7.4x |

### Recall@10 >= 0.95, c=8
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9500 | 21,248 | 0.55 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9507 | 10,728 | 0.97 | 2.0x |
| pgvector | pgvector-hnsw-halfvec | 0.9517 | 5,793 | 2.46 | 3.7x |
| pg_pinecone | pg_pinecone-native | 0.9516 | 5,412 | 2.04 | 3.9x |
| VectorChord | vectorchord-vchordrq | 0.9506 | 3,876 | 2.79 | 5.5x |
| pgvectorscale | pgvectorscale-diskann | 0.9503 | 1,674 | 6.88 | 12.7x |

### Recall@10 >= 0.99, c=8
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9900 | 10,102 | 1.12 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9901 | 4,310 | 2.36 | 2.3x |
| pg_pinecone | pg_pinecone-native-r99 | 0.9902 | 2,360 | 4.52 | 4.3x |
| pgvector | pgvector-hnsw-halfvec | 0.9902 | 2,268 | 5.50 | 4.5x |
| VectorChord | vectorchord-vchordrq | 0.9902 | 992 | 10.11 | 10.2x |
| pgvectorscale | pgvectorscale-diskann | 0.9900 | 174 | 67.91 | 58.2x |

### Recall@10 >= 0.9, c=32
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9001 | 29,992 | 2.09 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9009 | 23,414 | 2.98 | 1.3x |
| pgvector | pgvector-hnsw-halfvec | 0.9005 | 10,457 | 8.00 | 2.9x |
| VectorChord | vectorchord-vchordrq | 0.9023 | 8,308 | 8.68 | 3.6x |
| pg_pinecone | pg_pinecone-native | 0.9046 | 7,908 | 9.23 | 3.8x |
| pgvectorscale | pgvectorscale-diskann | 0.9015 | 4,408 | 16.09 | 6.8x |

### Recall@10 >= 0.95, c=32
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9500 | 23,941 | 2.69 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9507 | 13,081 | 5.50 | 1.8x |
| pgvector | pgvector-hnsw-halfvec | 0.9517 | 7,094 | 11.21 | 3.4x |
| pg_pinecone | pg_pinecone-native | 0.9516 | 5,582 | 12.09 | 4.3x |
| VectorChord | vectorchord-vchordrq | 0.9506 | 4,394 | 14.16 | 5.4x |
| pgvectorscale | pgvectorscale-diskann | 0.9503 | 2,063 | 28.31 | 11.6x |

### Recall@10 >= 0.99, c=32
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9900 | 10,977 | 7.03 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9901 | 5,030 | 12.52 | 2.2x |
| pgvector | pgvector-hnsw-halfvec | 0.9902 | 2,770 | 22.86 | 4.0x |
| pg_pinecone | pg_pinecone-native-r99 | 0.9902 | 2,671 | 21.15 | 4.1x |
| VectorChord | vectorchord-vchordrq | 0.9902 | 1,154 | 39.01 | 9.5x |
| pgvectorscale | pgvectorscale-diskann | 0.9900 | 199 | 246.47 | 55.2x |
