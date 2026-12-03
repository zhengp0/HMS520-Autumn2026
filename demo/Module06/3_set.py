# sets
# ====
# a set stores UNIQUE values -- no order, no duplicates, fast membership tests

visits_2025 = ["A", "B", "A", "C", "B", "A", "D"]
visits_2026 = ["B", "D", "E", "B", "F"]

# deduplicate ----------------------------------------------------------------
# how many DIFFERENT locations were visited each year?
# (set(...) ~ unique() in R, len(...) ~ length())


# membership -----------------------------------------------------------------
# was location "C" visited in 2026? (the `in` operator, ~ %in% in R)


# set algebra ----------------------------------------------------------------
# which locations were visited in both years?            (& intersection)
# which were visited in 2025 but not in 2026?            (- difference)
# which were visited in at least one of the two years?   (| union)


# exercise -------------------------------------------------------------------
# using the dicts from the dictionary demo: which locations appear in
# `population` but have no entry in `deaths`?
population = {"A": 1000, "B": 1500, "C": 800, "D": 1200}
deaths = {"A": 100, "B": 120, "C": 95}
