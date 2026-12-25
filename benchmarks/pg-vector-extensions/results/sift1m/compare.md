
### Recall@10 >= 0.9, c=1
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9062 | 9,284 | 0.14 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9061 | 4,089 | 0.39 | 2.3x |
| pg_pinecone | pg_pinecone-native | 0.9063 | 3,365 | 0.37 | 2.8x |
| VectorChord | vectorchord-vchordrq | 0.9024 | 2,454 | 0.56 | 3.8x |
| pgvector | pgvector-hnsw-halfvec | 0.9010 | 2,250 | 0.71 | 4.1x |
| pgvectorscale | target miss (best 0.8197) | | | | |

### Recall@10 >= 0.95, c=1
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9521 | 7,872 | 0.17 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9514 | 3,271 | 0.49 | 2.4x |
| pg_pinecone | pg_pinecone-native | 0.9527 | 2,754 | 0.46 | 2.9x |
| VectorChord | vectorchord-vchordrq | 0.9518 | 1,754 | 0.77 | 4.5x |
| pgvector | pgvector-hnsw-halfvec | 0.9500 | 1,635 | 0.91 | 4.8x |
| pgvectorscale | target miss (best 0.8197) | | | | |

### Recall@10 >= 0.99, c=1
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9902 | 5,115 | 0.25 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9900 | 2,241 | 0.74 | 2.3x |
| pg_pinecone | pg_pinecone-native-r99 | 0.9905 | 1,498 | 0.82 | 3.4x |
| VectorChord | vectorchord-vchordrq | 0.9900 | 857 | 1.51 | 6.0x |
| pgvector | pgvector-hnsw-halfvec | 0.9902 | 795 | 1.81 | 6.4x |
| pgvectorscale | target miss (best 0.8197) | | | | |

### Recall@10 >= 0.9, c=8
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9062 | 50,303 | 0.25 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9061 | 26,264 | 0.49 | 1.9x |
| pg_pinecone | pg_pinecone-native | 0.9063 | 21,323 | 0.48 | 2.4x |
| VectorChord | vectorchord-vchordrq | 0.9024 | 15,156 | 0.74 | 3.3x |
| pgvector | pgvector-hnsw-halfvec | 0.9010 | 13,572 | 0.96 | 3.7x |
| pgvectorscale | target miss (best 0.8197) | | | | |

### Recall@10 >= 0.95, c=8
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9521 | 44,053 | 0.28 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9514 | 21,160 | 0.62 | 2.1x |
| pg_pinecone | pg_pinecone-native | 0.9527 | 17,313 | 0.60 | 2.5x |
| VectorChord | vectorchord-vchordrq | 0.9518 | 10,533 | 1.05 | 4.2x |
| pgvector | pgvector-hnsw-halfvec | 0.9500 | 9,782 | 1.24 | 4.5x |
| pgvectorscale | target miss (best 0.8197) | | | | |

### Recall@10 >= 0.99, c=8
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9902 | 30,473 | 0.40 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9900 | 13,578 | 1.00 | 2.2x |
| pg_pinecone | pg_pinecone-native-r99 | 0.9905 | 9,334 | 1.09 | 3.3x |
| pgvector | pgvector-hnsw-halfvec | 0.9902 | 4,726 | 2.53 | 6.4x |
| VectorChord | vectorchord-vchordrq | 0.9900 | 4,716 | 2.28 | 6.5x |
| pgvectorscale | target miss (best 0.8197) | | | | |

### Recall@10 >= 0.9, c=32
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9062 | 57,362 | 1.07 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9061 | 36,428 | 1.97 | 1.6x |
| pg_pinecone | pg_pinecone-native | 0.9063 | 26,357 | 2.49 | 2.2x |
| VectorChord | vectorchord-vchordrq | 0.9024 | 17,472 | 4.19 | 3.3x |
| pgvector | pgvector-hnsw-halfvec | 0.9010 | 17,155 | 4.49 | 3.3x |
| pgvectorscale | target miss (best 0.8197) | | | | |

### Recall@10 >= 0.95, c=32
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9521 | 50,294 | 1.24 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9514 | 28,088 | 2.68 | 1.8x |
| pg_pinecone | pg_pinecone-native | 0.9527 | 20,969 | 3.26 | 2.4x |
| pgvector | pgvector-hnsw-halfvec | 0.9500 | 12,174 | 6.57 | 4.1x |
| VectorChord | vectorchord-vchordrq | 0.9518 | 11,553 | 6.71 | 4.4x |
| pgvectorscale | target miss (best 0.8197) | | | | |

### Recall@10 >= 0.99, c=32
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9902 | 34,492 | 1.91 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9900 | 16,891 | 4.62 | 2.0x |
| pg_pinecone | pg_pinecone-native-r99 | 0.9905 | 11,577 | 6.36 | 3.0x |
| pgvector | pgvector-hnsw-halfvec | 0.9902 | 5,735 | 12.37 | 6.0x |
| VectorChord | vectorchord-vchordrq | 0.9900 | 5,182 | 12.35 | 6.7x |
| pgvectorscale | target miss (best 0.8197) | | | | |
