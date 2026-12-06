def sum_positive(numbers):
    """Сумма положительных чисел."""
    total = 0
    for n in numbers:
        if n > 0:
            total += n
    return total
