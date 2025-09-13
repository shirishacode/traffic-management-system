def get_alternate_route(congested_route):
    alternatives = {
        "Route A": "Route B",
        "Route B": "Route C",
        "Route C": "Route A"
    }
    return alternatives.get(congested_route, "No alternate route available")
