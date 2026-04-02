import heapq
import sys

# for fast read
input = sys.stdin.read

def main():
    # makeset part
    v, e = map(int, input().split())
    arr = [[_, 0] for _ in range(v+1)]   # the vertices are indexed to their numbers from 1 to v.
    # The 0th entry of each element refers to their parent node(if it is root, itself)
    # and the 1st entry refers to the weight to their parent.

    edges = []  # input list
    X = []      # tree
    rank = [0 for _ in range(v+1)] # ranks of each vertex

    for i in range(e):
        x, y, w = map(int, input().split())
        heapq.heappush(edges, (w, x, y)) # weight is the key
    
    # the meaningful part of the algorithm
    for edge in edges: # of the increasing order of edges
        heapq.heappop(edges) # pop edge
        if find(edge[1], arr) != find(edge[2], arr):
            X.append(edge) # (w, x, y)
            union(edge, arr)
    
    result = 0
    # calculating the result
    while !X.empty():
        result += X[0]
        X.pop(0)

    print(result)

def union(edge, arr):
    w, a, b = edge
    ra = find(a, arr) # the root node
    rb = find(b, arr)
    if ra == rb: return # already in the same set
    if rank(ra) > rank(rb):
        arr[rb][0] = ra
    else:
        arr[ra][0] = rb
        if rank(ra) == rank(rb): rank(rb) = rank(rb) + 1

def rank(x, rank): # memoization
    if rank[x]: return rank[x]
    return rank(arr[x][0]) + 1

def find(x, arr):
    if arr[x][0] == x:
        return x
    return find(arr[x][0])

if __name__ == "__main__":
    main()

