import multiprocessing
import subprocess
import re
import time
import signal
import sys

# Target beban CPU per core (0.30 = 30%)
TARGET_LOAD = 0.30
# Siklus PWM beban dalam detik (100 ms)
PERIOD = 0.1  

def cpu_worker(stop_event):
    """Membebani 1 core CPU sebesar TARGET_LOAD menggunakan siklus busy/sleep."""
    busy_time = PERIOD * TARGET_LOAD
    idle_time = PERIOD * (1.0 - TARGET_LOAD)
    
    while not stop_event.is_set():
        start = time.perf_counter()
        # Fase sibuk (komputasi matematika)
        while (time.perf_counter() - start) < busy_time:
            _ = 12345.6789 ** 0.5
        # Fase istirahat
        time.sleep(idle_time)

def read_pi5_metrics():
    """Membaca total daya internal (W), tegangan input, dan suhu SoC."""
    # Baca daya PMIC
    adc_out = subprocess.check_output(["vcgencmd", "pmic_read_adc"]).decode("utf-8")
    currents, volts = {}, {}
    for line in adc_out.splitlines():
        match = re.search(r"(\w+)_([AV])\s+(?:current|volt)\(\d+\)=([\d\.]+)", line)
        if match:
            name, unit, val = match.groups()
            if unit == "A":
                currents[name] = float(val)
            elif unit == "V":
                volts[name] = float(val)

    total_watt = sum(currents[k] * volts[k] for k in currents if k in volts)
    ext5v = volts.get("EXT5V", 0.0)

    # Baca suhu CPU
    temp_out = subprocess.check_output(["vcgencmd", "measure_temp"]).decode("utf-8")
    temp = temp_out.strip().replace("temp=", "")

    return total_watt, ext5v, temp

if __name__ == "__main__":
    num_cores = multiprocessing.cpu_count()  # 4 core pada Pi 5
    stop_event = multiprocessing.Event()
    workers = []

    def cleanup(sig, frame):
        print("\nMenghentikan stress test...")
        stop_event.set()
        for w in workers:
            w.join()
        sys.exit(0)

    signal.signal(signal.SIGINT, cleanup)

    print(f"Memulai stress test ~{int(TARGET_LOAD*100)}% pada {num_cores} core CPU...")
    print("Tekan Ctrl+C untuk berhenti.\n")

    for _ in range(num_cores):
        p = multiprocessing.Process(target=cpu_worker, args=(stop_event,))
        p.start()
        workers.append(p)

    # Monitoring tiap detik
    try:
        while True:
            watt, v_in, temp = read_pi5_metrics()
            # Estimasi kasar daya di port USB-C (~15% overhead PMIC)
            est_usbc = watt * 1.15
            print(f"Internal: {watt:.2f} W | Est. USB-C: ~{est_usbc:.2f} W | Input: {v_in:.3f} V | Suhu: {temp}")
            time.sleep(1)
    except KeyboardInterrupt:
        cleanup(None, None)