import heapq

nums = [5, 2, 8, 1, 3]

heapq.heapify(nums)

print(nums)

heapq.heappush(nums, 0)

print(nums[0])

nums = [10, 4, 7, 2, 15, 8]

print(heapq.nsmallest(3, nums))
print(heapq.nlargest(3, nums))

transactions = [500, 1200, 300, 4500, 800, 2500]

top_3 = heapq.nlargest(3, transactions)

print(top_3)