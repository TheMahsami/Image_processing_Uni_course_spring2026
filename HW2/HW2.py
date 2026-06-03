import cv2
import numpy as np

block_size = 40      #اندازه هر مربع
rows = 8
cols = 14
gap_line = 1    #نوار بین ردیف ها

#در رابطه با نحوه صحیح شیفت دادن هر ردیف به مشکل خوردم و پرس و جو کردم
shifts = [0.0 , 0.33 , 0.66 , 0.33 , 0.0 , 0.33 , 0.66 , 0.33]

#مشخص کردن اندازه تصویر
height = rows * block_size + (rows-1) *gap_line
max_offset = int(max(shifts) * block_size)
width = cols * block_size + max_offset

#ابتدا یک تصویر سفید میسازیم
image = np.ones((height, width), dtype=np.uint8) * 255    #255برای سفید

for r in range(rows):
    #محاسبه آفست برای شیفت دادن هر ردیف
    offset = int(shifts[r % len(shifts)] * block_size)

    #مشخص کردن محدوده هر ردیف و خط زیر آن
    y_start = r * (block_size + gap_line)
    y_end = y_start + block_size
    cv2.line(image, (0,y_start) , (width,y_end) , 0 , 10)
    

    for c in range(cols + 1):
        x_start = c * block_size + offset
        x_end = x_start + block_size
        
        if x_start >= width:  #برای جلوگیری خروج تصویر از محدوده(در جهت رفع ارور قرار داده شده)
            break

        #تبدیل تصویر به یک تصویر سیاه سفید شطرنجی
        image[y_start:y_end, x_start:min(x_end, width)] = 0 if c%2 == 0 else 255
        
        #رسم خط خاکستری دور هر مربع با تابع آماده کتابخانه
        cv2.rectangle(image , (x_start, y_start) , (min(x_end, width)-1 , y_end-1) , 125 , 1)

    #نوار خاکستری زیر هر ردیف
    if r < rows - 1:
        image[y_end:y_end + gap_line, :] = 128

#ذخیره تصویر تولید شده
# cv2.imwrite('Final_Image.png', image)
cv2.imshow('test' , image)
cv2.waitKey(0)
cv2.destroyAllWindows()




# block_size = 60
# gap_line = 10
# border = 3

# #مشخص کردن ابعاد هر بلوک با توجه به کادر ها
# block_height = block_size + gap_line
# block_width = block_size + gap_line

# #مشخص کردن ابعاد تصویر
# height = (8 * block_height) + gap_line + (2*border)
# width = (14 * block_width) + gap_line + (2*border)

# #ابتدا یک تصویر سفید ایجاد میکنیم
# image = np.ones((height,width), dtype=np.uint8) * 255 #255 برای سفید بودن

# for r in range(8):
    
#     y_start = r * (block_size + gap_line)
#     y_end = y_start + block_size
    
#     for c in range(14 + 2):
        
#         x_start = c * (block_size + gap_line)
#         x_end = x_start + block_size
        
#         #تیدیل تصویر به یک تصویر شطرنجی سیاه و سفید
#         image[y_start:y_end , x_start:min(x_end , width)] = 0 if c % 2 == 0 else 255
        
       
#         #رسم کادر های خاکستری با استفاده از تابع آماده کتابخانه
#         cv2.rectangle(image, (x_start,y_start) , (min(x_end , width) - 1,y_end-1) , 128 , border)
        
#         #نوار خاکستری بین ردیف ها
#         if r < 7:
#             image[y_end:y_end+gap_line , :] = 128

# cv2.imshow('test' , image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
