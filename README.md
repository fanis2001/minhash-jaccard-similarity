# MinHash & Jaccard Similarity

A from-scratch implementation of document-similarity algorithms for **bag-of-words** datasets.

Documents are represented as sets of word IDs, and their similarity is computed in two ways:

- **Exact** Jaccard similarity (using sets and using ordered lists).
- **Approximate** similarity via **MinHash** signatures.

The project also performs a **brute-force** k-nearest-neighbors search for every document and compares the two methods in terms of accuracy and execution time.

## Project structure

```
.
├── README.md
├── src/
│   ├── main.py          # Interactive menu (entry point)
│   └── similarity.py    # Algorithm implementations
├── example_slides.txt   # Tiny dataset (lecture example) for verification
├── example_small.txt    # Tiny dataset for testing
└── DATA_readme.txt      # Description & sources of the full datasets
```

> **Note:** The full bag-of-words datasets (`DATA_1-docword.enron.txt`, `DATA_2-docword.nips.txt`, and their vocab files) are large and may not be tracked in version control. See `DATA_readme.txt` for sources and format.

## Data format

Each data file has 3 header lines followed by `docID wordID count` triples:

```
D        # number of documents
W        # vocabulary size
NNZ      # number of non-zero entries
docID wordID count
docID wordID count
...
```

## Datasets

Two tiny example datasets are included so you can run the project out of the box:

- `example_small.txt` — 4 documents over a 6-word vocabulary.
- `example_slides.txt` — the worked example from the lecture slides.

The full bag-of-words collections (Enron emails, NIPS papers) are **not** included due to their size and copyright. To use them, download the original `docword.*.txt` / `vocab.*.txt` files and place them in the project root following the format described in `DATA_readme.txt`.

## Requirements

- Python 3.x (standard library only: `random`, `json`, `time`)

## Usage

```bash
cd src
python main.py
```

On startup you are asked for the data file name (e.g. `../example_small.txt`) and the number of documents to read. An interactive menu then appears.

## Menu options

| # | Function | Description |
|---|----------|-------------|
| 1 | `MyReadDataRoutine` | Read data into a list of `frozenset`s |
| 2 | `MyJacSimWithSets` | Jaccard similarity using sets |
| 3 | `MyJacSimWithOrderedLists` | Jaccard similarity using sorted lists |
| 4 | `create_random_hash_dictionary` | Build a random hash function / permutation |
| 5 | `MyMinHash` | Compute MinHash signatures |
| 6 | `MySigSim` | Similarity estimated from signatures |
| 7 | `BruteForce` | k-nearest-neighbors search & method comparison |

Option 7 opens a sub-menu to print results: Jaccard vs signature similarity, distances, neighbors, averages, and execution times.

## Algorithms

- **Jaccard similarity:** `|A ∩ B| / |A ∪ B|`. The ordered-list variant runs in linear time using a merge-style scan of the sorted word IDs.
- **MinHash:** Builds a characteristic matrix, applies `k` random hash functions of the form `h(x) = 1 + ((a·x + b) mod p) mod m`, and derives the signatures. Permutations can either be generated randomly or loaded from `my_data.json`.

## License

Released under the MIT License. See `LICENSE` for details.
