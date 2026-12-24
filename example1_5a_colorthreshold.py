import numpy as np
import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise RuntimeError("เปิดกล้องไม่ได้ ลองเปลี่ยนเลข 0 เป็น 1")

TARGET_SIZE = (640,360)

while(True):
    ret,im = cap.read()

    if not ret or im is None:
            print("อ่านภาพจากกล้องไม่สำเร็จ")
            break
    
    im_resized = cv2.resize(im, TARGET_SIZE)
    im_flipped = cv2.flip(im_resized, 1)    

    # แปลงเป็น HSV เพื่อแยกสีด้วย Hue
    im_hsv = cv2.cvtColor(im_flipped, cv2.COLOR_BGR2HSV)

    # แดง: Hue วนข้ามขอบ 0/179 จึงต้องใช้ 2 ช่วงแล้วรวมกัน
    mask_red1 = cv2.inRange(im_hsv,(0,120,70),(10,255,255))
    mask_red2 = cv2.inRange(im_hsv,(170,120,70),(179,255,255))
    mask_coke = cv2.bitwise_or(mask_red1, mask_red2)

    mask_pepsi = cv2.inRange(im_hsv,(100,120,50),(130,255,255))   # น้ำเงิน
    mask_sprite = cv2.inRange(im_hsv,(40,80,50),(85,255,255))     # เขียว

    # แสดงหน้าต่าง mask รวมของทั้ง 3 สี
    mask = cv2.bitwise_or(mask_coke, cv2.bitwise_or(mask_pepsi, mask_sprite))
    cv2.imshow('mask', mask)
    cv2.moveWindow('mask',TARGET_SIZE[0],0)

    print(np.sum(mask_coke/255), np.sum(mask_pepsi/255), np.sum(mask_sprite/255))

    if(np.sum(mask_coke/255) > 0.1*im_flipped.shape[0]*im_flipped.shape[1]):
        cv2.putText(im_flipped,'Coke',(50,100),
                    fontFace = cv2.FONT_HERSHEY_PLAIN,
                    fontScale = 5,
                    thickness = 3,
                    color = (0,0,255))
    if(np.sum(mask_pepsi/255) > 0.1*im_flipped.shape[0]*im_flipped.shape[1]):
        cv2.putText(im_flipped,'pepsi',(50,200),
                    fontFace = cv2.FONT_HERSHEY_PLAIN,
                    fontScale = 5,
                    thickness = 3,
                    color = (255,0,0))
    if(np.sum(mask_sprite/255) > 0.1*im_flipped.shape[0]*im_flipped.shape[1]):
        cv2.putText(im_flipped,'sprite',(50,300),
                    fontFace = cv2.FONT_HERSHEY_PLAIN,
                    fontScale = 5,
                    thickness = 3,
                    color = (0,255,0))         

    cv2.imshow('camera', im_flipped)
    cv2.moveWindow('camera',0,0)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
