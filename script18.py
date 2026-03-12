import re

expression = "Loves(John,Mary)"

pattern = r'(\w+)\((\w+),(\w+)\)'

match = re.match(pattern, expression)

if match:
    predicate = match.group(1)
    arg1 = match.group(2)
    arg2 = match.group(3)

    print("Predicate:", predicate)
    print("Argument1:", arg1)
    print("Argument2:", arg2)
else:
    print("Invalid expression")