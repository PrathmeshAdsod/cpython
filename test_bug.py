import itertools

print("--- Testing map ---")
def conditional_raise_stop_iteration_map(i: int):
    if i == 3:
        raise StopIteration
    return i

iterator_map = map(conditional_raise_stop_iteration_map, range(5))

print(f"Consuming the map iterator: {tuple(iterator_map)}")
print(f"Consuming the map iterator again: {tuple(iterator_map)}")

print("\n--- Testing accumulate ---")
# The accumulator function for testing
def conditional_raise_stop_iteration_acc(total, i):
    # Stop when the next element is 3
    if i == 3:
        raise StopIteration
    return total + i

# The initial iterable for accumulate
iterable_acc = [1, 2, 3, 4, 5]

# Create the accumulate iterator with the custom function
acc_iterator = itertools.accumulate(iterable_acc, conditional_raise_stop_iteration_acc)

print(f"Consuming the accumulate iterator: {list(acc_iterator)}")
print(f"Consuming the accumulate iterator again: {list(acc_iterator)}")

# A slightly different accumulate case from the bug report
print("\n--- Testing accumulate (from bug report) ---")
def conditional_raise_stop_iteration_acc2(total, i):
    if i == 3:
        raise StopIteration
    return total + i

iterator_acc2 = itertools.accumulate(range(5), conditional_raise_stop_iteration_acc2)

print(f"Consuming the accumulate iterator: {list(iterator_acc2)}")
print(f"Consuming the accumulate iterator again: {list(iterator_acc2)}")
