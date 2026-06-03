from matplotlib import pyplot as plt
import cv2

image = cv2.imread("IMG_20260225_175648.jpg")
# image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
# image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
# print(image.shape)


model = cv2.CascadeClassifier('model.xml')

face = model.detectMultiScale(image)
# print(face)

n = len(face)
#این حلقه به ازای هر صورت تشخیص داده شده در تصویر یک مربع دور آن می کشد
#به عنوان مثال در این تصویر سه صورت تشخیص داده و سه تصویر با مربع تولید شده
for i in range(n):
    
    x , y , a , b = face[n-1]
    # print(x,y,a,b)
    image = cv2.rectangle(image, (x,y), (x+a, y+b), (0,0,0), 2)
    n -= 1
    
    cv2.imshow("Face Detect",image)
    cv2.waitKey(0)
    
    
cv2.destroyAllWindows()


