# CacheLab

Can a larger cache cause more misses? Run the same page requests through three replacement policies and inspect each eviction.

## Run locally

Use Python 3.10 or newer. From the project directory run

```sh
python -m pip install "Flask>=3.0,<4"
python app.py
```

Open http://127.0.0.1:5000 and try the 3-slot and 4-slot links. Stop the server with Ctrl+C. Run the tests with `python -m unittest -v`.

## Try Belady’s anomaly

With the default sequence `1 2 3 4 1 2 5 1 2 3 4 5`, FIFO has 9 misses with three slots and 10 with four. Look at request 7. The smaller cache still holds pages 1 and 2 after loading page 5. The larger one just evicted page 1, which is requested next.

## How it works

1. In app.py, `index` reads the form and `parse_pages` converts the input into integers. Each run starts empty.
2. In algorithms.py, `simulate` checks each page against a dictionary. A hit means the page is already present. On a miss with a full cache, `choose_victim` decides which page leaves.
3. FIFO preserves arrival order. LRU moves hits to the end. LFU also tracks access counts since admission and evicts the least frequent page, breaking ties by least recent use.
4. Each step copies the dictionary keys so later changes cannot overwrite history. Flask renders the snapshots in templates/index.html.

For n requests and capacity k, storing all snapshots costs up to O(nk) time and space. LFU scans up to k entries per eviction. The interface limits runs to 100 requests and 8 slots to keep the history readable.
