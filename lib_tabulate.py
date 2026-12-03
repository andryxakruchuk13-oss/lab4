from tabulate import tabulate
def f_tabulate():
    data = [["Яблуко", 10], ["Груша", 15]]
    print("Tabulate:\n" + tabulate(data, headers=["Фрукт", "К-сть"]))