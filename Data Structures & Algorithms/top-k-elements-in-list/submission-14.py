class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        counter = {}
        for num in nums:
            counter[num] = counter.get(num, 0) + 1
        
        buckets = [[] for _ in range(len(nums) + 1)]

        for key, value in counter.items():
            buckets[value].append(key)
        
        for bucket in reversed(buckets):
            # if len(bucket) > 0:
            #     index = 0
            #     while len(res) < k and index < len(bucket):
            #         res.append(bucket[index])
            #         index += 1
            for num in bucket:
                res.append(num)
                if len(res) == k:
                    return res
        
        # return res
