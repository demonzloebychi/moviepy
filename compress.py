import os
# В новой версии MoviePy импорт делается напрямую, без .editor
from moviepy import VideoFileClip 


def compress_video(input_path, output_path):
    print("Начинаем обработку видео...")

    # 1. Загружаем видео-файл
    clip = VideoFileClip(input_path)

    # 2. Уменьшаем разрешение до веб-стандарта 720p
    # В новой версии используется метод resized(width=...) вместо resize()
    clip_resized = clip.resized(width=1280)

    # 3. Полностью удаляем аудиодорожку
    # В новой версии используется метод without_audio()
    clip_muted = clip_resized.without_audio()

    print("Запускаем сжатие... Это может занять пару минут.")

    # 4. Сохраняем сжатое видео
    # В новой версии для отображения прогресса используется сap_logger='bar'
    # clip_muted.write_videofile(
    #     output_path,
    #     fps=20,
    #     bitrate="1200k",
    #     codec="libx264",
    #     preset="slow", 
    #     ffmpeg_params=["-crf", "22", "-movflags", "+faststart"],
    # )
    # clip_muted.write_videofile(
    #     output_path,
    #     fps=20,
    #     codec="libx264",
    #     preset="slow",  # Отличный выбор, делает файл еще компактнее
    #     ffmpeg_params=["-crf", "27", "-movflags", "+faststart"],
    # )
    clip_muted.write_videofile(
        output_path,
        fps=20,
        bitrate="1500k",  # Запас для динамичных сцен
        codec="libx264",
        preset="slow", 
        ffmpeg_params=["-movflags", "+faststart"],  # Строку -crf обязательно удалили!
    )


    # Закрываем файлы, чтобы освободить память
    clip.close()
    clip_resized.close()
    clip_muted.close()

    # Проверяем итоговый размер
    final_size = os.path.getsize(output_path) / (1024 * 1024)
    print(f"\nГотово! Видео успешно сжато.")
    print(f"Итоговый вес файла: {final_size:.2f} МБ")


# --- НАСТРОЙКИ ПУТЕЙ ---
# Убедитесь, что исходный файл лежит в папке ~/Desktop/moviepy и называется так же
INPUT_VIDEO = "Untitled.mp4"
OUTPUT_VIDEO = "compressed_banner.mp4"

compress_video(INPUT_VIDEO, OUTPUT_VIDEO)
