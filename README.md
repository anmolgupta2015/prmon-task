

# CERN-HSF GSoC 2026: Automated Software Performance Monitoring
### Warm-up Exercise: Anomaly Detection with `prmon`
**Candidate:** Anmol Gupta


## 1. Project Overview
This repository contains the results of the warm-up exercise for the ATLAS experiment's software performance monitoring task. The goal was to explore process resource monitoring and anomaly detection by analyzing time-series data generated with `prmon`.

## 2. Technical Setup & Installation
The `prmon` tool was built from source on an Ubuntu environment. To ensure all dependencies were met, the following steps were taken:

```bash
# Clone the repository with submodules
git clone --recurse-submodules https://github.com/HSF/prmon.git
cd prmon

# Build the project
mkdir build && cd build
cmake ..
make -j$(nproc)
```

## 3. Data Generation Strategy
I used `prmon` to monitor specific process behaviors to create a comparative dataset:

* **Normal Baseline:** Monitored a steady-state `sleep` process to establish a "noise-free" resource usage baseline.
* **Injected Anomaly:** Used a Python-based memory injector to simulate a **500MB memory spike (PSS)**. The process ran normally for 20 seconds, spiked for 20 seconds, and then released the memory, mimicking a sudden resource-intensive task or a transient leak.

## 4. Anomaly Detection Method
I employed the **Isolation Forest** algorithm (via `scikit-learn`) for identifying anomalies.

**Why Isolation Forest?**
* **Non-Parametric:** It does not assume a Gaussian (normal) distribution, which is ideal for software metrics that often move in discrete "steps."
* **Unsupervised:** It effectively isolates observations that are few and different (outliers) without needing a pre-labeled training set.

## 5. Visualizations & Results
The analysis script (`detect.py`) processes the `prmon` output and generates the following:

* **`plot_normal.png`**: Visualizes the stable baseline of the process.
* **`plot_anomaly.png`**: Displays the memory time-series with the injected spike clearly flagged in **red** as an anomaly.

## 6. Discussion & Trade-offs
* **Suitability:** Isolation Forest was highly effective at flagging the sudden PSS jump. Its ability to handle multi-dimensional data (e.g., monitoring CPU and Memory simultaneously) makes it a strong candidate for ATLAS software monitoring.
* **Trade-offs:** * **Configuration:** The `contamination` parameter needs to be tuned; otherwise, natural initialization spikes might be flagged as false positives.
    * **Resources:** For high-frequency monitoring, the computational overhead of ML models is higher than simple statistical Z-scores.

---
*Note: This task was completed following a brief delay due to a medical emergency (hospitalization for high fever). Thank you for your understanding.*
