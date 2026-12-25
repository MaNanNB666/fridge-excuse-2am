LINE = 'I hid nothing; you ate the last cheese at midnight and blamed the light.'

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
