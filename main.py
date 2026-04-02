import heapq

rank = [] # ranks of each vertex
arr = []

def main():
    # makeset part
    v, e = map(int, input().split())
    global arr
    arr = [[_, 0] for _ in range(v+1)]   # the vertices are indexed to their numbers from 1 to v.
    # The 0th entry of each element refers to their parent node(if it is root, itself)
    # and the 1st entry refers to the weight to their parent.

    edges = []  # input list
    X = []      # tree
    global rank
    rank = [0 for _ in range(v+1)]

    for i in range(e):
        x, y, w = map(int, input().split())
        heapq.heappush(edges, (w, x, y)) # weight is the key
    # the meaningful part of the algorithm
    while len(edges) != 0: # of the increasing order of edges
        edge = edges[0]
        heapq.heappop(edges) # pop edge
        if find(edge[1], arr) != find(edge[2], arr):
            X.append(edge) # (w, x, y)
            union(edge, arr)
    
    result = 0
    # calculating the result
    while len(X) != 0:
        result += X[0][0]
        X.pop(0)

    print(result)

def union(edge, arr):
    w, a, b = edge
    ra = find(a, arr) # the root node
    rb = find(b, arr)
    if ra == rb: return # already in the same set
    if rank[ra] > rank[rb]:
        arr[rb][0] = ra
    else:
        arr[ra][0] = rb
        if rank[ra] == rank[rb]: rank[rb] = rank[rb] + 1

def find(x, arr):
    if arr[x][0] == x:
        return x
    arr[x][0] = find(arr[x][0], arr) #memoi
    return arr[x][0]

if __name__ == "__main__":
    main()

