# PyraLanding

**PyraLanding** — это Python-библиотека для программатического создания лендингов и HTML-компонентов. Создавайте красивые, адаптивные веб-страницы на чистом Python с использованием fluent API.

## 🌟 Возможности

- **Fluent API** — Методы можно связывать в цепочки для чистого, читаемого кода
- **Встроенные темы** — Тёмная и светлая темы из коробки
- **Богатая библиотека компонентов** — 20+ готовых HTML-компонентов
- **Адаптивный дизайн** — Контейнеры и макеты на основе Flexbox
- **Без фронтенда** — Генерация полных HTML-страниц из Python
- **Кастомные стили** — Полный контроль над CSS-стилями

## 📦 Установка

```bash
pip install json5
```

## 🚀 Быстрый старт

```python
from main import App, Section, H1, Button, Container

# Создайте приложение
app = App().set_theme("dark").set_title("Моя лендинг-страница")

# Постройте контент
section = Section()
section.add_item(
    H1().set_text("Добро пожаловать в PyraLanding")
        .set_color("#ffffff")
        .set_align("center")
)
section.add_item(
    Button().set_text("Начать")
            .set_href("#signup")
            .set_background_color("#BB86FC")
)

app.add_item(section)

# Сгенерируйте HTML
html = app.compile()
print(html)
```

## 📚 Компоненты

### Текстовые компоненты

| Компонент | Описание |
|-----------|----------|
| `Text` | Встроенный текстовый span |
| `H1`–`H6` | Заголовки |

```python
H1().set_text("Главный заголовок").set_color("#333")
Text().set_text("Некоторый текст").set_font_size("14px")
```

### Компоненты макета

| Компонент | Описание |
|-----------|----------|
| `Container` | Flexbox-контейнер (вертикальный по умолчанию) |
| `RowContainer` | Горизонтальный flexbox-контейнер |
| `Section` | Семантический элемент section |
| `NavBar` | Навигационная панель с flexbox |
| `Footer` | Подвал страницы |
| `BtnContainer` | Контейнер, оптимизированный для кнопок |

```python
# Вертикальный контейнер
container = Container().set_orientation("vertical")

# Горизонтальный контейнер
row = RowContainer().set_align("center")

# Навигационная панель
nav = NavBar().set_align("space-between")
```

### Интерактивные компоненты

| Компонент | Описание |
|-----------|----------|
| `Button` | Кнопка-ссылка |
| `AuthForm` | Форма входа с AJAX-отправкой |
| `Logo` | Логотип бренда |

```python
Button().set_text("Нажми меня").set_href("/page")

AuthForm()
    .set_username_placeholder("Email")
    .set_password_placeholder("Пароль")
    .set_submit_text("Войти")
    .set_endpoint("/api/auth")
```

### Контентные компоненты

| Компонент | Описание |
|-----------|----------|
| `Card` | Карточка товара/контента |
| `Image` | Изображение |
| `Table` | Таблица данных |
| `Gallery` | Адаптивная галерея изображений |
| `GalleryItem` | Обёртка для элемента галереи |

```python
Card()
    .set_title("Название товара")
    .set_price("$99.99")
    .set_description("Описание товара")

Image()
    .set_src("photo.jpg")
    .set_alt("Описание")
    .set_size("300px", "200px")

Table()
    .set_headers(["Имя", "Возраст", "Город"])
    .add_rows([
        ["Алиса", "25", "Москва"],
        ["Боб", "30", "СПб"]
    ])
```

## 🎨 Стилизация

Все компоненты наследуются от `BaseComponent` и поддерживают следующие методы стилизации:

| Метод | Описание |
|-------|----------|
| `set_background_color(color)` | Установить цвет фона (hex или название) |
| `set_color(color)` | Установить цвет текста |
| `set_font_size(size)` | Установить размер шрифта |
| `set_align(align)` | Установить выравнивание текста |
| `add_style(key, value)` | Добавить любое CSS-свойство |

```python
component
    .set_background_color("#f0f0f0")
    .set_color("#333")
    .set_font_size("16px")
    .set_align("center")
    .add_style("border-radius", "8px")
    .add_style("padding", "20px")
```

### Допустимые значения выравнивания
`left`, `right`, `center`, `justify`, `start`, `end`, `flex-start`, `flex-end`, `space-between`, `space-around`

## 🎭 Темы

Компонент `App` поддерживает две встроенные темы:

```python
# Тёмная тема (по умолчанию)
app = App().set_theme("dark")

# Светлая тема
app = App().set_theme("light")
```

Темы автоматически стилизуют кнопки, формы, заголовки и другие компоненты.

## 📋 Полный пример

```python
from main import (
    App, NavBar, Logo, Button, Section,
    H1, H2, Text, Container, RowContainer,
    BtnContainer, Card, Gallery, GalleryItem, Image
)

# Инициализация приложения
app = App().set_title("Лендинг моего продукта").set_theme("dark")

# Навигация
nav = NavBar().set_align("space-between")
nav.add_items([
    Logo().set_text("BrandName"),
    BtnContainer().add_items([
        Button().set_text("Возможности").set_href("#features"),
        Button().set_text("Цены").set_href("#pricing"),
        Button().set_text("Контакты").set_href("#contact"),
    ])
])
app.add_item(nav)

# Герой-секция
hero = Section().set_background_color("#1e1e1e")
hero.add_items([
    H1().set_text("Создавайте лендинги на Python")
        .set_color("#ffffff")
        .set_align("center"),
    Text().set_text("Никакого HTML. Только чистый Python.")
        .set_color("#aaaaaa")
        .set_align("center"),
    BtnContainer().set_align("center").add_items([
        Button().set_text("Начать").set_href("#"),
    ])
])
app.add_item(hero)

# Секция возможностей
features = Section().set_align("center")
features.add_item(H2().set_text("Возможности"))

gallery = Gallery().set_columns(3)
gallery.add_items([
    GalleryItem().set_content("🚀 Быстрая разработка"),
    GalleryItem().set_content("🎨 Красивые темы"),
    GalleryItem().set_content("📱 Адаптивность"),
])
features.add_item(gallery)
app.add_item(features)

# Генерация HTML
with open("index.html", "w", encoding="utf-8") as f:
    f.write(app.compile())
```

## 🏗️ Архитектура

```
BaseComponent
├── Text
├── BaseHeading
│   ├── H1, H2, H3, H4, H5, H6
├── Button
├── Logo
├── Container
│   ├── RowContainer
│   └── BtnContainer
├── Section
├── NavBar
├── Footer
├── AuthForm
├── GalleryItem
├── Gallery
├── Card
├── Image
├── Table
└── App
```

## 🔧 Справочник API

### Методы BaseComponent

| Метод | Возвращает | Описание |
|-------|------------|----------|
| `set_background_color(color)` | `self` | Установить цвет фона |
| `set_color(color)` | `self` | Установить цвет текста |
| `set_font_size(size)` | `self` | Установить размер шрифта |
| `set_align(align)` | `self` | Установить выравнивание текста |
| `add_style(key, value)` | `self` | Добавить кастомный CSS |
| `add_item(component)` | `self` | Добавить дочерний компонент |
| `add_items(components)` | `self` | Добавить несколько дочерних элементов |
| `compile()` | `str` | Сгенерировать HTML-строку |

### Методы App

| Метод | Возвращает | Описание |
|-------|------------|----------|
| `set_theme(theme)` | `self` | Установить тему "dark" или "light" |
| `set_title(title)` | `self` | Установить заголовок страницы |
| `get_css()` | `str` | Получить CSS темы |
| `compile()` | `str` | Сгенерировать полный HTML-документ |

## 📄 Лицензия

MIT License

