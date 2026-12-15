def bubble_sort(a):
    n = len(a)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            yield ("compare", j, j + 1)
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
                yield ("swap", j, j + 1)
        if not swapped:
            break
    yield ("done", None, None)


def insertion_sort(a):
    for i in range(1, len(a)):
        j = i
        while j > 0:
            yield ("compare", j - 1, j)
            if a[j - 1] > a[j]:
                a[j - 1], a[j] = a[j], a[j - 1]
                yield ("swap", j - 1, j)
                j -= 1
            else:
                break
    yield ("done", None, None)


def selection_sort(a):
    n = len(a)
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            yield ("compare", j, m)
            if a[j] < a[m]:
                m = j
        if m != i:
            a[i], a[m] = a[m], a[i]
            yield ("swap", i, m)
    yield ("done", None, None)
    
def merge_sort(a):
    yield from _merge_sort(a, 0, len(a) - 1)
    yield ("done", None, None)


def _merge_sort(a, lo, hi):
    if lo >= hi:
        return
    mid = (lo + hi) // 2
    yield from _merge_sort(a, lo, mid)
    yield from _merge_sort(a, mid + 1, hi)
    yield from _merge(a, lo, mid, hi)


def _merge(a, lo, mid, hi):
    left = a[lo:mid + 1]
    right = a[mid + 1:hi + 1]
    i = j = 0
    k = lo
    while i < len(left) and j < len(right):
        yield ("compare", lo + i, mid + 1 + j)
        if left[i] <= right[j]:
            a[k] = left[i]
            i += 1
        else:
            a[k] = right[j]
            j += 1
        yield ("overwrite", k, a[k])
        k += 1
    while i < len(left):
        a[k] = left[i]
        yield ("overwrite", k, a[k])
        i += 1
        k += 1
    while j < len(right):
        a[k] = right[j]
        yield ("overwrite", k, a[k])
        j += 1
        k += 1


def quick_sort(a):
    yield from _quick_sort(a, 0, len(a) - 1)
    yield ("done", None, None)


def _quick_sort(a, lo, hi):
    if lo >= hi:
        return
    mid = (lo + hi) // 2
    a[mid], a[hi] = a[hi], a[mid]
    yield ("swap", mid, hi)
    pivot = a[hi]
    p = lo
    for j in range(lo, hi):
        yield ("compare", j, hi)
        if a[j] < pivot:
            if p != j:
                a[p], a[j] = a[j], a[p]
                yield ("swap", p, j)
            p += 1
    if p != hi:
        a[p], a[hi] = a[hi], a[p]
        yield ("swap", p, hi)
    yield from _quick_sort(a, lo, p - 1)
    yield from _quick_sort(a, p + 1, hi)


def heap_sort(a):
    n = len(a)
    for start in range(n // 2 - 1, -1, -1):
        yield from _sift_down(a, start, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        yield ("swap", 0, end)
        yield from _sift_down(a, 0, end)
    yield ("done", None, None)


def _sift_down(a, root, size):
    while True:
        child = 2 * root + 1
        if child >= size:
            return
        if child + 1 < size:
            yield ("compare", child, child + 1)
            if a[child + 1] > a[child]:
                child += 1
        yield ("compare", root, child)
        if a[root] >= a[child]:
            return  
        a[root], a[child] = a[child], a[root]
        yield ("swap", root, child)
        root = child


ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Insertion Sort": insertion_sort,
    "Selection Sort": selection_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
    "Heap Sort": heap_sort,
}

INFO = {
    "Bubble Sort": ("O(n)", "O(n²)", "O(n²)", "O(1)", "Yes"),
    "Insertion Sort": ("O(n)", "O(n²)", "O(n²)", "O(1)", "Yes"),
    "Selection Sort": ("O(n²)", "O(n²)", "O(n²)", "O(1)", "No"),
    "Merge Sort": ("O(n log n)", "O(n log n)", "O(n log n)", "O(n)", "Yes"),
    "Quick Sort": ("O(n log n)", "O(n log n)", "O(n²)", "O(log n)", "No"),
    "Heap Sort": ("O(n log n)", "O(n log n)", "O(n log n)", "O(1)", "No"),
}