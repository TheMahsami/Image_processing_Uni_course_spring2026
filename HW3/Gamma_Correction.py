import cv2
import numpy as np
from matplotlib import pylab as plt


# Gamma correction
#این تابع تبدیل گاما را روی سطحوح روشنایی تصویر پیاده می کند
def GammaCorrection(image, gamma_value): 
    
    #محاسبه فرمول تبدیل گاما بر روی سطوح روشنایی
    img = image.astype(np.float32) / 255.0
    img = np.power(img , gamma_value)
    
    #این کار را می کنیم تا میزان روشنایی در محدوده صحیح بماند(در نتیجه رفع یک ارور این کار را انجام دادم.)
    img_final =np.clip(img * 255.0 , 0 , 255).astype(np.uint8)
    return img_final


image = cv2.imread('fig0241.tif')
image = cv2.cvtColor(image , cv2.COLOR_BGR2RGB)
#نشان دادن تصویر اصلی
# cv2.imshow('Original', image)



gama_image1 = GammaCorrection(image, gamma_value=0.5)
gamma_image2 = GammaCorrection(image , gamma_value=2.0)
gamma_image3 = GammaCorrection(image , gamma_value=0.1)
gamma_image4 = GammaCorrection(image , gamma_value=3.5)


images = [gama_image1 , gamma_image2, gamma_image3, gamma_image4]
titles = ['0.5 lighter','2 darker','0.2 lighter','2.5 darker']

#نشان دادن همه تبدیلات
# plt.figure(figsize=(20,10))
# for i in range(4):
#         plt.subplot(2, 2, i + 1)
#         plt.imshow(images[i])
#         plt.title(titles[i])
#         plt.axis('off') 
# plt.show()

#نمایش نمودار های هیستوگرام
# plt.subplot(1,1,1)
# plt.title("Original")
# plt.hist(image.reshape(-1), 256 ,[0,256])

# plt.subplot(1,1,1)
# plt.title('0.5 Lighter')
# plt.hist(gama_image1.reshape(-1) , 256 , [0,256])

# plt.subplot(1,1,1)
# plt.title('2 Darker')
# plt.hist(gamma_image2.reshape(-1) , 256 , [0,256])

# plt.subplot(1,1,1)
# plt.title('0.2 Lighter')
# plt.hist(gamma_image3.reshape(-1) , 256 , [0,256])

plt.subplot(1,1,1)
plt.title('2.5 Darker')
plt.hist(gamma_image3.reshape(-1) , 256 , [0,256])

# plt.tight_layout()
plt.show()


# cv2.imshow('test' , test_image)
# cv2.waitKey(0)