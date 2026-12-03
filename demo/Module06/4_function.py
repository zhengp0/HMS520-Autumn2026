# functions
# =========
# def instead of function(), return is explicit, body is indented

import math

# define ---------------------------------------------------------------------
# write a function mortality_rate(deaths, population) that returns the ratio
# give it a docstring: a string as the first line of the body
# (""" what the function does """ ~ the comment block above our R functions)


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


# multiple return values -----------------------------------------------------
# write summarize(values) that returns the mean, min and max as a tuple:
# return mean, lo, hi
# then unpack the result: m, lo, hi = summarize(ages)
ages = [25, 32, 41, 58, 17, 68, 23, 35]
