#Practice problem Day 1 
#LEETCODE PROBLEM 217


def contains_duplicate(nums):
    hashset=set()

    for n in nums:
        if n in hashset:
            return True
        hashset.add(n)
    return False 

print(contains_duplicate([1,2,3,4,1]))

print(contains_duplicate([]))


