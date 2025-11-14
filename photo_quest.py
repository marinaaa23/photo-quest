import pygame
import random
import sys
import time
import os
import math

# Инициализация Pygame
pygame.init()

# Размеры окна
WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Photo Quest • Профессиональный фото-симулятор")

# Цветовая палитра
COLORS = {
    'bg': (10, 15, 25),
    'card': (25, 35, 50),
    'card_light': (35, 45, 65),
    'accent': (0, 200, 255),
    'accent_dark': (0, 150, 200),
    'text': (240, 245, 255),
    'text_secondary': (180, 190, 210),
    'success': (0, 230, 150),
    'warning': (255, 180, 70),
    'error': (255, 90, 90),
    'border': (60, 80, 120)
}

# Шрифты
title_font = pygame.font.Font(None, 42)
header_font = pygame.font.Font(None, 28)
body_font = pygame.font.Font(None, 22)
small_font = pygame.font.Font(None, 18)
icon_font = pygame.font.Font(None, 32)

def draw_rounded_rect(surface, rect, color, corner_radius=15):
    """Рисует скругленный прямоугольник"""
    x, y, width, height = rect
    pygame.draw.rect(surface, color, rect, border_radius=corner_radius)
    pygame.draw.rect(surface, COLORS['border'], rect, 2, border_radius=corner_radius)

def draw_stat_card(x, y, width, height, title, value, icon="●"):
    """Рисует карточку статистики"""
    draw_rounded_rect(screen, (x, y, width, height), COLORS['card'])
    
    # Иконка
    icon_surf = icon_font.render(icon, True, COLORS['accent'])
    screen.blit(icon_surf, (x + 15, y + 15))
    
    # Заголовок
    title_surf = small_font.render(title, True, COLORS['text_secondary'])
    screen.blit(title_surf, (x + 50, y + 15))
    
    # Значение
    value_surf = header_font.render(str(value), True, COLORS['text'])
    screen.blit(value_surf, (x + 50, y + 35))

def draw_progress_bar(x, y, width, height, progress, color=COLORS['accent']):
    """Рисует прогресс-бар"""
    # Фон
    draw_rounded_rect(screen, (x, y, width, height), COLORS['card_light'])
    
    # Заполнение
    if progress > 0:
        fill_width = max(20, int(width * progress))
        draw_rounded_rect(screen, (x, y, fill_width, height), color)
    
    # Обводка
    pygame.draw.rect(screen, COLORS['border'], (x, y, width, height), 2, border_radius=height//2)

def create_gradient(width, height, start_color, end_color, vertical=True):
    """Создает градиентную поверхность"""
    gradient = pygame.Surface((width, height))
    if vertical:
        for y in range(height):
            ratio = y / height
            r = int(start_color[0] + (end_color[0] - start_color[0]) * ratio)
            g = int(start_color[1] + (end_color[1] - start_color[1]) * ratio)
            b = int(start_color[2] + (end_color[2] - start_color[2]) * ratio)
            pygame.draw.line(gradient, (r, g, b), (0, y), (width, y))
    else:
        for x in range(width):
            ratio = x / width
            r = int(start_color[0] + (end_color[0] - start_color[0]) * ratio)
            g = int(start_color[1] + (end_color[1] - start_color[1]) * ratio)
            b = int(start_color[2] + (end_color[2] - start_color[2]) * ratio)
            pygame.draw.line(gradient, (r, g, b), (x, 0), (x, height))
    return gradient

def create_realistic_images():
    """Создает более реалистичные изображения"""
    images = {}
    
    # Портрет
    portrait = pygame.Surface((400, 250))
    # Градиентный фон
    bg_gradient = create_gradient(400, 250, (60, 80, 120), (30, 40, 70))
    portrait.blit(bg_gradient, (0, 0))
    # Лицо
    pygame.draw.ellipse(portrait, (255, 220, 180), (150, 80, 100, 120))
    # Волосы
    pygame.draw.ellipse(portrait, (80, 50, 30), (145, 70, 110, 40))
    # Глаза
    pygame.draw.ellipse(portrait, (255, 255, 255), (170, 120, 15, 10))
    pygame.draw.ellipse(portrait, (255, 255, 255), (215, 120, 15, 10))
    pygame.draw.ellipse(portrait, (50, 100, 150), (173, 122, 8, 8))
    pygame.draw.ellipse(portrait, (50, 100, 150), (218, 122, 8, 8))
    # Рот
    pygame.draw.arc(portrait, (200, 100, 100), (180, 150, 40, 20), 3.14, 6.28, 2)
    # Плечи
    pygame.draw.rect(portrait, (200, 170, 140), (140, 200, 120, 40))
    images["portrait"] = portrait
    
    # Пейзаж
    landscape = pygame.Surface((400, 250))
    # Небо
    sky_gradient = create_gradient(400, 150, (135, 206, 235), (100, 150, 200))
    landscape.blit(sky_gradient, (0, 0))
    # Горы
    pygame.draw.polygon(landscape, (120, 120, 120), [(0, 150), (100, 50), (200, 150)])
    pygame.draw.polygon(landscape, (100, 100, 100), [(150, 150), (250, 80), (350, 150), (400, 150)])
    # Снег на горах
    pygame.draw.polygon(landscape, (255, 255, 255), [(90, 70), (100, 50), (110, 70)])
    pygame.draw.polygon(landscape, (255, 255, 255), [(240, 100), (250, 80), (260, 100)])
    # Земля
    ground_gradient = create_gradient(400, 100, (100, 130, 70), (80, 110, 50))
    landscape.blit(ground_gradient, (0, 150))
    # Деревья
    for x in [50, 150, 300, 350]:
        pygame.draw.rect(landscape, (120, 80, 50), (x, 130, 15, 40))
        pygame.draw.circle(landscape, (60, 100, 60), (x+7, 110), 25)
    images["landscape"] = landscape
    
    # Город
    city = pygame.Surface((400, 250))
    # Небо
    city_sky = create_gradient(400, 150, (70, 70, 100), (40, 40, 70))
    city.blit(city_sky, (0, 0))
    # Здания
    buildings = [
        (50, 80, 40, 120), (100, 60, 35, 140), (150, 40, 50, 160),
        (220, 70, 45, 130), (280, 50, 60, 150), (350, 30, 40, 170)
    ]
    for x, y, w, h in buildings:
        building_color = (random.randint(80, 120), random.randint(80, 120), random.randint(100, 140))
        pygame.draw.rect(city, building_color, (x, y, w, h))
        # Окна
        for floor in range(3):
            for col in range(2):
                if random.random() > 0.3:  # Некоторые окна светятся
                    window_color = (255, 255, 200) if random.random() > 0.5 else (255, 200, 100)
                    pygame.draw.rect(city, window_color, (x + 5 + col*15, y + 20 + floor*25, 8, 12))
    # Дорога
    pygame.draw.rect(city, (60, 60, 70), (0, 190, 400, 60))
    # Разметка
    for x in range(20, 380, 40):
        pygame.draw.rect(city, (255, 255, 255), (x, 218, 20, 4))
    images["city"] = city
    
    # Макросъемка
    macro = pygame.Surface((400, 250))
    # Фон
    macro_bg = create_gradient(400, 250, (200, 230, 180), (150, 200, 140))
    macro.blit(macro_bg, (0, 0))
    # Стебель
    pygame.draw.rect(macro, (80, 150, 80), (195, 120, 10, 80))
    # Листья
    pygame.draw.ellipse(macro, (100, 180, 100), (170, 130, 60, 30))
    pygame.draw.ellipse(macro, (100, 180, 100), (180, 160, 50, 25))
    # Цветок
    pygame.draw.circle(macro, (255, 100, 100), (200, 110), 25)
    # Лепестки
    for angle in range(0, 360, 60):
        rad = math.radians(angle)
        x = 200 + math.cos(rad) * 20
        y = 110 + math.sin(rad) * 20
        pygame.draw.circle(macro, (255, 150, 150), (x, y), 15)
    # Центр цветка
    pygame.draw.circle(macro, (255, 200, 100), (200, 110), 12)
    images["macro"] = macro
    
    # Животное
    animal = pygame.Surface((400, 250))
    # Фон
    animal_bg = create_gradient(400, 250, (180, 200, 150), (140, 170, 120))
    animal.blit(animal_bg, (0, 0))
    # Тело оленя
    pygame.draw.ellipse(animal, (180, 140, 100), (150, 130, 120, 70))
    # Голова
    pygame.draw.ellipse(animal, (200, 160, 120), (260, 110, 60, 50))
    # Ноги
    for x in [160, 190, 230, 260]:
        pygame.draw.rect(animal, (180, 140, 100), (x, 200, 15, 40))
    # Уши
    pygame.draw.ellipse(animal, (200, 160, 120), (270, 100, 10, 20))
    pygame.draw.ellipse(animal, (200, 160, 120), (300, 100, 10, 20))
    # Глаза
    pygame.draw.circle(animal, (0, 0, 0), (285, 130), 4)
    # Рога
    pygame.draw.line(animal, (150, 120, 80), (275, 110), (265, 80), 3)
    pygame.draw.line(animal, (150, 120, 80), (295, 110), (305, 80), 3)
    images["animal"] = animal
    
    # Архитектура
    architecture = pygame.Surface((400, 250))
    # Небо
    arch_sky = create_gradient(400, 150, (200, 220, 240), (150, 180, 210))
    architecture.blit(arch_sky, (0, 0))
    # Историческое здание
    pygame.draw.rect(architecture, (220, 200, 180), (100, 80, 200, 120))
    # Колонны
    for x in [120, 160, 240, 280]:
        pygame.draw.rect(architecture, (240, 230, 210), (x, 60, 20, 140))
    # Купол
    pygame.draw.ellipse(architecture, (200, 180, 150), (150, 30, 100, 60))
    # Окна
    for x in [130, 190, 210, 270]:
        pygame.draw.rect(architecture, (100, 150, 200), (x, 120, 20, 30))
    # Двери
    pygame.draw.rect(architecture, (120, 80, 60), (180, 150, 40, 50))
    # Декор
    pygame.draw.rect(architecture, (180, 160, 140), (100, 75, 200, 5))
    images["architecture"] = architecture
    
    # Ночь
    night = pygame.Surface((400, 250))
    # Ночное небо
    night_sky = create_gradient(400, 180, (10, 15, 40), (5, 10, 25))
    night.blit(night_sky, (0, 0))
    # Луна
    pygame.draw.circle(night, (250, 250, 200), (320, 60), 25)
    # Звезды
    for _ in range(50):
        x = random.randint(10, 390)
        y = random.randint(10, 170)
        size = random.randint(1, 2)
        brightness = random.randint(200, 255)
        pygame.draw.circle(night, (brightness, brightness, brightness), (x, y), size)
    # Город внизу
    pygame.draw.rect(night, (20, 20, 30), (0, 180, 400, 70))
    # Огни города
    for x in range(20, 380, 15):
        if random.random() > 0.4:
            color = random.choice([(255, 100, 100), (100, 255, 100), (100, 100, 255), (255, 255, 100)])
            pygame.draw.circle(night, color, (x, 200), 2)
            # Отблеск
            pygame.draw.circle(night, (*color, 100), (x, 200), 4, 1)
    images["night"] = night
    
    return images

# Данные игры
photo_types = ["portrait", "landscape", "city", "macro", "animal", "architecture", "night"]
photo_names = {
    "portrait": "Портрет человека",
    "landscape": "Горный пейзаж",
    "city": "Городской пейзаж",
    "macro": "Макросъемка цветка",
    "animal": "Фото животного",
    "architecture": "Архитектурный снимок",
    "night": "Ночная фотография"
}

locations = [
    "Центральный парк",
    "Городская площадь",
    "Горный хребет",
    "Ботанический сад",
    "Исторический район",
    "Морская набережная",
    "Смотровая площадка"
]

location_descriptions = [
    "Отличное место для портретов и съемки природы",
    "Идеально для городской фотографии и архитектуры",
    "Панорамные виды и природные ландшафты",
    "Макросъемка растений и цветов",
    "Исторические здания и уличная фотография",
    "Водные пейзажи и закатные кадры",
    "Ночная съемка и городские огни"
]

class Game:
    def __init__(self):
        self.remaining_time = 180
        self.score = 0
        self.current_location = 0
        self.target_photos = random.sample(photo_types, 4)
        self.completed_photos = []
        self.camera_energy = 100
        self.start_time = time.time()
        self.message = "Добро пожаловать в Photo Quest! Снимайте фото (ПРОБЕЛ) и меняйте локации (→)"
        self.message_timer = 180
        self.message_type = "info"
        self.camera_shutter = False
        self.shutter_timer = 0
        
    def take_photo(self, photo_type):
        if self.camera_energy <= 0:
            self.show_message("❌ Камера разряжена! Смените локацию для подзарядки.", "error")
            return False
            
        self.camera_shutter = True
        self.shutter_timer = 15
        
        if photo_type in self.target_photos and photo_type not in self.completed_photos:
            self.completed_photos.append(photo_type)
            self.score += 100
            self.camera_energy -= 15  # Тратится энергия на фото
            self.show_message(f"✅ Отлично! {photo_names[photo_type]}! +100 очков (-15 энергии)", "success")
            return True
        else:
            self.camera_energy -= 10  # Тратится энергия даже на неудачное фото
            self.show_message("❌ Это не то, что нужно для задания! (-10 энергии)", "error")
            return False
    
    def change_location(self):
        self.current_location = (self.current_location + 1) % len(locations)
        self.camera_energy = min(100, self.camera_energy + 25)  # Подзарядка при смене локации
        self.show_message(f"📍 Перемещение: {locations[self.current_location]}! (+25 энергии)", "info")
    
    def show_message(self, text, msg_type="info"):
        self.message = text
        self.message_timer = 180
        self.message_type = msg_type
    
    def update_time(self):
        elapsed = time.time() - self.start_time
        self.remaining_time = max(0, 180 - elapsed)
        if self.message_timer > 0:
            self.message_timer -= 1
        if self.shutter_timer > 0:
            self.shutter_timer -= 1
        else:
            self.camera_shutter = False
    
    def is_game_over(self):
        return (self.remaining_time <= 0 or
                len(self.completed_photos) == len(self.target_photos) or
                self.camera_energy <= 0)

def draw_clean_ui(game, images):
    # Фон
    screen.fill(COLORS['bg'])
    
    # Верхняя панель с заголовком
    draw_rounded_rect(screen, (20, 20, WIDTH-40, 80), COLORS['card'])
    
    # Заголовок
    title = title_font.render("PHOTO QUEST", True, COLORS['accent'])
    subtitle = small_font.render("Профессиональный фото-симулятор", True, COLORS['text_secondary'])
    screen.blit(title, (50, 35))
    screen.blit(subtitle, (50, 65))
    
    # Статистика
    draw_stat_card(50, 120, 200, 70, "ВРЕМЯ", f"{int(game.remaining_time)}с", "⏱️")
    draw_stat_card(270, 120, 150, 70, "СЧЕТ", game.score, "⭐")
    
    # Энергия с цветовым индикатором
    energy_color = COLORS['success'] if game.camera_energy > 50 else COLORS['warning'] if game.camera_energy > 20 else COLORS['error']
    draw_stat_card(440, 120, 200, 70, "ЭНЕРГИЯ", f"{game.camera_energy}%", "🔋")
    
    draw_stat_card(660, 120, 200, 70, "ПРОГРЕСС",
                  f"{len(game.completed_photos)}/{len(game.target_photos)}", "📊")
    
    # Основная область - две колонки
    left_panel = pygame.Rect(50, 210, 500, 520)
    right_panel = pygame.Rect(580, 210, 570, 520)
    
    # Левая колонка - видоискатель
    draw_viewfinder(game, images, left_panel)
    
    # Правая колонка - задания и управление
    draw_assignments_panel(game, right_panel)
    
    # Уведомления
    if game.message_timer > 0:
        draw_notification(game)
    
    # Подсказка по энергии
    if game.camera_energy < 30:
        energy_warning = small_font.render("⚡ Мало энергии! Смените локацию для подзарядки", True, COLORS['warning'])
        screen.blit(energy_warning, (WIDTH//2 - energy_warning.get_width()//2, HEIGHT - 30))

def draw_viewfinder(game, images, panel_rect):
    # Панель видоискателя
    draw_rounded_rect(screen, panel_rect, COLORS['card'])
    
    # Заголовок
    header = header_font.render("ВИДОИСКАТЕЛЬ КАМЕРЫ", True, COLORS['text'])
    screen.blit(header, (panel_rect.x + 20, panel_rect.y + 20))
    
    # Область изображения
    img_rect = pygame.Rect(panel_rect.x + 50, panel_rect.y + 60, 400, 250)
    
    if game.camera_shutter:
        # Эффект вспышки
        pygame.draw.rect(screen, (255, 255, 255), img_rect)
        flash_text = header_font.render("📸 СНИМОК!", True, COLORS['bg'])
        screen.blit(flash_text, (img_rect.centerx - flash_text.get_width()//2,
                               img_rect.centery - flash_text.get_height()//2))
    else:
        # Текущее изображение
        location_to_photo = {
            0: "animal", 1: "architecture", 2: "landscape",
            3: "macro", 4: "portrait", 5: "city", 6: "night"
        }
        img_type = location_to_photo.get(game.current_location, "landscape")
        current_image = images[img_type]
        screen.blit(current_image, img_rect)
        
        # Сетка камеры (полупрозрачная)
        grid_surface = pygame.Surface((400, 250), pygame.SRCALPHA)
        for i in range(1, 3):
            pygame.draw.line(grid_surface, (255, 255, 255, 50),
                           (0, i*83), (400, i*83), 1)
        for i in range(1, 3):
            pygame.draw.line(grid_surface, (255, 255, 255, 50),
                           (i*133, 0), (i*133, 250), 1)
        screen.blit(grid_surface, img_rect)
        
        # Прицел
        pygame.draw.circle(screen, (255, 50, 50), img_rect.center, 20, 2)
        crosshair = body_font.render("+", True, (255, 50, 50))
        screen.blit(crosshair, (img_rect.centerx - 5, img_rect.centery - 8))
    
    # Управление под изображением
    controls_y = panel_rect.y + 330
    draw_rounded_rect(screen, (panel_rect.x + 50, controls_y, 400, 150), COLORS['card_light'])
    
    controls_header = header_font.render("УПРАВЛЕНИЕ", True, COLORS['text'])
    screen.blit(controls_header, (panel_rect.x + 70, controls_y + 20))
    
    controls = [
        ("ПРОБЕЛ", "Сделать снимок (-15 энергии)"),
        ("СТРЕЛКА ВПРАВО", "Следующая локация (+25 энергии)"),
        ("R", "Перезапуск игры")
    ]
    
    for i, (key, desc) in enumerate(controls):
        key_text = body_font.render(key, True, COLORS['accent'])
        desc_text = small_font.render(desc, True, COLORS['text_secondary'])
        screen.blit(key_text, (panel_rect.x + 70, controls_y + 60 + i*30))
        screen.blit(desc_text, (panel_rect.x + 200, controls_y + 60 + i*30))

def draw_assignments_panel(game, panel_rect):
    # Основная панель заданий
    draw_rounded_rect(screen, panel_rect, COLORS['card'])
    
    # Заголовок заданий
    header = header_font.render("ФОТО-ЗАДАНИЯ", True, COLORS['text'])
    screen.blit(header, (panel_rect.x + 20, panel_rect.y + 20))
    
    # Прогресс
    progress = len(game.completed_photos) / len(game.target_photos)
    progress_text = small_font.render(f"Выполнено: {len(game.completed_photos)}/{len(game.target_photos)}",
                                    True, COLORS['text_secondary'])
    screen.blit(progress_text, (panel_rect.x + 20, panel_rect.y + 50))
    draw_progress_bar(panel_rect.x + 20, panel_rect.y + 75, 500, 10, progress)
    
    # Список заданий
    y_start = panel_rect.y + 100
    for i, photo in enumerate(game.target_photos):
        task_rect = pygame.Rect(panel_rect.x + 20, y_start + i*70, 520, 60)
        draw_rounded_rect(screen, task_rect, COLORS['card_light'])
        
        if photo in game.completed_photos:
            status_icon = "✅"
            status_color = COLORS['success']
            status_text = "ВЫПОЛНЕНО"
        else:
            status_icon = "⭕"
            status_color = COLORS['text_secondary']
            status_text = "В ПРОЦЕССЕ"
        
        # Иконка статуса
        icon = body_font.render(status_icon, True, status_color)
        screen.blit(icon, (task_rect.x + 15, task_rect.y + 20))
        
        # Текст задания
        task_text = body_font.render(photo_names[photo], True, COLORS['text'])
        screen.blit(task_text, (task_rect.x + 50, task_rect.y + 15))
        
        # Статус
        status_text_surf = small_font.render(status_text, True, status_color)
        screen.blit(status_text_surf, (task_rect.x + 50, task_rect.y + 35))
    
    # Информация о локации
    loc_y = panel_rect.y + 400
    draw_rounded_rect(screen, (panel_rect.x + 20, loc_y, 520, 90), COLORS['card_light'])
    
    loc_header = header_font.render("ТЕКУЩАЯ ЛОКАЦИЯ", True, COLORS['text'])
    screen.blit(loc_header, (panel_rect.x + 40, loc_y + 15))
    
    loc_name = body_font.render(locations[game.current_location], True, COLORS['accent'])
    screen.blit(loc_name, (panel_rect.x + 40, loc_y + 45))
    
    loc_desc = small_font.render(location_descriptions[game.current_location], True, COLORS['text_secondary'])
    screen.blit(loc_desc, (panel_rect.x + 40, loc_y + 65))

def draw_notification(game):
    """Рисует уведомление"""
    if game.message_timer > 0:
        color_map = {
            "success": COLORS['success'],
            "error": COLORS['error'],
            "info": COLORS['accent']
        }
        color = color_map.get(game.message_type, COLORS['accent'])
        
        # Фон уведомления
        notif_rect = pygame.Rect(WIDTH//2 - 250, 50, 500, 50)
        draw_rounded_rect(screen, notif_rect, COLORS['card'])
        pygame.draw.rect(screen, color, notif_rect, 2, border_radius=15)
        
        # Текст уведомления
        msg_surf = body_font.render(game.message, True, color)
        screen.blit(msg_surf, (WIDTH//2 - msg_surf.get_width()//2, 65))

def draw_game_over(game):
    """Экран завершения игры"""
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 200))
    screen.blit(overlay, (0, 0))
    
    # Основная карточка
    card_rect = pygame.Rect(WIDTH//2 - 300, HEIGHT//2 - 150, 600, 300)
    draw_rounded_rect(screen, card_rect, COLORS['card'])
    
    # Статус
    if len(game.completed_photos) == len(game.target_photos):
        status = "🎉 МИССИЯ ВЫПОЛНЕНА!"
        status_color = COLORS['success']
    elif game.remaining_time <= 0:
        status = "⏰ ВРЕМЯ ВЫШЛО"
        status_color = COLORS['warning']
    else:
        status = "🔋 КАМЕРА РАЗРЯЖЕНА"
        status_color = COLORS['error']
    
    status_surf = title_font.render(status, True, status_color)
    screen.blit(status_surf, (WIDTH//2 - status_surf.get_width()//2, HEIGHT//2 - 120))
    
    # Статистика
    stats = [
        f"Финальный счет: {game.score}",
        f"Выполнено заданий: {len(game.completed_photos)}/{len(game.target_photos)}",
        f"Оставшееся время: {int(game.remaining_time)}с",
        f"Уровень энергии: {game.camera_energy}%"
    ]
    
    for i, stat in enumerate(stats):
        stat_surf = body_font.render(stat, True, COLORS['text'])
        screen.blit(stat_surf, (WIDTH//2 - stat_surf.get_width()//2, HEIGHT//2 - 60 + i*30))
    
    # Кнопка рестарта
    restart_rect = pygame.Rect(WIDTH//2 - 100, HEIGHT//2 + 50, 200, 50)
    draw_rounded_rect(screen, restart_rect, COLORS['accent'])
    restart_text = body_font.render("НОВАЯ ИГРА (R)", True, COLORS['bg'])
    screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 65))
    
    # Подсказка
    hint_text = small_font.render("Нажмите R для начала новой игры", True, COLORS['text_secondary'])
    screen.blit(hint_text, (WIDTH//2 - hint_text.get_width()//2, HEIGHT//2 + 110))

def main():
    game = Game()
    clock = pygame.time.Clock()
    images = create_realistic_images()
    
    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()
        mouse_clicked = False
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                if not game.is_game_over():
                    if event.key == pygame.K_SPACE:
                        location_to_photo = {
                            0: "animal", 1: "architecture", 2: "landscape",
                            3: "macro", 4: "portrait", 5: "city", 6: "night"
                        }
                        current_photo_type = location_to_photo.get(game.current_location, "landscape")
                        game.take_photo(current_photo_type)
                    elif event.key == pygame.K_RIGHT:
                        game.change_location()
                # Кнопка R работает всегда, даже когда игра окончена
                if event.key == pygame.K_r:
                    game = Game()  # Создаем новую игру
            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_clicked = True
        
        # Обновление
        game.update_time()
        
        # Отрисовка
        draw_clean_ui(game, images)
        
        if game.is_game_over():
            draw_game_over(game)
            
            # Проверка клика по кнопке "Новая игра"
            restart_rect = pygame.Rect(WIDTH//2 - 100, HEIGHT//2 + 50, 200, 50)
            if restart_rect.collidepoint(mouse_pos) and mouse_clicked:
                game = Game()
        
        pygame.display.flip()
        clock.tick(60)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
