#9.1
from PIL import image

try:
    image = image.open('image.jpg')
    image.show()

    width, height = image.size
    format = image.format
    mode = image.mode

    print("Информация об изображении:")
    print(f"Размер: {width} x {height} пикселей")
    print(f"Формат: {format}")
    print(f"Цветовая модель: {mode}")

except FileNotFoundError:
    print("Ошибка: файл 'image.jpg' не найден. Проверьте имя файла и его расположение.")
except Exception as e:
    print(f"Произошла ошибка: {e}")

#9.2
from PIL import image

try:
    image = image.open('image.jpg')
    image.show()

    image2 = image.copy()
    image2.save('copy_image')

    image2 = image.reduce(3)
    image2.save('res_image')
    print(f"\nУменьшенная копия сохранена как: {res_image}")

    image2_rotate_right = image.transpose(image.FLIP_LIET_RIGHT)
    image2_rotate.save('image2_rotate_right')
    print(f"Горизонтальное отражение сохранено как: {image2_rotate_right}")
    image2_rotate_top = image.transpose(image.FLIP_TOP_BOTTOM)
    image2_rotate.save('image2_rotate_top')
    print(f"Вертикальное отражение сохранено как: {image2_rotate_top}")

except Exception as e:
    print(f"Произошла ошибка: {e}")


#9.3
import os
from PIL import image, imageFilter

image = image.open ['1.jpg, 2.jpg, 3.jpg, 4.jpg, 5.jpg']
output_filter = 'processed_images'
if not os.path.exists (output_filter):
    os.path.makedirs(output_filter)

new_image = ['processed_1.jpg', 'processed_2.jpg', 'processed_3.jpg', 'processed_4.jpg', 'processed_5.jpg']
for i, filename in enumireate(image)
    try:
        with Image.open(image) as img:
            filtered_img = img.filter(ImageFilter.EMBOSS)
            output_path = os.path.join('output_filter', 'new_image')
            filtered_img.save(output_path)
            print(f"Обработан файл: {image} -> {new_image}")
    except FileNotFoundError:
        print(f"Ошибка: файл {filename} не найден!")
print("Обработка завершена!")


#9.4
from PIL import image
import os

input_folder = 'images'
output_folder = 'result'
watermark_file = 'watermark.png'

if not os.path.exists (output_folder):
    os.path.makedirs(output_folder)

watermark = image.open (watemark_file)

image_files = os.listdir(input_folder)

for filename in image_files
    input_path = os.path.join('input_folder', 'filename')
    img = image.open(input_path)
    position = (img.height - watemark.height - 10, img.wigth - watemark.wigth - 10)
    img.paste(watermark, position, watermark)

    output_path = os.path.join ('output_folder', 'wm_' + filename)
    img.save(output_path)
    print(f"Обработан файл: {filename}")
print("Готово! Все картинки с водяными знаками сохранены в папке 'result'")