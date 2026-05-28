import wave
import pyaudio
import time


FILENAME = "ee_p_recordB5.wav"  #file name
DURATION = 5                    #duration (s)
RATE = 44100                    #sample rate
CHUNK = 1024                    

#count down
for i in range(3, 0, -1):
    print(f"starting in {i} seconds...", end="\r")
    time.sleep(1)
    
p = pyaudio.PyAudio()
stream = p.open(format=pyaudio.paInt16, 
                channels=2, 
                rate=RATE, 
                input=True, 
                frames_per_buffer=CHUNK)

frames = []
print("start recording")

total_cycles = int(RATE / CHUNK * DURATION)

for i in range(total_cycles):
    data = stream.read(CHUNK)   
    frames.append(data)        
    if i % 40 == 0: 
        print("recording...")

print("recording ended. saving...")

stream.stop_stream()
stream.close()
p.terminate()

wf = wave.open(FILENAME, 'wb')
wf.setnchannels(2)
wf.setsampwidth(p.get_sample_size(pyaudio.paInt16))
wf.setframerate(RATE)
wf.writeframes(b''.join(frames))
wf.close()

print(f"file saved as: {FILENAME}")
