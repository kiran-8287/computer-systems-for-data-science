"""
Simple Paging Simulator 


Assumptions:
- Single process
- Fixed page size
- Fixed number of physical frames
- No TLB
"""

from collections import deque


class PagingSimulator:
    def __init__(self, page_size, num_frames):
        self.page_size = page_size
        self.num_frames = num_frames

        # Page table: VPN -> frame number
        self.page_table = {}

        # FIFO structures
        self.frame_queue = deque()          # stores VPNs in load order
        self.free_frames = deque(range(num_frames))

        # Statistics
        self.hits = 0
        self.faults = 0

    def access(self, virtual_address):
        """
        Access a virtual address and return:
        (result, physical_address)
        """

        # TODO 1: Compute the virtual page number (VPN)
        vpn = virtual_address//self.page_size

        # TODO 2: Compute the offset within the page
        offset = virtual_address%page_size

        # TODO 3: Check if the page is present in the page table
        if vpn in self.page_table:
            # Page HIT
            self.hits += 1
            result = "HIT"
            

            # TODO 4: Obtain the frame number from the page table
            frame = self.page_table[vpn]

        else:
            # Page FAULT
            self.faults += 1
            result = "FAULT"
            

            # TODO 5: Allocate a frame
            # - If a free frame exists, use it
            # - Otherwise, evict a page using FIFO
            if self.free_frames:
                frame = self.free_frames.popleft()
            else:
                # FIFO replacement (IMPLEMENTED)
                old_vpn = self.frame_queue.popleft()
                frame = self.page_table.pop(old_vpn)

            # TODO 7: Update the page table and FIFO queue
            # self.page_table[...]=...
            # self.frame_queue.append(...)
            self.page_table[vpn] = frame
            self.frame_queue.append(vpn)

        # TODO 8: Compute the physical address
        physical_address = frame*self.page_size + offset

        return result, physical_address

    def report(self):
        total = self.hits + self.faults
        return {
            "accesses": total,
            "hits": self.hits,
            "faults": self.faults,
            "fault_rate": self.faults / total if total > 0 else 0
        }

def run_trace(simulator, trace, title):
    print(f"\n=== {title} ===")
    print("VA\tResult\tPA")
    print("--------------------")
    for addr in trace:
        result, pa = simulator.access(addr)
        print(f"{addr}\t{result}\t{pa}")

    print("\nStatistics:")
    
    for k, v in simulator.report().items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    # Configuration
    page_size = 4
    num_frames = 2

    # ----------------------------
    # Address Trace 1: Temporal Locality
    # ----------------------------
    trace_temporal = [
        0, 1, 2, 3,
        0, 1, 2, 3,
        0, 1
    ]

    # ----------------------------
    # Address Trace 2: FIFO Eviction
    # ----------------------------
    trace_fifo = [
        0, 1, 2, 3,     # Page 0
        4, 5, 6, 7,     # Page 1
        8, 9, 10, 11,  # Page 2
        0, 1           # Page 0 again → FIFO eviction
    ]

    # Run Trace 1
    sim1 = PagingSimulator(page_size, num_frames)
    run_trace(sim1, trace_temporal, "Trace 1: Temporal Locality")

    # Run Trace 2
    sim2 = PagingSimulator(page_size, num_frames)
    run_trace(sim2, trace_fifo, "Trace 2: FIFO Replacement")
