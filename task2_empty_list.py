def get_max(nums):
    """Возвращает максимум списка или None для пустого списка."""
    if not nums:
        return None
    maximum = nums[0]
    for n in nums:
        if n > maximum:
            maximum = n
    return maximum
