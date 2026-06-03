import cv2
import numpy as np
import matplotlib.pyplot as plt


#سوال یک آستانه گذاری
#ابتدا به صورت دستی و سپس با استفاده از کتابخانه آماده 

image = cv2.imread('Fig0911(a)(noisy_fingerprint).tif', cv2.IMREAD_GRAYSCALE).astype(np.float64)
    
result = np.zeros_like(image)

height , width = image.shape

# #آستانه ثابت
# for i in range(height):
#     for j in range(width):
#         if image[i,j] > 128:
#             result[i,j] = 255
#         else:
#             result[i,j] = 0
            
# cv2.imshow('Manual' , result)
# #با تابع آماده کتاب خانه
# t , binary = cv2.threshold(image , 128 , 255 , cv2.THRESH_BINARY)
# cv2.imshow('With opencv' , binary)
# cv2.waitKey(0)

#آستانه گذاری سراسری ساده
#ابتدا با یک تخمین اولیه آستانه گذاری می کنیم
# t = 128
# while True:
#     g1=image[image > 128]
#     g2=image[image <= 128]
#     new_t = (np.mean(g1) + np.mean(g2)) / 2
#     if abs(new_t - t) < 0.5:
#         break
#     t = new_t
#     #هنگام خارج شدن از حلقه ما آستانه مناسب را به دست آوردیم
# print(new_t)
# for i in range(height):
#     for j in range(width):
#         if image[i,j] > t:
#             result[i,j] = 255
#         else:
#             result[i,j] = 0
             
# cv2.imshow('Manual' , result)
# cv2.waitKey(0)
    
# #Otsu
# #محاسبه هیستوگرام
img_hist = image.astype(np.uint8)
# histogram = cv2.calcHist([img_hist],[0] , None , [256] , [0,256]).flatten()
# #احتمال هر سطح 
# #p = hist /n
# p = histogram / (width * height)

# best_variance = 0
# best_t = int(np.mean(image))

# #محاسبه میانگین تجمعی
# temp = np.arange(256)

# for t in range(1, 255):
#     x = np.sum(p[:t+1])
#     y = np.sum(p[t+1:])
#     if x == 0 or y == 0 :
#         continue
#     #محاسبه m(g)
#     mkx = np.sum(temp[:t+1] * p[:t+1]) / x
#     mky = np.sum(temp[t+1:] * p[t+1:]) / y
    
#     #محاسبه واریانس
#     variance = x * y * (mkx - mky) ** 2
#     if variance > best_variance:
#         best_variance = variance
#         best_t = t
# print(best_t)       
# for i in range(height):
#     for j in range(width):
#         if image[i,j] > best_t:
#             result[i,j] = 255
#         else:
#             result[i,j] = 0

# cv2.imshow('Manual' , result)
# #با تابع آماده کتاب خانه
# t , binary = cv2.threshold(img_hist ,0 , 255 , cv2.THRESH_OTSU + cv2.THRESH_BINARY)
# cv2.imshow('With opencv' , binary)
# cv2.waitKey(0)

#هیستوگرام

hist = cv2.calcHist([img_hist] , [0] , None , [256] , [0,256]).flatten()
# plt.figure()
# plt.title("Histogram")
# plt.xlabel("Bins")
# plt.ylabel("Number of Pixels")
# plt.plot(hist)
# plt.xlim([0, 256])
# plt.show()
# print(img_hist.min())
# print(img_hist.max())

#تعداد کل پیکسل ها
N = image.size
# محاسبه جمع های تجمیعی
sum = np.sum(np.arange(256) * hist)

sum_class1= 0
w_class1= 0
max_vaeriance = 0
best_t = 0

#حالا برای هر آستانه ممکن بررسی می کنیم
for t in range(256):
    w_class1 += hist[t]
    if w_class1 == 0:
        continue
    
    w_class2 = N - w_class1
    if w_class2 == 0:
        break
    
    #میانگین تجمیعی
    sum_class1 += t * hist[t]
    
    #میانگین شدت روشنایی
    mg1= sum_class1 / w_class1
    mg2= (sum - sum_class1) / w_class2
    
    #واریانس
    variance = (w_class1*w_class2 * (mg1 - mg2)**2)
    
    if variance > max_vaeriance:
        max_vaeriance = variance
        best_t = t

# print(best_t)
for i in range(height):
    for j in range(width):
        if image[i,j] > best_t:
            result[i,j] = 255
        else:
            result[i,j] = 0

cv2.imshow('Otsu result' , result)
cv2.waitKey(0)