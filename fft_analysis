import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
import os
import glob
import pandas as pd
from scipy.signal import find_peaks

audio_folder = r"D:\fis\ee"
#ee_fl_recordA4.wav
search_path = os.path.join(audio_folder, "*.wav")

wav_files = glob.glob(search_path)

print(f"successfully found {len(wav_files)} wav files")
results_list = []

for single_file_path in wav_files:
    file_name = os.path.basename(single_file_path)
    print(f"processing: {single_file_path}")

    sample_rate, data = wavfile.read(single_file_path)
    if len(data.shape) > 1:
        data = data[:, 0] 
    n = len(data)
    
    #fft
    fft_res = np.fft.fft(data)
    freq = np.fft.fftfreq(n, 1 / sample_rate)
    half_n = n // 2
    
    positive_freq = freq[:half_n]
    
    fft_magnitudes = np.abs(fft_res[:half_n]) * 2 / n

    # find peak
    threshold = np.max(fft_magnitudes) * 0.05

    hz_resolution = sample_rate / n
    min_distance = int(50 / hz_resolution) 
    
    peaks, _ = find_peaks(fft_magnitudes, height=threshold, distance=min_distance)

    peak_freqs = positive_freq[peaks]
    peak_mags = fft_magnitudes[peaks]

    num_peaks_to_save = min(5, len(peak_freqs))
    
    file_info = {
        "File Name": file_name,
        "Sample Rate(Hz)": sample_rate,
        "Total Samples": n,
    }
    
    for i in range(num_peaks_to_save):
        file_info[f"Freq Point {i+1}(Hz)"] = round(peak_freqs[i], 2)
        file_info[f"Magnitude {i+1}"] = round(peak_mags[i], 5)
        
    results_list.append(file_info)

df = pd.DataFrame(results_list)
print(df.to_string(index=False))

output_excel_path = os.path.join(audio_folder, "FFT_Analysis_Results.xlsx")
df.to_excel(output_excel_path, index=False)
print(f"\n Data successfully saved to Excel: {output_excel_path}")
