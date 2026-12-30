---
name: akasicdb-lite
description: >-
  Use when the user wants to run, connect to, or troubleshoot AkasicDB Lite, write vector search
  SQL or create vector indexes (USING vectoron: HNSW, Vamana, IVF) on it, tune recall or latency,
  migrate from pgvector to it, or check its license terms. Covers the free Lite edition (image
  graphai/akasicdb-lite), which needs no license file. Do NOT use for other AkasicDB editions,
  or for generic PostgreSQL or pgvector questions that do not involve AkasicDB Lite.
license: Apache-2.0
---

# AkasicDB Lite

AkasicDB Lite is a PostgreSQL 18 based DBMS for relational and vector data. Everyday SQL, drivers,
and tools work as in PostgreSQL. Vector indexes use the `vectoron` access method, not pgvector.

This skill is based on the official documentation for v2026.12.1. The documentation is the source
of truth: read the matching page before you rely on an option, default, or limit that is not below.

## Documentation

Base URL: `https://docs.graphai.io/akasicdb-docs/lite/en/` (Korean: drop `en/`).

| Topic | Path |
| --- | --- |
| Quick start, installation | `getting-started/quick-start/`, `installation/installation/` |
| RAM and disk sizing | `installation/capacity/` |
| Settings | `installation/configuration/` |
| Create indexes | `usage/vector-features/indexing/`, `.../vamana/`, `.../other-indexes/` |
| Quantization | `usage/vector-features/quantization/` |
| Search, filters, sphere search | `usage/vector-features/querying/` |
| Many query vectors in one statement | `usage/vector-features/batch-ann/` |
| Migrate from pgvector | `usage/vector-features/pgvector-migration/` |
| Index state, recovery | `usage/vector-features/operations/` |
| Backup, restore, shutdown | `database-administration/server-operations/` |
| Update to a new release | `installation/update/`, `release-note/` |
| Python, LangChain | `client-packages/python-library/`, `client-packages/langchain-integration/` |
| Errors | `troubleshooting/`, `faq/` |
| License | `license/`, `license/eula/` |

## Run with Docker

Before you start a container:

- Tell the user that downloading or running the image means accepting the EULA, and link to it.
- Check for an existing container, volume, or port: `docker ps -a --filter name=akasicdb-lite`,
  `docker volume ls --filter name=akasicdb-lite`. An existing volume is reused with its old
  password. Never remove a container or volume you did not create without asking.
- Do not invent or print a password. Have the user set `POSTGRES_PASSWORD` in the environment.

```sh
docker run -d --name akasicdb-lite \
  -e POSTGRES_PASSWORD \
  -v akasicdb-lite-data:/var/lib/postgresql \
  -p 127.0.0.1:5432:5432 \
  --stop-timeout 120 \
  docker.graphai.io/graphai/akasicdb-lite:latest
until docker exec akasicdb-lite pg_isready -q -h 127.0.0.1; do sleep 1; done
```

- Mount the volume at `/var/lib/postgresql`, not `/var/lib/postgresql/data`.
- Keep the port on `127.0.0.1`. For remote access, use an SSH tunnel or a firewall, and TLS.
- Keep `--stop-timeout 120`. With the Docker default of 10 seconds, a clean shutdown can be killed.
- For production, pin a release tag such as `v2026.12.1-pg18` instead of `latest`.
- If a client such as Podman gets HTTP 429 from `docker.graphai.io`, use
  `docker.io/graphai/akasicdb-lite`. It is the same image.

Verify:

```sql
SELECT extname, extversion FROM pg_extension WHERE extname IN ('akasicdb', 'vectoron');
SELECT status, error FROM vectoron_worker_status();   -- expect: normal
```

The image enables the extension in `postgres` and `template1`, so new databases have it. Only for a
database created from another template, run as a superuser:

```sql
CREATE EXTENSION IF NOT EXISTS akasicdb CASCADE;
SELECT akasicdb_admin.initialize();
```

## Create an index

Index options are a TOML document in `options`. Without `WITH`, the index is HNSW with `m = 12` and
`ef_construction = 300`.

```sql
CREATE INDEX items_embedding_idx ON items
  USING vectoron (embedding vector_cos_ops)
  WITH (options = $$
    [indexing.hnsw]
    m = 16
    ef_construction = 128
    [optimizing]
    optimizing_threads = 8
  $$);
SELECT fence_vector_index('items_embedding_idx'::regclass);
```

Index work continues in the background after `CREATE INDEX` returns. Call `fence_vector_index()`
before you measure recall, latency, or index size.

| Distance | Operator | Operator class |
| --- | --- | --- |
| Squared L2 | `<->` | `vector_l2_ops` |
| Negative inner product | `<#>` | `vector_dot_ops` |
| Cosine | `<=>` | `vector_cos_ops` |

The operator in `ORDER BY` must match the operator class of the index.

| Index | Section | Use it for | Search width (default) |
| --- | --- | --- | --- |
| HNSW | `[indexing.hnsw]` | Default choice; all distances | `vectoron.hnsw_ef_search` (100) |
| Vamana | `[indexing.vamana]` | **L2 only** | `vectoron.vamana_l_search` (100) |
| IVF | `[indexing.ivf]` | Tuning cluster count and scan width | `vectoron.ivf_nprobe` (10) |
| Flat | `[indexing.flat]` | Exact baseline, small data | None |

For cosine distance, use HNSW or IVF. To use Vamana for cosine ranking, store unit-length vectors
and search them by L2, which gives the same order.

Quantization is a subtable. Recommended profiles:

- HNSW: `[indexing.hnsw.quantization.scalar]` (4 bits by default)
- Vamana: `[indexing.vamana.quantization.projected_minmax8]`, only for `vector` with 161 or more
  dimensions

Do not recommend quantized HNSW or Vamana to save disk space. The index keeps the original vectors to
recalculate distances, and in the published measurements its files are larger than without
quantization.

## Search and tune

```sql
BEGIN;
SET LOCAL vectoron.hnsw_ef_search = 200;
SELECT id FROM items WHERE category_id = 3 ORDER BY embedding <=> '[...]' LIMIT 10;
COMMIT;
```

- Tune the search width first. Change build options only if that is not enough, because they need a
  rebuild. A higher width can raise recall and also raises latency.
- `SET LOCAL` works only inside a transaction.
- For filters, add ordinary indexes on the filter columns.
- For a distance threshold, use `WHERE embedding <<->> sphere('[...]'::vector, r)`. A condition such
  as `embedding <-> q < r` does not use the vector index.
- To measure recall, compute exact results in a separate session with
  `SET vectoron.enable_index = off;`.

If the index is not used, check with `EXPLAIN`: `ORDER BY <operator>` with `LIMIT`, a matching
operator class, the same dimension, and enough rows. On small tables, a sequential scan is normal.

## Differences from pgvector

Check these first. The first four can give wrong results without an error.

1. `<->` returns the **squared** L2 distance. The order is the same, but thresholds must be squared
   and displayed distances need `sqrt()`.
2. `SET hnsw.ef_search = ...` succeeds but has no effect unless compatibility mode is on. Use
   `vectoron.hnsw_ef_search`.
3. `sparsevec` positions start at 1 in pgvector, but `svector` positions start at 0. Do not copy the
   text form directly.
4. `<~>` is Hamming distance in pgvector but Jaccard distance in AkasicDB.
5. `CREATE EXTENSION vector` fails. The types are built in: `vector`, `vecf16` (`halfvec`),
   `svector` (`sparsevec`), `bvector` (`bit`).
6. Operator classes differ: `vector_ip_ops` is `vector_dot_ops`, and `vector_cosine_ops` is
   `vector_cos_ops`.
7. The `pgvector` Python package sends a binary format that AkasicDB does not read. Use the
   `akasicdb` package, for example `from akasicdb.psycopg import register_vector`.
8. A schema dump from pgvector does not restore as is. Create the tables, copy the rows as text, and
   then create the indexes.

`SET vectoron.pgvector_compatibility = on;` lets existing `USING hnsw` and `USING ivfflat`
statements and `hnsw.ef_search` work. It does not change the value of `<->`. Read the migration page
before you move real data.

## Operate

- **Index health:** `SELECT indexname, idx_status, idx_indexing, idx_error FROM vectoron_index_stat;`
  A healthy index is `NORMAL`. For any other status, read the operations page before `REINDEX`: some
  failures need `DROP INDEX` and `CREATE INDEX` instead.
- **Index size:** use `idx_size` in `vectoron_index_stat`. `pg_relation_size()` returns 0.
- **RAM:** recommended is raw vector size (rows x dimensions x 4 bytes) x 2.5 + 2 GiB for HNSW. The
  minimum to build an index is x 1.4 + 2 GiB. If the server is killed during a build, suspect
  memory first.
- **Backup:** `pg_dump -Fc` for one database. Restore into a database created with
  `TEMPLATE template0`; otherwise it fails with `schema "akasicdb" already exists`.
- **Update:** a new image does not update existing databases. Back up the volume, then follow the
  update page for each database, including `template1`.

## License of AkasicDB Lite

This skill is under Apache 2.0, but the AkasicDB Lite software is not. AkasicDB Lite is proprietary and free of charge for commercial and non-commercial use. The engine
source code is not published. Point out these limits when a request touches them:

- No redistribution of the image, or of images built on it, to third parties or a public registry.
- No managed database service in which customers connect to the database or run their own SQL.
- No bundling with a product delivered to customers, and no installation for customers as part of a
  system deployment service.
- No reverse engineering, and no use to develop a competing product.

This is a summary, not legal advice. The EULA governs. Send licensing questions to
akasicdb@graphai.io.
