# dictionaries
# ============
# a dict maps keys to values, like a named list in R

population = {"A": 1000, "B": 1500, "C": 800}
deaths = {"A": 100, "B": 120, "C": 95}

# access ---------------------------------------------------------------------
# look up the population of location "B"
# add a new location "D" with population 1200
# what happens when you look up deaths["D"]?
# try deaths.get("D", 0) -- a lookup with a default
print(f"population in location B: {population['B']}")
population["D"] = 1200
# print(deaths["D"])  # KeyError: 'D' -- the key does not exist
print(deaths.get("D", 0))


# looping --------------------------------------------------------------------
# loop over population.items() and print "location <key>: <value> people"
# (.keys() and .values() give the pieces separately)
for k in population.keys():
    print(k)
for v in population.values():
    print(v)
for k, v in population.items():
    print(f"location {k}: {v} people")


# exercise -------------------------------------------------------------------
# build a dict `mortality_rate` that maps each location in `deaths` to
# deaths / population -- with a loop first, then as a dict comprehension:
# {loc: ... for loc in deaths}
# which location has the highest mortality rate?
# (hint: max(mortality_rate, key=mortality_rate.get))
mortality_rate = {}
for k in deaths.keys():
    mortality_rate[k] = deaths[k] / population[k]
print(mortality_rate)

# the comprehension needs the key: part -- without it, {.. for ..} builds a SET
mortality_rate = {
    k: deaths[k] / population[k] for k in deaths.keys()
}
print(mortality_rate)

print(f"highest mortality rate: {max(mortality_rate, key=mortality_rate.get)}")

# counting -------------------------------------------------------------------
# count how often each letter appears in the word below, using a dict
# (hint: counts.get(letter, 0) + 1)
word = "mississippi"
counts = {}
for letter in word:
    counts[letter] = counts.get(letter, 0) + 1
print(counts)
