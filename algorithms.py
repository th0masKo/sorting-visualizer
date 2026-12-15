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


ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Insertion Sort": insertion_sort,
    "Selection Sort": selection_sort,
}