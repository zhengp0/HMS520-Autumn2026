# classes
# =======
# a class bundles data (attributes) with functions that act on it (methods)
# we have been using them all along: "hello".upper(), list.append(), ...

# define ---------------------------------------------------------------------
# create a class Location with
# * __init__(self, name, population, deaths) that stores the three attributes
#   (self.name = name, ...) -- __init__ runs when the object is created
# * a method mortality_rate(self) that returns deaths / population
# * __repr__(self) that returns f"Location({self.name})" so printing looks nice
class Location:
    def __init__(self, name, population, deaths):
        self.name = name
        self.population = population
        self.deaths = deaths

    def mortality_rate(self):
        return self.deaths / self.population

    def __repr__(self):
        return f"Location({self.name})"


# use ------------------------------------------------------------------------
# create the three locations from the dictionary demo:
# "A": population 1000, deaths 100
# "B": population 1500, deaths 120
# "C": population 800, deaths 95
# access an attribute (loc.population) and call a method (loc.mortality_rate())
loc_a = Location("A", 1000, 100)
loc_b = Location("B", 1500, 120)
loc_c = Location("C", 800, 95)
print(loc_a)
print(loc_a.population)
print(loc_a.mortality_rate())


# exercise -------------------------------------------------------------------
# put the three locations in a list and find the one with the highest
# mortality rate (hint: max(locations, key=lambda loc: ...))
# compare: with dicts we needed two parallel dicts that had to stay in sync --
# the class keeps each location's data and its rate calculation together
locations = [loc_a, loc_b, loc_c]
worst = max(locations, key=lambda loc: loc.mortality_rate())
print(f"highest mortality rate: {worst} with {worst.mortality_rate():.4f}")
