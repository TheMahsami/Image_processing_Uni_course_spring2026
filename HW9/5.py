import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread("Fig0114(b)(pills).tif")
image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

#برای اجرای کنی نویز احتمالی را حذف می کنیم
blur = cv2.GaussianBlur(image, (3,3), 0)

#با کنی لبه های تصویر را استخراج می کنیم
edges = cv2.Canny(blur, 100, 200)

#با reter external دور تا دور لبه های مشخص شده را به عنوان کانتور در نظر می گیریم
c, _ = cv2.findContours(edges,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)

result = image.copy()

cv2.drawContours(result,c,-1,(255,255,0),3)

plt.figure(figsize=(10,10))

plt.imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
plt.title("Result")

plt.show()


from collections import deque

image = cv2.imread("Fig0109(a)(taxol-anti-cancer agent).tif")
image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

rows, cols = image.shape

#نقطه شروع
seed = (0,0)

#مقدار آستانه با تست و تکرار به دست آمد
threshold = 85

result = np.zeros_like(image)

#پیکسل ها و همسایه های بررسی شده
visited = np.zeros_like(image, dtype=bool)

queue = deque([seed])

seed_value = image[seed]

#4 connectivity
neighbors = [(-1,0),(1,0),(0,-1),(0,1)]

#تا زمانی که همسایه ای جهت بررسی وجود دارد
while queue:
    x, y = queue.popleft()

    if visited[x,y]:
        continue

    visited[x,y] = True

    #معیار اختلاف با تفاضل و قدر مطلق
    if abs(int(image[x,y]) - int(seed_value)) < threshold:

        result[x,y] = 255

        for dx, dy in neighbors:

            nx = x + dx
            ny = y + dy

            if (0 <= nx < rows and 0 <= ny < cols):
                queue.append((nx, ny))
                
plt.imshow(result, cmap='gray')
plt.title("Result")
plt.axis('off')
plt.show()