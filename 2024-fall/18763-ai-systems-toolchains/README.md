# 18-763 - Systems and Tool Chains for AI Engineers

> **Academic integrity:** This is my own past coursework, shared for reference only. Do not copy or submit any of it. See [DISCLAIMER](../../DISCLAIMER.md).

**Term:** Fall 2024

## About

A hands-on tour of the infrastructure around machine learning: relational and graph databases, Spark pipelines, cloud clusters, streaming, and deep learning frameworks. Most of the homework uses one dataset, NSL-KDD network intrusion records, and rebuilds the same kind of classifier in SparkML, PyTorch and TensorFlow.

## Contents

| Folder | Topic | What is there |
|---|---|---|
| [hw2](hw2/hw2-sql-spark-postgres.ipynb) | SQL and SparkSQL on PostgreSQL | Loads Google News RSS feeds into Postgres, then queries, categorizes and deletes records through Spark |
| [hw3](hw3/hw3-neo4j-graph.ipynb) | NoSQL / graph databases | Shopping-trends data modelled as a Neo4j user-item graph, with Cypher queries and simple per-state recommendations |
| [hw4](hw4/hw4-data-engineering.ipynb) | Data engineering | Spark analysis of NSL-KDD locally and on Dataproc, ingestion into Postgres, and a feature pipeline for NFL play data |
| [hw5](hw5/hw5-spark-ml.ipynb) | SparkML | Attack classification with logistic regression and random forest (tuned test accuracy 0.67 and 0.72), plus a Dataproc run |
| [hw6](hw6/hw6-pytorch.ipynb) | PyTorch | Custom datasets, a small MLP, a training loop, hyperparameter comparison (reported test accuracy 0.60), and the saved weights `best_model.pth` |
| [hw7](hw7/hw7-tensorflow-kafka.ipynb) | TensorFlow and Kafka | Binary normal/attack classifier in Keras (test accuracy 0.76), and a YouTube-comment stream: [producer.py](hw7/producer.py) and [consumer.py](hw7/consumer.py) |
| [hw8](hw8/hw8-tinyml.ipynb) | TinyML | Prepares Speech Commands audio for an on/off keyword model built in Edge Impulse |

In hw6 the label is the last column of the raw NSL-KDD file, which is the difficulty score rather than the attack type, so its accuracy is not comparable with hw5 or hw7.

## Running it

The notebooks were written with Python 3.10 on Windows. hw2 and hw4 mix SQL cells with Python cells; run the SQL in a Postgres client.

**Packages:** `pyspark`, `findspark`, `python-dotenv`, `requests`, `psycopg2`, `neo4j`, `torch`, `tensorflow`, `tensorflow_datasets`, `scikit-learn`, `pandas`, `numpy`, `scipy`, `matplotlib`, `seaborn`, `confluent_kafka`, `google-api-python-client`, `streamlit`, `gcsfs`, `google-cloud-storage`. Spark also needs Java and the PostgreSQL JDBC driver.

**Credentials (not included):**

- hw2, hw4: a `.env` file with `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`
- hw3: `NEO4J_URI`, `NEO4J_USERNAME`, `NEO4J_PASSWORD`
- hw7: a Google Cloud service-account JSON with the YouTube Data API enabled, in place of `YOUR_GCP_SERVICE_ACCOUNT.json`
- hw4, hw5 cloud sections: your own Dataproc cluster and storage bucket

**Data (not included):**

- [NSL-KDD](https://www.unb.ca/cic/datasets/nsl.html): `hw4/NSL-KDD/` for hw4; hw5, hw6 and hw7 use a hard-coded `NSL_KDD_DATA_DIR` that you need to change
- Shopping trends CSV (supplied by the course): `hw3/data/shopping_trends.csv`
- [NFL Big Data Bowl](https://github.com/nfl-football-ops/Big-Data-Bowl) `plays.csv`: `hw4/data/plays.csv`
- [Speech Commands v0.02](http://download.tensorflow.org/data/speech_commands_v0.02.tar.gz): downloaded by the hw8 notebook

**hw7 streaming:** start Kafka on `localhost:9092` with Confluent's [cp-all-in-one-kraft](https://github.com/confluentinc/cp-all-in-one/tree/v7.7.1/cp-all-in-one-kraft) Compose file (7.7.1), then run `python producer.py` (it asks for up to five YouTube video IDs) and `streamlit run consumer.py`.

## Not included

- Homework and project handouts, and lecture slides and notebooks: they belong to the course staff. The NSL-KDD preprocessing pipeline in the first code cell of hw7 comes from lecture code, and the YouTube/Kafka scripts extend a lecture demo; that scaffolding belongs to the course staff.
- hw1 (software installation check): only course-supplied test notebooks and screenshots of my own machine.
- Course project: only the handout was in my archive.
- The Kafka Compose file: an unmodified copy of the Confluent file linked above.
- Datasets, credentials, and the hw7/hw8 screenshots and demo video. The notebooks mark where these were.
- Account and cloud identifiers are covered with grey boxes in some embedded screenshots or replaced by placeholders.
