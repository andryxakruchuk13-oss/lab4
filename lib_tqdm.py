from tqdm import tqdm
import time
def f_tqdm():
    for i in tqdm(range(10), desc="Tqdm"):
        time.sleep(0.05)