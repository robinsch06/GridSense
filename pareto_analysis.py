def find_pareto_systems(valid_systems):

    pareto_systems = []

    smallest_capacity = None

    for power, capacity, coverage in sorted(valid_systems):

        if smallest_capacity is None or capacity < smallest_capacity:

            pareto_systems.append((
                power,
                capacity,
                coverage
            ))

            smallest_capacity = capacity

    return pareto_systems