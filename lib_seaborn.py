import matplotlib
matplotlib.use("Agg")
import seaborn as sns
import matplotlib.pyplot as plt
def f_seaborn():
    sns.barplot(x=[1, 2, 3], y=[3, 2, 1])
    plt.savefig("sns.png")
    plt.close()
    print("Seaborn: графік у sns.png")