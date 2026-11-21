---
title: "Un año desarrollando un videojuego con Claude Code"
date: 2026-11-21T22:14:32+05:00
draft: false
tags: []
ShowToc: true
cover:
  image: "img-2.webp"
  alt: ""
  caption: ""
  relative: true
---

Esta no es una historia sobre cómo «la IA programó un juego». Es la historia de cómo dos participantes con fortalezas muy distintas construyeron una forma de trabajar juntos. El experimento funcionó: el proyecto tiene reglas, memoria, instrumentos, bancos de pruebas y un registro de errores. Cada regla dentro de él tuvo un costo.

## Introducción

El primer concepto del juego SST quedó registrado el 15/11/2025; todo comenzó con la idea de hacer un juego como Frostpunk, sobre el desarrollo de una ciudad, pero no dentro de un cráter térmico, sino en las agujas rocosas que forman parte de la superficie de la Mega-ameba.

En lugar del frío, hay una niebla venenosa en la que habitan monstruos.

Los monstruos atacan por las noches, cazando a las personas y saqueando los almacenes y las instalaciones de producción.

Posteriormente, se tomó la decisión de incluir en el primer juego una sola aguja rocosa que el propio jugador pudiera personalizar. Mientras que el desarrollo de una ciudad completa y la exploración del mundo se trasladaron a la siguiente entrega.

En cuanto a la trama, SST está conectada con el universo de las islas flotantes y sirve como puerta de entrada a este mundo para una nueva audiencia.

Las agujas rocosas son seudópodos petrificados de la mega-ameba que se desprendieron y murieron tras las pruebas de un arma de los Antiguos.

No sé programar, y al principio las redes neuronales tenían problemas para recuperar el contexto del proyecto. Por eso armamos una especie de plantilla para guardar el historial de cambios, las tareas actuales, las técnicas utilizadas y los planes a futuro en un archivo de contexto separado. Como sistema de control de versiones usamos Git. En el archivo de contexto se guardaban los encabezados de los cambios por sesión, mientras que la descripción detallada se almacenaba en un archivo de historial aparte. Hoy en día, implementaría desde el principio un sistema distribuido para almacenar ese archivo histórico, de modo que cada caso quedara guardado en su propio archivo.

## Prácticas de trabajo con Claude Code

Las fortalezas del humano y del agente en este proyecto casi no se superponen. Precisamente eso es lo que hizo que esta dupla funcionara.

Para trabajar con el contexto del proyecto, se crearon los siguientes comandos:

-    Actualiza el contexto (Обнови контекст): Claude registra en el archivo histórico los cambios realizados desde la última actualización del contexto, arma un commit y sube (pushea) los cambios al repositorio de Git.

-     Restaura el contexto (Восстанови контекст): Claude lee el historial y el contexto actual del proyecto, revisa los cambios realizados en la sesión anterior y la lista de tareas. Resume brevemente en qué punto nos quedamos y propone en qué trabajar en este momento.

Durante el proceso de trabajo con Claude Code, establecimos las siguientes reglas de interacción:

-    **Haz preguntas antes de empezar la implementación**: Es mejor aclarar todo de antemano que tener que rehacer el trabajo. Necesitamos un entendimiento mutuo sobre en qué estamos trabajando y qué resultado esperamos.

-    **No hagas afirmaciones sobre código que no hayas leído**: En una ocasión, Claude describió con total seguridad un código antiguo tras un fallo y un cierre de sesión sin actualizar el contexto. Aunque el código nuevo ya estaba escrito, el asistente asumió que la descripción guardada en su memoria anterior sería suficiente.

-    **No ejecutes el juego por tu cuenta**: De vez en cuando, Claude prueba el juego y termina tapando todo el escritorio. Este problema es especialmente molesto en los gestores de ventanas en mosaico (tiling window managers), donde abrir una nueva ventana reorganiza el contenido de las demás; por ejemplo, el navegador recarga la página que estaba viendo y devuelve el foco hasta arriba, obligándome luego a buscar dónde me había quedado.

-    **Solo inglés en el código; los textos visibles para el jugador van a través del sistema de localización**: El juego tiene tres idiomas: inglés, español y ruso. A veces Claude intenta escribir comentarios en el código en cirílico, lo cual es inaceptable.

-    **Antes de hacer pruebas, elimina las partidas guardadas del jugador**: Para evitar que la configuración quede guardada entre una sesión de prueba y otra.

## Un diario en lugar de memoria

Claude no tiene memoria entre sesiones, por lo que los archivos ocupan su lugar.

**Diario del proyecto**. En nueve meses creció hasta alcanzar las doce mil quinientas líneas. Llegó un punto en que ya nadie lo leía. Entonces lo dividimos: los registros antiguos pasaron al historial y en el archivo principal quedaron solo las últimas diez sesiones.

**Mapa de sistemas**: es la descripción de cómo está estructurado el juego. Incluye una sección especial llamada «Cuándo actualizar este archivo», que sirve como recordatorio de que el mapa está a punto de quedar obsoleto; por ejemplo, si en el juego aparece una nueva forma de asignar tareas a los habitantes.

**Manual de reglas de trabajo**. En él se recogen las lecciones que «costaron una sesión entera»: cómo verificar, cómo buscar la causa raíz y cómo no engañarse a uno mismo.

## Cómo es un día normal

Para el otoño, el ritmo de trabajo era el siguiente:

1.     Mañana. Alrededor de las 6:30 juego la compilación (build) recién salida tras el trabajo nocturno de Claude, tomo capturas de pantalla y anoto sobre ellas qué es lo que falla.

2.    Conversación. Claude revisa la grabación de la partida, encuentra las causas y hace preguntas. Mientras desayuno, voy respondiendo a sus preguntas.

3.    Trabajo. Claude corrige los errores, escribe nuevas pruebas y ejecuta casi un centenar de pruebas anteriores para asegurarse de no romper nada.

4.    Reporte. Qué se hizo, cómo se verificó y qué quedó pendiente por comprobar.

5.    «Compila las builds» — y comienza un nuevo ciclo.

A las 8:00 me preparo y me voy al trabajo. Si Claude sigue trabajando, al mediodía reviso los resultados y la compilación de las builds, aunque no hago pruebas en ese momento.

1.    A las 18:10 suelo estar ya en casa y puedo probar la compilación de la mañana.

2.    Se repite el ciclo: pruebas, conversación y planificación.

3.    Para la noche dejo asignada una tarea voluminosa que no requiera mi aprobación ni intervención.

Por supuesto, si se agotan los límites semanales de la suscripción de 20 dólares, lo único que puedo hacer es probar la última compilación y guardar capturas de pantalla.

## Historia del trabajo

Durante las primeras semanas trabajé con Claude desde el navegador. En ese entonces tomaba el código que me daba y lo pegaba yo mismo en los archivos del proyecto. Más adelante descubrí Claude Code y la posibilidad de delegar el trabajo con los archivos directamente a la red neuronal en mi computadora.

Unos meses antes de eso estuve trabajando en el documento de diseño de juego (GDD): las mecánicas de construcción, supervivencia y colocación vertical de los edificios. Al principio pensé en colocar los edificios en celdas predefinidas sobre la aguja rocosa, pero luego decidí que debía darle al jugador la libertad de elegir dónde y cómo ubicar cada construcción.

Lo primero que hice en el motor Godot fue organizar la estructura de archivos y carpetas siguiendo las guías oficiales. Después armé la escena principal con la aguja inicial. En aquel momento el concepto incluía construir sobre varias agujas, pero más tarde decidí dejar la conexión entre agujas para la siguiente entrega del juego. La niebla y las nubes estaban hechas con mapas de ruido planos. En general, yo mismo no me llevo muy bien con el motor, incluso copiando código desde el chat web de Claude.

Cuando ejecuté Claude Code por primera vez dentro del proyecto, se sintió como un milagro tecnológico llevado al máximo. Hoy esa sensación ya se ha calmado un poco, pero aun así cada actualización importante trae sorpresas y nuevas posibilidades que entusiasman y acercan el desarrollo a la magia.

Antes de instalar Claude Code en el proyecto, estuve varias semanas conversando con Claude en el chat normal de claude.ai, usando el plan gratuito. Los títulos de aquellos chats cuentan la historia por sí solos:

-    «Fundamentos de Godot»;

-    «Configuración de Godot en Linux Mint con Nvidia»;

-    «Motor 3D para Spire Survive Town»;

-    «Comparación entre Claude de pago y gratuito para desarrollar un juego»;

-    «Instrucciones de Claude para un proyecto en Godot».

El 14/12/2025 le pedí: «Piénsalo bien y detalla la producción del juego según el GDD de SST». La respuesta fue un plan concienzudo propio de un estudio clásico:

-    8 etapas: desde el prototipo del núcleo hasta el pulido final;

-    equipo para el prototipo: un programador a tiempo completo, un diseñador de juego a medio tiempo y un artista 3D a un tercio de jornada;

-    presupuesto del prototipo: alrededor de 10 000 a 16 000 dólares;

-    plazos: MVP en 6 a 9 meses, alfa en 12 a 15 y lanzamiento en 18 a 24.

Comparen eso con lo que terminó pasando:

Plan del chat (diciembre de 2025)	              Realidad (2026)
Equipo de 3 personas	                                  1 persona + Claude Code
MVP en 6–9 meses	                                  Demo jugable 0.1.0 en 8 meses (02/10/2026)
Artista 3D a un tercio de jornada	             El propio autor hizo los modelos; desde finales de septiembre, Claude mediante scripts en Blender MCP
Herramientas integradas de Godot            Módulo propio en C++ para navegación y terreno
5 niveles en la alfa	                                  Aguja rocosa procedural con generador + mapa narrativo del prólogo

El plan no se equivocó en el volumen de trabajo, sino en su forma. Suponía un programador que sabe por sí mismo qué hacer y escribe el código. Salió distinto: el código lo escribe el agente, mientras que el saber «qué hacer» y el verificar «si se hizo lo correcto» quedaron en manos del humano.

Para octubre de 2026, el juego ya cuenta con:

-    una aguja rocosa procedural de forma personalizable: pila de modificadores, terrazas y columnas de basalto (módulo escrito en C++);

-    56 edificios distribuidos en seis categorías, cada uno con un modelo 3D en tres variantes: para superficie horizontal, para pared vertical y en estado destruido;

-    habitantes con necesidades, trabajo, moral, enfermedades y refugios, con distintos aspectos visuales y animaciones para sus acciones principales;

-    logística mediante mensajeros físicos;

-    tres capas de niebla y sistema de clima;

-    oleadas nocturnas con tres tipos de enemigos, torres, balistas y lanzallamas;

-    un árbol de 52 tecnologías;

-    50 eventos con toma de decisiones;

-    un prólogo narrativo-tutorial («Tutorial») dividido en tres capítulos y con desenlace;

-    soporte para control (gamepad) y tres idiomas (ruso, inglés y español);

-    compilaciones (builds) para Linux y Windows.

El número de commits por mes es un buen pulso del proyecto:

ene  ████ 17
feb  ███████████████ 75
mar  ██████████████████████ 111
abr  ██████████ 49
may  ███████████ 55
jun  █████ 26
jul  ███████ 35
ago  ████████████ 61
sep  ██████████████ 68
oct  ████████████ 58   (en 14 días)

La cantidad de commits no equivale al volumen de trabajo. Un commit de marzo suele ser una sola funcionalidad (feature). Uno de septiembre es una sesión llevada hasta el fondo con instrumentos de medición y un mock de pruebas. En mayo, algunos commits abarcaban toda una fase de descomposición.

## Stack tecnológico

Capa - Qué se utiliza
Motor - Godot 4.6, compilación propia desde el código fuente: lleva integrado el módulo en C++ del proyecto. Las plantillas de exportación para Linux y Windows también se compilan de forma propia
Lógica del juego - GDScript con tipado estricto: 428 archivos, ~150 mil líneas
Módulo octree_pathfinding (C++) - Terreno con Marching Cubes, octree de navegación, A* y HPA* jerárquico, suavizado funnel, capa superpuesta (overlay) de infraestructura (pasarelas, escaleras, puentes) y máscaras de transitabilidad
Gráficos - Shaders propios: roca y musgo de la aguja rocosa, cúmulos, mar de nubes, hierba y niebla. Los edificios se renderizan con texturas de trim sheets creadas por el autor, cuentan con efecto de humedad según el clima y etapas de construcción mediante corte progresivo
Assets - Blender. Hasta el 30/09/2026 los modelos los hacía el autor; después, Claude los generó y perfeccionó mediante scripts a través de Blender MCP
Sonido - Kenney y Freesound (CC0), seleccionados e integrados por Claude respetando las licencias
Localización - translations.csv: 2114 claves × 3 idiomas
Plataforma de desarrollo - Arch Linux, Wayland
Pruebas - 98 bancos de pruebas headless tools/verify_*.gd con mocks de prueba y un umbral mínimo de aserciones ejecutadas
Compilación de lanzamiento - tools/export_release.sh: verificación de símbolos de las plantillas, exportación, paquetes comprimidos y sello de versión

## Por qué un módulo propio en C++

El plan original era el habitual: Godot, el NavigationServer integrado y el addon VoxelTools para el terreno. Cada una de estas opciones chocó contra la propia forma del mundo. Una aguja rocosa es un cuerpo de cientos de metros de altura con paredes verticales, terrazas y salientes, y es necesario poder caminar sobre su superficie en cualquier dirección. La evolución de la navegación fue la siguiente:

`malla de puntos (febrero) → HPA* sobre la malla → NavMesh → octree en C++ (19/03/2026)`

Un día después, el 20/03, reemplazamos VoxelTools por una implementación propia de Marching Cubes. El motivo: tanto la navegación como la malla visual (mesh) debían leer el mismo campo de distancias con signo (SDF) mediante la misma función. De lo contrario, el habitante camina sobre una superficie mientras nosotros vemos otra distinta.

El módulo lo escribió Claude: la primera versión tuvo unas 7500 líneas de C++ en una sola sesión. Después lo fuimos ajustando durante medio año basándonos en mediciones de rendimiento. Ahora tiene alrededor de 14 000 líneas.

## Escala del código por subsistemas

Hubo que dividir los monolitos. En mayo de 2026 llevamos a cabo seis fases de descomposición siguiendo un mismo patrón: el gestor (manager) pesado conserva el estado y la API, mientras que la lógica pasa a módulos de flujo (RefCounted Flow).
Archivo - Líneas antes - Líneas después
path_manager.gd - 3155 - 1162
citizen_manager.gd - 3077 - 1752
enemy.gd - 1911 - 907
citizen_visual_manager.gd - 1319 - 488
gamepad_manager.gd - 1312 - 597
El mapa arquitectónico del proyecto vive en SYSTEMS.md (~2300 líneas).
---
Un juego hecho en su mayor parte por una red neuronal se ve bien, pero para aportar al apartado visual esas emociones y atmósferas que quiero transmitirles a los jugadores, es necesario contratar artistas humanos con verdadera experiencia de vida. Por eso, este juego —y todos los siguientes— seguirá evolucionando incluso después del lanzamiento. Voy a armar un presupuesto para el trabajo artístico y, cuando gane el dinero suficiente, contrataré a personas que se encarguen de la parte visual.

![](img-2.webp)

![](img.webp)

![](img-3.webp)
