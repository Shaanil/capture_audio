import wave

obj = wave.open('test.wav', 'rb')

print(obj.getframerate())
print(obj.getnframes())
print(obj.getnchannels())
print(obj.getsampwidth())
print(obj.getparams())
audio = obj.readframes(-1)

obj1 = wave.open('test_new.wav',"wb")

obj1.setnchannels(1)
obj1.setsampwidth(2)
obj1.setframerate(48000)
obj1.writeframes(audio)
