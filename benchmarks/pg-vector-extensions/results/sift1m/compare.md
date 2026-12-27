
### Recall@10 >= 0.9, c=1
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9060 | 9,292 | 0.14 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9049 | 4,100 | 0.39 | 2.3x |
| pg_pinecone | pg_pinecone-native | 0.9050 | 3,370 | 0.37 | 2.8x |
| VectorChord | vectorchord-vchordrq | 0.9017 | 2,468 | 0.55 | 3.8x |
| pgvector | pgvector-hnsw-halfvec | 0.9018 | 2,229 | 0.70 | 4.2x |
| pgvectorscale | target miss (best 0.8230) | | | | |

### Recall@10 >= 0.95, c=1
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9519 | 7,868 | 0.17 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9516 | 3,272 | 0.50 | 2.4x |
| pg_pinecone | pg_pinecone-native | 0.9511 | 2,763 | 0.46 | 2.8x |
| VectorChord | vectorchord-vchordrq | 0.9517 | 1,773 | 0.76 | 4.4x |
| pgvector | pgvector-hnsw-halfvec | 0.9524 | 1,578 | 0.94 | 5.0x |
| pgvectorscale | target miss (best 0.8230) | | | | |

### Recall@10 >= 0.99, c=1
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9902 | 5,098 | 0.26 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9905 | 2,056 | 0.81 | 2.5x |
| pg_pinecone | pg_pinecone-native-r99 | 0.9904 | 1,538 | 0.81 | 3.3x |
| VectorChord | vectorchord-vchordrq | 0.9900 | 863 | 1.50 | 5.9x |
| pgvector | pgvector-hnsw-halfvec | 0.9902 | 797 | 1.83 | 6.4x |
| pgvectorscale | target miss (best 0.8230) | | | | |

### Recall@10 >= 0.9, c=8
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9060 | 50,074 | 0.25 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9049 | 26,486 | 0.49 | 1.9x |
| pg_pinecone | pg_pinecone-native | 0.9050 | 21,302 | 0.48 | 2.4x |
| VectorChord | vectorchord-vchordrq | 0.9017 | 15,124 | 0.74 | 3.3x |
| pgvector | pgvector-hnsw-halfvec | 0.9018 | 13,516 | 0.95 | 3.7x |
| pgvectorscale | target miss (best 0.8230) | | | | |

### Recall@10 >= 0.95, c=8
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9519 | 43,986 | 0.28 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9516 | 21,282 | 0.62 | 2.1x |
| pg_pinecone | pg_pinecone-native | 0.9511 | 17,334 | 0.60 | 2.5x |
| VectorChord | vectorchord-vchordrq | 0.9517 | 10,544 | 1.05 | 4.2x |
| pgvector | pgvector-hnsw-halfvec | 0.9524 | 9,501 | 1.28 | 4.6x |
| pgvectorscale | target miss (best 0.8230) | | | | |

### Recall@10 >= 0.99, c=8
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9902 | 30,489 | 0.40 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9905 | 13,118 | 1.03 | 2.3x |
| pg_pinecone | pg_pinecone-native-r99 | 0.9904 | 9,572 | 1.08 | 3.2x |
| VectorChord | vectorchord-vchordrq | 0.9900 | 4,748 | 2.28 | 6.4x |
| pgvector | pgvector-hnsw-halfvec | 0.9902 | 4,719 | 2.54 | 6.5x |
| pgvectorscale | target miss (best 0.8230) | | | | |

### Recall@10 >= 0.9, c=32
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9060 | 57,572 | 1.06 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9049 | 36,740 | 1.94 | 1.6x |
| pg_pinecone | pg_pinecone-native | 0.9050 | 26,300 | 2.50 | 2.2x |
| VectorChord | vectorchord-vchordrq | 0.9017 | 17,458 | 4.23 | 3.3x |
| pgvector | pgvector-hnsw-halfvec | 0.9018 | 17,132 | 4.47 | 3.4x |
| pgvectorscale | target miss (best 0.8230) | | | | |

### Recall@10 >= 0.95, c=32
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9519 | 50,278 | 1.24 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9516 | 28,344 | 2.61 | 1.8x |
| pg_pinecone | pg_pinecone-native | 0.9511 | 21,220 | 3.17 | 2.4x |
| pgvector | pgvector-hnsw-halfvec | 0.9524 | 11,816 | 6.86 | 4.3x |
| VectorChord | vectorchord-vchordrq | 0.9517 | 11,516 | 6.75 | 4.4x |
| pgvectorscale | target miss (best 0.8230) | | | | |

### Recall@10 >= 0.99, c=32
| product | fastest config | recall | QPS | P99 ms | AkasicDB Lite is |
|---|---|---:|---:|---:|---:|
| AkasicDB Lite | akasicdb-hnsw-sq | 0.9902 | 34,432 | 1.90 |  |
| pg_vectorsearch | pg_vectorsearch-prism | 0.9905 | 16,650 | 4.70 | 2.1x |
| pg_pinecone | pg_pinecone-native-r99 | 0.9904 | 11,747 | 6.32 | 2.9x |
| pgvector | pgvector-hnsw-halfvec | 0.9902 | 5,740 | 12.30 | 6.0x |
| VectorChord | vectorchord-vchordrq | 0.9900 | 5,236 | 12.18 | 6.6x |
| pgvectorscale | target miss (best 0.8230) | | | | |
