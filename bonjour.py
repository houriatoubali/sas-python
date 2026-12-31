print("Bonjour SAS")
import pandas as pd
import matplotlib.pyplot as plt

notes = pd.read_csv("notes.csv")
print(notes)
print("Moyenne :", notes["minutes"].mean())
notes.plot(x="jour", y="minutes", kind="bar")
plt.show()