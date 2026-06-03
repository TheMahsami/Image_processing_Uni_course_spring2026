import cv2
import numpy as np
from matplotlib import pyplot as plt


image = cv2.imread('Fig0241.tif')
image = cv2.cvtColor(image , cv2.COLOR_BGR2GRAY)

#تابع دستی برای انجام کشش هیستوگرام
# def HistogramStrech(image):
#     #محاسبه مقادیر ماکسیموم و مینیموم پیکسل های تصویر
#     min = np.min(image)
#     max = np.max(image)
#     image_streched = (image - min) * ((max - min) / (max - min))
#     result = image_streched.astype(np.uint8)
#     return result
# image_streched = HistogramStrech(image)

#اصلاح با کشش هیستوگرام و استفاده از تابع آماده 
#کشش بین مینیموم = 0 و ماکسیموم = 255
image_streched = cv2.normalize(image , None , alpha=0 , beta=255 , norm_type=cv2.NORM_MINMAX)
    
#اصلاح با الگوریتم متعادل سازی هیستوگرام با تابع آماده کتابخانه
image_equalized = cv2.equalizeHist(image)

#نمایش تصاویر اصلاح شده
images = [image_streched , image_equalized]
titles = ['Streched' , 'Equalized']

# for i in range(2):
#     plt.subplot(1, 2 , i+1)
#     plt.imshow(images[i], cmap='gray')
#     plt.title(titles[i])
#     plt.axis('off')
# plt.show()

#نمایش نمودار های هیستوگرام
plt.subplot(2,3,1)
plt.title("Original")
plt.hist(image.reshape(-1), 256 ,[0,256])

plt.subplot(2,3,5)
plt.title('Streched Histogram')
plt.hist(image_streched.reshape(-1) , 256 , [0,256])

plt.subplot(2,3,6)
plt.title('Equalized Histogram')
plt.hist(image_equalized.reshape(-1) , 256 , [0,256])
plt.tight_layout()
plt.show()



# cv2.imshow('Oroginal' , image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()