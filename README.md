# 🎯 General

## 🔍 Overview

This repository provides a comprehensive data analysis framework for <br>
investigating MRI scanner energy consumption and operational efficiency. <br>
The main focus is the analysis of MRI scanner usage patterns, energy demand, <br>
power consumption, and relationships between scanning parameters.

The analysis uses preprocessed MRI scanner and energy data to investigate <br>
temporal usage patterns, scanner occupancy, energy consumption across different <br>
operating modes, and relationships between scan duration, power, and energy consumption.

### 🚀 **Research Impact**

The data-driven analysis provides insights into MRI scanner utilization and <br>
energy consumption patterns. The results help identify energy-intensive <br>
operating conditions, understand differences between scanners, and assess <br>
opportunities for improving MRI energy efficiency.

The generated analyses and visualizations support the *MRI general sustainability* <br>
and can contribute to sequence optimization, workflow management, and standardized <br>
energy-efficiency benchmarking.

### 🔬 **Methodological Approach**

- **🧲 MRI Usage & Operational Insights**: Analyze temporal scanner usage <br>
  patterns, examination and measurement frequencies, scanner occupancy, and <br>
  operational characteristics.
- **⚡ Energy Consumption Analysis**: Investigate average and temporal energy <br>
  consumption across different scanner operating modes (EcoPower, Idle, Scan) <br>
  and their contribution to total energy demand.
- **🔗 Parameter Relations**: Explore co-occurrence and correlations between <br>
  scanning parameters and examine relationships between scan duration, power, <br>
  and energy consumption.
- **📊 Statistical Analysis & Visualization**: Generate statistical summaries, <br>
  interactive plots, and heatmaps to identify patterns and relationships in MRI <br>
  scanner operation and energy consumption.

## 🔄 Workflow

- This section provides a general overview of the files to execute and the <br>
  recommended order of operations.

1. **📂 Raw Data**
   - The raw data is not included in this repository and must be obtained separately.

2. **🔧 Preprocessing**
   - ⚡ **Determine power thresholds** for scanner modes (scanning, idle, and ecopowermode):
     - 📝 Run:  
       `MRI_general_sustainability/Data preprocessing/Determine power threshold_opt/Determine_power_threshold.ipynb`
     - ✍️ Manually define the boundaries based on the measured power output.
     - 💾 Create a CSV file named `powerboundries_scanner_mapping.csv` and save it in:  
       `MRI_general_sustainability/Data storage Siemens/MRI data/powerboundries_scanner_mapping.csv`
   - 🐍 **Main preprocessing:**
     - Run the Python script: `MRI_general_sustainability/Data preprocessing/Data preprocessing_opt/data_preprocessing.py`
   - 💾 **Output:** Preprocessed datasets will be saved in: `MRI_general_sustainability/saved_datasets/preprocessing`

3. **📊 Run the MRI General Sustainability Analysis**
   - ⚠️ Before running the analysis, make sure that the preprocessing steps <br>
     in `MRI_general_sustainability/Data preprocessing/Data preprocessing_opt` have been completed.
   - 📓 Run the following Jupyter Notebook to perform the general MRI energy <br>
     analysis and generate the plots for the publication:  
     `MRI_general_sustainability/MRI_general_sustainability.ipynb`
   - The notebook covers:
     - 🧲 MRI scanner specifications and technical characteristics.
     - 📅 MRI usage patterns and operational insights.
     - ⚙️ Scanner occupancy and utilization.
     - ⚡ Energy consumption across scanner operating modes.
     - 🔗 Relationships and correlations between scanning parameters.
   - 📈 **Output:** Statistical analyses, tables, and visualizations for the <br>
                    *General Energy Paper*.

## 📄 License
This project is licensed under the Creative Commons <br>
Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0).

See the `LICENSE` file for license rights and limitations.# MRI_general_sustainability
