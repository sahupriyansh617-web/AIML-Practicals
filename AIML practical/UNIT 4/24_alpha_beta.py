"""Compare leaf evaluations for plain minimax and alpha-beta pruning."""

def search(node, maximize, prune, alpha=float("-inf"), beta=float("inf")):
    if isinstance(node, int):
        return node, 1
    value = float("-inf") if maximize else float("inf")
    leaves = 0
    for child in node:
        score, count = search(child, not maximize, prune, alpha, beta)
        leaves += count
        value = max(value, score) if maximize else min(value, score)
        if maximize:
            alpha = max(alpha, value)
        else:
            beta = min(beta, value)
        if prune and alpha >= beta:
            break
    return value, leaves


tree = [[3, 5, 2], [9, 1, 7], [4, 6, 8]]
for pruning in (False, True):
    score, leaves = search(tree, True, pruning)
    print("Alpha-beta" if pruning else "Minimax", "score:", score, "leaves:", leaves)
