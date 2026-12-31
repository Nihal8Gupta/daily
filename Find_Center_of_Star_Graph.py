def findCenter(edges: list[list[int]]) -> int:
    check = set(edges[0]).intersection(set(edges[1]))
    for i in range(2,len(edges)):
        check = check.intersection(set(edges[i]))
    return check.pop()

edges = [[1,2],[5,1],[1,3],[1,4]]
print(findCenter(edges=edges))

