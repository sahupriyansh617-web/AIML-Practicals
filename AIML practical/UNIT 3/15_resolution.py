"""Unification and resolution proof that Ram is mortal."""


def parse_literal(literal):
    literal = literal.strip()
    negated = literal.startswith("NOT ")
    if negated:
        literal = literal[4:].strip()

    predicate, arguments = literal[:-1].split("(", 1)
    return negated, predicate, [item.strip() for item in arguments.split(",")]


def unify_terms(term1, term2, substitution):
    if term1 == term2:
        return True
    if term1 == "x":
        substitution["x"] = term2
        return True
    if term2 == "x":
        substitution["x"] = term1
        return True
    return False


def substitute(literal, substitution):
    negated, predicate, arguments = parse_literal(literal)
    arguments = [substitution.get(argument, argument) for argument in arguments]
    prefix = "NOT " if negated else ""
    return f"{prefix}{predicate}({', '.join(arguments)})"


def resolve(positive_literal, negative_literal):
    positive_negated, positive_predicate, positive_args = parse_literal(positive_literal)
    negative_negated, negative_predicate, negative_args = parse_literal(negative_literal)

    if positive_negated or not negative_negated:
        return None
    if positive_predicate != negative_predicate or len(positive_args) != len(negative_args):
        return None

    substitution = {}
    for left, right in zip(positive_args, negative_args):
        if not unify_terms(left, right, substitution):
            return None
    return substitution


if __name__ == "__main__":
    clause1 = ["NOT Human(x)", "Mortal(x)"]
    clause2 = ["Human(Ram)"]
    goal = "Mortal(Ram)"

    print("Knowledge Base:")
    print("C1:", clause1)
    print("C2:", clause2)
    print("Goal:", goal)

    print("\n--- Unification ---")
    substitution = resolve(clause2[0], clause1[0])
    print("Substitution:", substitution)

    unified_clause = [substitute(literal, substitution) for literal in clause1]
    print("After Unification:", unified_clause)

    print("\n--- Resolution ---")
    resolvent = [literal for literal in unified_clause if literal != "NOT Human(Ram)"]
    print("After First Resolution:", resolvent)

    negated_goal = "NOT " + goal
    print("\nNegated Goal:", negated_goal)
    final_substitution = resolve(resolvent[0], negated_goal)

    if final_substitution is not None:
        print("After Second Resolution: Empty Clause")
        print("\nRam is Mortal is PROVED!")
