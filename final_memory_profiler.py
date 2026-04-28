import psutil
import time
import matplotlib.pyplot as plt
import numpy as np

# Step 1: Get Top Memory Processes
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

# Step 2: Display Top Processes
top = get_top_processes()

print("\n🔥 Top Memory Consuming Processes:")
for pid, name, mem in top:
    print(f"PID: {pid} | {name} | {mem:.2f} MB")

# Step 3: Select Process Automatically (Top 1)
pid, name, _ = top[0]
process = psutil.Process(pid)

print(f"\n📊 Tracking Process: {name} (PID: {pid})")

# Step 4: Track Memory Over Time
usage = []

for i in range(10):
    mem = process.memory_info().rss / (1024 * 1024)
    usage.append(mem)
    print(f"Time {i}: {mem:.2f} MB")
    time.sleep(1)

# Step 5: Leak Detection (Advanced)
def detect_leak(data):
    growth = data[-1] - data[0]
    trend = np.polyfit(range(len(data)), data, 1)[0]

    print("\n🔍 Analysis:")
    print(f"Total Growth: {growth:.2f} MB")
    print(f"Trend Slope: {trend:.2f}")

    if growth > 50 or trend > 1:
        print("⚠️ Possible Memory Leak Detected!")
    else:
        print("✅ Memory Usage Stable")

detect_leak(usage)

# Step 6: Plot Graph
plt.plot(usage, marker='o')
plt.title(f"Memory Usage: {name}")
plt.xlabel("Time (seconds)")
plt.ylabel("Memory (MB)")
plt.grid()
plt.show()
