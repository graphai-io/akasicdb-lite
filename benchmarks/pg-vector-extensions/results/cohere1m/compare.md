
### Recall@10 >= 0.9, c=1
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9051 | 4,888 | 0.28 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9036 | 3,017 | 0.42 | 1.6x |
| pg_pinecone | pg_pinecone-native-r99 | 0.9012 | 1,565 | 0.77 | 3.1x |
| pgvector | pgvector-hnsw | 0.9038 | 1,403 | 1.23 | 3.5x |
| VectorChord | vectorchord-vchordrq | 0.9022 | 1,306 | 1.03 | 3.7x |
| pgvectorscale | pgvectorscale-diskann | 0.9013 | 524 | 2.75 | 9.3x |

### Recall@10 >= 0.95, c=1
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9504 | 3,990 | 0.34 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9511 | 1,784 | 0.70 | 2.2x |
| pg_pinecone | pg_pinecone-native-r99 | 0.9500 | 1,021 | 1.19 | 3.9x |
| pgvector | pgvector-hnsw | 0.9505 | 947 | 1.81 | 4.2x |
| VectorChord | vectorchord-vchordrq | 0.9504 | 674 | 1.95 | 5.9x |
| pgvectorscale | pgvectorscale-diskann | 0.9501 | 268 | 5.22 | 14.9x |

### Recall@10 >= 0.99, c=1
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9900 | 1,921 | 0.68 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9901 | 738 | 1.64 | 2.6x |
| pg_pinecone | pg_pinecone-native | 0.9900 | 421 | 2.86 | 4.6x |
| pgvector | pgvector-hnsw-halfvec | 0.9900 | 369 | 4.01 | 5.2x |
| VectorChord | vectorchord-vchordrq | 0.9901 | 188 | 6.41 | 10.2x |
| pgvectorscale | pgvectorscale-diskann | 0.9900 | 32 | 44.14 | 59.3x |

### Recall@10 >= 0.9, c=8
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9051 | 25,804 | 0.46 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9036 | 18,057 | 0.58 | 1.4x |
| pgvector | pgvector-hnsw | 0.9038 | 8,433 | 1.74 | 3.1x |
| pg_pinecone | pg_pinecone-native | 0.9016 | 8,076 | 1.32 | 3.2x |
| VectorChord | vectorchord-vchordrq | 0.9022 | 7,693 | 1.44 | 3.4x |
| pgvectorscale | pgvectorscale-diskann | 0.9013 | 3,498 | 3.33 | 7.4x |

### Recall@10 >= 0.95, c=8
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9504 | 21,056 | 0.55 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9511 | 10,487 | 1.00 | 2.0x |
| pgvector | pgvector-hnsw-halfvec | 0.9504 | 5,805 | 2.39 | 3.6x |
| pg_pinecone | pg_pinecone-native | 0.9513 | 5,088 | 2.12 | 4.1x |
| VectorChord | vectorchord-vchordrq | 0.9504 | 3,823 | 2.84 | 5.5x |
| pgvectorscale | pgvectorscale-diskann | 0.9501 | 1,759 | 6.45 | 12.0x |

### Recall@10 >= 0.99, c=8
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9900 | 9,783 | 1.16 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9901 | 4,194 | 2.47 | 2.3x |
| pgvector | pgvector-hnsw-halfvec | 0.9900 | 2,237 | 5.56 | 4.4x |
| pg_pinecone | pg_pinecone-native | 0.9900 | 2,193 | 4.85 | 4.5x |
| VectorChord | vectorchord-vchordrq | 0.9901 | 997 | 10.14 | 9.8x |
| pgvectorscale | pgvectorscale-diskann | 0.9900 | 206 | 56.89 | 47.5x |

### Recall@10 >= 0.9, c=32
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9051 | 29,418 | 2.12 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9036 | 23,281 | 2.98 | 1.3x |
| pgvector | pgvector-hnsw-halfvec | 0.9010 | 10,176 | 8.30 | 2.9x |
| VectorChord | vectorchord-vchordrq | 0.9022 | 8,780 | 8.33 | 3.4x |
| pg_pinecone | pg_pinecone-native | 0.9016 | 7,753 | 9.38 | 3.8x |
| pgvectorscale | pgvectorscale-diskann | 0.9013 | 4,377 | 16.15 | 6.7x |

### Recall@10 >= 0.95, c=32
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-sq | 0.9504 | 23,530 | 2.74 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9511 | 12,638 | 5.80 | 1.9x |
| pgvector | pgvector-hnsw-halfvec | 0.9504 | 7,141 | 11.18 | 3.3x |
| pg_pinecone | pg_pinecone-native | 0.9513 | 5,410 | 12.31 | 4.3x |
| VectorChord | vectorchord-vchordrq | 0.9504 | 4,325 | 14.72 | 5.4x |
| pgvectorscale | pgvectorscale-diskann | 0.9501 | 2,170 | 27.23 | 10.8x |

### Recall@10 >= 0.99, c=32
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-vamana-pq | 0.9900 | 10,680 | 7.14 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9901 | 4,889 | 12.73 | 2.2x |
| pgvector | pgvector-hnsw-halfvec | 0.9900 | 2,740 | 22.88 | 3.9x |
| pg_pinecone | pg_pinecone-native | 0.9900 | 2,484 | 22.03 | 4.3x |
| VectorChord | vectorchord-vchordrq | 0.9901 | 1,160 | 40.16 | 9.2x |
| pgvectorscale | pgvectorscale-diskann | 0.9900 | 236 | 216.68 | 45.2x |
