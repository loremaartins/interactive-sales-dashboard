# 📊 Interactive Sales Dashboard

An interactive data visualization web application built with **Python**, **Streamlit**, **Pandas**, and **Plotly**. This dashboard allows users to explore sales performance across different regions and product categories through dynamic filters and responsive charts.

![Python](https://shields.io)
![Streamlit](https://shields.io)
![Pandas](https://shields.io)
![Plotly](https://shields.io)

## ✨ Features

* **Dynamic Filtering:** Filter sales data in real time by **Region** and **Product Category** using the sidebar.
* **Key Performance Indicators (KPIs):** Instant calculation of Total Revenue, Total Units Sold, and Average Order Value.
* **Interactive Visualizations:**
  * Bar chart comparing revenue across product categories.
  * Donut chart showing revenue share by region.
  * Line chart tracking monthly revenue trends.
* **Raw Data Explorer:** Expandable table view to inspect the underlying filtered dataset.

## 📁 Project Structure

```text
interactive-sales-dashboard/
├── app.py              # Main Streamlit application and visualization logic
├── sales_data.csv      # Sample sales dataset
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd interactive-sales-dashboard
   ```

2. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit app:**
   ```bash
   streamlit run app.py
   ```

## 🛠️ Technologies Used

* **Python** – Core programming language
* **Streamlit** – Web framework for data apps
* **Pandas** – Data manipulation and aggregation
* **Plotly Express** – Interactive charting library
