def main():
    # makeset part
    v, e = map(int, input().split())
    arr = [[_, 0] for _ in range(v+1)]   # the vertices are indexed to their numbers from 1 to v.
    # The 0th entry of each element refers to their parent node(if it is root, itself)
    # and the 1st entry refers to the weight to their parent.

    edges = heap # to be implemented

    for i in range(e):
        x, y, w = map(int, input().split())
        edges <= edges
        # to be implemented
        union()
    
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

