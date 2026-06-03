import cv2
import matplotlib.pyplot as plt

image = cv2.imread('photo-1514888286974-6c03e2ca1dba.jpeg')

print(image.shape)
# if image is None:
#     print('invalid')
# else:
#     print('yes')
    
image_black_white = cv2.cvtColor(image , cv2.COLOR_BGR2GRAY)

#جداسازی کانال ها
b , g , r= cv2.split(image)

#
kernel = cv2.getStructuringElement(cv2.MORPH_RECT , (5,5))

#Erotion
b_eroded = cv2.erode(b , kernel)
g_eroded = cv2.erode(g , kernel)
r_eroded = cv2.erode(r , kernel)

colored_erode = cv2.merge([b_eroded , g_eroded , r_eroded])
bw_eroded = cv2.erode(image_black_white , kernel)

#Dilation
b_dilated = cv2.dilate(b , kernel)
g_dilated = cv2.dilate(g , kernel)
r_dilated = cv2.dilate(r , kernel)

colored_dilated = cv2.merge([b_dilated , g_dilated , r_dilated])
bw_dilated = cv2.dilate(image_black_white , kernel)

image_rgb = cv2.cvtColor(image , cv2.COLOR_BGR2RGB)
plt.figure(figsize=(7,7))
plt.subplot(3,2,1)
plt.imshow(image_rgb)
plt.title("Colored")
plt.axis("off")

plt.subplot(3,2,2)
plt.imshow(image_black_white , cmap='gray')
plt.title("Black and white")
plt.axis("off")

plt.subplot(3,2,3)
plt.imshow(cv2.cvtColor(colored_erode, cv2.COLOR_BGR2RGB))
plt.title("Eroded Color Image")
plt.axis("off")

plt.subplot(3,2,4)
plt.imshow(bw_eroded , cmap='gray')
plt.title("Eroded Black and white Image")
plt.axis("off")

plt.subplot(3,2,5)
plt.imshow(cv2.cvtColor(colored_dilated, cv2.COLOR_BGR2RGB))
plt.title("Dilated Color Image")
plt.axis("off")

plt.subplot(3,2,6)
plt.imshow(bw_dilated , cmap='gray')
plt.title("Dilated Black and White Image")
plt.axis("off")
plt.show()
