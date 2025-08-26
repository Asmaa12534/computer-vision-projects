import cv2
from pyzbar.pyzbar import decode
cam = cv2.VideoCapture(0)
while True:
    st,frame = cam.read()
    d = decode(frame)
    if len (d) > 0 :
        for code in d :
            print (code.data)
    cv2.imshow("Qr Code Reader",frame)
    if cv2.waitKey (33)& 0xff == ord ("x"):
         break
cam.release()
cv2.destroyAllWindows()
