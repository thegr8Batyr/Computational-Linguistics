from tokeniser import Tokeniser
from tokeniser import get_stats
import re
check = Tokeniser()
path = r"C:\Users\Batyrkhan\OneDrive\Рабочий стол\Masters\Computational Linguistics\frequency-based-tokeniser\data.txt"
with open (path) as file:
    text = file.read()

check.train(text)
tokenised = check.tokenise(text)
output = check.tokenise_with_freq_threshold(text, 0.0001, use_unk = False)
print(output[50:100])