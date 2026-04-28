import psutil
import time
import matplotlib.pyplot as plt

pid = int(input("Enter PID of process: "))
process = psutil.Process(pid)

usage = []

print("Tracking memory...")

for i in range(10):
    mem = process.memory_info().rss / (1024 * 1024)
    usage.append(mem)
    print(f"Time {i}: {mem:.2f} MB")
    time.sleep(1)

# Leak detection
increasing = all(usage[i] < usage[i+1] for i in range(len(usage)-1))

if increasing:
    print("⚠️ Possible Memory Leak Detected!")
else:
    print("✅ Memory usage looks stable")

# Graph
plt.plot(usage)
plt.title("Memory Usage Over Time")
plt.xlabel("Time")
plt.ylabel("Memory (MB)")
plt.show()