#image correction with gamma correction , complement , strecch histogram , histogram equalizer , slicing transformation
import cv2
import numpy as np
from matplotlib import pyplot as plt

image = cv2.imread('fractured_spine.tif')
#checker
# if image is None:
#     print(f"Wrong")
# else:
#     print("yesss")
image =cv2.cvtColor(image , cv2.COLOR_BGR2GRAY)

#Gamma Correction
def GammaCorrection(image, gamma_value): 
    
    #محاسبه فرمول تبدیل گاما بر روی سطوح روشنایی
    img = image.astype(np.float32) / 255.0
    img = np.power(img , gamma_value)
    
    img_final =np.clip(img * 255.0 , 0 , 255).astype(np.uint8)
    return img_final
image_with_gamma = GammaCorrection(image , gamma_value=0.5)

#Histogram Streched
image_streched = cv2.normalize(image , None , alpha=0 , beta=255 , norm_type=cv2.NORM_MINMAX)

#Histogram Equalizer
image_with_equalizer = cv2.equalizeHist(image)

#Image Complement
image_complement = 255 - image

#Slicing Transformation
#برای برجسته سازی یک بازه خاص از یک تصویر است و به نظر من مناسب عکس نمی باشد

images = [image_with_gamma , image_streched , image_with_equalizer , image_complement]
titles = [ "Gamma Correction", "Histogram Streched" , "Histogram Equalized" , "Complement" ]
plt.figure(figsize=(30,30))
for i in range(4):
    plt.subplot(2 , 2 , i+1)
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i])
    plt.axis('off')
plt.show()


