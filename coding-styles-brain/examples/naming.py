"""style.naming, more descriptive at the boundary, concise in small scopes: put the unit in the name; keep loop names short."""

# before: a comment has to say what the names mean, and the loop name is long for a two-line scope
def calc(d, t):  # d in km, t in minutes
    return d / (t / 60)

def fastest_before(trips):
    best_trip_speed_value_so_far = 0
    for current_trip_record_item in trips:
        best_trip_speed_value_so_far = max(best_trip_speed_value_so_far, calc(*current_trip_record_item))
    return best_trip_speed_value_so_far

# after: units in the names, so no comment is needed; short names where the scope is short
def speed_kmh(distance_km, duration_min):
    return distance_km / (duration_min / 60)

def fastest_after(trips):
    return max((speed_kmh(km, mins) for km, mins in trips), default=0)

if __name__ == "__main__":
    trips = [(12.0, 30), (5.0, 20), (42.2, 180)]
    assert fastest_before(trips) == fastest_after(trips) == 24.0
    assert fastest_before([]) == fastest_after([]) == 0
    print("ok: same results; the unit moved from a comment into the names")
