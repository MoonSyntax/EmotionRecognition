from facial_emotion_recognition import EmotionRecognition
import urllib.request #to access url
import cv2 
import numpy as np
import imutils

er = EmotionRecognition(device='cpu')
url='http://[2402:4000:2258:f544:185f:f5da:5dcc:f646]:8080/shot.jpg'

while True:
    
    
    imgPath = urllib.request.urlopen(url)
    imgNp = np.array(bytearray(imgPath.read()), dtype=np.uint8)
    frame = cv2.imdecode(imgNp, -1)
    
    cv2.imshow('frame', frame)
    key = cv2.waitKey(1)
    if key == 27:
        break

cv2.destroyAllWindows()
