"""Print the coffee machine's one-liner and save it to /output/entry.txt when possible."""

entry = "Mark, you left Friday's coffee in my pot all weekend, so Monday I'm serving it back first, one slow drip at a time, until you finish what you started."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
