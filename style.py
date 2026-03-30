dark = """
body {
    background-color: #121212;
    color: #e0e0e0;
    font-family: Arial, sans-serif;
    margin: 0;
    padding: 0;
}
.link-button {
    background-color: #BB86FC; /* фиолетовый акцент из Material Dark */
    color: #000000;
    text-decoration: none;
    padding: 10px 20px;
    border-radius: 15px;
    display: inline-block;
    margin: 5px;
    transition: background-color 0.3s ease;
}
.link-button:hover {
    background-color: #9a67ea;
}
input, button {
    background-color: #1e1e1e;
    color: #ffffff;
    border: 1px solid #333333;
    border-radius: 6px;
    padding: 8px;
}
input::placeholder {
    color: #666666;
}
form {
    background-color: #1e1e1e;
    border: 1px solid #333;
}
h1, h2, h3, h4, h5, h6 {
    color: #ffffff;
}
footer {
    background-color: #1e1e1e;
    color: #aaaaaa;
}
"""

light = """
body {
    background-color: #ffffff;
    color: #333333;
    font-family: Arial, sans-serif;
    margin: 0;
    padding: 0;
}
.link-button {
    background-color: #4c4d48; /* тёмно-серый, как в твоём примере */
    color: #ffffff;
    text-decoration: none;
    padding: 10px 20px;
    border-radius: 15px;
    display: inline-block;
    margin: 5px;
    transition: background-color 0.3s ease;
}
.link-button:hover {
    background-color: #3a3b36;
}
input, button {
    background-color: #ffffff;
    color: #000000;
    border: 1px solid #cccccc;
    border-radius: 6px;
    padding: 8px;
}
input::placeholder {
    color: #999999;
}
form {
    background-color: #f9f9f9;
    border: 1px solid #ddd;
}
h1, h2, h3, h4, h5, h6 {
    color: #222222;
}
footer {
    background-color: #f0f0f0;
    color: #555555;
}
"""