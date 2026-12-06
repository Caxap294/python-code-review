def filter_even(nums):
    """Возвращает новый список чётных чисел."""
    result = []
    for n in nums:
        if n % 2 == 0:
            result.append(n)
    return result
