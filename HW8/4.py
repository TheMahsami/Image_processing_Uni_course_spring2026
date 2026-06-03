import cv2
import numpy as np
import matplotlib.pyplot as plt

# image = cv2.imread('Fig1116(leg_bone).tif').astype(np.uint8)
# # print(image.shape)
# image = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)


# #ابتدا تصویر را باینری می کنیم
# t , binary = cv2.threshold(image, 127 , 255 , cv2.THRESH_BINARY)
# kernel = cv2.getStructuringElement(cv2.MORPH_RECT , (3,3))
# skelet = np.zeros_like(binary)
# # cv2.imshow('binary' , binary)
# # cv2.waitKey(0)

# #اجرای فرمول 
# while True:
#     #A erode kB
#     eroded = cv2.erode(binary , kernel)
    
#     #(A erode kB) opening B
#     opened = cv2.morphologyEx(eroded , cv2.MORPH_OPEN , kernel)
    
#     #(A erode kB) - ((A erode kB) opening B)
#     sk = cv2.subtract(eroded , opened)
    
#     skelet = cv2.bitwise_or(skelet , sk)
    
#     #این قسمت در نتیجه ارور سایش بیش از حد تصویر و از بین رفتن کامل شکل اضافه شده
#     if cv2.countNonZero(eroded) == 0:
#         break
    
#     binary = eroded.copy()

# plt.figure(figsize=(10, 5))
# plt.subplot(1, 2, 1)
# plt.imshow(image, cmap='gray')
# plt.title('Original Image')
# plt.subplot(1, 2, 2)
# plt.imshow(skelet, cmap='gray')
# plt.title('Skeleton')
# plt.show()