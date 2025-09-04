# Aircraft Fuel Efficiency Analysis (Boeing vs Airbus)

## Overview
This project analyzes aircraft fuel economy with a focus on **Boeing vs Airbus**.  
The dataset was sourced from [Wikipedia: Fuel economy in aircraft](https://en.wikipedia.org/wiki/Fuel_economy_in_aircraft) and cleaned using Python.  
The goal is to understand fuel efficiency patterns across aircraft models and highlight Boeing’s performance relative to Airbus.  

---

## Data & Cleaning
- **Raw data** contained fuel burn (kg/km), fuel per seat (L/100 km), and seating capacity.  
- **Cleaning steps included:**
  - Extracting numeric values from text (e.g., “3.1 L/100 km per seat”).  
  - Creating a derived metric:  
    \[
    \text{Fuel Burn per Seat per 1000 km} = \frac{\text{Fuel Burn (kg/km)} \times 1000}{\text{Seats}}
    \]
  - Dropping missing values for consistency.  

This resulted in a structured dataset ready for analysis.

---

## Key Findings
1. **Raw fuel burn favors small planes**  
   Regional aircraft (e.g., Pilatus PC-12, Embraer Brasilia) dominate efficiency rankings, but this metric doesn’t reflect commercial aviation scale.  

2. **Airbus outperforms Boeing in raw averages**  
   On a simple fuel-burn-per-km basis, Airbus aircraft show lower averages.  

3. **Seat capacity drives per-passenger efficiency**  
   Larger planes tend to use less fuel per seat, showing economies of scale.  

4. **Boeing closes the gap on a per-seat basis**  
   When normalizing for passenger capacity, Boeing’s widebody jets (notably the 787 Dreamliner) emerge as highly competitive in long-haul efficiency.  

---

## Visual Highlights
- **Boeing vs Airbus (Raw Fuel Burn):** Airbus slightly ahead.  
- **Boeing vs Airbus (Per-Seat Efficiency):** Boeing closes the gap and competes strongly.  
- **Top 10 Efficient Aircraft:** Boeing models appear among the best when considering per-passenger metrics.  

---

## Final Insights
Fuel efficiency is a critical driver of both **sustainability** and **economic performance** in aviation.  
While Airbus shows stronger raw averages, Boeing’s innovations in widebody aircraft design highlight its strengths in **per-passenger efficiency**, a key measure for global aviation sustainability.  

---

## Skills Demonstrated
- Data cleaning & transformation with **pandas**  
- Exploratory analysis & visualization with **matplotlib**  
- Modular project structure (`src/`, `notebooks/`, `reports/`)  
- Connecting **data science skills** to a real-world aerospace challenge  

---

### Reflection
This project reflects my passion for **data science applied to aerospace**.  
It not only strengthened my technical skills but also connected directly to Boeing’s mission of advancing fuel-efficient aviation technologies.
