import numpy as np
import matplotlib.pyplot as plt

def heap_sort_visual(arr, pause_time=0.5):
    n = len(arr)
    arr_copy = list(arr)  # working copy
    snapshots = []
    colors_list = []

    def heapify(size, root_index):
        largest = root_index
        left = 2 * root_index + 1
        right = 2 * root_index + 2

        # Highlight current root
        current_colors = ["tab:blue"] * n
        current_colors[root_index] = "red"
        if left < size:
            current_colors[left] = "yellow"
        if right < size:
            current_colors[right] = "yellow"
        snapshots.append(arr_copy.copy())
        colors_list.append(current_colors.copy())

        # Compare left child
        if left < size and arr_copy[left] > arr_copy[largest]:
            largest = left
        # Compare right child
        if right < size and arr_copy[right] > arr_copy[largest]:
            largest = right

        # Swap if needed
        if largest != root_index:
            arr_copy[root_index], arr_copy[largest] = arr_copy[largest], arr_copy[root_index]

            # Snapshot after swap
            swapped_colors = ["tab:blue"] * n
            swapped_colors[root_index] = "green"
            swapped_colors[largest] = "green"
            snapshots.append(arr_copy.copy())
            colors_list.append(swapped_colors.copy())

            heapify(size, largest)

    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(n, i)

    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        arr_copy[0], arr_copy[i] = arr_copy[i], arr_copy[0]

        # Snapshot after moving max to end
        final_colors = ["tab:blue"] * n
        final_colors[i] = "green"  # Sorted element
        snapshots.append(arr_copy.copy())
        colors_list.append(final_colors.copy())

        heapify(i, 0)

    # Final snapshot: all green
    snapshots.append(arr_copy.copy())
    colors_list.append(["green"] * n)

    # ---------------- Visualization ----------------
    fig, ax = plt.subplots()
    bars = ax.bar(range(n), arr_copy, color="tab:blue")
    ax.set_title("Heap Sort Visualization")

    for snapshot, color in zip(snapshots, colors_list):
        for bar, h, c in zip(bars, snapshot, color):
            bar.set_height(h)
            bar.set_color(c)
        plt.pause(pause_time)
        plt.draw()

    plt.show()


# ---------------- Example usage ----------------
arr = np.arange(1, 51)
np.random.shuffle(arr)
heap_sort_visual(arr, pause_time=0.05)
