import cv2
import numpy as np
import serial
import time


SERIAL_PORT = None # e.g. 'COM4' or '/dev/ttyUSB0'
BAUDRATE = 115200


def open_serial(port: str, baud: int = BAUDRATE, timeout=1):
global SERIAL_PORT
SERIAL_PORT = serial.Serial(port, baud, timeout=timeout)
time.sleep(2)
return SERIAL_PORT


def send_command(cmd: str):
"""Send ASCII command over serial (ends with newline)."""
if SERIAL_PORT is None:
raise RuntimeError('Serial port not opened')
SERIAL_PORT.write((cmd + "\n").encode())




def read_frame_from_cam(cam_index=0, width=640, height=480):
cap = cv2.VideoCapture(cam_index)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
ret, frame = cap.read()
cap.release()
if not ret:
raise RuntimeError('Could not read from camera')
return frame