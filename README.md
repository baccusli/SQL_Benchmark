# SQL_Benchmark

## Abstract

This project was developed for a mPA (mediengestützte Projektarbeit) in Computer Science (Informatik) in tenth grade.

This project investigates how the size of a relational database affects the execution time of different SQL queries.

This experiment uses Python and SQLite to generate synthetic databases of different sizes.

## Research question

How does the size of a relational database affect the execution time of different SQL queries?

## Goals

* Generate relational databases of different sizes
* Use different SQL queries
* Measure execution times of different queries
* Analyze the relationship between database size and query execution time
* Visualize relationship using matplotlib

## Prerequisites

* Python 3.12+
* SQLite 3
* Matplotlib (for data visualization)
* pip (Python Package manager)

### Python Dependencies

Install the required packages using:

```
pip install -r requirements.txt
```

## Methodology

Datasets of different sizes will be generated.

Each query will execute multiple times on each dataset. Execution time will be timed and analyzed.

Using a fixed random seed will make the execution reproducible.

## Experiment setup

This experiment uses generated databases stored in SQLite database.

Different sizes of datasets were tested, to investigate the relationship between database size and execution time of SQL queries.

| Dataset | Customers | Products | Orders |
|---------|-----------|----------|--------|
| Small   | 100       | 50       | 500    |
| Medium  | 1,000     | 200      | 5,000  |
| Large   | 10,000    | 500      | 50,000 |
| Very Large | 50,000 | 1,000    | 250,000 |

All datasets are generated using a fixed random seed to make it reproducible.
