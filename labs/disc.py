# =========================================================
# Disk Scheduling Simulation: SCAN & C-SCAN
# =========================================================

class DiskScheduler:
    def __init__(self, requests, head_start, disk_size=200):
        """
        Initialize the scheduler.
        :param requests: List of pending I/O requests (track numbers)
        :param head_start: Initial head position
        :param disk_size: Maximum track number (default 0-199)
        """
        self.requests = sorted(requests)
        self.head = head_start
        self.disk_size = disk_size

    # =====================================================
    # TODO 1: Implement FCFS scheduling for reference
    # =====================================================
    def fcfs(self):
        total_movement = 0
        current = self.head
        sequence = []
        sequence.append(self.head)
        # TODO: Traverse requests in order, calculate total head movement
        # Hint: total_movement += abs(req - current)
        for n in self.requests:
            total_movement += abs(n-current)
            sequence.append(n)
            current = n
        return sequence, total_movement

    # =====================================================
    # TODO 2: Implement SCAN scheduling
    # =====================================================
    def scan(self, direction="up"):
        """
        Implement SCAN (Elevator) algorithm.
        :param direction: "up" → move to higher tracks first
                          "down" → move to lower tracks first
        """
        sequence = []
        total_movement = 0
        current = self.head

        # TODO: Separate requests to left and right of current head
        left = []
        right = []
        for n in self.requests:
            if n < self.head:
                left.append(n)
            else:
                right.append(n)
        
        # TODO: If direction == "up":
        #   1. Serve right requests in order
        #   2. Move to disk end if needed
        #   3. Serve left requests in reverse order
        # TODO: Else if direction == "down":
        #   1. Serve left requests in reverse order
        #   2. Move to disk start if needed
        #   3. Serve right requests in order
        sequence.append(current)
        if(direction == "up"):
            for r in right:
                total_movement += abs(current - r)
                sequence.append(r)
                current = r
            for l in left[::-1]:
                total_movement += abs(current - l)
                sequence.append(l)
                current = l
        return sequence, total_movement

    # =====================================================
    # TODO 3: Implement C-SCAN scheduling
    # =====================================================
    def cscan(self, direction="up"):
        """
        Implement Circular SCAN (C-SCAN) algorithm.
        :param direction: "up" → move to higher tracks, wrap to 0 after end
                          "down" → move to lower tracks, wrap to end after 0
        """
        sequence = []
        total_movement = 0
        current = self.head

        # TODO: Separate requests to left and right of current head
        left = []
        right = []
        for n in self.requests:
            if n < self.head:
                left.append(n)
            else:
                right.append(n)

        # TODO: If direction == "up":
        #   1. Serve right requests
        #   2. Move to disk end, wrap to start
        #   3. Serve left requests
        # TODO: Else if direction == "down":
        #   1. Serve left requests in reverse
        #   2. Move to disk start, wrap to end
        #   3. Serve right requests in reverse
        if(direction == "up"):
            for r in right:
                total_movement += abs(current - r)
                sequence.append(r)
                current = r
            total_movement += abs(current - 199)
            sequence.append(199)
            current = 0
            total_movement += abs(199-0)
            sequence.append(current)
            for l in left:
                total_movement += abs(current - l)
                sequence.append(l)
                current = l

        return sequence, total_movement

# =========================================================
# Demonstration / Test
# =========================================================
if __name__ == "__main__":
    # Example request queue
    requests = [95, 180, 34, 119, 11, 123, 62, 64]
    head_start = 50
    disk_size = 200

    scheduler = DiskScheduler(requests, head_start, disk_size)

    # TODO 4: Test SCAN algorithm
    seq, mov = scheduler.scan(direction="up")
    print("=== SCAN Scheduling ===")
    print("Sequence:", seq)
    print("Total Head Movement:", mov)

    # TODO 5: Test C-SCAN algorithm
    seq, mov = scheduler.cscan(direction="up")
    print("\n=== C-SCAN Scheduling ===")
    print("Sequence:", seq)
    print("Total Head Movement:", mov)