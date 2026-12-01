"""Verify small broadcast instances by BFS and exhaustive subset enumeration."""

from collections import deque
from itertools import combinations


def subdivided_star(arms, length):
    adjacency = [[] for _ in range(1 + arms * length)]
    leaves = []
    for arm in range(arms):
        parent = 0
        for vertex in range(1 + arm * length, 1 + (arm + 1) * length):
            adjacency[parent].append(vertex)
            adjacency[vertex].append(parent)
            parent = vertex
        leaves.append(parent)
    return adjacency, leaves


def cartesian(left, right):
    width = len(right)
    return [
        [a * width + j for a in neighbors] + [i * width + b for b in adjacent]
        for i, neighbors in enumerate(left)
        for j, adjacent in enumerate(right)
    ]


def all_signals(graph, strength):
    rows = []
    for start in range(len(graph)):
        distance = [-1] * len(graph)
        distance[start] = 0
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            if distance[vertex] == strength - 1:
                continue
            for neighbor in graph[vertex]:
                if distance[neighbor] == -1:
                    distance[neighbor] = distance[vertex] + 1
                    queue.append(neighbor)
        rows.append(tuple(0 if d == -1 else strength - d for d in distance))
    return rows


def covers(signals, towers):
    return all(sum(row[tower] for tower in towers) >= 2 for row in signals)


def check_witness(signals, towers, prove_minimal):
    if not covers(signals, towers):
        raise AssertionError(f"Uncovered vertex for towers {towers}")
    if not prove_minimal:
        return
    # Coverage is monotone, so only one fewer tower needs to be checked.
    for smaller in combinations(range(len(signals)), len(towers) - 1):
        if covers(signals, smaller):
            raise AssertionError(f"Smaller cover: {smaller}")


def main():
    for t, n, m, exact in (
        (2, 2, 2, True), (2, 2, 3, True), (2, 3, 3, True),
        (3, 2, 2, True), (4, 2, 2, True), (7, 4, 5, False),
    ):
        left, leaves_l = subdivided_star(n, t - 1)
        right, leaves_r = subdivided_star(m, t - 1)
        check_witness(all_signals(left, t), leaves_l, exact)
        check_witness(all_signals(right, t), leaves_r, exact)
        axes = [leaf * len(right) for leaf in leaves_l] + leaves_r
        check_witness(all_signals(cartesian(left, right), t), axes, exact)
        label = "exact optima" if exact else "feasible tower counts"
        print(f"t={t}, n={n}, m={m}: {label} {n}, {m}, {n + m}")


if __name__ == "__main__":
    main()
