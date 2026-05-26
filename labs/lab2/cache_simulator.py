from collections import deque

class CacheStats:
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
    def __init__(self, num_lines):
        self.num_lines = num_lines
        self.lines = [{"valid": False, "tag": None} for _ in range(num_lines)]
        self.stats = CacheStats()

    def access(self, address):
        index = address % self.num_lines
        tag = address // self.num_lines
        
        line = self.lines[index]
        if(line["valid"] == True and line["tag"]==tag):
            self.stats.record_hit()
            return "HIT"
        if(line["valid"]):
            self.stats.record_miss()
            self.lines[index]["tag"] = tag
            return "MISS"
        else:
            self.stats.record_miss()
            self.lines[index]["valid"] = True
            self.lines[index]["tag"] = tag
            return "MISS"
    def report(self):
        return self.stats.report()
        
class SetAssociativeCache:
    def __init__(self, num_sets, ways):
        self.num_sets = num_sets
        self.ways = ways
        self.sets = [deque(maxlen=ways) for _ in range(num_sets)]
        self.stats = CacheStats()

    def access(self, address):
        index = address % self.num_sets
        tag = address // self.num_sets

        cache_set = self.sets[index]
        if(tag in cache_set):
            self.stats.record_hit()
            cache_set.remove(tag)
            cache_set.appendleft(tag)
            return "HIT"
        else:
            self.stats.record_miss()
            cache_set.appendleft(tag)
            return "MISS"
    def report(self):
        return self.stats.report()
        
def run_trace(cache, trace):
    print("Address\tResult")
    print("----------------")
    for addr in trace:
        result = cache.access(addr)
        print(f"{addr}\t{result}")

    print("\nFinal Statistics:")
    for k, v in cache.report().items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    trace = [0, 1, 2, 3, 0, 1, 4, 0, 1]

    dm_cache = DirectMappedCache(num_lines=4)
    run_trace(dm_cache, trace)

    sa_cache = SetAssociativeCache(num_sets=2, ways=2)
    run_trace(sa_cache, trace)