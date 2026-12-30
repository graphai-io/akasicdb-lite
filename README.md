# AkasicDB Lite

AkasicDB Lite is a high-performance PostgreSQL-based vector and relational DBMS. It is free of charge for commercial and non-commercial use under the [End User License Agreement (EULA)](https://docs.graphai.io/akasicdb-docs/lite/en/license/eula/).

- [Product page](https://graphai.io/en/products/akasicdb/lite)
- [Documentation](https://docs.graphai.io/akasicdb-docs/lite/en/) ([한국어](https://docs.graphai.io/akasicdb-docs/lite/))

## Run AkasicDB Lite

You need Docker. The image is based on PostgreSQL 18 and is available for `linux/amd64` and `linux/arm64`. No license file or license key is required. Review the [EULA](https://docs.graphai.io/akasicdb-docs/lite/en/license/eula/) before you download the image.

1. Start the server:

   ```sh
   docker run -d --name akasicdb-lite \
     -e POSTGRES_PASSWORD='choose-a-password' \
     -v akasicdb-lite-data:/var/lib/postgresql \
     -p 127.0.0.1:5432:5432 \
     --stop-timeout 120 \
     docker.graphai.io/graphai/akasicdb-lite:latest
   ```

   The server accepts connections only from this host. If port 5432 is in use, change the first port number, for example `127.0.0.1:5433:5432`. The password applies only when the data volume is first created.

2. Wait until the server accepts connections:

   ```sh
   until docker exec akasicdb-lite pg_isready -q -h 127.0.0.1; do sleep 1; done
   ```

3. Create a table and a vector index, and run a search:

   ```sh
   docker exec -i akasicdb-lite psql -U postgres -v ON_ERROR_STOP=1 <<'SQL'
   CREATE TABLE items (id bigint PRIMARY KEY, embedding vector(3) NOT NULL);
   INSERT INTO items VALUES (1, '[1, 0, 0]'), (2, '[0, 1, 0]'), (3, '[0.9, 0.1, 0]');
   CREATE INDEX items_embedding_idx ON items USING vectoron (embedding vector_l2_ops);
   SELECT id, embedding <-> '[1, 0, 0]' AS distance
     FROM items
    ORDER BY embedding <-> '[1, 0, 0]'
    LIMIT 2;
   SQL
   ```

   The search returns the rows with `id` 1 and 3. In AkasicDB Lite, `<->` is the squared L2 distance.

To stop the server cleanly, run `docker stop akasicdb-lite`. The data stays in the `akasicdb-lite-data` volume.

For more, see:

- [Quick Start](https://docs.graphai.io/akasicdb-docs/lite/en/getting-started/quick-start/): Docker Compose, sample data, and Python
- [Installation](https://docs.graphai.io/akasicdb-docs/lite/en/installation/installation/): all Docker options and the AWS Marketplace AMI
- [Migrate from pgvector](https://docs.graphai.io/akasicdb-docs/lite/en/usage/vector-features/pgvector-migration/): differences in distances, types, and indexes

## Source code

AkasicDB Lite is proprietary software, not open source. GraphAI does not publish the source code of the engine, and this repository does not contain it. AkasicDB Lite is distributed in binary form, as a Docker image and as an AMI on AWS Marketplace.

This repository contains:

- [`benchmarks/`](benchmarks/): benchmark scripts, results, and reports
- [`skills/akasicdb-lite/`](skills/akasicdb-lite/): an agent skill for working with AkasicDB Lite

The open source components included in AkasicDB Lite are covered by their own licenses. See [Open Source Notices](https://docs.graphai.io/akasicdb-docs/lite/en/license/oss-notices/).

## Licenses

The AkasicDB Lite software and the contents of this repository have different licenses.

### AkasicDB Lite

Your use of AkasicDB Lite is subject to the End User License Agreement: [English](https://docs.graphai.io/akasicdb-docs/lite/en/license/eula/), [한국어](https://docs.graphai.io/akasicdb-docs/lite/license/eula/). By downloading, installing, or running AkasicDB Lite, you accept the agreement.

For a short overview of permitted uses and restrictions, see the [license summary](https://docs.graphai.io/akasicdb-docs/lite/en/license/). The agreement takes precedence over the summary and this README.

### This repository

Copyright 2026 GraphAI, Co., Ltd.

The contents of this repository, such as the benchmark scripts and the agent skill, are licensed under the [Apache License 2.0](LICENSE). This license does not apply to the AkasicDB Lite software, including its Docker image and AMI.

The patches in [`benchmarks/pg-pinecone-harness/patches/`](benchmarks/pg-pinecone-harness/patches/) modify and include parts of [pg_pinecone](https://github.com/pinecone-io/pg_pinecone), which is also licensed under the Apache License 2.0.

## Use with an AI coding agent

The [`akasicdb-lite` skill](skills/akasicdb-lite/SKILL.md) helps an agent run AkasicDB Lite, write vector SQL for it, and migrate from pgvector. To install it for Claude Code, run this command from the root of this repository:

```sh
mkdir -p ~/.claude/skills && cp -R skills/akasicdb-lite ~/.claude/skills/
```

## Feedback

Report bugs and request features in [GitHub Issues](https://github.com/graphai-io/akasicdb-lite/issues). Do not report security vulnerabilities there. Send them to privacy@graphai.io.
