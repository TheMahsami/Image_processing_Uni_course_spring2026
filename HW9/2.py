import cv2
import numpy as np
import matplotlib.pyplot as plt

#edge detection
image = cv2.imread('(nickel oxide thin film).tif')
image = cv2.cvtColor(image , cv2.COLOR_RGB2GRAY)

# manual Sobel
# x = np.array([
#     [-1,0,1],
#     [-2,0,2],
#     [-1,0,1]
# ])
# y = np.array([
#     [-1,-2,-1],
#     [0,0,0],
#     [1,2,1]
# ])

# rows , cols = image.shape
# #اعمال کرنل روی تصویر
# gx = np.zeros_like(image , dtype=np.float64)
# gy = np.zeros_like(image , dtype=np.float64)

# for i in range(1,rows-1):
#     for j in range(1,cols-1):
        
#         #به اندازه کرنل
#         window = image[i-1:i+2 , j-1:j+2]
        
#         gx[i,j] = np.sum(window * x)
#         gy[i,j] = np.sum(window * y)

# gradiant = np.sqrt(gx**2 + gy**2)
# gradiant = (gradiant / gradiant.max()) * 255 #برای نرمال سازی این کار را کردیم
# gradiant = gradiant.astype(np.uint8)

# x = cv2.Sobel(image , cv2.CV_64F, 1, 0)
# y = cv2.Sobel(image , cv2.CV_64F, 0,1)
# sobel = np.sqrt(x**2 , y**2).astype('uint8')

# plt.subplot(1,2,1)
# plt.imshow(gradiant, cmap='gray')
# plt.title("Manual Sobel")
# plt.axis('off')
# plt.subplot(1,2,2)
# plt.imshow(sobel, cmap='gray')
# plt.title("Sobel")
# plt.axis('off')
# plt.show()

# #Manual Prewitt
# x = np.array([
#     [-1,0,1]<
#     [-1,0,1]<
#     [-1,0,1]
# ])
# y = np.array([
#     [-1,-1,-1],
#     [0,0,0],
#     [1,1,1]
# ])

# rows , cols = image.shape
# #اعمال کرنل روی تصویر
# gx = np.zeros_like(image , dtype=np.float64)
# gy = np.zeros_like(image , dtype=np.float64)

# for i in range(1,rows-1):
#     for j in range(1,cols-1):
        
#         #به اندازه کرنل
#         window = image[i-1:i+2 , j-1:j+2]
        
#         gx[i,j] = np.sum(window * x)
#         gy[i,j] = np.sum(window * y)

# gradiant = np.sqrt(gx**2 + gy**2)
# gradiant = (gradiant / gradiant.max()) * 255 #برای نرمال سازی این کار را کردیم
# gradiant = gradiant.astype(np.uint8)


# plt.imshow(gradiant, cmap='gray')
# plt.title("Manual Prewit")
# plt.axis('off')
# plt.show()


#Manual Canny
# ابتدا فیلتر گوسی اعمال می کنیم (جهت رفع نویز)
# filtred = cv2.GaussianBlur(image, (5,5) , 1)
# gx = cv2.Sobel(filtred , cv2.CV_64F , 1,0)
# gy = cv2.Sobel(filtred, cv2.CV_64F , 0 ,  1)

# gradiant = np.sqrt(gx**2 + gy**2)

# edges = np.zeros_like(gradiant)

# edges[gradiant>100] = 255

# plt.subplot(1,2,1)
# plt.imshow(edges, cmap='gray')
# plt.title("Manual Canny")
# plt.axis('off')
# plt.subplot(1,2,2)
# edges2 = cv2.Canny(image , 100, 200)
# plt.imshow(edges2, cmap='gray')
# plt.title("Canny")
# plt.axis('off')
# plt.show()

#Manual SD
kernel = np.array([
    [-1,-1,-1],
    [-1,8,-1],
    [-1,-1,-1]
])

rows , cols = image.shape
result = np.zeros_like(image , dtype=np.float64)

#اعمال کرنل
for i in range(1, rows-1):
    for j in range(1 , cols-1):
        
        #حرکت به اندازه کرنل
        window = image[i-1:i+2 , j-1:j+2]
        
        result[i,j] = np.sum(window * kernel)
        
#برای اینکه خروجی قدر مطلق بشود
result = np.abs(result)

result = (result / result.max()) * 255
result = result.astype(np.uint8)

#با تابع آماده
laplacian = cv2.Laplacian(image,cv2.CV_64F)
laplacian = np.abs(laplacian)
laplacian = np.uint8(laplacian)

plt.subplot(1,2,1)
plt.imshow(result, cmap='gray')
plt.title("Manual")
plt.axis('off')
plt.subplot(1,2,2)
plt.imshow(laplacian, cmap='gray')
plt.title("Second Drivative")
plt.axis('off')
plt.show()