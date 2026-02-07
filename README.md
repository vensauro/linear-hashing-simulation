# Linear Hashing Simulation

This project implements a Linear Hashing data structure in Python and performs simulations to analyze its performance under various configurations of page sizes and maximum load factors.

## Project Structure

-   **`linear_hash.py`**: Contains the hash function logic used for mapping data to chains.
-   **`chain_struct.py`**: Defines the `PageStruct` and `ChainStruct` classes. `PageStruct` represents a fixed-size page for storing elements, and `ChainStruct` manages a dynamic list of pages (linked list behavior).
-   **`collection_struct.py`**: Implements the `CollectionStruct` class, which is the core linear hashing controller. It manages the collection of chains, handles data insertion, and triggers chain splitting (expansion) when the load factor exceeds the defined threshold.
-   **`main.py`**: The entry point for running simulations. It benchmarks the linear hashing implementation by varying the page size and maximum load factor, collecting metrics like average load factor, page utilization, and execution time.

## Usage

To run the simulation:

1.  Ensure you have Python installed.
2.  Navigate to the project directory.
3.  Run the `main.py` script:

    ```bash
    python main.py
    ```

The script will execute multiple test cases based on defined combinations of `size_pages` and `max_load_factors` and print the results for each case.

## Features

-   **Dynamic Expansion**: The hash table grows linearly by splitting buckets (chains) one by one.
-   **Configurable Parameters**: Supports adjustment of page size and load factor thresholds to study their impact on performance.
-   **Performance Metrics**: Calculates and reports:
    -   `load_factor`: The ratio of elements to total capacity.
    -   `page_factor`: Metric related to page utilization.
    -   `total_time`: Time taken for insertions.
