"""Check a complete Blocks World state. Each pair means (top, support)."""

def valid(blocks, on, clear, on_table):
    support = dict(on)
    if len(on) != len(support) or len(set(support.values())) != len(on):
        return False  # A block has one support and can hold at most one block.
    if not set(support) <= blocks or not set(support.values()) <= blocks:
        return False
    if on_table != blocks - support.keys() or clear != blocks - set(support.values()):
        return False
    for block in blocks:
        seen = set()
        while block in support:
            if block in seen:
                return False
            seen.add(block)
            block = support[block]
    return True


blocks = set("ABC")
print("A on B on C:", valid(blocks, ["AB", "BC"], {"A"}, {"C"}))
print("Circular stack:", valid(blocks, ["AB", "BA"], {"C"}, {"C"}))
print("Two blocks on C:", valid(blocks, ["AC", "BC"], set("AB"), {"C"}))
