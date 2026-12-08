# lists
# =====
# a list is Python's workhorse container (closer to R's list than to c())

ages = [25, 32, 41, 58, 17, 68, 23, 35]

# indexing -------------------------------------------------------------------
# get the first element, the last element, and the first three elements
# remember: indexing starts at 0, negative counts from the end,
# and a slice EXCLUDES its endpoint: ages[0:3] is indices 0, 1, 2
print(ages[0])     # first element
print(ages[-1])    # last element
print(ages[0:3])   # first three elements (indices 0, 1, 2)
# two ways to loop with the index:
# for i in range(len(ages)):
#   print(ages[i])
# for i, v in enumerate(ages):
#   print(f"ages[{i}] = {v}")

# modifying ------------------------------------------------------------------
# append the age 50, then sort the list with .sort()
# both are methods that modify the list IN PLACE (like := in data.table)
ages.append(50)
ages.sort()
print(ages)


# looping --------------------------------------------------------------------
# compute the mean age, first with a for loop,
# then in one line with sum() and len()
total = 0
for age in ages:
    total += age
print(total / len(ages))
print(sum(ages) / len(ages))

# list comprehension ---------------------------------------------------------
# build a list with every age in months: [age * 12 for age in ages]
# build a list with only the ages 65 and over (add an if to the comprehension)
# ~ sapply + filtering in one expression
age_in_months = [age * 12 for age in ages]
print(age_in_months)
seniors = [age for age in ages if age >= 65]
print(seniors)

# caution --------------------------------------------------------------------
# what does [1, 2] + [3, 4] give? and [1, 2] * 3?
# lists do not do element-wise math -- that is NumPy's job
a = [1, 2]
b = [3, 4]
print(f"{a} + {b} = {a + b}")
print(f"{a} * 3 = {a * 3}")
