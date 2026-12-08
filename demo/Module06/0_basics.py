# python basics
# =============
# run me with: python 0_basics.py

# variables and types --------------------------------------------------------
# create a variable `age` with value 30 and a variable `name` with value "Amy"
# print the type of each with type() -- there is no <-, assignment is =
age = 30
name = "Amy"
print(f"age = {age}")
print(f"type(age) = {type(age)}")
print(f"type(name) = {type(name)}")


# f-strings ------------------------------------------------------------------
# print the sentence "Amy is 30 years old" using an f-string:
# f"{name} is ..." (~ paste0 / sprintf in R)
print(f"{name} is {age} years old")


# numbers --------------------------------------------------------------------
# compute 7 / 2, 7 // 2 and 7 % 2 -- what is the difference?
# compute 2 ** 10 (power is **, not ^)
result = 7 / 2    # true division: 3.5
print(result)
result = 7 // 2   # floor division: 3
print(result)
result = 7 % 2    # remainder: 1
print(result)
print(2 ** 10)


# booleans -------------------------------------------------------------------
# check whether age is at least 18 and store the result in `is_adult`
# note: True/False are capitalized, and `not`, `and`, `or` are words
is_adult = age >= 18
print(f"is_adult = {is_adult}")
print(True and False)
print(not True)
print(True or False)


# control flow ---------------------------------------------------------------
# write an if/elif/else that prints the age group of `age`:
# "child" (under 15), "adult" (15 to 64), "senior" (65 and over)
# the header line ends with : and the body is indented -- no braces
if age < 15:
    print("child")
elif age < 65:
    print("adult")
else:
    print("senior")


# loops ----------------------------------------------------------------------
# use a for loop and range(1, 11) to sum the numbers 1 to 10
# print the running total inside the loop to watch it grow
# bonus: what does range(10) start at? -- 0, and it ends at 9
total = 0
for i in range(1, 11):
    total += i
    print(f"i = {i}, total = {total}")
