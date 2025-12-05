import matplotlib.pyplot as plt
import numpy as np
import time

def merge_sort_visual(arr, pause_time=0.05):
    snapshots = []
    colors_list = []

    def recursive_sort(sub_arr, start_idx):
        if len(sub_arr) <= 1:
            return sub_arr

        mid = len(sub_arr) // 2
        left = recursive_sort(sub_arr[:mid], start_idx)
        right = recursive_sort(sub_arr[mid:], start_idx + mid)

        merged = []
        i = j = 0
        while i < len(left) or j < len(right):
            current_colors = ["tab:blue"] * len(arr)
            for idx in range(start_idx, start_idx + len(sub_arr)):
                current_colors[idx] = "red"  # Current merging section

            if i < len(left) and (j >= len(right) or left[i] <= right[j]):
                merged.append(left[i])
                arr[start_idx + i + j] = left[i]
                current_colors[start_idx + i + j] = "yellow"  # Element being merged
                i += 1
            else:
                merged.append(right[j])
                arr[start_idx + i + j] = right[j]
                current_colors[start_idx + i + j] = "yellow"
                j += 1

            snapshots.append(arr.copy())
            colors_list.append(current_colors.copy())

        # Mark merged section as green
        final_colors = ["tab:blue"] * len(arr)
        for idx in range(start_idx, start_idx + len(sub_arr)):
            final_colors[idx] = "green"
        snapshots.append(arr.copy())
        colors_list.append(final_colors.copy())

        return merged

    recursive_sort(list(arr), 0)

    # ---------------- Visualization using plt.pause ----------------
    fig, ax = plt.subplots()
    bars = ax.bar(range(len(arr)), snapshots[0], color=colors_list[0])
    ax.set_title("Merge Sort Visualization")

    for snapshot, color in zip(snapshots, colors_list):
        for bar, h, c in zip(bars, snapshot, color):
            bar.set_height(h)
            bar.set_color(c)
        plt.pause(pause_time)  # Adjust speed here (seconds)
        plt.draw()

    plt.show()

# ---------------- Example usage ----------------
arr = np.arange(1, 51)
np.random.shuffle(arr)
merge_sort_visual(arr, pause_time=0.05)  # change pause_time to speed up or slow down
