import cv2
import os


OUT_DIR = 'dataset/images'
CLASS = 'plastic' # change to paper/organic when capturing respective class
os.makedirs(os.path.join(OUT_DIR, CLASS), exist_ok=True)
count = len(os.listdir(os.path.join(OUT_DIR, CLASS)))


cap = cv2.VideoCapture(0)
print('Press SPACE to capture, ESC to exit')
while True:
ret, frame = cap.read()
if not ret:
break
cv2.imshow('capture', frame)
k = cv2.waitKey(1)
if k%256 == 27: # ESC
break
elif k%256 == 32: # SPACE
fname = os.path.join(OUT_DIR, CLASS, f'{CLASS}_{count:04d}.jpg')
cv2.imwrite(fname, frame)
print('Saved', fname)
count += 1
cap.release()
cv2.destroyAllWindows()