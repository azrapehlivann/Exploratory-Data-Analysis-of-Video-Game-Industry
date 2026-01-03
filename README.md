# Video Game Industry Analysis (EDA)

This project performs an exploratory data analysis (EDA) on a video game industry dataset stored in an Excel file (`Video_Games.xlsx`).  
The goal is to investigate how **genre preferences**, **regions**, **multiplayer modes**, **ratings**, **playtime**, and **review scores** relate to **global sales**.

The codebase was originally split across multiple small scripts (different contributors). This repository merges everything into a **single coherent project** with:
- A unified data loading / processing pipeline
- All visualizations in one module
- A single entry point (`main.py`) to reproduce results

---

## Dataset

Expected file: `Video_Games.xlsx`

The dataset is assumed to contain (at minimum) the following columns used by the analysis:
- `Genre`
- `Region`
- `Multiplayer_Mode`
- `Global_Sales`
- `Playtime_Hours`
- `Rating`
- `Critic_Score`
- `User_Score`

Each row represents a video game record (or a game entry).

