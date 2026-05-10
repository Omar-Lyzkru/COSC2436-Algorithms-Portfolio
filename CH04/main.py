def quicksort(array):
    if len(array) < 2:
        return array
    pivot = array[0]
    less = [x for x in array[1:] if x <= pivot]
    greater = [x for x in array[1:] if x > pivot]
    return quicksort(less) + [pivot] + quicksort(greater)


    # TODO: Implement quicksort
    # 1. Check if array length is less than 2 for base case
    # 2. Select pivot as the first element
    # 3. Partition: elements less than or equal to pivot
    # 4. Partition: elements greater than pivot
    # 5. Combine: quicksort(less) + [pivot] + quicksort(greater)
    pass  # Remove this and add your code


if __name__ == "__main__":
    # Test cases
    print(quicksort([10, 5, 2, 3]))
    print(quicksort([33, 15, 10]))
    print(quicksort([3, 5, 2, 1, 4]))
    print(quicksort([1]))
    print(quicksort([]))
    print(quicksort([8, 7, 6, 5, 4, 3, 2, 1]))
