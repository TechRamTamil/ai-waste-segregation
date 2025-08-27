import serial, time


def send_bin_cmd(port, bin_name):
s = serial.Serial(port, 115200, timeout=1)
time.sleep(2)
s.write((f'BIN:{bin_name}\n').encode())
s.close()