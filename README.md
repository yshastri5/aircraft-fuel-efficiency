# ✈️ Aircraft Fuel Efficiency Analysis (Boeing vs Airbus)

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)]()
[![pandas](https://img.shields.io/badge/pandas-✓-yellow.svg)]()
[![matplotlib](https://img.shields.io/badge/matplotlib-✓-red.svg)]()

---

## 📌 Overview
This project analyzes **aircraft fuel efficiency**, focusing on a comparison between **Boeing** and **Airbus**. Using data sourced from Wikipedia’s aircraft fuel economy tables, the project includes:  
- ✅ Data cleaning & feature engineering  
- 📊 Exploratory data analysis with actionable conclusions  
- 🎨 Professional visualizations comparing manufacturers  
- 🗂️ A clean and structured project layout (notebooks, scripts, reports)  

The analysis bridges **data science skills** with a **real-world aviation challenge**: making air travel more sustainable and efficient.  

---

## 📂 Project Structure
```bash
aircraft-fuel-efficiency/
├── data/                # Dataset
│   └── aircraft_fuel_efficiency_wiki.csv
├── notebooks/           # Jupyter notebooks
│   └── 01_fuel_efficiency.ipynb
├── reports/             # Final written reports
│   └── final_report.md
├── src/                 # Reusable scripts
│   ├── data_cleaning.py
│   └── visualizations.py
└── README.md            # Project overview (this file)


 Installation & Setup

# Clone the repository
git clone https://github.com/your-username/aircraft-fuel-efficiency.git
cd aircraft-fuel-efficiency

# (You can also create a virtual environment)
pip install -r requirements.txt

Requirements:
Python 3.10+ (for this project I used on 3.12.7)
pandas
matplotlib
jupyter


📊 Results & Insights
- Raw efficiency favors small aircraft → Regional planes (e.g., Pilatus PC-12) dominate in raw fuel burn but this is misleading for 
large-scale commercial aviation.

- Airbus shows better raw averages → On a per-kilometer basis, Airbus aircraft tend to be more fuel-efficient than Boeing, especially in narrow-body categories.

- Bigger planes = better per-seat efficiency → Larger jets benefit from economies of scale, reducing fuel consumption per seat.

- Boeing closes the gap with per-seat normalization → When normalized per seat per 1000 km, Boeing widebodies (e.g., 787 Dreamliner) 
show strong long-haul efficiency.

📈 Example Visualizations
✈️ Boeing vs Airbus ( Raw Fuel Burn)

🏆 Top 10 Most Efficient Aircraft ( Per Seat Basis)
(Visualizations available in the notebooks and reports.)

💡 Reflection
Through this project I practiced and demonstrated:
🔹 Data cleaning & transformation with pandas
🔹 Exploratory analysis leading to actionable insights
🔹 Visualization with matplotlib ( polished, annotated charts)
🔹 Professional project structuring for GitHub/Kaggle

This project also connected my passion for data science with aviation sustainability, aligning with my long-term interests in technology and aerospace.

🚀 Future Work
Extend dataset with CO₂ emissions estimates

Compare efficiency across decades ( older vs newer aircraft)

Explore fuel innovations ( biofuels, hydrogen, hybrid-electric)

Add interactive dashboards with Plotly or Streamlit

📜 License
This project is released under the MIT License. Feel free to use, adapt, and share with attribution.