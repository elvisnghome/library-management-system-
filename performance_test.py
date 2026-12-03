from time import perf_counter
from statistics import median
import csv
from reports_module import merge_sort


def bubble_sort(data, key_index, ascending):
    sorted_data = []
    for row in data:
        sorted_data.append(row[:])

    n = len(sorted_data)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            left_value = sorted_data[j][key_index].lower()
            right_value = sorted_data[j + 1][key_index].lower()

            if (ascending and left_value > right_value) or (not ascending and left_value < right_value):
                temp = sorted_data[j]
                sorted_data[j] = sorted_data[j + 1]
                sorted_data[j + 1] = temp
                swapped = True

        if swapped == False:
            break

    return sorted_data


def generate_records(number):
    records = []
    for i in range(number):
        title_number = (i * 7919) % number
        title = "Title " + str(title_number).zfill(6)
        records.append([str(i), title])
    return records


def measure_sort(data, method):
    times = []
    for i in range(5):
        if method == "Bubble Sort":
            start = perf_counter()
            bubble_sort(data, 1, True)
            finish = perf_counter()
        else:
            start = perf_counter()
            merge_sort(data, 1, True)
            finish = perf_counter()
        times.append(finish - start)
    return median(times)


book_file = open("books.csv", "r", encoding="utf-8")
book_rows = list(csv.reader(book_file))
book_file.close()
actual_books = book_rows[1:]

print("Bubble Sort and Merge Sort Performance Comparison")
print("Five runs were performed for each method; the median time is shown.")
print("Size | Bubble Sort (s) | Merge Sort (s) | Ratio")

for number in [130, 500, 1000, 2000]:
    if number == 130:
        test_data = actual_books
    else:
        test_data = generate_records(number)

    bubble_time = measure_sort(test_data, "Bubble Sort")
    merge_time = measure_sort(test_data, "Merge Sort")

    if merge_time > 0:
        ratio = bubble_time / merge_time
    else:
        ratio = 0

    print(f"{number:4} | {bubble_time:15.6f} | {merge_time:14.6f} | {ratio:5.2f}x")
