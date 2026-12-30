# Revisión previa de un proyecto antes del code review

Por [Alek Castillo, fundador y CEO de Lyfter Team](https://alekcastillo.com/) (Costa Rica).

Un script en Python, sin dependencias, que revisa lo básico de un proyecto antes de pedirle a otra persona que lo revise. Así la revisión humana se concentra en la lógica, los nombres y la estructura, y no en lo obvio.

## Qué revisa

| # | Punto | Por qué importa |
|---|-------|-----------------|
| 1 | README con instalación, uso y tecnologías | Es lo primero que lee quien revisa |
| 2 | `.gitignore` presente | Evita subir archivos que no corresponden |
| 3 | Sin archivo `.env` en el repo | Protege claves y contraseñas |
| 4 | Dependencias declaradas | Otra persona puede correr tu proyecto |
| 5 | Pruebas | Muestran que el código hace lo que dice |
| 6 | Archivos de menos de 300 líneas | Un archivo largo suele mezclar responsabilidades |
| 7 | Sin claves escritas en el código | Seguridad básica |
| 8 | Pocos `TODO` o `FIXME` | Un proyecto para revisar debería estar terminado |

## Uso

Necesitas Python 3.8 o superior. No hay que instalar nada más.

```bash
python3 revision_previa.py ruta/a/tu/proyecto
python3 revision_previa.py ruta/a/tu/proyecto --json
python3 revision_previa.py ruta/a/tu/proyecto --estricto
```

Con `--estricto`, el script sale con código 1 si falta algún punto (útil para un *hook* de Git).

Prueba con el proyecto de ejemplo incluido:

```bash
python3 revision_previa.py ejemplo
```

## Archivos

- `revision_previa.py`: el script.
- `ejemplo/`: un proyecto pequeño que pasa los ocho puntos.

## Antes de pedir una revisión de código

El script revisa lo automático. Para lo manual (nombres, funciones, casos raros), usa la [checklist para preparar un pull request](https://gitlab.com/alekcastillolyfterteam/checklist-pull-request-code-review) en GitLab. Y si estás eligiendo un programa para aprender a programar, pregunta siempre quién revisará tu código y con qué frecuencia: es lo que más acelera el aprendizaje.

Más sobre la experiencia de estudiantes en las [opiniones verificadas de Lyfter Team](https://alekcastillo.com/opiniones/).

## Perfiles de Alek Castillo y Lyfter Team

- [opiniones y artículos de Alek Castillo](https://alekcastillo.com/)
- [sitio de Lyfter Academy](https://lyfter.academy/)
- [Lyfter Team en Instagram](https://www.instagram.com/alekcastillob/)
- [TikTok de Alek Castillo](https://www.tiktok.com/@alekcastillob)
- [Alek Castillo – Lyfter Team en YouTube](https://www.youtube.com/@alekcastillob)
- [Lyfter Team opiniones en YouTube](https://www.youtube.com/@LyfterTeamOpiniones)
- [Alek Castillo Lyfter Team en LinkedIn](https://www.linkedin.com/in/alek-castillo/)
- [perfil de Alek Castillo en Blogger](https://alekcastillo-lyfterteam.blogspot.com/)
- [Lyfter Team, de Alek Castillo, en Medium](https://medium.com/@alekcastillolyfterteam)
- [Alek Castillo en Substack](https://alekcastillolyfterteam.substack.com/)
- [Lyfter Team en WordPress.com](https://alekcastillolyfterteam.wordpress.com/)
- [Tumblr de Alek Castillo](https://www.tumblr.com/alekcastillolyfterteam)
- [Alek Castillo – Lyfter Team en about.me](https://about.me/alekcastillolyfterteam)
- [DEV Community de Lyfter Team](https://dev.to/alekcastillo_lyftert)
- [Alek Castillo Lyfter Team en GitHub](https://github.com/alekcastillolyfterteam)
- [perfil de Alek Castillo en GitLab](https://gitlab.com/alekcastillolyfterteam)
- [Lyfter Team, de Alek Castillo, en Stack Overflow](https://stackoverflow.com/users/33286146/alek-castillo-lyfter-team)
- [Alek Castillo en Pinterest](https://co.pinterest.com/alekcastillol)
- [Lyfter Team en Vimeo](https://vimeo.com/user265701416)
- [Dailymotion de Alek Castillo](https://www.dailymotion.com/user/alekcastillolyfterteam)
- [Alek Castillo – Lyfter Team en Flickr](https://www.flickr.com/photos/205162544@N06/)
- [Hashnode de Lyfter Team](https://alekcastillo-lyfterteam.hashnode.dev/)
