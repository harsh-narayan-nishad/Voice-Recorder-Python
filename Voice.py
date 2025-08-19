# import sounddevice as sd

# def list_audio_devices():
#     try:
#         # Query and print all devices
#         devices = sd.query_devices()
#         print("Available audio devices:\n")
#         for i, device in enumerate(devices):
#             print(f"{i}: {device['name']} "
#                   f"(Input Channels: {device['max_input_channels']}, "
#                   f"Output Channels: {device['max_output_channels']})")
#     except Exception as e:
#         print("Error while querying devices:", e)

# if __name__ == "__main__":
#     list_audio_devices()


import sounddevice as sd
import soundfile as sf

# Set device ID for recording (MacBook Air Microphone is device 0)
device_id = 0
samplerate = 44100  # CD quality
duration = 5  # seconds

print("Recording...")
recording = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, device=device_id)
sd.wait()
print("Recording finished.")

# Save to file
sf.write("my_recording.wav", recording, samplerate)
print("Saved as my_recording.wav")
