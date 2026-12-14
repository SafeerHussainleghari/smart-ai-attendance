import csv
from datetime import datetime
from pathlib import Path
import cv2
image = cv2.imread(input('Path to consented demo image: '))
if image is None:
    raise SystemExit('Image not found')
face = cv2.CascadeClassifier(cv2.data.haarcascades+'haarcascade_frontalface_default.xml')
boxes = face.detectMultiScale(cv2.cvtColor(image,cv2.COLOR_BGR2GRAY),1.1,5)
print('Faces detected:',len(boxes))
if len(boxes) == 1 and input('Confirm demo attendance (yes/no): ') == 'yes':
    with Path('attendance.csv').open('a',newline='') as f:
        csv.writer(f).writerow(['demo-student',datetime.now().isoformat()])
    print('Demo attendance saved')
