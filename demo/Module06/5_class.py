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


# use ------------------------------------------------------------------------
# create the three locations from the dictionary demo:
# "A": population 1000, deaths 100
# "B": population 1500, deaths 120
# "C": population 800, deaths 95
# access an attribute (loc.population) and call a method (loc.mortality_rate())


# exercise -------------------------------------------------------------------
# put the three locations in a list and find the one with the highest
# mortality rate (hint: max(locations, key=lambda loc: ...))
# compare: with dicts we needed two parallel dicts that had to stay in sync --
# the class keeps each location's data and its rate calculation together
