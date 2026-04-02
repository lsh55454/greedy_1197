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

    for i in range(e):
        x, y, w = map(int, input().split())
        heapq.heappush(edges, (w, x, y)) # weight is the key
    
    # the meaningful part of the algorithmimport heapq
    for edge in edges: # of the increasing order of edges
        heapq.heappop(edges) # pop edge
        if find(edge[1]) != find(edge[2]):
            X.append(edge) # (w, x, y)
            union(edge)
    
    # calculating the result
    #while the finding node is the root of min-spanning tree
        #result += w

    print(result)

def union():
    heap pop and add

def find(x):
    if arr[x] == x:
        return x
    return find(x)

if __name__ == "__main__":
    main()

