#Define a function to find a cube and define another function which let execute the cube function if the number is divisible by 3
def cube(num):
    return num ** 3

def cube_if_divisible_by_3(num):
    if num % 3 == 0:
        return cube(num)
    else:
        return None
#Example usage:
number = 9
result = cube_if_divisible_by_3(number)
if result is not None:
    print(f"The cube of {number} is {result}")
else:
    print(f"{number} is not divisible by 3, so no cube is calculated.")