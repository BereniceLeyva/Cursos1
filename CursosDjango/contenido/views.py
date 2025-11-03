from django.shortcuts import render, HttpResponse

# Create your views here.

menu = """
    <a href="/">Inicio</a> |
    <a href="/cursos">Cursos</a> |
    <a href="/contacto">Contacto</a>
    <hr>
"""


def principal(request):
    contenido = """
    <h1>Bienvenido al portal de Cursos Django</h1>
    <p>Este sitio tiene como objetivo ofrecer información sobre cursos relacionados con programación, bases de datos y mucho más.</p>
    """
    return HttpResponse(menu + contenido)


def cursos(request):
    contenido = """<h2>Lista de Cursos Disponibles</h2>
    <ul>
        <li>Bases de Datos</li>
        <li>Programación</li>
        <li>Desarrollo Web</li>
        <li>Python con Django</li>
        <li>Etc.</li>
        
    </ul>
    """
    return HttpResponse(menu + contenido)


def contacto(request):
    contenido = """<h2>Formulario de Contacto</h2>
    <form>
    <p>Nombre: <input type="text" name="nombre"></p>
    <p>Correo electrónico: <input type="email" name="correo"></p>
    <p>Curso de interés:
    <select name="curso">
    <option>Bases de Datos</option>
    <option>Programación</option>
    <option>Desarrollo Web</option>
    <option>Python con Django</option>
    </select>
    </p>
    <p>Comentarios:</p>
    <p><textarea cols="50" rows="5" name="comentarios"></textarea></p>
    <p><input type="submit" value="Enviar"></p>
    </form>
    """
    return HttpResponse(menu + contenido)
