import cv2
import numpy as np
from matplotlib import pyplot as plt

image = cv2.imread('lena_std.tif')
image = cv2.cvtColor(image , cv2.COLOR_BGR2RGB)

#اعمال فیلتر متوسط گیر
#ابعاد کرنل 3
mean_filtred = cv2.blur(image , (3,3))

#اعمال فیلتر لاپلاسین برای مشخص کردن و تیز کردن لبه ها
laplacianed = cv2.Laplacian(mean_filtred, cv2.CV_64F , ksize=3)

#ترکیب کردن تصویر اصلی با نتیجه لاپلاسین
result = cv2.subtract(mean_filtred.astype(np.float64) , laplacianed)

result = np.clip(result , 0 , 255).astype(np.uint8)

plt.subplot(1,2,1)
plt.imshow(image)
plt.title("original")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(result)
plt.title("result")
plt.axis('off')

plt.show()
