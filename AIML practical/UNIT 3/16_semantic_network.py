"""Semantic network with forward-chaining inheritance."""

semantic_network = {
    "Dog": {
        "is_a": "Animal",
        "has": "Tail",
        "can": "Bark",
    },
    "Cat": {
        "is_a": "Animal",
        "has": "Tail",
        "can": "Meow",
    },
    "Animal": {
        "needs": "Food",
        "can": "Move",
    },
}


def forward_chain(network):
    facts = {
        (entity, relation, value)
        for entity, relations in network.items()
        for relation, value in relations.items()
    }

    changed = True
    while changed:
        changed = False
        for entity, relation, parent in tuple(facts):
            if relation != "is_a":
                continue
            for inherited_relation, value in network.get(parent, {}).items():
                if inherited_relation == "is_a":
                    continue
                inherited_fact = (entity, inherited_relation, value)
                if inherited_fact not in facts:
                    facts.add(inherited_fact)
                    changed = True

    return facts


if __name__ == "__main__":
    print("Semantic Network:")
    for entity, relations in semantic_network.items():
        for relation, value in relations.items():
            print(entity, "----", relation, "---->", value)

    initial_facts = {
        (entity, relation, value)
        for entity, relations in semantic_network.items()
        for relation, value in relations.items()
    }
    inferred_facts = forward_chain(semantic_network) - initial_facts

    print("\nFacts inferred by Forward Chaining:")
    for entity, relation, value in sorted(inferred_facts):
        print(entity, "----", relation, "---->", value)
