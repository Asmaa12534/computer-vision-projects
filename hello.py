import cv2
import numpy as np
img = np.zeros((512,512,3))
cv2.line (img , (100,30) , (400 , 30 ), (0,255,0), 4)
cv2.rectangle (img , (150,150),(370,270),(255,255,255),2)
cv2.circle (img,(210,210),50,(255,0,150), cv2.FILLED)
cv2.putText(img,"hello",(150,150), cv2.FONT_HERSHEY_COMPLEX_SMALL,2,(255,0,255),1)
cv2.imshow("test", img)









#cam = cv2.VideoCapture(0)
#while True :
    #st , frame = cam.read()
    #gray = cv2.cvtColor(frame , cv2.COLOR_BGR2GRAY)
    #cv2.imshow("cam", gray)
    #if cv2. waitKey(33) & 0xff == ord ("x"):
        #break
#cam.release()
#cv2.destroyAllWindows()
     
#img = cv2.imread("D:/Asmaa/computer vision/cat2.jpg")
#new_cropped = img [48:323,50:370]
#cv2.imshow("test" , new_cropped)
#new_img = cv2.resize(img,(700,700))
#cv2.imshow("cat",new_img)
#print(img.shape)
#cam = cv2.VideoCapture(0)
#while True:
   # st , frame = cam.read()
    #new_frame = cv2.resize(frame , (500,800))
    #cv2.imshow("cam",new_frame)
    #if cv2.waitKey(33) & 0xff == ord ("x"):
        #break
#cam.release()
#cv2.destroyAllWindows()



