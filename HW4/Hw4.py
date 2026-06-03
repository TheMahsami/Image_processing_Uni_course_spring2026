import cv2
import numpy as np
from matplotlib import pyplot as plt

image = cv2.imread('lena_std.tif')
image = cv2.cvtColor(image , cv2.COLOR_BGR2RGB)

#تابع برای نمایش تصاویر
def show(image, title=str):
    plt.figure()
    plt.imshow(image)
    plt.title(title)
    plt.axis('off')

#اضافه کردن نویز فلفل نمک به تصویر به صورت دستی
def SaltPepperNoise(image , present):
    image_noised = image.copy()
    #ابعاد تصویر را می دانبم
    nu_of_pixels =  512 * 512
    #نیمی از درصد را میزان نمک و نیم دیگر را به فلفل اختصاص می دهیم
    salt =  int(nu_of_pixels * present / 2)
    pepper = int(nu_of_pixels * present / 2)
    
    #به صورت تصادفی پیکسل هایی را برای نویز انتخاب می کنیم
    pixels = [np.random.randint(0 , i-1 , salt) for i in image.shape[:2]]
    image_noised[pixels[0] , pixels[1]] = 255
    
    pixels = [np.random.randint(0 , i-1 , pepper) for i in image.shape[:2]]
    image_noised[pixels[0] , pixels[1]] = 0
    
    return image_noised
#اعمال 20 درصد نویز به تصویر
noised = SaltPepperNoise(image , 0.2)

# show(image, 'Original')
# show(noised, 'Noised')
# plt.show()



# plt.figure(figsize=(10,10))
# plt.subplot(3,2,1)
# plt.imshow(noised)
# plt.title('20 present salt pepper')
# plt.axis('off')

# #اعمال فیلتر متوسط گیر
# #اعمال با کرنل های 3*3 و 5*5
# mean_filtred = cv2.blur(noised ,(3,3))
# mean_filtred2 = cv2.blur(noised , (5,5))

# plt.subplot(3,2,3)
# plt.imshow(mean_filtred)
# plt.title('Mean Filtred 3*3')
# plt.axis('off')

# plt.subplot(3,2,4)
# plt.imshow(mean_filtred2)
# plt.title('Mean Filtred 5*5')
# plt.axis("off")

# #اعمال فیلتر گوسی
# #اعمال با کرنل های 3*3 و 5*5
# gussian_filtred = cv2.GaussianBlur(noised, (3,3) , 0)
# gussian_filtred2 = cv2.GaussianBlur(noised, (5,5) , 0)

# plt.subplot(3,2,5)
# plt.imshow(gussian_filtred)
# plt.title('Guassian Filtred 3*3')
# plt.axis('off')

# plt.subplot(3,2,6)
# plt.imshow(gussian_filtred2)
# plt.title('Guassian Filtred 5*5')
# plt.axis("off")

# plt.show()


# #اعمال فیلتر میانه با پنجره های مختلف
# median_filtred1 =cv2.medianBlur(noised,3)
# median_filtred2 = cv2.medianBlur(noised,5)
# median_filtred3 = cv2.medianBlur(noised,7)

# plt.figure(figsize=(10,10))
# plt.subplot(2,3,1)
# plt.imshow(noised)
# plt.title('20 present salt pepper')
# plt.axis('off')

# plt.subplot(2,3,4)
# plt.imshow(median_filtred1)
# plt.title('Median Filter 3*3')
# plt.axis('off')

# plt.subplot(2,3,5)
# plt.imshow(median_filtred2)
# plt.title('Median Filtred 5*5')
# plt.axis("off")

# plt.subplot(2,3,6)
# plt.imshow(median_filtred3)
# plt.title('Median Filtred 7*7')
# plt.axis('off')


noised = cv2.cvtColor(noised , cv2.COLOR_BGR2GRAY)
#اعمال فیلتر  alfa trimmed median
def AlfaTrimmedMedian(image , kernel_size , alfa):
    pad = kernel_size // 2
    padding = cv2.copyMakeBorder(image , pad , pad , pad , pad , cv2.BORDER_REFLECT)
    
    height , width = image.shape[:2]
    result = np.zeros_like(image)
    
    for i in range(height):
        for j in range(width):
            
            #پنجره مورد اعمال
            w = padding[i : i+kernel_size , j : j + kernel_size].flatten()
            #مرتب کردن پنجره
            w.sort()
            #حذف آلفا تا از ابتدا و انتهای پنجره
            trim_size = int(alfa/2)
            trimmed = w[trim_size : len(w) - trim_size]
            #میانگین باقی مانده
            result[i,j] = np.mean(trimmed)
            
    return result.astype(np.uint8)
                        
alfa_trimmed_filtred = AlfaTrimmedMedian(noised,3,2)
alfa_trimmed_filtred2 = AlfaTrimmedMedian(noised,5,2)
alfa_trimmed_filtred3 = AlfaTrimmedMedian(noised,7,4)

plt.subplot(2,3,1)
plt.imshow(noised , cmap='gray')
plt.title("original")
plt.axis('off')

plt.subplot(2,3,4)
plt.imshow(alfa_trimmed_filtred , cmap='gray')
plt.title('Kernel size 3 , alfa 2')
plt.axis('off')

plt.subplot(2,3,5)
plt.imshow(alfa_trimmed_filtred2 , cmap='gray')
plt.title('Kernel size 5 , alfa 2')
plt.axis('off')

plt.subplot(2,3,6)
plt.imshow(alfa_trimmed_filtred3, cmap='gray')
plt.title('Kernel size 7 , alfa 4')
plt.axis('off')

plt.show()
    