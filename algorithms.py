"""Cache keys stay in insertion order unless a hit updates their recency."""

POLICIES = {
    "FIFO": "First in, first out",
    "LRU": "Least recently used",
    "LFU": "Least frequently used",
}


def choose_victim(cache, policy):
    # LFU ties go to the least recently used key. min keeps the first tie.
    if policy == "LFU":
        return min(cache, key=cache.get)
    return next(iter(cache))


def simulate(requests, capacity, policy):
    """Return a snapshot after each request. Each simulation starts empty."""
    if capacity < 1 or policy not in POLICIES:
        raise ValueError("Expected a positive capacity and a known policy.")

    cache = {}  # page -> LFU uses the value as accesses since admission
    steps = []
    hits = 0
    for page in requests:
        hit = page in cache
        evicted = None
        if hit:
            hits += 1
            if policy != "FIFO":
                # Removing and reinserting moves the page to the newest end.
                count = cache.pop(page)
                cache[page] = count + 1
        else:
            if len(cache) == capacity:
                evicted = choose_victim(cache, policy)
                del cache[evicted]
            cache[page] = 1

        steps.append(dict(page=page, hit=hit, evicted=evicted, slots=list(cache)))

    total = len(steps)
    return dict(steps=steps, hits=hits, misses=total - hits,
                rate=round(100 * hits / total, 1) if total else 0)
