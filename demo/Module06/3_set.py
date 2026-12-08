# sets
# ====
# a set stores UNIQUE values -- no order, no duplicates, fast membership tests

visits_2025 = ["A", "B", "A", "C", "B", "A", "D"]
visits_2026 = ["B", "D", "E", "B", "F"]

# deduplicate ----------------------------------------------------------------
# how many DIFFERENT locations were visited each year?
# (set(...) ~ unique() in R, len(...) ~ length())
locations_2025 = set(visits_2025)
locations_2026 = set(visits_2026)
print(locations_2025, len(locations_2025))
print(locations_2026, len(locations_2026))


# membership -----------------------------------------------------------------
# was location "C" visited in 2026? (the `in` operator, ~ %in% in R)
print("C" in locations_2026)


# set algebra ----------------------------------------------------------------
# which locations were visited in both years?            (& intersection)
# which were visited in 2025 but not in 2026?            (- difference)
# which were visited in at least one of the two years?   (| union)
print(f"both years:    {locations_2025 & locations_2026}")
print(f"only in 2025:  {locations_2025 - locations_2026}")
print(f"either year:   {locations_2025 | locations_2026}")


# exercise -------------------------------------------------------------------
# using the dicts from the dictionary demo: which locations appear in
# `population` but have no entry in `deaths`?
population = {"A": 1000, "B": 1500, "C": 800, "D": 1200}
deaths = {"A": 100, "B": 120, "C": 95}
print(set(population) - set(deaths))
