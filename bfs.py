# Get probability
def get_prob(var, val, parents, cpt, evidence):
    if not parents:
        return cpt[val]
    else:
        key = tuple(evidence[p] for p in parents)
        return cpt[key][val]


def main():
    n = int(input("Number of variables: "))
    
    variables = []
    parents = {}
    cpt = {}

    # Input
    for _ in range(n):
        var = input("\nVariable: ")
        variables.append(var)

        p = input("Parents (comma or none): ")
        parents[var] = [] if p == "none" else p.split(',')

        cpt[var] = {}

        # No parents
        if not parents[var]:
            k = int(input("Entries: "))
            for _ in range(k):
                val, prob = input().split()
                cpt[var][val] = float(prob)

        # With parents
        else:
            k = int(input("Entries: "))
            for _ in range(k):
                data = input().split()
                parent_vals = tuple(data[0].split(','))
                val = data[1]
                prob = float(data[2])

                if parent_vals not in cpt[var]:
                    cpt[var][parent_vals] = {}

                cpt[var][parent_vals][val] = prob

    # Query
    evidence = {}
    print("\nEnter values:")
    for v in variables:
        evidence[v] = input(f"{v} = ")

    # Joint probability
    jp = 1
    for v in variables:
        jp *= get_prob(v, evidence[v], parents[v], cpt[v], evidence)

    print("\nJoint Probability =", jp)


if __name__ == "__main__":
    main()
