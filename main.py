from lib_requests import f_requests
from lib_numpy import f_numpy
from lib_pandas import f_pandas
from lib_matplotlib import f_matplotlib
from lib_seaborn import f_seaborn
from lib_colorama import f_colorama
from lib_tabulate import f_tabulate
from lib_tqdm import f_tqdm
from lib_pyfiglet import f_pyfiglet
from lib_dotenv import f_dotenv
from builtin_os import f_os
from builtin_datetime import f_datetime
from builtin_math import f_math
from builtin_random import f_random
from builtin_json import f_json

print("=== ВБУДОВАНІ ===")
f_os(); f_datetime(); f_math(); f_random(); f_json()

print("\n=== СТОРОННІ ===")
f_requests(); f_numpy(); f_pandas(); f_matplotlib(); f_seaborn()
f_colorama(); f_tabulate(); f_tqdm(); f_pyfiglet(); f_dotenv()

print("\n=== ГОТОВО ===")