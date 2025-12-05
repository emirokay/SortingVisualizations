import numpy as np
import matplotlib.pyplot as plt

def insertion_sort_visual(arr, pause_time=0.5):
    n = len(arr)
    arr_copy = list(arr)  # working copy
    snapshots = []
    colors_list = []

    for i in range(1, n):
        key = arr_copy[i]
        j = i - 1

        # Highlight the key element
        current_colors = ["green" if k < i else "tab:blue" for k in range(n)]
        current_colors[i] = "red"  # Key element
        snapshots.append(arr_copy.copy())
        colors_list.append(current_colors.copy())

        # Shift elements of arr_copy[0..i-1] that are greater than key
        while j >= 0 and arr_copy[j] > key:
            arr_copy[j + 1] = arr_copy[j]

            # Snapshot for each shift
            shift_colors = ["green" if k < i else "tab:blue" for k in range(n)]
            shift_colors[j] = "yellow"       # element being compared
            shift_colors[j + 1] = "red"      # position key will move to
            snapshots.append(arr_copy.copy())
            colors_list.append(shift_colors.copy())

            j -= 1

        arr_copy[j + 1] = key

        # Snapshot after inserting key
        insert_colors = ["green" if k <= i else "tab:blue" for k in range(n)]
        insert_colors[j + 1] = "red"  # newly inserted element
        snapshots.append(arr_copy.copy())
        colors_list.append(insert_colors.copy())

    # Final snapshot: all green
    snapshots.append(arr_copy.copy())
    colors_list.append(["green"] * n)

    # ---------------- Visualization ----------------
    fig, ax = plt.subplots()
    bars = ax.bar(range(n), arr_copy, color="tab:blue")
    ax.set_title("Insertion Sort Visualization")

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
insertion_sort_visual(arr, pause_time=0.05)
