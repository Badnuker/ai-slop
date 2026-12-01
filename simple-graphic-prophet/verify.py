"""Exact finite certificate and an exhaustive small contraction check."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def require(condition, error):
    if not condition:
        raise AssertionError(error)


def exact_instance(p, sizes):
    """Return exact values under the finite sufficient condition in README.md."""
    h = Q(1)
    disconnected = Q(0)
    vertices_in_tree = 1
    for n in sizes:
        q = 1 - p * p
        # Condition making the all-risky endpoint no better than the safe one.
        require(Q(1) / (n * p) + q**n <= p, 'Online bound not certified')
        disconnected = n * (disconnected + h * ((1 - p)**2 + (2*p - p*p) / p))
        h *= n
        p *= p
        vertices_in_tree = 1 + n * vertices_in_tree
    prophet = disconnected + h * (3 - p)  # Includes the splitter.
    policy = (2 + len(sizes)) * h
    return vertices_in_tree + 2, 3 * vertices_in_tree, prophet, policy


def make_tiny(n, p):
    # Two hubs (0, 1), target (2), and n distinct children, in arrival order.
    h = n
    edges = [(0, 1, Q(h), Q(1))]
    for v in range(3, 3 + n):
        edges.extend([(0, v, Q(1), Q(1)), (1, v, 1 / p, p), (v, 2, 1 / p, p)])
    edges.extend([(0, 2, Q(h), Q(1)), (1, 2, h / (p*p), p*p)])
    return edges


def contraction(edges):
    return [(0 if u == 1 else u, 0 if v == 1 else v, w, p) for u, v, w, p in edges[1:]]


def connected(adjacency, u, v):
    seen = {u}
    pending = [u]
    while pending:
        a = pending.pop()
        if a == v:
            return True
        for b in adjacency[a]:
            if b not in seen:
                seen.add(b)
                pending.append(b)
    return False


def forest_reward(ends, weights, arrivals, reject_cycles):
    adjacency = defaultdict(list)
    reward = Q(0)
    chosen = []
    for e in arrivals:
        u, v = ends[e]
        if connected(adjacency, u, v):
            if reject_cycles:
                return None
            continue
        adjacency[u].append(v)
        adjacency[v].append(u)
        reward += weights[e]
        chosen.append(e)
    return reward, chosen


def outcomes(edges):
    supports = [[(w, p)] if p == 1 else [(Q(0), 1 - p), (w, p)] for _, _, w, p in edges]
    return [(tuple(w for w, _ in row), prod(p for _, p in row)) for row in product(*supports)]


def exhaustive_split_check(edges):
    ends = [(u, v) for u, v, _, _ in edges]
    contracted = [(u, v) for u, v, _, _ in contraction(edges)]
    m = len(edges)
    scenarios = outcomes(edges)
    # Eligibility modes: never, positive value only, or include zero ties.
    choices = [(0, 1) if p == 1 else (0, 1, 2) for _, _, _, p in edges[1:]]
    best_take = best_skip = best_original = Q(0)
    for modes in product(*choices):
        take = skip = original = Q(0)
        for weights, probability in scenarios:
            eligible = [i for i, mode in enumerate(modes, 1)
                        if mode == 2 or (mode == 1 and weights[i] > 0)]
            a, with_splitter = forest_reward(ends, weights, [0] + eligible, False)
            b, without_splitter = forest_reward(ends, weights, eligible, False)
            c, after_contracting = forest_reward(contracted, weights[1:], (i-1 for i in eligible), False)
            require(with_splitter == [0] + [i + 1 for i in after_contracting], 'Contraction mismatch')
            require(set(with_splitter[1:]) <= set(without_splitter) and
                    len(without_splitter) - len(with_splitter[1:]) in (0, 1), 'One-edge coupling fails')
            take += probability * a
            skip += probability * b
            original += probability * c
        require(take >= skip and take == edges[0][2] + original, 'Threshold shift fails')
        best_take, best_skip, best_original = max(best_take, take), max(best_skip, skip), max(best_original, original)

    def prophet(endpoints, offset):
        subsets = [s for k in range(len(endpoints) + 1) for s in combinations(range(len(endpoints)), k)]
        return sum(probability * max(result[0] for s in subsets
                   if (result := forest_reward(endpoints, weights[offset:], s, True)) is not None)
                   for weights, probability in scenarios)

    before = prophet(contracted, 1)
    after = prophet(ends, 0)
    require(after == before + edges[0][2], 'Offline shift fails')
    return best_original, max(best_take, best_skip), before, after


def main():
    v, e, offline, online = exact_instance(Q(1, 5), (75, 2500))
    require((v, e, offline, online) == (190003, 570003, 1560000, 750000), 'Unexpected finite instance')
    require(offline / online == Q(52, 25), 'Missing strict separation')
    n, p = 2, Q(1, 2)
    base, split, prophet, split_prophet = exhaustive_split_check(make_tiny(n, p))
    predicted_prophet = n * (2 - p*p + (1-p)**2 + (2*p-p*p)/p)
    require(prophet == predicted_prophet, 'Offline recurrence fails exhaustive check')
    print(f'Explicit instance: {v} vertices, {e} edges; prophet={offline}; fixed thresholds={online}; ratio={offline/online}')
    print(f'Exhaustive small graph: fixed thresholds {base} -> {split}; prophet {prophet} -> {split_prophet}')


if __name__ == '__main__':
    main()
