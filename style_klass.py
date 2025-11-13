def timestamp_to_str(ts):
    return datetime.fromtimestamp(ts).strftime("%H:%M:%S")


axis_bottom = self.bottom_plot.getAxis('bottom')
axis_top = self.top_plot.getAxis('bottom')  # обе оси используют 'bottom'

if len(times_line) > 1:
    step = max(1, len(times_line) // 10)
    # создаем список тиков
    ticks = [
        (ts, timestamp_to_str(ts))
        for ts in times_line[::step]
    ]
    # устанавливаем одинаковые тики для обеих осей
    axis_bottom.setTicks([ticks])
    axis_top.setTicks([ticks])

# Обновляем подписи к осям
self.top_plot.setLabel('left', 'Значения')
self.top_plot.setLabel('bottom', 'Время')
self.bottom_plot.setLabel('left', 'Значения')
self.bottom_plot.setLabel('bottom', 'Время')