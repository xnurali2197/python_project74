class Sorting:
    def __init__(self, array):
        self.array = array

    def bubble_sort(self):
        n = len(self.array)
        for i in range(n):
            for j in range(0, n - i - 1):
                if self.array[j] > self.array[j + 1]:
                    self.array[j], self.array[j + 1] = self.array[j + 1], self.array[j]
        return self.array

    def selection_sort(self):
        for i in range(len(self.array)):
            min_idx = i
            for j in range(i + 1, len(self.array)):
                if self.array[j] < self.array[min_idx]:
                    min_idx = j
            self.array[i], self.array[min_idx] = self.array[min_idx], self.array[i]
        return self.array

    def insertion_sort(self):
        for i in range(1, len(self.array)):
            key = self.array[i]
            j = i - 1
            while j >= 0 and key < self.array[j]:
                self.array[j + 1] = self.array[j]
                j -= 1
            self.array[j + 1] = key
        return self.array

    def merge_sort(self):
        if len(self.array) <= 1:
            return self.array
        mid = len(self.array) // 2
        left = self.array[:mid]
        right = self.array[mid:]
        left_sort = Sorting(left)
        right_sort = Sorting(right)
        left = left_sort.merge_sort()
        right = right_sort.merge_sort()
        return self.merge(left, right)

    def merge(self, left, right):
        merged = []
        left_index = 0
        right_index = 0
        while left_index < len(left) and right_index < len(right):
            if left[left_index] <= right[right_index]:
                merged.append(left[left_index])
                left_index += 1
            else:
                merged.append(right[right_index])
                right_index += 1
        merged += left[left_index:]
        merged += right[right_index:]
        return merged

    def quick_sort(self):
        if len(self.array) <= 1:
            return self.array
        pivot = self.array[len(self.array) // 2]
        left = [x for x in self.array if x < pivot]
        middle = [x for x in self.array if x == pivot]
        right = [x for x in self.array if x > pivot]
        left_sort = Sorting(left)
        right_sort = Sorting(right)
        left = left_sort.quick_sort()
        right = right_sort.quick_sort()
        return left + middle + right

arr = [64, 34, 25, 12, 22, 11, 90]
sorting = Sorting(arr)
print("Original array:", arr)
print("Bubble sort:", sorting.bubble_sort())
print("Selection sort:", sorting.selection_sort())
print("Insertion sort:", sorting.insertion_sort())
print("Merge sort:", sorting.merge_sort())
print("Quick sort:", sorting.quick_sort())