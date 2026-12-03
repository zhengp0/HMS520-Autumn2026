# python basics
# =============
# run me with: python 0_basics.py

# variables and types --------------------------------------------------------
# create a variable `age` with value 30 and a variable `name` with value "Amy"
# print the type of each with type() -- there is no <-, assignment is =
age = 30
print(f"age = {age}")
print(f"type(age) = {type(age)}")


# f-strings ------------------------------------------------------------------
# print the sentence "Amy is 30 years old" using an f-string:
# f"{name} is ..." (~ paste0 / sprintf in R)


# numbers --------------------------------------------------------------------
# compute 7 / 2, 7 // 2 and 7 % 2 -- what is the difference?
# compute 2 ** 10 (power is **, not ^)
result = 7 / 2
print(result)
result = 7 // 2
print(result)
result = 7 % 2
print(result)

# booleans -------------------------------------------------------------------
# check whether age is at least 18 and store the result in `is_adult`
# note: True/False are capitalized, and `not`, `and`, `or` are words
print(True and False)
print(not True)
print(True or False)


# control flow ---------------------------------------------------------------
# write an if/elif/else that prints the age group of `age`:
# "child" (under 15), "adult" (15 to 64), "senior" (65 and over)
# the header line ends with : and the body is indented -- no braces
if age < 15:
  print("under 15")
elif age < 64:
  print("adult")
elif age < 85:
  print("senior")
else:
  print("super senior")


# loops ----------------------------------------------------------------------
# use a for loop and range(1, 11) to sum the numbers 1 to 10
# print the running total inside the loop to watch it grow
# bonus: what does range(10) start at?

for i in range(10):
  print(f"i = {i}")
