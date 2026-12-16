<a href="https://github.com/a4ahad/telecom-telemetry-pipeline/actions/workflows/ci.yml"><img src="https://github.com/a4ahad/telecom-telemetry-pipeline/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>

<p>
  <img src="https://img.shields.io/badge/python-3.12-blue" alt="Python Version" />
  <img src="https://img.shields.io/badge/Apache_Spark-v3.5+-orange?logo=apachespark" alt="Apache Spark" />
  <img src="https://img.shields.io/badge/Power_BI-Desktop-F2C811?logo=powerbi&logoColor=black" alt="Power BI" />
  <img src="https://img.shields.io/badge/Architecture-Medallion_Lakehouse-cyan" alt="Data Architecture" />
  <img src="https://img.shields.io/badge/Docker-Supported-blue?logo=docker" alt="Docker Supported" />
</p>

<img src="https://raw.githubusercontent.com/a4ahad/telecom-telemetry-pipeline/main/picture/Fleet%20Profiling.png" alt="Fleet Profiling" width="100%" />
<img src="https://raw.githubusercontent.com/a4ahad/telecom-telemetry-pipeline/main/picture/StreamlitAppUI.png" alt="Streamlit App UI" width="100%" />
<img src="https://raw.githubusercontent.com/a4ahad/telecom-telemetry-pipeline/main/picture/StreamlitAppUI2.png" alt="Streamlit App UI 2" width="100%" />
<img src="https://raw.githubusercontent.com/a4ahad/telecom-telemetry-pipeline/main/picture/qStreamlitAppUI.png" alt="Streamlit App UI 3" width="100%" />


# ⚡ Telecom Telemetry Ingestion Pipeline & NOC Dashboard

An enterprise-grade, end-to-end data engineering and BI platform that ingests, transforms, profiles, and serves massive streams of cellular and network device telemetry. Built using a **Medallion Lakehouse Architecture**, this system processes over 500,000 concurrent network logs in under a minute using localized multi-threaded Apache Spark workers, exposing the resulting gold-layer metrics through both a live **Streamlit NOC app** and a 3-page **Power BI Executive Dashboard**.

---

## 📊 Power BI Executive Dashboard

An interactive 3-page Power BI report built on **500,000 telemetry readings** across **500 network devices** ([Download .pbix](powerbi/telecom-network-health-dashboard.pbix) | [View PDF Export](powerbi/telecom-network-health-dashboard.pdf)).

### Key Finding: Alert Label Audit
* **87.8% of high-risk readings were mislabelled `OK`** (only 21 high-risk events were flagged `CRITICAL`).
* Average signal (`-75.00 dBm`), latency (`30.03 ms`), and packet loss (`0.12%`) are nearly identical across `OK`, `WARNING`, and `CRITICAL`.
* **Recommendation:** Replace legacy status-code alerts with direct thresholds on signal strength (`< -85 dBm`) and packet loss.

### Interactive Demos

#### 1. Network Health Overview
<img src="https://raw.githubusercontent.com/a4ahad/telecom-telemetry-pipeline/main/powerbi/Overview_demo.gif" alt="Network Health Overview" width="100%" />

#### 2. Device Drill-Down
<img src="https://raw.githubusercontent.com/a4ahad/telecom-telemetry-pipeline/main/powerbi/DeviceDrill_demo.gif" alt="Device Drill-Down" width="100%" />

#### 3. Data Quality Check
<img src="https://raw.githubusercontent.com/a4ahad/telecom-telemetry-pipeline/main/powerbi/DataQuality_demo.gif" alt="Data Quality Check" width="100%" />

---

## 🏗️ Architecture Overview

The platform implements a structured data lakehouse methodology to optimize storage footprint, preserve data lineage, and enforce strict analytical performance boundaries:

1. **Bronze Layer (Raw Ingestion):** Ingests volatile network performance logs containing raw hardware measurements (Signal strength in dBm, latency, and packet drops).
2. **Silver Layer (Cleanse & Enrich):** Leverages PySpark to drop corrupted payloads, cast schema typing, and compute high-risk alert flags. Data is persisted to disk using columnar **Apache Parquet**, dynamically partitioned by `status_code` to allow downstream engines to leverage **partition pruning**.
3. **Gold Layer (Business Aggregates):** Computes rolling fleet matrices, mapping hardware health profiles, maximum packet loss boundaries, and average operational latencies per asset.
4. **Serving Layer (Interactive Dashboards):** A responsive **Streamlit + Plotly** web application and a 3-page **Power BI (DAX)** executive report backed by the Gold storage layer for instantaneous network diagnostic profiling and alert-quality auditing.

---

## 🛠️ Tech Stack & Frameworks

* **Data Processing Core:** Apache Spark (PySpark v3.5+)
* **Distributed Storage Blueprint:** Apache Parquet (Columnar, Partitioned)
* **Executive BI Dashboard:** Power BI Desktop (DAX)
* **Serving Layer Frontend:** Streamlit
* **Interactive Visualization:** Plotly Express
* **Compute Environment:** Python 3.12.2 / Java JDK 21 (LTS) Baseline

---

## 🚀 Performance Metrics & Optimization Inversions

* **High Throughput:** Processes and restructures **500,000 complex telemetry records in ~51 seconds** utilizing local thread allocations (`local[*]`).
* **Storage Footprint Reduction:** Transitioning from row-oriented raw storage to columnar Parquet achieved massive compression benefits alongside lightning-fast schema discovery.
* **Catalyst Optimization Proofing:** Built-in Spark SQL views validate structural data constraints before analytical runs, utilizing partition pruning to bypass redundant directories (e.g., completely skipping `status_code=OK` when targeting critical platform failures).

---

## 📂 Repository Blueprint

```text
telecom-telemetry-pipeline/
├── data/
│   ├── raw/                     # Incoming telemetry source streams (.csv)
│   └── processed/               # Compressed Parquet storage tables
│       ├── detailed_telemetry/  # Silver layer partitioned by status_code
│       └── device_profiles/     # Gold layer hardware asset aggregates
├── powerbi/
│   ├── telecom-network-health-dashboard.pbix  # Interactive Power BI report
│   ├── telecom-network-health-dashboard.pdf   # Static 3-page PDF export
│   ├── Overview_demo.gif                      # Page 1 walkthrough
│   ├── DeviceDrill_demo.gif                   # Page 2 slicer drill-down
│   └── DataQuality_demo.gif                   # Page 3 alert audit
├── src/
│   ├── process_telemetry.py     # Core PySpark ETL pipeline routine
│   └── query_lakehouse.py       # Analytical Spark SQL query validation script
├── app.py                       # Streamlit NOC Interactive UI
├── requirements.txt             # Package dependency manifest
├── .gitignore                   # System environment and data isolation boundaries
└── README.md                    # System documentation
```

## ⚙️ Execution & Deployment Guide

### 1. Prerequisites & Environment Setup
This platform targets a stable Java 21 Long-Term Support (LTS) environment to avoid reflection mapping warnings common in modern vector-incubating runtimes.

```bash
# Explicitly point environment mapping to Java 21 LTS
export JAVA_HOME=$(/usr/libexec/java_home -v 21)

# Clear legacy option overlays to ensure a stable cluster spin-up
unset JDK_JAVA_OPTIONS

# Initialize and source virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Run the Ingestion Pipeline (ETL)
Execute the core PySpark engine to transform raw streams into the partitioned storage layers:

```bash
python3 src/process_telemetry.py
```

### 3. Run Lakehouse SQL Queries
Query the Silver and Gold storage layers directly via the localized Spark SQL compilation engine:

```bash
python3 src/query_lakehouse.py
```

### 4. Launch the NOC Operations Dashboard
Spin up the presentation layer to interactively filter and monitor device fleet health metrics in real-time:

```bash
streamlit run app.py
```
