COVID-19 Data Analysis and Visualization
This project presents an Exploratory Data Analysis (EDA) and visualization of global COVID-19 data using Python, Pandas, and Matplotlib inside a Jupyter Notebook.



# Data Visualization

Visualized the Top 5 Countries by Total Cases (USA, Brazil, India, Russia, South Africa):
Bar Chart: Top 5 Countries by Total Cases

plt.bar(df.head(5)["Country/Region"], df.head(5)["TotalCases"])
plt.title("Top 5 Countries by Total Cases")
plt.xlabel("Country")
plt.ylabel("Total Cases")
plt.tight_layout()
plt.show()

plt.figure(figsize=(10, 5))
plt.plot(df.head(5)["Country/Region"], df.head(5)["TotalCases"], marker="o")
plt.title("Country Wise Total Cases")
plt.xlabel("Country")
plt.ylabel("Total Cases")
plt.show()
