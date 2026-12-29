class Solution:
    def maxProfit(self, inventory: list[int], orders: int) -> int:
        # max-heap
        mod = 10**9 + 7
        inventory.sort(reverse=True)

        maxheap = [-x for x in inventory]
        heapq.heapify(maxheap)

        res = 0

        while maxheap and orders > 0:
            n1 = -heapq.heappop(maxheap)

            # Count how many inventories have the same maximum
            count = 1

            while maxheap and -maxheap[0] == n1:
                heapq.heappop(maxheap)
                count += 1

            # Next highest inventory
            nxtball = -maxheap[0] if maxheap else 0

            # Number of balls available between these levels
            available = (n1 - nxtball) * count

            if orders >= available:
                # Sell all balls from n1 down to nxtball + 1
                total = (n1 * (n1 + 1) // 2) - (nxtball * (nxtball + 1) // 2)

                res += (total * count) % mod
                orders -= available

                # Merge these inventories at the next level
                if nxtball > 0:
                    for _ in range(count):
                        heapq.heappush(maxheap, -nxtball)

            else:
                # Not enough orders to reach the next level
                levels, remainder = divmod(orders, count)

                low = n1 - levels

                total = (n1 * (n1 + 1) // 2) - (low * (low + 1) // 2)

                res += (total * count) % mod
                res += (remainder * low) % mod

                orders = 0

        return res % mod