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

# Callback function to process audio data
def process_block(indata, frames, time, status):
    """This function is called for every audio block received."""
    if status:
        print(status) # Print any warnings or errors
    
    # Process the audio data in 'indata' (a NumPy array)
    # For example, you can print the average amplitude of the block:
    print(f"Average amplitude: {np.mean(np.abs(indata))}")

    # Send the audio data over UDP
    sock.sendto(indata.tobytes(), (UDP_IP, UDP_PORT))


def start_server():
    """Start the audio stream server."""
    print("Starting audio stream server...")
    
    # Open an input stream
    try:
        with (
            sd.InputStream(samplerate=SAMPLE_RATE, channels=CHANNELS,
                    blocksize=BLOCK_SIZE, callback=process_block) as istream,
            ):
            print("Starting real-time audio stream. Press Enter to stop.")
            input() # Keep the stream open until Enter is pressed
    except Exception as e:
        print(f"Error: {e}")

    print("Stream stopped.")


if __name__ == "__main__":
    start_server()
