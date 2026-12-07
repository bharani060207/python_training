import struct
num = float(input())
num = struct.unpack('f', struct.pack('f', num))[0]
print(f"{num:.5f}")
print(f"{num:.4f}")
print(f"{num:.3f}")
print(f"{num:.2f}")
print(f"{num:.1f}")
print(f"{num:.0f}")