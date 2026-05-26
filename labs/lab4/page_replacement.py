"""

"""

from collections import deque


class PagingSimulator:
    def __init__(self, page_size, num_frames, policy):
        self.page_size = page_size
        self.num_frames = num_frames
        self.policy = policy            # "FIFO" or "OPT"

        # Page table: VPN -> frame number
        self.page_table = {}

        # Frame list: frame index -> VPN
        self.frames = []

        # FIFO metadata
        self.fifo_queue = deque()

        # Statistics
        self.hits = 0
        self.faults = 0

    def access(self, virtual_address, future_trace):
        """
        Access a virtual address.
        future_trace is required for Optimal replacement.
        Returns "HIT" or "FAULT".
        """

        # TODO 1: Compute virtual page number (VPN)
        vpn = virtual_address//self.page_size

        # TODO 2: Check if VPN is already in page_table
        if vpn in self.page_table:
            # Page HIT
            # TODO 3: Update hit count
            self.hits += 1
            return "HIT"

        # Page FAULT
        # TODO 4: Update fault count
        self.faults += 1

        # TODO 5: Check if free frame is available
        if len(self.frames) < self.num_frames:
            # TODO 6: Allocate free frame
            self.frames.append(vpn)
            self.fifo_queue.append(vpn)
            self.page_table[vpn] = len(self.frames)-1
            return "FAULT"

        # TODO 7: Choose victim based on replacement policy
        if self.policy == "FIFO":
            # TODO 8: Select FIFO victim
            victim = self.fifo_queue.popleft()
            self.fifo_queue.append(vpn)
        elif self.policy == "OPT":
            # TODO 9: Select Optimal victim using future_trace
            farthest = -1            
            victim = None
            for mem in self.frames:
                if(mem not in future_trace):
                    idx = float('inf')
                else:
                    idx = future_trace.index(mem)
                if idx > farthest:
                    farthest = idx
                    victim = mem
        else:
            raise ValueError("Unknown replacement policy")

        # TODO 10: Replace victim page with current page
        # - Update page_table
        # - Update frames
        # - Update metadata (FIFO queue if needed)
        frame_idx = self.page_table[victim]
        self.frames[frame_idx] = vpn
        del self.page_table[victim]
        self.page_table[vpn] = frame_idx
        return "FAULT"

    def report(self):
        total = self.hits + self.faults
        return {
            "accesses": total,
            "hits": self.hits,
            "faults": self.faults,
            "fault_rate": self.faults / total if total else 0
        }


def run_trace(trace, policy, num_frames):
    sim = PagingSimulator(page_size=1, num_frames=num_frames, policy=policy)

    print(f"\nPolicy: {policy} | Frames: {num_frames}")
    print("Access\tResult")
    print("--------------")

    for i, addr in enumerate(trace):
        future = trace[i + 1:]
        result = sim.access(addr, future)
        print(addr, "\t", result)

    print("\nStatistics:")
    for k, v in sim.report().items():
        print(f"{k}: {v}")


if __name__ == "__main__":

    # -------------------------------------------------
    # Belady’s Anomaly Address Trace (Classic)
    # -------------------------------------------------
    # This trace shows that FIFO can produce MORE faults
    # with MORE frames.
    belady_trace = [
        1, 2, 3, 4,
        1, 2, 5,
        1, 2, 3, 4, 5
    ]

    # Run FIFO with different frame counts
    run_trace(belady_trace, policy="FIFO", num_frames=3)
    run_trace(belady_trace, policy="FIFO", num_frames=4)

    # Optional comparison with Optimal
    run_trace(belady_trace, policy="OPT", num_frames=3)
    run_trace(belady_trace, policy="OPT", num_frames=4)
