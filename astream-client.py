import sounddevice as sd
import numpy as np
import socket

# Configuration parameters
SAMPLE_RATE = 44100  # samples per second (Hz)
CHANNELS = 1  # Mono audio
BLOCK_SIZE = 1024  # Number of frames per block (chunk size)

UDP_IP = "127.0.0.1"  # IP address to send audio data
UDP_PORT = 5005       # Port to send audio data

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))

# Create an output stream for playing received audio
stream = sd.OutputStream(samplerate=SAMPLE_RATE, channels=CHANNELS, dtype=np.int16, blocksize=BLOCK_SIZE)
stream.start()

print(f"Listening for audio on {UDP_IP}:{UDP_PORT}...")

try:
    while True:
        data, addr = sock.recvfrom(BLOCK_SIZE * np.dtype(np.int16).itemsize * CHANNELS) # Receive data
        # Convert received bytes back to a NumPy array
        audio_data = np.frombuffer(data, dtype=np.int16)
        stream.write(audio_data) # Play the audio data
except KeyboardInterrupt:
    print("Stopping audio playback.")
finally:
    stream.stop()
    stream.close()
    sock.close()
