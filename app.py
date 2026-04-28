import streamlit as st
import psutil
import time
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="Memory Profiler", layout="centered")

st.title("🧠 Memory Usage Profiler & Leak Detector")

# Get top processes
def get_top_processes(n=5):
    processes = []
    for p in psutil.process_iter(['pid', 'name', 'memory_info']):
        try:
            mem = p.info['memory_info'].rss / (1024 * 1024)
            processes.append((p.info['pid'], p.info['name'], mem))
        except:
            pass

    processes.sort(key=lambda x: x[2], reverse=True)
    return processes[:n]

top = get_top_processes()

st.subheader("🔥 Top Memory Consuming Processes")
for pid, name, mem in top:
    st.write(f"PID: {pid} | {name} | {mem:.2f} MB")

# Select process
process_dict = {f"{name} (PID: {pid})": pid for pid, name, _ in top}
selected = st.selectbox("Select Process to Monitor", list(process_dict.keys()))

pid = process_dict[selected]
process = psutil.Process(pid)
name = selected

st.subheader(f"📊 Tracking: {name} (PID: {pid})")

if st.button("Start Monitoring"):
    usage = []

    for i in range(10):
        mem = process.memory_info().rss / (1024 * 1024)
        usage.append(mem)
        st.write(f"Time {i}: {mem:.2f} MB")
        time.sleep(1)

    # Leak detection
    growth = usage[-1] - usage[0]
    trend = np.polyfit(range(len(usage)), usage, 1)[0]

    st.subheader("🔍 Analysis")
    st.write(f"Total Growth: {growth:.2f} MB")
    st.write(f"Trend Slope: {trend:.2f}")

    if growth > 50 or trend > 1:
        st.error("⚠️ Possible Memory Leak Detected!")
    else:
        st.success("✅ Memory Usage Stable")

    # Plot graph
    fig, ax = plt.subplots()
    ax.plot(usage, marker='o')
    ax.set_title("Memory Usage Over Time")
    ax.set_xlabel("Time")
    ax.set_ylabel("Memory (MB)")
    st.pyplot(fig)