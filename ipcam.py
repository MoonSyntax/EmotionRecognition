import urllib.request #to access url
import cv2 
import numpy as np
import imutils

url='http://[2402:4000:b107:e3cd:185d:fd94:2868:9a96]:8080/shot.jpg'
while True:
    imgPath = urllib.request.urlopen(url)
    imgNp = np.array(bytearray(imgPath.read()), dtype=np.uint8)
    frame = cv2.imdecode(imgNp, -1)
    
    frame = imutils.resize(frame, width=450)
    cv2.imshow("CameraFeed",frame)
    if ord('q') ==  cv2.waitKey(1):
        exit(0)
