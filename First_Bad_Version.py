def isBadVersion(version: int) -> bool:
    # This is a mock implementation for testing purposes.
    # In a real scenario, this function would be provided and would check if the version is bad.
    return version >= bad

def firstBadVersion(n: int) -> int:
    start = 1
    end = n
    result = None
    while start <= end:
        mid = start + (end - start) // 2
        if isBadVersion(mid):
            result = mid
            end  = mid - 1
        else:
            start = mid + 1
    return result

n = 5
bad = 4
print(firstBadVersion(n))  # Output: 4