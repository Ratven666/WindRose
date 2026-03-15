# from whether_history import Wind
# from whether_history.HistoryDownloader import HistoryDownloader
#
#
# def main():
#     latitude = 44.7244
#     longitude = 37.7675
#
#     downloader = HistoryDownloader(
#         latitude=latitude,
#         longitude=longitude,
#         timezone="Europe/Moscow",
#         cls=Wind,
#         base_dir="data",
#         progress_filename="progress.json",
#     )
#
#     downloader.download_history(
#         start_date="1940-01-01",
#         end_date="2026-03-10",
#         chunk_days=2500,
#         timeout=10,
#         file_ext=".parquet",
#     )
#
#
# if __name__ == "__main__":
#     main()

from whether_history import Wind
from windrose import WindRose

import inspect
from windrose.WindRose import WindRose

print("WindRose defined in:", inspect.getfile(WindRose))


latitude = 44.7244
longitude = 37.7675

# 1. Загружаем исторические данные из директории с чанками
wind = Wind(latitude=latitude, longitude=longitude)
wind.load_from_directory("data/wind/lat_44.7244_lon_37.7675")
df = wind.whether_data

# 2. Создаём розу ветров: 16 секторов, шаг скорости 5 км/ч
wr = WindRose(n_directions=32, speed_step=5)
wr.fit(df)

# 3. Общая статистика по скорости и порывам
# print(wr.summary())

# print(wr.speed_table_)

print(wr.speed_table_)

# 4. Преобладающее направление
print("Преобладающее направление:", wr.dominant_direction())

# # 5. Интерактивный график скоростей в браузере
wr.plot(mode="speed", title="Новороссийск 1940–2026")
#
# # 6. Интерактивный график порывов
# wr.plot(mode="gusts", title="Новороссийск: порывы 1940–2026")
#
# # 7. Скорость + порывы вместе
# wr.plot(mode="both")

# 8. Сохранить PNG без показа
# wr.plot(mode="speed")
