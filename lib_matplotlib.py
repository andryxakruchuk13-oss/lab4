import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
def f_matplotlib():
    plt.plot([1, 2, 3], [1, 4, 9])
    plt.savefig("plot.png")
    plt.close()
    print("Matplotlib: графік у plot.png")