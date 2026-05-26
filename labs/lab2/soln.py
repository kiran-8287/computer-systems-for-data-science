"""
Cache Simulator (Starter Stub)

Assumptions:
- One address corresponds to one memory block
- Cache starts empty
- Data values are not modeled
"""

from collections import deque


class CacheStats:
    """Tracks cache performance statistics."""
    def __init__(self):
        self.hits = 0
        self.misses = 0

    def record_hit(self):
        self.hits += 1

    def record_miss(self):
        self.misses += 1

    def report(self):
        total = self.hits + self.misses
        hit_rate = self.hits / total if total > 0 else 0
        miss_rate = self.misses / total if total > 0 else 0

        return {
            "accesses": total,
            "hits": self.hits,
            "misses": self.misses,
            "hit_rate": hit_rate,
            "miss_rate": miss_rate
        }


class DirectMappedCache:
    """
    Direct-Mapped Cache
    Each address maps to exactly one cache line.
    """

    def __init__(self, num_lines):
        self.num_lines = num_lines
        self.lines = [{"valid": False, "tag": None} for _ in range(num_lines)]
        self.stats = CacheStats()

    def access(self, address):
        """
        Access a memory address.
        Returns: "HIT" or "MISS"
        """

        # TODO 1: Compute cache line index
        line_index = address % self.num_lines

        # TODO 2: Compute tag
        tag = address // self.num_lines

        line = self.lines[line_index]

        if line["valid"] and line["tag"] == tag:
            self.stats.record_hit()
            return "HIT"
        else:
            self.stats.record_miss()
            line["valid"] = True
            line["tag"] = tag
            return "MISS"

    def report(self):
        return self.stats.report()


class SetAssociativeCache:
    """
    Set-Associative Cache with LRU replacement.
    """

    def __init__(self, num_sets, ways):
        self.num_sets = num_sets
        self.ways = ways

        # Each set is a deque storing tags (LRU order)
        self.sets = [deque(maxlen=ways) for _ in range(num_sets)]
        self.stats = CacheStats()

    def access(self, address):
        """
        Access a memory address.
        Returns: "HIT" or "MISS"
        """

        # TODO 3: Compute set index
        set_index = address % self.num_sets

        # TODO 4: Compute tag
        tag = address // self.num_sets

        cache_set = self.sets[set_index]

        if tag in cache_set:
            self.stats.record_hit()
            cache_set.remove(tag)
            cache_set.appendleft(tag)   # Update LRU
            return "HIT"
        else:
            self.stats.record_miss()
            cache_set.appendleft(tag)   # Evict if full (handled by deque)
            return "MISS"

    def report(self):
        return self.stats.report()


def run_trace(cache, trace):
    """
    Runs a memory trace on a cache and prints results.
    """
    print("Address\tResult")
    print("----------------")
    for addr in trace:
        result = cache.access(addr)
        print(f"{addr}\t{result}")

    print("\nFinal Statistics:")
    for k, v in cache.report().items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    # Example memory access trace
    trace = [0, 1, 2, 3, 0, 1, 4, 0, 1]

    print("=== Direct-Mapped Cache ===")
    dm_cache = DirectMappedCache(num_lines=4)
    run_trace(dm_cache, trace)

    print("\n=== 2-Way Set-Associative Cache ===")
    sa_cache = SetAssociativeCache(num_sets=2, ways=2)
    run_trace(sa_cache, trace)
