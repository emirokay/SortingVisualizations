import numpy as np
import random
import matplotlib.pyplot as plt

def quick_sort_visual(arr, pause_time=0.5):
    n = len(arr)
    arr_copy = list(arr)  # working copy for visualization

    snapshots = []
    colors_list = []

    def quicksort(low, high):
        if low < high:
            pivot_index = partition(low, high)
            quicksort(low, pivot_index - 1)
            quicksort(pivot_index + 1, high)

    def partition(low, high):
        # Random pivot selection
        pivot_index = random.randint(low, high)
        arr_copy[pivot_index], arr_copy[high] = arr_copy[high], arr_copy[pivot_index]
        pivot = arr_copy[high]

        # Base colors for this partition
        base_colors = ["tab:blue"] * n
        for i in range(low, high + 1):
            base_colors[i] = "red"
        snapshots.append(arr_copy.copy())
        colors_list.append(base_colors.copy())

        i = low - 1
        for j in range(low, high):
            # Highlight current element and pivot
            current_colors = base_colors.copy()
            current_colors[j] = "yellow"
            current_colors[high] = "yellow"

            if arr_copy[j] <= pivot:
                i += 1
                arr_copy[i], arr_copy[j] = arr_copy[j], arr_copy[i]
                # Only save snapshot if a swap happens
                snapshots.append(arr_copy.copy())
                colors_list.append(current_colors.copy())
            else:
                # Save snapshot even without swap for visualization
                snapshots.append(arr_copy.copy())
                colors_list.append(current_colors.copy())

        # Swap pivot into correct position
        arr_copy[i + 1], arr_copy[high] = arr_copy[high], arr_copy[i + 1]

        # Mark pivot as sorted (green)
        final_colors = base_colors.copy()
        final_colors[i + 1] = "green"
        snapshots.append(arr_copy.copy())
        colors_list.append(final_colors.copy())

        return i + 1

    # Start quicksort
    quicksort(0, n - 1)

    # Final snapshot: all green
    snapshots.append(arr_copy.copy())
    colors_list.append(["green"] * n)

    # ---------------- Visualization ----------------
    fig, ax = plt.subplots()
    bars = ax.bar(range(n), arr_copy, color="tab:blue")
    ax.set_title("Quick Sort Visualization")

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
quick_sort_visual(arr, pause_time=0.05)
