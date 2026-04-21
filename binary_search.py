def binary_search(arr, target, left, right):
    """使用二元搜尋找到 target 應插入的位置"""
    while left < right:
        mid = (left + right) // 2
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left


def binary_insertion_sort(arr):
    """二元插入排序"""
    for i in range(1, len(arr)):
        key = arr[i]
        # 在已排序的部分 arr[0..i-1] 中找插入位置
        pos = binary_search(arr, key, 0, i)
        # 將元素往右移，騰出插入位置
        arr[pos + 1 : i + 1] = arr[pos:i]
        arr[pos] = key
    return arr


# ── 測試 ──────────────────────────────────────────
if __name__ == "__main__":
    test_cases = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 1, 4, 2, 8],
        [],
        [1],
        [3, 3, 3, 1, 2],
        [-3, 0, -1, 5, 2],
    ]

    for data in test_cases:
        original = data.copy()
        sorted_data = binary_insertion_sort(data)
        print(f"原始: {original}")
        print(f"排序: {sorted_data}")
        print("-" * 40)
