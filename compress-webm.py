import os
from moviepy import VideoFileClip 


def compress_video(input_path, output_path):
    print("Начинаем обработку веб-баннера...")

    clip = VideoFileClip(input_path)

    # 1. Оставляем 720p — золотой стандарт для баннеров
    clip_resized = clip.resized(width=1280)

    # 2. Убираем звук (обязательно для автовоспроизведения на сайтах)
    clip_muted = clip_resized.without_audio()

    print("Запускаем эффективное сжатие в WebM (VP9)...")

    # 3. Сохраняем сжатое видео
    clip_muted.write_videofile(
        output_path,
        fps=20,
        bitrate="1000k",      
        codec="libvpx-vp9",   
        # Заменили "-row-threaded" на универсальный "-threads 4"
        # Цифру 4 можно увеличить, если у вашего процессора много ядер
        ffmpeg_params=["-deadline", "good", "-cpu-used", "2", "-threads", "4"] 
    )


    clip.close()
    clip_resized.close()
    clip_muted.close()

    final_size = os.path.getsize(output_path) / (1024 * 1024)
    print(f"\nГотово! Баннер создан.")
    print(f"Итоговый вес файла: {final_size:.2f} МБ")


# --- НАСТРОЙКИ ПУТЕЙ ---
INPUT_VIDEO = "z9xd2frj6haov230m2y9rk31n01o1m0g.mp4"
OUTPUT_VIDEO = "compressed_banner.webm" 

compress_video(INPUT_VIDEO, OUTPUT_VIDEO)
