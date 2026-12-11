## Power BI Executive Dashboard

An interactive 3-page Power BI report built on **500,000 telemetry readings** across **500 network devices** ([Download .pbix](telecom-network-health-dashboard.pbix) | [View PDF Export](telecom-network-health-dashboard.pdf)).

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

