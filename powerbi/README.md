## Power BI Executive Dashboard

An interactive 3-page Power BI report built on **500,000 telemetry readings** across **500 network devices** ([Download .pbix](powerbi/telecom-network-health-dashboard.pbix) | [View PDF Export](powerbi/telecom-network-health-dashboard.pdf)).

### Key Finding: Alert Label Audit
* **87.8% of high-risk readings were mislabelled `OK`** (only 21 high-risk events were flagged `CRITICAL`).
* Average signal (`-75.00 dBm`), latency (`30.03 ms`), and packet loss (`0.12%`) are nearly identical across `OK`, `WARNING`, and `CRITICAL`.
* **Recommendation:** Replace legacy status-code alerts with direct thresholds on signal strength (`< -85 dBm`) and packet loss.

### Interactive Demos

#### 1. Network Health Overview
[powerbi/Overview_demo.gif]

#### 2. Device Drill-Down
[powerbi/DeviceDrill_demo.gif]

#### 3. Data Quality Check
[powerbi/DataQuality_demo.gif]
