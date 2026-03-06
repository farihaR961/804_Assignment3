import os
import pandas as pd
import plotly.express as px


os.makedirs("outputs", exist_ok=True)

DATA_PATH = "data/collision_report.csv"

# Loading dataset
df = pd.read_csv(DATA_PATH)

print("Dataset Loaded Successfully")
print("Total Rows:", len(df))
print("Columns:", list(df.columns))

# Saving first 10 rows
df.head(10).to_csv("outputs/first10.csv", index=False)

year_col = "Collision Report Year"
value_col = "Sum of Injuries and Fatalities"
severity_col = "Injury Severity"
gender_col = "Injury Gender"


df[value_col] = pd.to_numeric(df[value_col], errors="coerce")


# Visualization 1-LINE chart
# Total injuries+fatalities over years
yearly_sum = (
    df.dropna(subset=[year_col, value_col])
      .groupby(year_col, as_index=False)[value_col]
      .sum()
      .sort_values(year_col)
)

fig1 = px.line(
    yearly_sum,
    x=year_col,
    y=value_col,
    markers=True,
    title="Total Injuries + Fatalities Over Years",
    hover_data={year_col: True, value_col: True}
)
fig1.write_html("outputs/chart1_line_yearly_total.html")
fig1.write_image("outputs/chart1_line_yearly_total.png")

# Visualization 2-BAR chart
# Total injuries+fatalities by Injury Severity
severity_sum = (
    df.dropna(subset=[severity_col, value_col])
      .groupby(severity_col, as_index=False)[value_col]
      .sum()
      .sort_values(value_col, ascending=False)
)

fig2 = px.bar(
    severity_sum,
    x=severity_col,
    y=value_col,
    title="Total Injuries + Fatalities by Injury Severity",
    hover_data={severity_col: True, value_col: True}
)
fig2.write_html("outputs/chart2_bar_severity_total.html")
fig2.write_image("outputs/chart2_bar_severity_total.png")

print("Done. outputs/ folder.")