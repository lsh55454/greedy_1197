# 🌲 Kruskal's MST: 최적화된 Disjoint-Set 구현 프로젝트

이 프로젝트는 그래프 내의 모든 정점을 가장 적은 비용으로 연결하는 **최소 신장 트리(Minimum Spanning Tree)**를 찾기 위해 Kruskal 알고리즘을 구현한 파이썬 프로그램입니다.

## 1. 알고리즘 개요
* [cite_start]**목적**: 무방향 그래프 $G=(V,E)$에서 간선 가중치 $w_e$의 합을 최소화하는 트리 $T$ 구축 [cite: 31, 32]
* [cite_start]**핵심 전략**: 그리디(Greedy) 접근법을 사용하여 가중치가 낮은 간선부터 사이클을 형성하지 않는 경우에만 선택 [cite: 33, 34]

## 2. 최적화된 자료구조: Disjoint-Set
단순한 형태의 Union-Find를 넘어, 성능을 극대화하기 위해 두 가지 핵심 최적화 기법을 적용했습니다.

### ⚡ 경로 압축 (Path Compression)
`find` 함수 실행 시 방문하는 모든 노드가 직접 루트 노드를 가리키도록 업데이트합니다.
```python
def find(x, arr):
    if arr[x][0] == x:
        return x
    # 루트를 찾으며 경로상의 모든 부모를 루트로 직접 연결 (메모이제이션)
    arr[x][0] = find(arr[x][0], arr) 
    return arr[x][0]
```
* **효과**: 트리의 구조가 매우 평평해지며, 이후 `find` 연산이 거의 $O(1)$에 가깝게 수행됩니다.

### ⚡ Union by Rank
[cite_start]집합을 합칠 때 항상 높이가 낮은 트리를 높은 트리 밑에 붙여 트리의 전체 높이를 최소화합니다 [cite: 197, 209-212].
```python
def union(edge, arr):
    w, a, b = edge
    ra = find(a, arr)
    rb = find(b, arr)
    if ra == rb: return 
    
    [cite_start]if rank[ra] > rank[rb]: # 랭크가 더 높은 쪽이 부모가 됨 [cite: 209, 210]
        arr[rb][0] = ra
    else:
        arr[ra][0] = rb
        [cite_start]if rank[ra] == rank[rb]: # 랭크가 같다면 한쪽의 랭크를 높임 [cite: 213]
            rank[rb] = rank[rb] + 1
```
* [cite_start]**효과**: 트리의 높이가 항상 $\log V$ 이하로 유지됨을 보장합니다[cite: 297, 303].

---

## 3. 개발 중 직면한 과제 및 해결 (Troubleshooting)

### 🔴 파이썬 재귀 한도 문제 (RecursionError)
* **문제**: 경로 압축(Path Compression)은 재귀를 사용하므로, 정점의 개수가 매우 많은 대규모 데이터에서 파이썬의 기본 재귀 한도를 초과하여 런타임 에러가 발생했습니다.
* **해결**: `sys.setrecursionlimit(10**6)`을 설정하여 충분한 재귀 깊이를 확보하거나, 반복문 기반의 `find` 로직을 검토하여 안정성을 높였습니다.

### 🔴 리스트 순회 중 수정(Mutation) 오류
* **문제**: `for` 루프를 돌며 힙에서 원소를 제거(`heappop`)할 때 인덱스가 밀려 간선을 건너뛰는 현상이 있었습니다.
* **해결**: `while edges:` 문을 사용하여 힙이 빌 때까지 안전하게 최소 가중치 간선을 추출하도록 수정했습니다.

---

## 4. 성능 분석 (Complexity)
* **시간 복잡도**:
  * [cite_start]간선 정렬: $O(|E| \log |E|)$ [cite: 321]
  * [cite_start]Union-Find 연산: 경로 압축과 Union by Rank를 모두 사용하여 $O(|E| \alpha(|V|))$ (여기서 $\alpha$는 아커만 역함수이며 사실상 상수) [cite: 322]
  * [cite_start]**총 복잡도**: $O(|E| \log |V|)$ [cite: 321]

## 5. 결론
이 프로젝트를 통해 그리디 알고리즘의 효율성을 극대화하기 위해서는 적절한 자료구조(최소 힙, Disjoint-Set)의 선택과 최적화(Path Compression, Rank)가 필수적임을 학습했습니다. 특히 파이썬 환경에서 대규모 데이터를 다룰 때의 재귀 관리와 메모리 효율성에 대한 깊은 이해를 얻을 수 있었습니다.