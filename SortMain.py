# 团队排序算法整合项目 - First_Main_组长学号
# 项目名称：First_Main_组长学号
# 开发规范：遵循驼峰命名、注释完整、格式统一
# 排序算法函数预留区域：组内成员依次在下方添加自己的算法
# 示例格式：def 姓名首拼_算法名(参数): 如 zsBubbleSort(arr)
# 归并排序
# 功能：对数字数组进行升序排序（分治策略，递归拆分后有序合并）
# 参数：arr - 待排序的数字数组
# 返回值：sortedArr - 排序后的升序数组
def lhyMergeSort(arr):
    # 复制原数组，避免修改原数据
    sortedArr = arr.copy()

    # 递归终止条件：数组长度为 1 时直接返回
    if len(sortedArr) <= 1:
        return sortedArr

    # 计算中间索引，将数组拆分为左右两个子数组
    mid = len(sortedArr) // 2
    leftArr =lhyMergeSort(sortedArr[:mid])
    rightArr = lhyMergeSort(sortedArr[mid:])

    # 合并两个有序子数组
    return lhyMergeSort_merge(leftArr, rightArr)


# 合并两个有序数组-辅助函数
# 功能：将两个升序数组合并为一个升序数组
# 参数：left - 左侧有序数组，right - 右侧有序数组
# 返回值：merged - 合并后的升序数组1
def lhyMergeSort_merge(left, right):
    merged = []
    i = j = 0
    # 双指针逐一比较两数组元素，按升序写入结果
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    # 追加左侧数组剩余元素
    merged.extend(left[i:])
    # 追加右侧数组剩余元素
    merged.extend(right[j:])
    return merged
# 快速排序
# 功能：对数字数组进行升序排序（分治策略，选取基准值划分子数组）
# 参数：arr - 待排序的数字数组
# 返回值：sortedArr - 排序后的升序数组
def xqfQuickSort(arr):
    # 复制原数组，避免修改原数据
    sortedArr = arr.copy()

    # 内部递归函数，对指定范围进行原地快速排序
    def _quickSort(nums, low, high):
        if low < high:
            # 获取基准值的最终位置索引
            pivotIndex = _partition(nums, low, high)
            # 递归排序基准值左侧子数组
            _quickSort(nums, low, pivotIndex - 1)
            # 递归排序基准值右侧子数组
            _quickSort(nums, pivotIndex + 1, high)

    # 内部分区函数：以末尾元素为基准，将数组划分为左小右大两部分
    def _partition(nums, low, high):
        # 选取末尾元素作为基准值
        pivot = nums[high]
        # i 为小于基准值区域的右边界
        i = low - 1
        for j in range(low, high):
            if nums[j] <= pivot:
                # 将小于等于基准值的元素移至左侧区域
                i += 1
                nums[i], nums[j] = nums[j], nums[i]
        # 将基准值放置到最终正确位置
        nums[i + 1], nums[high] = nums[high], nums[i + 1]
        return i + 1

    _quickSort(sortedArr, 0, len(sortedArr) - 1)
    return sortedArr
# 程序运行测试入口：所有成员最终在此处调用自己的算法
if __name__ == '__main__':
    # 测试数组：统一使用该数组验证排序效果，保证一致性
    testArr = [9, 3, 7, 1, 5, 8, 2, 6, 4]
    print("原始测试数组：", testArr)

    # 成员调用自己的算法：后续在此处添加代码
    print("\n=== 归并排序结果：zsMergeSort ===")
    result3 = lhyMergeSort(testArr)
    print("排序后数组：", result3)
    print("排序验证：", "✓" if result3 == [1, 2, 3, 4, 5, 6, 7, 8, 9] else "✗")

    print("\n=== 快速排序结果：zsQuickSort ===")
    result1 = xqfQuickSort(testArr)
    print("排序后数组：", result1)
    print("排序验证：", "✓" if result1 == [1, 2, 3, 4, 5, 6, 7, 8, 9] else "✗")
