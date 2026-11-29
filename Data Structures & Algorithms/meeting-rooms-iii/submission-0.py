class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        # We need two heaps for available and used rooms
        meetings.sort(key = lambda x : x[0])
        available = [i for i in range(n)]
        used = [] # (end_time , room)
        count = [0] * n

        for start , end in meetings:
            # We free up any used meetings if possible
            while used and used[0][0] <= start:
                e , room = heapq.heappop(used)
                heapq.heappush(available , room)
            # We check if any of the room if not availabe
            if not available:
                e , room =  heapq.heappop(used)
                end = e + (end-start)
                heapq.heappush(available , room)
            
            room = heapq.heappop(available)
            heapq.heappush(used , (end , room))
            count[room] += 1
        return count.index(max(count))