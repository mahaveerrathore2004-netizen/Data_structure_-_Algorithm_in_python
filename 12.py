#Sorting

#Bubble Sort & Modified Bubble Sort
"""
def bubble_sort(data_list):
    for r in range(1, len(data_list)):
         for i in range(len(data_list) - r):
              if data_list[i] > data_list [i + 1]:
                   data_list[i], data_list[i + 1] = data_list[i + 1], data_list[i]
l = [34, 67, 12, 89, 25, 50]
bubble_sort(l)
print(l)


def bubble_sort(data_list):
    flag = False
    for r in range(1, len(data_list)):
         flag = False
         for i in range(len(data_list) - r):
              if data_list[i] > data_list [i + 1]:
                   data_list[i], data_list[i + 1] = data_list[i + 1], data_list[i]
                   flag = True
         if not flag:
             break
l = [34, 67, 12, 89, 25, 50]
bubble_sort(l)
print(l)
"""

#Selection Sort
"""
def selection_sort(list1):
    n = len(list1)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if list1[j] < list1[min_index]:
                min_index = j
        list1[i], list1[min_index] = list1[min_index], list1[i]

l1 = [64, 35, 89, 21, 72, 13]
selection_sort(l1)
print(l1)
"""

#Insertion Sort
"""
def insertion_sort(list1):
    for i in range(1, len(list1)):
        temp = list1[i]

        j = i - 1
        while j >= 0 and temp < list1[j]:
            list1[j + 1] = list1[j]
            j -= 1
        list1[j + 1] = temp

mylist = [25, 37, 14, 68, 82, 18, 41]
insertion_sort(mylist)
print(mylist)
"""

#Quick Sort
"""
def quick_sort(list1):
    if len(list1) <= 1:
        return list1
    else:
        pivot = list1[0]
        lesser = [x for x in list1[1:] if x <= pivot]
        greater = [x for x in list1[1:] if x > pivot]
        return quick_sort(lesser) + [pivot] + quick_sort(greater)
    
mylist = [53, 11, 72, 68, 41, 25, 18, 37, 44, 80]  
mylist = quick_sort(mylist)
print(mylist)
"""

#Merge Sort
"""
def merge_sort(list1):
    if len(list1) > 1:
        mid = len(list1) // 2
        leftlist = list1[:mid]
        rightlist = list1[mid:]

        merge_sort(leftlist)
        merge_sort(rightlist)

        i = j = k = 0
        while i < len(leftlist) and j < len(rightlist):
            if leftlist[i] < rightlist[j]:
                list1[k] = leftlist[i]
                i += 1
            else:
                list1[k] = rightlist[j]
                j += 1
            k += 1
        while i < len(leftlist):
            list1[k] = leftlist[i]
            i += 1
            k += 1
        while j < len(rightlist):
            list1[k] = rightlist[j]
            j += 1
            k += 1

mylist = [75, 29, 83, 42, 16, 90, 56, 34, 20, 71, 88, 92, 7]
merge_sort(mylist)
print(mylist)
"""

#Heap Sort

class Heap:
    def __init__(self):
        self.heap = []

    def createHeap(self, list1):
        for e in list1:
            self.insert(e)

    def insert(self, e):
        index = len(self.heap)
        self.heap.append(e)

        parentIndex = (index - 1) // 2
        while index > 0 and self.heap[parentIndex] < self.heap[index]:
            self.heap[parentIndex], self.heap[index] = self.heap[index], self.heap[parentIndex]
            index = parentIndex
            parentIndex = (index - 1) // 2

    def top(self):
        if len(self.heap) == 0:
            raise EmptyHeapException()
        return self.heap[0]

    def delete(self):
        if len(self.heap) == 0:
            raise EmptyHeapException()

        if len(self.heap) == 1:
            return self.heap.pop()

        max_value = self.heap[0]
        temp = self.heap.pop()
        self.heap[0] = temp

        index = 0
        n = len(self.heap)

        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            largest = index

            if left < n and self.heap[left] > self.heap[largest]:
                largest = left
            if right < n and self.heap[right] > self.heap[largest]:
                largest = right

            if largest == index:
                break

            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            index = largest

        return max_value

    def heapSort(self, list1):
        self.createHeap(list1)
        list2 = []

        try:
            while True:
                list2.insert(0, self.delete())
        except EmptyHeapException:
            pass

        return list2


class EmptyHeapException(Exception):
    def __init__(self, msg="Empty Heap"):
        self.msg = msg

    def __str__(self):
        return self.msg


list1 = [34, 56, 12, 78, 43, 25, 10, 80, 60]
h = Heap()
sorted_list = h.heapSort(list1)
print(sorted_list)