# Template Demo
**Author:** Hirotaka Iwaki  
**Last updated:** August 11, 2025

This repository is based on the [Small Analysis Project Template](https://github.com/MJFF-ResearchCommunity/small-analysis-project-template) and **demonstrates how to use it**.  
It process Fox DEN height/weight data and **visualizes them as a scatter plot**.

---

## Prerequisites
This project uses data from the [Fox DEN](https://foxden.michaeljfox.org/insight/explore/insight.jsp) platform (Michael J. Fox Foundation for Parkinson’s Research).

Please download the **November 2024 Monthly Data Cut**:
- Navigate to **Fox DEN → Monthly Data Cuts**
- Select **November 2024 Data Cut** ([DOI](https://doi.org/10.25549/bxya-6133))
- Download and unzip the dataset

---

## Instructions

1. **Clone this repository**
   ```bash
   git clone https://github.com/hirotaka-i/template-demo.git
   cd template-demo
   ```

2. **Create a `data` directory**
   ```bash
   mkdir -p data
   ```

3. **Place the downloaded Fox DEN data into `data/`**
   - Unzip the Monthly Data Cut you downloaded
   - Ensure the extracted folder sits **directly** under `data/`

4. **Run the analysis**
   ```bash
   python code/height_vs_weight.py
   ```
   This generates a visualized report (PNG) in the `report/` folder.

---

## Workflow diagram
```mermaid
flowchart LR
    A([About.csv]):::data --> B([height_vs_weight.py]):::code --> C([height_vs_weight.png]):::output

    classDef data fill:#f4cccc,stroke:#cc0000,stroke-width:2px,color:#000;
    classDef code fill:#c9daf8,stroke:#1155cc,stroke-width:2px,color:#000;
    classDef output fill:#d9ead3,stroke:#38761d,stroke-width:2px,color:#000;
```

**Color legend**
- <span style="background-color:#f4cccc; padding:2px 6px; border:1px solid #cc0000;">Red/Pink</span> = **Input data file** (e.g., `About.csv`)
- <span style="background-color:#c9daf8; padding:2px 6px; border:1px solid #1155cc;">Blue</span> = **Analysis script** (e.g., `height_vs_weight.py`)
- <span style="background-color:#d9ead3; padding:2px 6px; border:1px solid #38761d;">Green</span> = **Output file** (e.g., `height_vs_weight.png`)

---

## Code
**`code/height_vs_weight.py`**
- Loads height and weight from `data/About.csv`
- Produces a scatter plot
- Saves to `report/height_vs_weight.png`

