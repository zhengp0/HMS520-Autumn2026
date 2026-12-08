# functions
# =========
# def instead of function(), return is explicit, body is indented

import math

# define ---------------------------------------------------------------------
# write a function mortality_rate(deaths, population) that returns the ratio
# give it a docstring: a string as the first line of the body
# (""" what the function does """ ~ the comment block above our R functions)
def mortality_rate(deaths, population):
    """Return the mortality rate: the ratio between deaths and population."""
    return deaths / population


print(mortality_rate(100, 1000))


# default arguments ----------------------------------------------------------
# write rmse(residual, na_rm=False), like in assignment 2:
# * residual is a list of numbers that may contain None (~ NA)
# * if na_rm is True, drop the None values first
#   (hint: [r for r in residual if r is not None])
# * return math.sqrt(sum of squares / count)
# tests:
# * rmse([1, -1]) should be 1.0
# * rmse([1, -1, None], na_rm=True) should be 1.0
# * what happens with rmse([1, -1, None])? read the error message!
def rmse(residual, na_rm=False):
    """Return the root mean squared error of the residuals."""
    if na_rm:
        residual = [r for r in residual if r is not None]
    return math.sqrt(sum(r**2 for r in residual) / len(residual))


print(rmse([1, -1]))
print(rmse([1, -1, None], na_rm=True))
# print(rmse([1, -1, None]))
# TypeError: unsupported operand type(s) for ** or pow(): 'NoneType' and 'int'


# multiple return values -----------------------------------------------------
# write summarize(values) that returns the mean, min and max as a tuple:
# return mean, lo, hi
# then unpack the result: m, lo, hi = summarize(ages)
ages = [25, 32, 41, 58, 17, 68, 23, 35]


def summarize(values):
    """Return the mean, min and max of values as a tuple."""
    return sum(values) / len(values), min(values), max(values)


m, lo, hi = summarize(ages)
print(f"mean = {m}, min = {lo}, max = {hi}")
