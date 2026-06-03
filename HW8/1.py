import cv2
from matplotlib import pyplot as plt
import numpy as np

#1
image = cv2.imread("FigP0936(bubbles_on_black_background).tif")
image = cv2.cvtColor(image , cv2.COLOR_RGB2GRAY)

#تصویر را باینری می کنیم
#threshold = 127
t,binary = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY)

#structure element
#کتابخانه این قابلیت را دارد که از کرنل دایره ای استفاده کنیم که برای این کار مناسب تر است
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5,5))

# #انجام اوپنینگ برای حذف جزئیات غیر ضروری
# opening = cv2.morphologyEx(binary , cv2.MORPH_OPEN , kernel)
# #انجام کلوسینگ برای پر کردن شکاف ها و خوردگی های شکل
# closing = cv2.morphologyEx(opening, cv2.MORPH_CLOSE , kernel)

#انجام erosion های پی در پی برای جداسازی حباب های به هم چسبیده
curr = binary.copy()
best_result = 0
best_result_image = curr.copy()
best_iteration = 0

for i in range(50):
    curr = cv2.erode(curr , kernel)

    numbers , labels = cv2.connectedComponents(curr)
    cntr = numbers - 1
    
    #این قسمت در جهت رفع مشکل شمارش اشکالی که حباب نبودند اضافه شده
    valid = 0
    for label in range(numbers):
        component = (labels == label)
        area = np.sum(component)
        
        if area > 30 :
            valid +=1
            
    #ذخیره بهترین نتیجه در حلقه
    if valid > best_result:
        best_result = valid
        best_result_image = curr.copy()
        best_iteration = i
print(best_iteration)
print(best_result)

cv2.imshow('result',best_result_image)




# plt.figure(figsize=(20,20))
# plt.subplot(2,2,1)
# plt.imshow(image , cmap='gray')
# plt.title('original')
# plt.axis('off')
# plt.subplot(2,2,2)
# plt.imshow(best_result_image , cmap='gray')
# plt.title('result')
# plt.axis('off')
# # plt.subplot(2,2,3)

# # plt.imshow(closing , cmap='gray')
# # plt.title('closed')
# # plt.axis('off')
# # plt.subplot(2,2,4)
# # plt.imshow(opening , cmap='gray')
# # plt.title('opened')
# # plt.axis('off')
# plt.show()

#2
# image =cv2.imread('finger_print.jfif')
# image = cv2.cvtColor(image , cv2.COLOR_RGB2GRAY)
# # if image is None:
# #     print("error")
# # else:   
# #     print("yes")
    
# equalized = cv2.equalizeHist(image)

# kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE , (7,7))

# #برای تقویت خطوط
# tophat = cv2.morphologyEx(equalized , cv2.MORPH_TOPHAT , kernel)

# #تصویر را باینری می کنیم
# binary = cv2.adaptiveThreshold(tophat, 255 , cv2.ADAPTIVE_THRESH_GAUSSIAN_C , cv2.THRESH_BINARY_INV , 21 , 5)

# #برای یکپارچه کردن تصویر اثر انگشت
# #از پنجره 3 در 3 و کوچکتر استفاده می کنیم چون پنجره بزرگ باعث مات شدن تصویر میشد
# open_kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE , (3,3))
# opening = cv2.morphologyEx(binary , cv2.MORPH_OPEN , open_kernel)


# plt.figure(figsize=(15,15))
# plt.subplot(2,2,1)
# plt.imshow(equalized , cmap='gray')
# plt.title('Enhanced')
# plt.axis('off')
# plt.subplot(2,2,2)
# plt.imshow(binary, cmap='gray')
# plt.title('binary')
# plt.axis('off')
# plt.subplot(2,2,3)
# plt.imshow(tophat , cmap='gray')
# plt.title('TopHated')
# plt.axis('off')
# plt.subplot(2,2,4)
# plt.imshow(opening , cmap='gray')
# plt.title('Opened')
# plt.axis('off')
# plt.show()


#3
# image = cv2.imread('edge-detection.png')
# image = cv2.cvtColor(image , cv2.COLOR_RGB2GRAY)
# #تصویر را باینری می کنیم
# t , binary = cv2.threshold(image , 0 , 255 , cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5,5))

# Erosion = cv2.erode(binary, kernel)

# #به پیشنهاد استک اورفلو راه حل ساده تر برای ایکسور دو تصویر
# result = cv2.bitwise_xor(binary , Erosion)

# #اجرای دستی xor

# # height , width = binary.shape
# # result = np.zeros_like(binary)
# # for i in range(height):
# #     for j in range(width):
# #         result[i,j] = binary[i,j] ^ Erosion[i,j]
# #خروجی هر دو حالت یکسان است
# # cv2.imshow('result' , result)

# plt.figure()
# plt.imshow(result , cmap='gray')
# plt.title("Result")
# plt.axis("off")
# plt.show()


cv2.waitKey(0)