import cv2
import matplotlib.pyplot as plt
import numpy as np


image = cv2.imread('./1773603188946.jpg')
# checker
# if image is not None:
#     print('successfully')
# else:
#     print('faild')

# print(image.shape)
image_rgb = cv2.cvtColor(image , cv2.COLOR_BGR2RGB)
    
# show loaded image for vscode
cv2.imshow('Loaded image',image)
cv2.waitKey(0)

#show loaded image for notebook+
# def rgb_convert(image):
#     return cv2.cvtColor(image , cv2.COLOR_BGR2RGB)
# img = rgb_convert(image)
# plt.imshow(img)


#جداسازی کانال های تصویر
#کانال آبی
b , g , r = cv2.split(image_rgb)
b = b*0
g = g*0
blue_image = cv2.merge([r,g,b])
cv2.imshow('Blue' ,  blue_image)

# # #کانال سبز
b , g , r = cv2.split(image_rgb)
r = r * 0
b = b*0
green_image = cv2.merge([r,g,b])
cv2.imshow('Green' , green_image)

# # #کانال قرمز
b,g,r = cv2.split(image_rgb)
r = r*0
g = g *0
red_image = cv2.merge([r,g,b])
cv2.imshow('Red' , red_image)

# #خاکستری
gray_image = cv2.cvtColor(image_rgb , cv2.COLOR_RGB2GRAY)
cv2.imshow('Gray' , gray_image)


#تغییر میزان RGB
b , g , r = cv2.split(image_rgb)

en_blue = cv2.multiply(b , 1.5)
# print(en_blue.shape)
cv2.imshow('1.5 more Blue' , en_blue)

en_green = cv2.multiply(g , 2)
cv2.imshow('2 more Green' , en_green)

en_red = cv2.multiply(r, 2.5)
cv2.imshow('2.5 more Red' , en_red)

en_image = cv2.merge([en_blue, en_green, en_red])

cv2.imshow('en image' , en_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

