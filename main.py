import json5
import style

class BaseComponent:
    def __init__(self):
        self._styles = {}
        self._children = []

    def _normalize_color(self, color):
        if not color:
            return None
        return color if color.startswith("#") else f"#{color}"

    def set_background_color(self, color):
        self._styles['background-color'] = self._normalize_color(color)
        return self

    def set_color(self, color):
        self._styles['color'] = self._normalize_color(color)
        return self

    def set_align(self, align):
        valid_aligns = ['left', 'right', 'center', 'justify', 'start', 'end',
                        'flex-start', 'flex-end', 'space-between', 'space-around']
        if align in valid_aligns:
            self._styles['text-align'] = align
        return self

    def set_font_size(self, size):
        self._styles['font-size'] = str(size)
        return self

    def add_style(self, key, value):
        if value is not None:
            self._styles[key] = value
        return self

    def get_style_str(self):
        if not self._styles:
            return ""
        styles_parts = [f"{k}: {v}" for k, v in self._styles.items()]
        return f'style="{"; ".join(styles_parts)}"'

    def add_item(self, item):
        self._children.append(item)
        return self

    def add_items(self, items):
        for item in items:
            self.add_item(item)
        return self

    def compile_children(self):
        return "".join([item.compile() for item in self._children])

    def compile(self):
        raise NotImplementedError("Каждый компонент должен иметь свой метод compile()")


class Text(BaseComponent):
    def __init__(self):
        super().__init__()
        self.content = ""

    def set_text(self, text):
        self.content = text
        return self

    def compile(self):
        style_attr = self.get_style_str()
        tag_content = f'<span {style_attr}>{self.content}</span>' if style_attr else f'<span>{self.content}</span>'
        return tag_content


class BaseHeading(BaseComponent):
    tag_name = "h1"

    def __init__(self):
        super().__init__()
        self.text = ""

    def set_text(self, text):
        self.text = text
        return self

    def compile(self):
        style_attr = self.get_style_str()
        if style_attr:
            return f'<{self.tag_name} {style_attr}>{self.text}</{self.tag_name}>'
        return f'<{self.tag_name}>{self.text}</{self.tag_name}>'


class H1(BaseHeading): tag_name = "h1"


class H2(BaseHeading): tag_name = "h2"


class H3(BaseHeading): tag_name = "h3"


class H4(BaseHeading): tag_name = "h4"


class H5(BaseHeading): tag_name = "h5"


class H6(BaseHeading): tag_name = "h6"


class Button(BaseComponent):
    def __init__(self):
        super().__init__()
        self.text = ""
        self.href = "#"

    def set_text(self, text):
        self.text = text
        return self

    def set_href(self, href):
        self.href = href
        return self

    def compile(self):
        style_attr = self.get_style_str()
        if style_attr:
            return f'<a class="link-button" href="{self.href}" {style_attr}>{self.text}</a>'
        return f'<a class="link-button" href="{self.href}">{self.text}</a>'


class Logo(BaseComponent):
    def __init__(self):
        super().__init__()
        self.text = ""
        self.add_style('font-weight', 'bold')
        self.add_style('font-size', '1.2em')

    def set_text(self, text):
        self.text = text
        return self

    def compile(self):
        style_attr = self.get_style_str()
        return f'<div class="logo" {style_attr}>{self.text}</div>'


class Container(BaseComponent):
    def __init__(self):
        super().__init__()
        self.orientation = "column"

    def set_orientation(self, orientation):
        self.orientation = "column" if orientation == "vertical" else "row"
        return self

    def compile(self):
        content = self.compile_children()

        self.add_style('display', 'flex')
        self.add_style('flex-direction', self.orientation)
        self.add_style('gap', '10px')

        if 'text-align' in self._styles:
            val = self._styles.pop('text-align')
            self.add_style('justify-content', val)

        style_attr = self.get_style_str()
        class_name = "row-container" if self.orientation == "row" else "container-div"

        return f'<div class="{class_name}" {style_attr}>{content}</div>' if style_attr else f'<div class="{class_name}">{content}</div>'


class RowContainer(Container):
    def __init__(self):
        super().__init__()
        self.set_orientation("horizontal")


class BtnContainer(Container):
    def compile(self):
        content = self.compile_children()
        self.add_style('display', 'flex')
        self.add_style('flex-wrap', 'wrap')
        self.add_style('gap', '10px')

        if 'text-align' in self._styles:
            val = self._styles.pop('text-align')
            self.add_style('justify-content', val)

        style_attr = self.get_style_str()
        return f'<div class="btn-container" {style_attr}>{content}</div>' if style_attr else f'<div class="btn-container">{content}</div>'


class Section(BaseComponent):
    def compile(self):
        content = self.compile_children()
        style_attr = self.get_style_str()
        return f'<section {style_attr}>{content}</section>' if style_attr else f'<section>{content}</section>'


class NavBar(BaseComponent):
    def __init__(self):
        super().__init__()

    def set_align(self, align):
        self.add_style('justify-content', align)
        return self

    def compile(self):
        content = self.compile_children()
        self.add_style('display', 'flex')
        style_attr = self.get_style_str()
        return f'<nav {style_attr}>{content}</nav>' if style_attr else f'<nav>{content}</nav>'


class Footer(BaseComponent):
    def compile(self):
        content = self.compile_children()
        style_attr = self.get_style_str()
        return f'<footer {style_attr}>{content}</footer>' if style_attr else f'<footer>{content}</footer>'


class AuthForm(BaseComponent):
    def __init__(self):
        super().__init__()
        self.username_placeholder = "Username"
        self.password_placeholder = "Password"
        self.submit_text = "Войти"
        self.action = ""
        self.method = "POST"
        self.endpoint = ""  # Адрес сервера для отправки данных

        self.add_style('max-width', '300px')
        self.add_style('margin', '20px auto')
        self.add_style('display', 'flex')
        self.add_style('flex-direction', 'column')

    def set_username_placeholder(self, text):
        self.username_placeholder = text
        return self

    def set_password_placeholder(self, text):
        self.password_placeholder = text
        return self

    def set_submit_text(self, text):
        self.submit_text = text
        return self

    def set_action(self, url):
        self.action = url
        self.endpoint = url  # Также сохраняем как endpoint
        return self

    def set_endpoint(self, url):
        """Устанавливаем адрес API для отправки данных"""
        self.endpoint = url
        return self

    def set_max_width(self, width):
        self.add_style('max-width', width)
        return self

    def compile(self):
        style_attr = self.get_style_str()

        # Скрипт для отправки данных на сервер без перезагрузки страницы
        script = f"""
        <script>
            var form = document.getElementById('authForm');

            form.onsubmit = function(event) {{
                event.preventDefault(); // Останавливаем перезагрузку страницы

                // Получаем данные из полей
                var username = form.querySelector('input[name="username"]').value;
                var password = form.querySelector('input[name="password"]').value;

                // Адрес сервера
                var url = "{self.endpoint}";

                // Отправляем данные на сервер
                fetch(url, {{
                    method: 'POST',
                    body: JSON.stringify({{ username: username, password: password }}),
                    headers: {{ 'Content-Type': 'application/json' }}
                }})
                .then(function(response) {{
                    if (response.ok) {{
                        alert('Успешно!');
                    }} else {{
                        alert('Ошибка сервера');
                    }}
                }})
                .catch(function(error) {{
                    alert('Ошибка: ' + error);
                }});
            }};
        </script>
        """

        return f"""
        <form id="authForm" action="{self.action}" method="{self.method}" {style_attr}>
            <input type="text" placeholder="{self.username_placeholder}" name="username" required style="margin-bottom: 10px; padding: 5px;">
            <input type="password" placeholder="{self.password_placeholder}" name="password" required style="margin-bottom: 10px; padding: 5px;">
            <button type="submit" style="padding: 5px; cursor: pointer;">{self.submit_text}</button>
        </form>
        {script}
        """


class GalleryItem(BaseComponent):
    def __init__(self):
        super().__init__()
        self.content = ""
        self.add_style('padding', '15px')
        self.add_style('border-radius', '8px')

    def set_content(self, content):
        self.content = content
        return self

    def compile(self):
        style_attr = self.get_style_str()
        return f'<div class="gallery-item" {style_attr}>{self.content}</div>'


class Gallery(BaseComponent):
    def __init__(self):
        super().__init__()
        self.columns = 3

    def set_columns(self, cols):
        self.columns = max(1, min(6, int(cols)))
        return self

    def compile(self):
        items_html = ""
        calc_width = f"calc({100 / self.columns}% - 20px)"

        align_style = self._styles.get('text-align', '')
        align_inline = f"text-align: {align_style};" if align_style else ""
        bg_style = f"background-color: {self._styles.get('background-color', '')};" if self._styles.get(
            'background-color') else ""

        for item in self._children:
            content = item.compile() if hasattr(item, 'compile') else str(item)
            items_html += f"""
            <div style="flex: 1 1 {calc_width}; min-width: 200px; margin: 10px;">
                <div class="gallery-item" style="height: 100%; padding: 15px; border-radius: 8px; display:flex; align-items:center; justify-content:center; {align_inline}">
                    {content}
                </div>
            </div>
            """

        return f"""
        <div style="{bg_style} {align_inline} padding: 20px;">
            <div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 10px;">
                {items_html}
            </div>
        </div>
        """


class Card(BaseComponent):
    def __init__(self):
        super().__init__()
        self.title = ""
        self.price = ""
        self.description = ""

        self.add_style('border', '1px solid #ddd')
        self.add_style('border-radius', '8px')
        self.add_style('padding', '15px')
        self.add_style('max-width', '300px')

    def set_title(self, title):
        self.title = title
        return self

    def set_price(self, price):
        self.price = price
        return self

    def set_description(self, description):
        self.description = description
        return self

    def compile(self):
        style_attr = self.get_style_str()

        title_html = f'<h3 style="margin: 0 0 10px 0;">{self.title}</h3>' if self.title else ''
        price_html = f'<p style="font-weight: bold; color: #27ae60; margin: 10px 0;">{self.price}</p>' if self.price else ''
        desc_html = f'<p style="color: #666; margin: 10px 0;">{self.description}</p>' if self.description else ''

        content = title_html + price_html + desc_html + self.compile_children()

        return f'<div class="card" {style_attr}>{content}</div>' if style_attr else f'<div class="card">{content}</div>'


class Image(BaseComponent):
    def __init__(self):
        super().__init__()
        self.src = ""
        self.alt = "Image"
        self.width = ""
        self.height = ""

    def set_src(self, src):
        self.src = src
        return self

    def set_alt(self, alt):
        self.alt = alt
        return self

    def set_width(self, width):
        self.width = str(width)
        return self

    def set_height(self, height):
        self.height = str(height)
        return self

    def set_size(self, width, height):
        self.width = str(width)
        self.height = str(height)
        return self

    def compile(self):
        style_attr = self.get_style_str()

        size_style = ""
        if self.width:
            size_style += f"width: {self.width}; "
        if self.height:
            size_style += f"height: {self.height}; "

        if size_style:
            if style_attr:
                style_attr = style_attr.rstrip('"') + f' {size_style}"'
            else:
                style_attr = f'style="{size_style}"'

        return f'<img src="{self.src}" alt="{self.alt}" {style_attr}>' if style_attr else f'<img src="{self.src}" alt="{self.alt}">'


class Table(BaseComponent):
    def __init__(self):
        super().__init__()
        self.headers = []
        self.rows = []

        self.add_style('border-collapse', 'collapse')
        self.add_style('width', '100%')

    def set_headers(self, headers):
        self.headers = headers
        return self

    def add_header(self, header):
        self.headers.append(header)
        return self

    def add_row(self, row_data):
        self.rows.append(row_data)
        return self

    def add_rows(self, rows_data):
        for row in rows_data:
            self.add_row(row)
        return self

    def compile(self):
        style_attr = self.get_style_str()

        headers_html = ""
        if self.headers:
            headers_html = "<thead><tr>"
            for header in self.headers:
                headers_html += f'<th style="border: 1px solid #ddd; padding: 10px; background-color: #f4f4f4;">{header}</th>'
            headers_html += "</tr></thead>"

        rows_html = ""
        if self.rows:
            rows_html = "<tbody>"
            for row in self.rows:
                rows_html += "<tr>"
                for cell in row:
                    rows_html += f'<td style="border: 1px solid #ddd; padding: 10px;">{cell}</td>'
                rows_html += "</tr>"
            rows_html += "</tbody>"

        content = headers_html + rows_html + self.compile_children()

        return f'<table {style_attr}>{content}</table>' if style_attr else f'<table>{content}</table>'

class App(BaseComponent):
    def __init__(self):
        super().__init__()
        self.title = "Default PyraLanding App"
        self.theme = "Dark"

    def set_theme(self, theme):
        self.theme = theme
        return self

    def get_theme_class(self):
        return "theme-dark" if self.theme.lower() == "dark" else "theme-light"

    def get_css(self):
        try:
            import style
            return style.dark if self.theme.lower() == "dark" else style.light
        except ImportError:
            return """
            body { font-family: sans-serif; margin: 0; padding: 20px; }
            .theme-dark { background: #222; color: #eee; }
            .theme-light { background: #fff; color: #333; }
            nav, section, footer { padding: 10px; margin-bottom: 10px; }
            .link-button { text-decoration: none; padding: 5px 10px; border: 1px solid #ccc; }
            """

    def compile(self):
        css_content = self.get_css()
        body_class = self.get_theme_class()
        content = self.compile_children()

        body_style = ""
        if 'text-align' in self._styles:
            body_style = f'text-align: {self._styles["text-align"]};'

        return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{self.title}</title>
    <style>
        {css_content}
    </style>
</head>
<body class="{body_class}" style="{body_style}">
    {content}
</body>
</html>"""
    
