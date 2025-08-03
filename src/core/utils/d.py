import timeit

# Define two functions to benchmark
def f_star(list1, list2):
    return (*(list1 + list2),)

def f_tuple(list1, list2):
    return tuple(list1 + list2)

# Inputs
list1 = list(range(50))
list2 = list(range(50, 100))

# Benchmark
star_time = timeit.timeit("f_star(list1, list2)", globals=globals(), number=100000)
tuple_time = timeit.timeit("f_tuple(list1, list2)", globals=globals(), number=100000)

print(star_time, tuple_time)