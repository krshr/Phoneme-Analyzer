import matplotlib.pyplot as plt
from collections import Counter
from matplotlib import rcParams

# Set a Tamil-compatible font
rcParams['font.family'] = 'Latha'  # or 'Noto Sans Tamil'

def char_frequency(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()
    clean_text = ''.join([c for c in text if c.isalpha() or c.isspace()])
    chars = list(clean_text)
    return Counter(chars)

# Load two texts
freq_tamil = char_frequency("tamil.txt")
freq_english = char_frequency("text.txt")

# Plot side-by-side
fig, axs = plt.subplots(1, 2, figsize=(16,6))

axs[0].bar(freq_tamil.keys(), freq_tamil.values(), color="crimson")
axs[0].set_title("Tamil Text")
axs[0].set_xlabel("Character / Phoneme")
axs[0].set_ylabel("Count")

axs[1].bar(freq_english.keys(), freq_english.values(), color="navy")
axs[1].set_title("English Text")
axs[1].set_xlabel("Character / Phoneme")

plt.suptitle("Language Fingerprint Comparison", fontsize=16)
plt.show()
