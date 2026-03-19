import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest

def process_file(filename, output_plot, title):
    # Load the prmon data (it is space-separated)
    df = pd.read_csv(filename, sep='\s+')
    
    # We use 'pss' (Proportional Set Size) as our memory metric
    # It's a standard metric for Linux process memory
    X = df[['pss']].values
    
    # Machine Learning: Isolation Forest isolates 'outliers' (anomalies)
    # contamination=0.1 means we expect roughly 10% of data to be anomalous
    model = IsolationForest(contamination=0.1, random_state=42)
    df['anomaly_flag'] = model.fit_predict(X)
    
    # Plotting
    plt.figure(figsize=(10, 6))
    plt.plot(df['wtime'], df['pss'], color='blue', label='Memory (PSS)')
    
    # Mark anomalies in red
    anomalies = df[df['anomaly_flag'] == -1]
    plt.scatter(anomalies['wtime'], anomalies['pss'], color='red', label='Detected Anomaly')
    
    plt.title(title)
    plt.xlabel('Time (s)')
    plt.ylabel('Memory (KB)')
    plt.legend()
    plt.grid(True)
    plt.savefig(output_plot)
    print(f"Analysis complete for {filename}. Plot saved as {output_plot}")

# Run the analysis
process_file('normal.txt', 'plot_normal.png', 'Normal Baseline Process')
process_file('anomaly.txt', 'plot_anomaly.png', 'Process with Injected Memory Spike')
