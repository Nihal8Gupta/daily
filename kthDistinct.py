def kthDistinct(arr: list[str], k: int) -> str:
    res = []
    seen = set()
    for n in arr:
        if n not in seen:
            seen.add(n)
            res.append(n) 
        else:
            if n in res:
                res.remove(n)
    print(res)

    return res[k-1] if len(res) >= k else ""

# arr = ["d","b","c","b","c","a"]
arr = ["a", "b", "a", "a"]
k = 2
print(kthDistinct(arr, k))