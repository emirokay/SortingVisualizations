import numpy as np
import matplotlib.pyplot as plt

def bubble_sort_visual(arr, pause_time=0.5):
    n = len(arr)
    arr_copy = list(arr)  # working copy
    snapshots = []
    colors_list = []

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            # Highlight the two elements being compared
            current_colors = ["tab:blue"] * n
            current_colors[j] = "yellow"
            current_colors[j + 1] = "yellow"
            for k in range(n - i, n):  # Mark sorted part
                current_colors[k] = "green"

            snapshots.append(arr_copy.copy())
            colors_list.append(current_colors.copy())

            if arr_copy[j] > arr_copy[j + 1]:
                arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]
                swapped = True

                # Snapshot after swap
                swap_colors = current_colors.copy()
                swap_colors[j] = "red"
                swap_colors[j + 1] = "red"
                snapshots.append(arr_copy.copy())
                colors_list.append(swap_colors.copy())

        # If no swaps occurred, array is sorted
        if not swapped:
            break

    # Final snapshot: all green
    snapshots.append(arr_copy.copy())
    colors_list.append(["green"] * n)

    # ---------------- Visualization ----------------
    fig, ax = plt.subplots()
    bars = ax.bar(range(n), arr_copy, color="tab:blue")
    ax.set_title("Bubble Sort Visualization")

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
bubble_sort_visual(arr, pause_time=0.05)
