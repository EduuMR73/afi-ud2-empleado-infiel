# Informe pericial · Análisis del equipo de R. E. Warner

**Cliente:** InnovaTech Solutions, S.L. Laura Ortega Pinzón, Responsable de Personas y Cumplimiento  
**Referencia:** ITS-P03  
**Peritos:** Eduardo Francisco Moreno Rodríguez (custodio de la evidencia), Jesús Alfonso Pedreño Domínguez, Sergio Estudillo Marabot y Mohammed Ghayat Zayoun  
**Versión:** 1.0, final, aprobada por los cuatro peritos  
**Fecha de emisión:** 18/12/2026

**Documentos que lo acompañan:** anexo de hallazgos (`anexo-hallazgos.md`, fichas H01 a H24), registro de custodia firmado (`registro-custodia.pdf`), notas de trabajo de cada perito (`notas/`) y capturas (`capturas/`).

**Cómo se cita la prueba.** Cada afirmación remite a su ficha del anexo de hallazgos y a la figura donde se ve, por ejemplo «(H07, fig. 1)». El anexo B de este informe dice qué captura corresponde a cada número de figura. Los términos técnicos se explican en el glosario (apartado 8).

## Índice

1. Parte 1. Resumen ejecutivo
2. Parte 2. Informe técnico
   - 0. Identificación, juramento y tachas
   - 1. Objeto y alcance
   - 2. Evidencia y método
   - 3. Resultados de las ocho preguntas
   - 4. Línea temporal
   - 5. Actuaciones realizadas, no realizadas y propuestas
   - 6. Recomendaciones
   - 7. Conclusiones
   - 8. Glosario
   - 9. Referencias
3. Anexo A. Detalle de custodia e integridad
4. Anexo B. Índice de figuras

---

## Parte 1. Resumen ejecutivo

**El encargo.** InnovaTech nos pidió averiguar qué hizo Richard Warner con su portátil de empresa antes de marcharse, respondiendo a ocho preguntas concretas y sin salir de ellas.

**Qué se ha examinado y cómo.** Hemos estudiado la copia del disco del portátil que hizo Alan, de sistemas. Primero comprobamos que era la misma que él entregó. Después los cuatro peritos la analizamos por separado, cada uno sobre su propia copia, y comparamos los resultados.

**Qué se ha encontrado.**

- La copia es fiable. De los tres códigos de control que anotó Alan, uno coincide por completo y los otros dos difieren en un solo carácter, lo que apunta a un error al apuntarlos.
- Desde el correo personal de Richard se enviaron a un tercero, «Tom», cuatro archivos del proyecto Social Query como muestra, en la madrugada del 22 de febrero de 2023. Tom ofreció «hasta 100K» en bitcoin por «todo el código». Esa tarde se le envió un enlace a un archivo protegido y, después, la contraseña.
- Esa misma madrugada hubo conectada una memoria USB que contenía una carpeta y un archivo con el nombre de ese proyecto.
- El portátil se usó para fines personales: fútbol, música rock y la búsqueda de una película. El martes 21 hubo casi cinco horas de fútbol.
- Se buscó un vuelo de Vigo a Gran Canaria, del 11 al 18 de marzo, y hotel.
- El portátil se llama LADRONERA, usa Windows 10 y abría el navegador Opera al iniciar sesión.

**Qué significa para la empresa.** Lo hallado afecta a las tres prohibiciones de la política de uso que nos describió InnovaTech: memorias USB, envíos a cuentas externas y uso personal. El riesgo principal es que el código de Social Query haya salido de la empresa.

**Qué no se puede afirmar.** No hemos visto el contenido del archivo enlazado ni el de la memoria. No consta que Tom pagara, que descargara el archivo ni para quién trabaja. Tampoco consta que se reservara el viaje ni que se viera la película. El portátil demuestra qué se hizo con la cuenta de Richard, no quién estaba ante el teclado. Sin su horario real, no se puede determinar si el uso personal fue en horas de trabajo.

**Qué recomendamos.** Lo más urgente es retirar los accesos que conserve Richard, confirmar que los archivos enviados son de la empresa y revisar quién accedió a los proyectos esos días. Conviene también recuperar la memoria USB y valorar con los abogados si se solicitan a Google los datos del archivo enlazado.

---

## Parte 2. Informe técnico

### 0. Identificación, juramento y tachas

**Peritos.** Eduardo Francisco Moreno Rodríguez, Jesús Alfonso Pedreño Domínguez, Sergio Estudillo Marabot y Mohammed Ghayat Zayoun, alumnos del curso de especialización en ciberseguridad (módulo Análisis Forense Informático, UD2). La evidencia está bajo la custodia de Eduardo Francisco Moreno Rodríguez.

**Solicitante.** InnovaTech Solutions, S.L., por correo de Laura Ortega Pinzón con el asunto «Análisis del equipo de R. Warner · Ref. ITS-P03».

**Juramento o promesa.** Los peritos abajo firmantes, Eduardo Francisco Moreno Rodríguez, Jesús Alfonso Pedreño Domínguez, Sergio Estudillo Marabot y Mohammed Ghayat Zayoun, juran o prometen decir verdad, de acuerdo con el artículo 335.2 de la Ley 1/2000, de Enjuiciamiento Civil. Declaran que han actuado y, en su caso, actuarán con la mayor objetividad posible, tomando en consideración tanto lo que pueda favorecer como lo que sea susceptible de causar perjuicio a cualquiera de las partes, y que conocen las sanciones penales en las que podrían incurrir si incumplieran su deber como peritos.

**Declaración de tachas.** Cada uno de los cuatro peritos declara, por sí mismo, que no tiene ninguna relación con InnovaTech Solutions, S.L., con Richard Eduardo Warner ni con las personas que aparecen en los hallazgos que pueda comprometer su imparcialidad (artículo 343 de la misma ley).

**Firma, lugar y fecha.**

| Perito | Firma |
|---|---|
| Eduardo Francisco Moreno Rodríguez | <img src="capturas/firma-eduardo.png" alt="Firma de Eduardo Francisco Moreno Rodríguez" height="48"> |
| Jesús Alfonso Pedreño Domínguez | <img src="capturas/firma-jesus.png" alt="Firma de Jesús Alfonso Pedreño Domínguez" height="48"> |
| Sergio Estudillo Marabot | <img src="capturas/firma-sergio.png" alt="Firma de Sergio Estudillo Marabot" height="48"> |
| Mohammed Ghayat Zayoun | <img src="capturas/firma-moha.png" alt="Firma de Mohammed Ghayat Zayoun" height="48"> |

En Cádiz, a 18 de diciembre de 2026.

**Palabras clave** (todas definidas en el glosario): imagen forense, hash, cadena de custodia, UTC, registro de Windows, SAM, `USBSTOR`, evento 1006, acceso directo, Jump List, Prefetch, SRUM, NTFS, mbox, caché del navegador, `pagefile.sys`.

### 1. Objeto y alcance

**Objeto.** Responder a las ocho preguntas del correo de InnovaTech:

| N.º | Pregunta del cliente | Apartado |
|---|---|---|
| P1 | ¿La imagen entregada es íntegra? | 3.1 |
| P2 | ¿Qué usuario usaba Richard y cuándo inició sesión por última vez? | 3.2 |
| P3 | ¿Cuál es el nombre del equipo y la versión del sistema operativo? | 3.3 |
| P4 | ¿Conectó alguna memoria USB, cuál y cuándo? | 3.4 |
| P5 | ¿Usaba el equipo para fines personales en horario de trabajo (fútbol, rock, películas)? | 3.5 |
| P6 | ¿Tenía previsto ir a algún sitio tras dejar la empresa, y cómo? | 3.6 |
| P7 | ¿Tenía configurado algún navegador que no fuera de Microsoft y se abriera al iniciar sesión? | 3.7 |
| P8 | ¿Envió información de la empresa por correo a la competencia o a terceros? | 3.8 |

**Antecedentes aportados por el cliente, no comprobados por los peritos.** Richard Eduardo Warner, desarrollador del equipo de producto, dejó la empresa tras una discusión con su responsable. En el departamento se comentaba que podía haberse llevado información de los proyectos Ligueitor, Social Query y Palomitas. Alan, de sistemas, retiró el portátil e hizo una imagen de su disco. El equipo es de la empresa y, según InnovaTech, los empleados firman una política de uso que prohíbe conectar memorias USB, enviar información a cuentas externas y el uso personal, y que advierte de que los equipos pueden revisarse. No hemos visto el documento firmado.

**Alcance.** El análisis se limita a las sospechas del correo, como pide la asesoría jurídica del cliente. Lo que pertenece a la vida privada de Richard y no responde a las preguntas no se describe. Los datos de terceros se reducen al mínimo: el destinatario de los correos del apartado 3.6 se nombra como «un tercero, Phy», sin su dirección; en este informe la dirección de bitcoin va truncada (completa solo consta en la captura de H19, fig. 68, y en las notas de trabajo, porque forma parte del hecho investigado); no se transcriben la contraseña del fichero ni las cifras del sueldo.

**Limitaciones generales.**

- El portátil es una máquina virtual de VirtualBox (H06, fig. 2). El equipo anfitrión no forma parte de la evidencia.
- Windows se instaló el 20/02/2023 a las 18:30:01 UTC (H05, fig. 3), dos días antes del último uso. Lo anterior no está en la imagen y no consta por qué se instaló entonces.
- La memoria USB y el Google Drive de Richard no forman parte de la evidencia. Solo se conocen las huellas que dejaron en el portátil.
- La imagen no guarda la fecha en que se hizo. Se acota entre el último apagado (22/02/2023, 21:59:59 UTC; H02, fig. 4) y la última modificación del fichero según el zip recibido (22:22:58 UTC, según el reloj del equipo de Alan, que no se puede comprobar) (H01).
- El encargo no indica el horario de trabajo de Richard. El apartado 3.5 da el día y la hora de cada hecho, sin clasificarlo como dentro o fuera de la jornada.
- El equipo prueba qué se hizo con la cuenta `Richard`. Cuando este informe dice que «Richard» hizo algo, se refiere a la actividad de su cuenta, con el límite que explica el apartado 3.2.

### 2. Evidencia y método

#### 2.1. Evidencia recibida

La evidencia es `traidor.img`, una imagen forense en formato raw del disco del portátil (53 687 091 200 B), entregada dentro de `traidor.img.zip` (18 742 971 982 B) mediante un enlace del cliente. El custodio la descargó el 01/12/2026, entre las 17:24:40 y las 17:42:41 UTC (18:24:40 a 18:42:41, hora de España). El hash del zip dio el mismo valor el 01/12 y el 04/12 (H01, fig. 5). La imagen recibida se guarda como maestra y no se abre en ninguna herramienta de análisis.

El equipo se llama LADRONERA y tiene Windows 10 Pro Education N 22H2 (H04 y H05, fig. 6). Su zona horaria es la de Madrid (fig. 7): en febrero de 2023, la hora local es UTC más una hora.

#### 2.2. Integridad y cadena de custodia

La tabla resume las comprobaciones. Los valores completos están en el apartado 3.1 y en la ficha H01; las horas, las herramientas y las desviaciones, en el anexo A.

| Soporte | Algoritmos | Cotejo al recibir o copiar | Cotejo al cerrar |
|---|---|---|---|
| Imagen maestra frente a los valores de Alan | MD5, SHA-1, SHA-256 | SHA-1 coincide; MD5 y SHA-256 difieren en un carácter cada uno (fig. 8 y 9) | Los tres, iguales a los del 04/12, 18/12 (fig. 83 y 84) |
| Copia de Eduardo | MD5, SHA-1, SHA-256 | Igual a la maestra (fig. 10) | Igual a la maestra, 18/12 (fig. 83 y 84) |
| Copia de Jesús | MD5, SHA-1, SHA-256 | Igual a la maestra (fig. 11) | Igual a la maestra, 06/12 (fig. 12); repetido el 08/12, sin captura en el repositorio |
| Copia de Sergio | MD5 y SHA-256; el SHA-1, sin captura (A.3) | Igual a la maestra (fig. 13) | Los tres, iguales a la maestra, 16/12 (fig. 14) |
| Copia de Mohammed | MD5, SHA-1, SHA-256 | Igual a la maestra (fig. 15 y 16) | Igual a la maestra, 16/12 (fig. 17) |

En todas las comprobaciones hechas, cada copia era idéntica bit a bit a la maestra. Al cierre, los tres hashes de la maestra son los mismos que el 04/12, antes del análisis, y los de las cuatro copias coinciden con ellos.

Hubo desviaciones de método que afectan a la trazabilidad, no al contenido comprobado: tres copias salieron de una descarga propia y no de la maestra, dos se abrieron en Autopsy antes de tener los tres hashes, y hubo cierres que no cubrían todo el trabajo y se repitieron el 16/12. Se detallan en A.4 y A.5. El aviso «failed» que dio Autopsy en las copias de Eduardo y de Jesús se debe a los valores introducidos en el módulo y no indica un cambio en la imagen (A.6; H01, fig. 18).

#### 2.3. Método

El trabajo siguió las cuatro fases de la guía NIST SP 800-86: recolección, examen, análisis e informe.

En la recolección se calculó el hash de la imagen antes de abrirla, se cotejó con los valores de Alan y se verificó cada copia de trabajo. En el examen, cada perito creó su propio caso de Autopsy y extrajo los artefactos relevantes: registro de Windows, registros de eventos, historial de navegación, correo y huellas de ficheros abiertos. En el análisis, cada uno respondió a las ocho preguntas en sus notas, buscando una segunda fuente siempre que fue posible. Por último se pusieron en común los resultados, se contrastaron con los artefactos las horas que no coincidían (apartado 4.1: seis casos, uno sin resolver) y se redactaron las fichas y este informe.

Todas las horas del equipo se dan en UTC, la zona que acordó el grupo, con la hora local entre paréntesis cuando ayuda. Cada resultado separa los hechos observados, las inferencias y lo que no se puede probar.

#### 2.4. Herramientas

| Herramienta y versión | Para qué se usó |
|---|---|
| `sha256sum` 8.32 | SHA-256 del zip y de la imagen al recibirlos |
| Windows PowerShell 5.1 (`Get-FileHash`, `Copy-Item`) | Hashes de la maestra y de las copias; creación de copias de trabajo |
| 7-Zip 26.05 y 26.06 | Listar y descomprimir el zip recibido |
| Autopsy 4.23.1 | Caso de cada perito: integridad, registro, cuentas, historial web, correo, búsquedas y metadatos |
| RECmd 2.0.0.0 | Segunda lectura del registro de Windows |
| MiTeC Windows Registry Recovery (WRR64) 3.1.3.0 | Lectura independiente de las colmenas exportadas (Mohammed) |
| RegRipper, incluido en Autopsy 4.23.1 | Cuentas del SAM y carpetas abiertas en el Explorador (Shellbags) |
| EvtxECmd 1.0.0.1 | Registros de eventos: sesiones, arranques y conexiones USB |
| LECmd 1.5.0.0 y JLECmd 1.5.0.0 | Accesos directos y Jump Lists |
| MFTECmd 1.2.2.1 | Tabla de ficheros de NTFS (`$MFT`) |
| PECmd 1.5.0.0 | Prefetch: ejecución de programas |
| SBECmd 2.0.0.0 | Segunda lectura de las Shellbags |
| Python 3.12.0 y 3.13.5, con scripts propios | Decodificar valores binarios, leer el correo y la caché de Opera, consultar los datos exportados |

La versión exacta que usó cada perito y los hashes de los scripts están en las notas de trabajo.

### 3. Resultados de las ocho preguntas

#### 3.1. Integridad de la imagen (P1)

**Respuesta: sí. La imagen analizada es la misma que resumió Alan, según su SHA-1.**

| Algoritmo | Valor anotado por Alan | Valor de la maestra y de las copias | Resultado |
|---|---|---|---|
| SHA-1 | `f476a81089a10f9d5393aa8c2f8bbccdb87f7d3c` | `f476a81089a10f9d5393aa8c2f8bbccdb87f7d3c` | Coincide |
| MD5 | `dfdfba2231e3fa409676b1b737474208` | `dfdfba2231e3fa409676b1b737474288` | Difiere en el carácter 31 de 32 |
| SHA-256 | `66d6ee7a61ea7a986e8f6bb54b9986f79d95b5a0278bef86678ed42ace320d96` | `66d6ee7a61ea7a986e8f6bb54b9986f79d95b5a0278bef86678ed42ace320d9b` | Difiere en el carácter 64 de 64 |

**Hechos.** El SHA-1 es idéntico al de Alan. Los tres valores de la maestra se repiten en las cuatro copias de trabajo (H01, fig. 8, 9 y 10).

**Inferencia.** Un cambio en la imagen, aunque fuera de un bit, habría alterado por completo los tres hashes, no un carácter en dos de ellos. La explicación más probable es un error al anotar el MD5 y el SHA-256.

**Límite.** La conclusión depende de que el SHA-1 de Alan esté bien anotado. El registro de su herramienta de copia permitiría confirmarlo.

#### 3.2. Usuario de Richard y último inicio de sesión (P2)

**Respuesta: la cuenta local `Richard`. Su último inicio de sesión fue el 22/02/2023 a las 13:55:18 UTC (14:55:18, hora local).**

**Hechos.** La cuenta, cuyo SID termina en 1001, se creó el 20/02/2023 a las 18:33:00 UTC y suma 16 inicios de sesión (H02, fig. 19, 20 y 21). El registro de eventos de seguridad da los mismos 16 inicios y la misma hora para el último, con 40 milésimas de diferencia (H02, sin captura). La sesión se cerró a las 21:56:40 UTC y el equipo se apagó a las 21:59:59 UTC (H01 y H02, fig. 4).

No hay otra cuenta que corresponda a una persona. Las demás son las que crea Windows, la cuenta temporal de la instalación y un identificador ajeno que nunca inició sesión y solo consta como propietario de dos ficheros del sistema (H03, fig. 22, 23 y 24).

**Límite: quién tecleaba.** Consta que se usó la cuenta `Richard`, no que la usara Richard en persona. La cuenta tenía activada la opción que permite no tener contraseña (fig. 25), aunque hay tres intentos fallidos por contraseña incorrecta el 20/02, lo que es compatible con que la tuviera. No se comprobó si la contraseña estaba vacía (A.7). Lo que apunta a Richard es el contenido de los correos: salen de una cuenta a nombre de «Richard Eduardo Warner» y uno de ellos dice que acaba de comunicar su marcha al jefe (H16, fig. 26). **Grado de certeza:** compatible con que fuera Richard, no acreditado por el equipo.

#### 3.3. Nombre del equipo y versión del sistema operativo (P3)

**Respuesta: el equipo se llama LADRONERA y tiene Windows 10 Pro Education N, versión 22H2, compilación 19045.2604, de 64 bits.**

**Hechos.** El nombre figura en el registro de Windows (H04, fig. 6 y 27), en el conjunto de configuración que estaba en uso (fig. 28). El equipo se llamaba antes `DESKTOP-DSPL6QV` y cambió de nombre el 22/02/2023: el cambio se escribió a las 13:53:33 UTC y los eventos muestran el nombre nuevo desde las 13:53:57 UTC, tras un reinicio (apartado 4.1). La versión consta en el registro y la confirma el evento 6009 del último arranque (H05, fig. 3).

**Límite.** No consta quién cambió el nombre.

#### 3.4. Memorias USB conectadas (P4)

**Respuesta: sí, una. Es una Kingston DataTraveler 3.0 con número de serie `002618525C8EF0B0E87D2853`, montada como `E:` con la etiqueta «Mantemento». Se conectó por primera vez el 20/02/2023 a las 20:09:49 UTC (21:09:49) y por última vez el 22/02/2023 a las 00:27:42 UTC (01:27:42).**

**Hechos.**

- *Qué memoria.* Es la única que Windows tiene registrada (H06, fig. 29 y 30). Los otros dos dispositivos USB que muestra Autopsy son el concentrador y la tableta que emula VirtualBox (fig. 2).
- *Cuándo.* Constan al menos cuatro conexiones: el 20/02 a las 20:09:49, el 21/02 a las 23:39:16 y el 22/02 a las 00:04:11 y a las 00:27:42 UTC (H07, fig. 1). La primera y la última se confirman con el registro de Windows (H06, fig. 31 y 32).
- *En qué sesión.* La memoria se montó en la sesión de la cuenta `Richard` (H08, fig. 33).
- *Qué contenía.* Los accesos directos y las Jump Lists de esa cuenta registran en `E:` la carpeta `social-query-2.0`, creada a las 00:04:56 UTC del 22/02, y el fichero `social-query.7z`, de 27 386 000 B, escrito entre las 00:27:21 y las 00:27:26 UTC (H09, fig. 34 y 35).
- *Otros ficheros.* El 21/02 a las 23:40:07 UTC, 51 segundos después de una conexión, aparecieron en `C:\Users\Richard\Proyectos` cinco zips con nombres de proyectos de código abierto; ninguno se llama como los proyectos de InnovaTech. Su contenido no se revisó (apartado 5), así que esto se juzga solo por el nombre: no descarta que contengan código de la empresa (H11, fig. 36).

**Inferencias.**

- Es probable que los cinco zips se copiaran desde la memoria, aunque ninguna fuente los sitúa en ella (H11).
- Es posible que `social-query.7z` se creara en otro equipo. Un evento de las 00:26:33 UTC indica, según una única fuente externa, que la memoria se retiró antes de que se escribiera el fichero (H07, fig. 1). Además, 7-Zip no estaba instalado entonces en el portátil (H10, fig. 37).
- El 22/02, entre las 17:04:55 y las 17:06:55 UTC, se intentó abrir `E:\social-query.7z` y se instaló 7-Zip, cuando ya no consta la memoria conectada (H10, fig. 38, 39 y 40).

**Grado de certeza:** las tres inferencias son compatibles con los datos, no están acreditadas.

**Límites.** La memoria no está en la imagen, así que no se conoce el contenido de la carpeta ni del `.7z`, ni de dónde se copió la carpeta. Tampoco consta la hora de la última retirada ni quién conectó físicamente la memoria.

#### 3.5. Uso personal del equipo (P5)

**Respuesta: sí hubo uso personal, con fútbol, música rock y la búsqueda de una película. No se puede determinar si fue en horario de trabajo, porque el encargo no da el de Richard. No consta que se viera la película.**

**Horario de trabajo.** El encargo no da el horario de Richard y este informe no supone ninguno. Se indica el día y la hora de cada hecho, en UTC y en hora local, para que InnovaTech los pueda comparar con el horario real.

| Actividad | Día y hora UTC (hora local) | Prueba |
|---|---|---|
| Fútbol: prensa deportiva y vídeos del Barça | Martes 21/02, 13:11 a 17:51 (14:11 a 18:51) | H12, fig. 41 y 42 |
| Rock: unas 25 canciones en YouTube | Miércoles 22/02, 14:11 a 17:00 (15:11 a 18:00) | H13, fig. 39, 43 y 44 |
| Búsqueda de *Trabajo basura*, descarga de VLC y entrada en un reproductor en línea | Miércoles 22/02, 14:29 a 14:41 (15:29 a 15:41) | H14, fig. 43, 44 y 45 |
| VLC se abre una vez | Miércoles 22/02, 16:24:57 (17:24:57) | H14, fig. 46 |
| Fútbol: noticias en Sport | Miércoles 22/02, 16:26 a 16:31 (17:26 a 17:31) | H13, fig. 47 |

Hay más actividad del mismo tipo: fútbol el lunes 20/02 desde las 18:43:30 UTC (19:43:30), *heavy metal* en YouTube esa noche desde las 22:55:59 UTC (23:55:59), y fútbol y rock en la madrugada del miércoles, desde las 23:19:55 UTC del martes (00:19:55) (H22, fig. 48 y 49).

**Lectura.** El lunes y el martes Richard aún no había anunciado su marcha. El miércoles, a las 14:25:57 UTC (15:25:57), escribe que acaba de decirle al jefe que se va (H16, fig. 26), casi toda la actividad es posterior y no consta si seguía trabajando. Según InnovaTech, su política prohíbe el uso personal sin limitarlo a una franja horaria.

**Límites.** El historial registra visitas, no que alguien viera o escuchara el contenido. En cuanto a la película, no hay rastro de que VLC abriera un vídeo, el reproductor en línea redirigió a publicidad y Firefox recibió solo 74 MB en ese intervalo (H14, fig. 44). VLC tampoco guarda vídeos recientes ni elementos en su biblioteca (fig. 50 y 51).

#### 3.6. Planes de viaje tras dejar la empresa (P6)

**Respuesta: los indicios apuntan a un viaje en avión de Vigo a Las Palmas de Gran Canaria, del 11 al 18 de marzo de 2023. No consta que se reservara.**

**Hechos.** El 22/02, entre las 00:32 y las 00:36 UTC, se consultaron vuelos en Vueling y eDreams y hoteles en Las Palmas. La dirección de la búsqueda en eDreams recoge el trayecto, las fechas y un adulto (H15, fig. 52, 53 y 54). A las 00:40:17 UTC, Richard escribe a un tercero, Phy, que quiere tomarse «unas vacaciones a costa del jefe», y a las 14:25:57 UTC, que «luego me voy de vacaciones» (H16, fig. 26 y 55).

**Inferencia.** El destino previsto era Gran Canaria y el medio, el avión. Los correos no nombran el destino; la relación sale de que el primero se escribe cuatro minutos después de la búsqueda.

**Límites.** Se llegó a la página de datos del pasajero de Vueling, pero no hay página de pago ni de confirmación, ni correos de aerolíneas, agencias u hoteles (H15). Una reserva hecha desde otro dispositivo no aparecería en esta imagen.

#### 3.7. Navegador que se abre al iniciar sesión (P7)

**Respuesta: sí, Opera.**

**Hechos.** La clave `Run` de la cuenta `Richard` contiene la entrada `Opera Stable`, que ejecuta `C:\Users\Richard\AppData\Local\Programs\Opera\launcher.exe` (H17, fig. 56 y 57). Las otras dos entradas, OneDrive y Edge, son de Microsoft. La clave se escribió por última vez el 20/02/2023 a las 19:40:49 UTC y no consta que la entrada se desactivara. Se descartaron otros arranques automáticos, como las carpetas de inicio y las tareas programadas (H17).

**Límite.** En el último inicio de sesión Opera se abrió a los 42 segundos, pero el programa concreto de la clave no consta ejecutado hasta las 14:06:04 UTC, y no se ha podido explicar (H17). La respuesta se apoya en la configuración y en su coincidencia con otros inicios de sesión, no en una ejecución aislada.

#### 3.8. Envío de información por correo (P8)

**Respuesta: sí consta el envío a un tercero de cuatro ficheros del proyecto Social Query y de un enlace al fichero `social-query.7z`, en una negociación con pago en bitcoin. Que ese tercero sea de la competencia no está probado.**

Los correos están en el programa Thunderbird del portátil, en la cuenta personal `proba1.seguridade@gmail.com`, a nombre de «Richard Eduardo Warner». El interlocutor firma como «Tom» y escribe desde `proba2.seguridade@gmail.com`.

**Hechos, por orden.**

1. *Negociación.* El 20/02 a las 19:53:11 UTC, Richard plantea a Tom una subida de sueldo y que «la operación que acordamos» sea compensada (H18, fig. 58). Tom responde a las 20:05:16 UTC que por su parte no hay problema con la subida y que la compensación dependerá de lo que Richard pueda ofrecerles (fig. 59).
2. *Muestra.* El 21/02 a las 23:58:55 UTC ofrece «una muestra» y pide «el dinero en mi cuenta mañana y el contrato listo para firmar» (H18, fig. 60). El 22/02 a las 00:06:44 UTC envía «Ahí tienes» con cuatro ficheros `pom.xml` de Social Query (H18, fig. 61 y 62).
3. *Oferta.* A las 00:22:41 UTC, Tom contesta: «Si está completo como parece te podemos pagar hasta 100K», con bitcoin, «en cuanto nos pases el enlace con todo el código» (H18, fig. 63).
4. *Preparación.* A las 00:24:08 UTC se busca y se abre Google Drive (H21, fig. 64). A las 00:28:05 UTC se elige `E:\social-query.7z` en un cuadro de diálogo de Windows (H21, fig. 65 y 66). A las 00:30:01 UTC, y de nuevo a las 13:59:03 UTC, se buscan monederos de bitcoin (H23, fig. 67).
5. *Enlace.* A las 14:06:09 UTC, Richard envía a Tom un enlace de Google Drive «protegido por contraseña», con una dirección de bitcoin (`bc1qar0s…f5mdq`) y la frase «En cuanto me hayas ingresado el dinero, te la doy» (H19, fig. 68).
6. *Contraseña.* Tom responde a las 14:08:59 UTC: «Hecho. Si todo está bien, por favor envía la contraseña». A las 14:10:23 UTC Richard se la envía (H19, fig. 69).

**Qué fichero hay detrás del enlace.** El identificador del enlace corresponde a `social-query.7z`, en el Drive de la cuenta personal de Richard. Lo relacionan tres fuentes: un fragmento de `pagefile.sys` donde aparecen juntos el identificador y el nombre, la sesión guardada de Opera y la caché de Opera (H20, fig. 70, 71 y 72). Como el fragmento de memoria está troceado, la conclusión se apoya en las tres y no solo en él. Que sea el mismo fichero que se escribió en la memoria USB es una inferencia: coinciden el nombre y la secuencia de horas, pero no se han podido comparar los dos (H20 y H21).

**Inferencias.**

- El fichero se subió a Drive con Opera hacia las 00:28 UTC del 22/02. Ninguna fuente da la hora exacta de la subida (H21, fig. 42 y 73).
- Los cuatro `pom.xml` enviados son los de la carpeta de la memoria: coinciden el nombre, el módulo y el tamaño (H09, fig. 35; H18, fig. 62). No se pueden comparar sus hashes porque la memoria no está en la imagen.

**Comprobaciones con resultado negativo.** En la carpeta Enviados hay once mensajes: ocho dirigidos a la dirección de Tom, uno de la cuenta a sí misma (una prueba de correo cifrado de 2018) y dos a Phy (H24, fig. 74). Ningún fichero del equipo lleva «ligueitor» ni «palomitas» en el nombre (H24, fig. 75, 76 y 82). Esa búsqueda fue por nombre, no por contenido, y no descarta copias con otro nombre.

**Límites.**

- *Propiedad.* Que Social Query sea de InnovaTech lo dice el cliente. Los `pom.xml` incluyen una referencia a la Universidad de Kioto que no se interpreta (H18). Debe confirmarlo InnovaTech.
- *Contenido.* No se ha visto qué contiene `social-query.7z`. Su nombre no prueba que guarde el código del proyecto (apartado 3.9).
- *Pago y descarga.* Solo consta el «Hecho» de Tom. No hay prueba del pago ni de que descargara el fichero (H19).
- *Quién es Tom.* Habla en plural y ofrece una subida salarial, pero ningún correo nombra una empresa (H18). Que actúe para un competidor es una hipótesis sin acreditar.

#### 3.9. Tratamiento del fichero protegido con contraseña

**Qué se hizo.** Se identificó el elemento enlazado a partir de las huellas del portátil (H20, fig. 70) y se buscó `social-query.7z` en el disco. No aparece en `C:`, ni en uso ni como fichero borrado que conserve su entrada en la `$MFT` (H10, fig. 37). Se documentó que la contraseña se envió, sin transcribirla (H19, fig. 69).

**Qué no se hizo y por qué.** No se descargó el fichero de Google Drive ni, por tanto, se probó la contraseña. El fichero está en una cuenta personal, fuera de la imagen entregada, y el encargo no autoriza a acceder a ella. Tampoco se pudo examinar la copia de la memoria USB, porque no forma parte de la evidencia.

**Qué se propone.** Obtener el fichero por vía judicial o recuperar la memoria, y analizarlo entonces como evidencia nueva (apartado 6, recomendaciones 4 y 5).

**Qué se puede concluir.** Se compartió con Tom un fichero llamado `social-query.7z`. Ni el nombre ni la existencia de una contraseña permiten afirmar qué contiene, y este informe no califica el hecho jurídicamente.

### 4. Línea temporal

Todas las horas están en UTC; entre paréntesis, la hora local del equipo, con el día local cuando cambia. `%USER%` abrevia `C:\Users\Richard`. La ruta completa de cada artefacto está en su ficha.

| Fecha y hora UTC (local) | Qué hizo Richard o qué registra el equipo | Artefacto y ruta | Herramienta | Prueba |
|---|---|---|---|---|
| 20/02/2023 18:30:01 (19:30:01) | Se instala Windows | `SOFTWARE`, clave `CurrentVersion` | Autopsy, Python | H05, fig. 3 |
| 20/02 18:33:00 (19:33:00) | Se crea la cuenta `Richard` | `SAM`, `Names\Richard`; `Security.evtx` | Autopsy, RECmd, EvtxECmd | H02, fig. 22 |
| 20/02 18:43:30 a 20:17 (19:43:30 a 21:17) | Busca «mundo deportivo» y lee noticias del Barça | Opera, `History` | Autopsy | H22, fig. 48 |
| 20/02 19:40:49 (20:40:49) | Última escritura de la clave que abre Opera al iniciar sesión | `%USER%\NTUSER.DAT`, clave `Run` | Autopsy, RECmd | H17, fig. 56 |
| 20/02 19:53:11 (20:53:11) | Plantea a Tom el sueldo y la compensación por «la operación» | Thunderbird, `Enviados` | Autopsy | H18, fig. 58 |
| 20/02 20:05:16 (21:05:16) | Tom no pone problema a la subida; la compensación dependerá de lo que Richard ofrezca | Thunderbird, `Todos` | Autopsy | H18, fig. 59 |
| 20/02 20:09:49 (21:09:49) | Primera conexión de la memoria Kingston | `SYSTEM`, `USBSTOR`; `Partition%4Diagnostic.evtx` | Autopsy, EvtxECmd | H06 y H07, fig. 1 y 31 |
| 20/02 22:55:59 a 21/02 01:37 (23:55:59 a 02:37) | *Heavy metal* en YouTube | Opera, `History` | Autopsy | H22, fig. 49 |
| 21/02 13:11 a 17:51 (14:11 a 18:51) | Fútbol: prensa y vídeos del Barça | Opera, `History`; SRUM | Autopsy | H12, fig. 41 |
| 21/02 23:19:55 a 22/02 00:50 (22/02 00:19:55 a 01:50) | Fútbol y rock clásico, de forma intermitente | Opera, `History` | Autopsy | H22, fig. 49 |
| 21/02 23:39:16 (22/02 00:39:16) | Conexión de la memoria | `Partition%4Diagnostic.evtx`, evento 1006 | EvtxECmd | H07, fig. 1 |
| 21/02 23:40:07 (22/02 00:40:07) | Aparecen cinco zips de código abierto | `%USER%\Proyectos\` | Autopsy, MFTECmd | H11, fig. 36 |
| 21/02 23:58:55 (22/02 00:58:55) | Ofrece a Tom «una muestra» | Thunderbird, `Enviados` | Autopsy | H18, fig. 60 |
| 22/02 00:01:19 (01:01:19) | Tom: «tú envía muestra» | Thunderbird, `INBOX` | Autopsy | H18, fig. 77 |
| 22/02 00:04:11 (01:04:11) | Conexión de la memoria | `Partition%4Diagnostic.evtx`, evento 1006 | EvtxECmd | H07, fig. 1 |
| 22/02 00:04:56 a 00:05:46 (01:04:56 a 01:05:46) | Se crea `E:\social-query-2.0` | Accesos directos y Jump Lists en `%USER%\AppData\Roaming\Microsoft\Windows\Recent\` | LECmd, JLECmd | H09, fig. 35 |
| 22/02 00:06:44 (01:06:44) | Envía a Tom cuatro `pom.xml` | Thunderbird, `Enviados` | Autopsy | H18, fig. 61 y 62 |
| 22/02 00:22:41 (01:22:41) | Tom ofrece «hasta 100K» en bitcoin | Thunderbird, `INBOX` | Autopsy | H18, fig. 63 |
| 22/02 00:24:08 a 00:25:00 (01:24:08 a 01:25:00) | Busca Google Drive, inicia sesión y entra | Opera, `History` | Autopsy | H21, fig. 64 |
| 22/02 00:26:33 (01:26:33) | Posible retirada de la memoria | `Partition%4Diagnostic.evtx`, evento 1006 con capacidad 0 | EvtxECmd | H07, fig. 1 |
| 22/02 00:27:21 a 00:27:26 (01:27:21 a 01:27:26) | Se escribe `E:\social-query.7z` | Accesos directos y Jump Lists (fechas del destino) | LECmd, JLECmd | H09, fig. 35 |
| 22/02 00:27:42 (01:27:42) | Última conexión de la memoria | `USBSTOR`; evento 1006; `MountPoints2` | Autopsy, RECmd, EvtxECmd | H06 a H08, fig. 1, 32 y 33 |
| 22/02 00:28:05 (01:28:05) | Se elige `E:\social-query.7z` en un diálogo; subida a Drive, por inferencia | `%USER%\NTUSER.DAT`, `OpenSavePidlMRU` | RECmd, Autopsy | H21, fig. 65 |
| 22/02 00:30:01 y 00:30:12 (01:30:01 y 01:30:12) | Busca un monedero de bitcoin | Opera, `History` | Autopsy | H23, fig. 67 |
| 22/02 00:32 a 00:36 (01:32 a 01:36) | Busca vuelo de Vigo a Las Palmas y hotel | Opera, `History` | Autopsy | H15, fig. 52 y 53 |
| 22/02 00:40:17 (01:40:17) | Escribe a Phy sobre «unas vacaciones a costa del jefe» | Thunderbird, `Todos` | Autopsy | H16, fig. 55 |
| 22/02 00:58:50 a 00:58:56 (01:58:50 a 01:58:56) | Reinicio iniciado desde la cuenta `Richard` (evento 1074: «actualización (planeada)», tipo «Reinicio»); el sistema se detiene a las 00:58:56 (evento 13). La memoria no vuelve a constar | `System.evtx` | EvtxECmd | H07, fig. 85 |
| 22/02 13:53:00 (14:53:00) | Intento fallido de acceso a la cuenta `Invitado`, deshabilitada, desde el Explorador de Windows de la sesión de `Richard`; sin dirección remota | `Security.evtx`, evento 4625 | EvtxECmd | H03, fig. 85 |
| 22/02 13:53:33 a 13:53:57 (14:53:33 a 14:53:57) | El equipo pasa a llamarse LADRONERA | `SYSTEM`, `ComputerName`; `System.evtx` | Autopsy, EvtxECmd | H04, fig. 27 |
| 22/02 13:55:18 (14:55:18) | Último inicio de sesión de `Richard` | `SAM`, `Users\000003E9`; `Security.evtx` | RECmd, EvtxECmd | H02, fig. 21 |
| 22/02 13:59:03 (14:59:03) | Vuelve a buscar un monedero de bitcoin | Opera, `History` | Autopsy | H23, fig. 67 |
| 22/02 14:00:45 a 14:01:49 (15:00:45 a 15:01:49) | Abre `social-query.7z` en Drive y el diálogo de compartir | Opera, caché e `History` | Script propio, Autopsy | H20 y H19, fig. 72 y 78 |
| 22/02 14:06:09 (15:06:09) | Envía a Tom el enlace y la dirección de bitcoin | Thunderbird, `Enviados` | Autopsy | H19, fig. 68 |
| 22/02 14:08:59 (15:08:59) | Tom: «Hecho» y pide la contraseña | Thunderbird, citado en `Enviados` | Autopsy | H19, fig. 69 |
| 22/02 14:10:23 (15:10:23) | Envía la contraseña a Tom | Thunderbird, `Enviados` | Autopsy | H19, fig. 69 |
| 22/02 14:11 a 17:00 (15:11 a 18:00) | Lista de rock en YouTube | Opera, `History`; SRUM | Autopsy | H13, fig. 39 y 43 |
| 22/02 14:25:57 (15:25:57) | Escribe a Phy que acaba de avisar al jefe de que se va | Thunderbird, `Todos` | Autopsy | H16, fig. 26 |
| 22/02 14:29:30 a 14:41:12 (15:29:30 a 15:41:12) | Busca *Trabajo basura*, instala VLC y entra en un reproductor en línea | Firefox, `places.sqlite`; Edge, `History`; Prefetch | Autopsy, PECmd | H14, fig. 43, 44 y 45 |
| 22/02 16:24:57 (17:24:57) | Se abre VLC una vez | `C:\Windows\Prefetch\VLC.EXE-A11F73EE.pf`; BAM | PECmd, Autopsy | H14, fig. 46 |
| 22/02 16:26:36 (17:26:36) | Entra en Google Drive y cierra la sesión de Google | Opera, `History` | Autopsy | H20, fig. 81 |
| 22/02 16:26:50 a 16:31:04 (17:26:50 a 17:31:04) | Noticias de fútbol en Sport | Opera, `History` | Autopsy | H13, fig. 47 |
| 22/02 16:31:42 (17:31:42) | Visita la página de registro de BTC Direct | Opera, `History` | Autopsy | H23, fig. 79 |
| 22/02 17:04:55 a 17:06:55 (18:04:55 a 18:06:55) | Instala 7-Zip; posible intento de abrir `E:\social-query.7z` sin la memoria | `Recent\E.lnk`; Prefetch de `7z.exe` | Autopsy, PECmd | H10, fig. 38 y 40 |
| 22/02 20:27:50 a 20:27:52 (21:27:50 a 21:27:52) | Se abre de nuevo la pantalla de inicio de sesión de Google Drive | Opera, `History` | Autopsy | H20 y H23, fig. 79 |
| 22/02 21:56:40 (22:56:40) | Cierre de sesión de `Richard` | `Security.evtx` | EvtxECmd | H02, fig. 4 |
| 22/02 21:59:59 (22:59:59) | Último apagado del equipo | `System.evtx` | EvtxECmd | H02, fig. 4 |

#### 4.1. Horas que no coinciden y a cuál se da más peso

| Hecho | Horas en conflicto (UTC) | Se toma | Motivo |
|---|---|---|---|
| Aparición de `social-query.7z` | 17:05:58 y 00:27:21 a 00:27:26 | 00:27:21 a 00:27:26 | Las 17:05:58 son la creación del acceso directo en el portátil. El propio acceso directo guarda aparte las fechas del fichero, que son las de las 00:27 (H09, fig. 35) |
| Cambio de nombre del equipo | 13:53:33 en el registro y 13:53:57 en los eventos | Las dos | No se contradicen: primero se escribe el nombre y después, tras el reinicio, los eventos empiezan a mostrarlo. Hasta las 13:53:40 siguen dando el antiguo (H04; fig. 27 para el registro; el campo `Computer` de los eventos, sin captura) |
| Último inicio de sesión | 13:55:18.368 en el SAM y 13:55:18.408 en los eventos | SAM | Son dos registros del mismo hecho, con 40 milésimas de diferencia (H02) |
| Inicio del fútbol del lunes 20/02 | 19:11 y 18:43:30 | 18:43:30 | A las 19:11 se abren las primeras noticias; la búsqueda que las inicia es anterior (H22, fig. 48) |
| Arranque de Opera en el último inicio | 42 s después de iniciar sesión y 14:06:04 | Sin resolver | No cambia la respuesta a P7 (H17) |
| Dos vistas de Autopsy | Una hora menos que el resto de fuentes | El resto de fuentes | Las vistas de Shellbags y de historial de Edge salen desplazadas una hora (anexo de hallazgos, «Cómo leer este anexo») |

Algunas capturas muestran la hora local (CET) y no UTC. En este informe esas horas ya están convertidas.

### 5. Actuaciones realizadas, no realizadas y propuestas

**Realizadas.** Verificación de hashes de la maestra y de las cuatro copias (2.2), análisis de la imagen con Autopsy y otras herramientas (2.4), respuesta a las ocho preguntas por cada perito y puesta en común (2.3).

**No realizadas.** No se descargó el fichero de Google Drive, por falta de autorización (3.9). No se examinó la memoria USB, porque no se entregó. No se revisó el contenido de los cinco zips de código abierto (H11): de ellos solo se sabe que sus nombres no coinciden con los de los proyectos de InnovaTech, no lo que contienen. Ligueitor y Palomitas solo se documentan buscados por nombre de fichero, no por contenido (3.8).

**Propuestas.** Son las del apartado siguiente. Ninguna se ha ejecutado.

### 6. Recomendaciones

1. **Confirmar la titularidad de lo enviado.** El equipo de producto debería comprobar si los cuatro `pom.xml` son de Social Query (H18, fig. 62).
2. **Retirar accesos.** Sistemas debería revocar los que conserve Richard y cambiar las credenciales que pudiera incluir el código, ya que no se conoce el contenido del `.7z` (H20, fig. 70).
3. **Revisar los repositorios.** Conviene consultar los accesos a Ligueitor, Social Query y Palomitas del 20 al 22/02/2023, porque el origen de la carpeta de la memoria no consta en el portátil (H09, fig. 35).
4. **Valorar la vía judicial.** La asesoría jurídica puede estudiar si se solicitan a Google los datos del fichero enlazado y de las dos cuentas de correo. Podría aclarar el contenido, la descarga y la identidad de Tom (H19, fig. 68; H20, fig. 70).
5. **Recuperar la memoria Kingston** con número de serie `002618525C8EF0B0E87D2853` y analizarla como evidencia nueva, con su propia custodia (H06, fig. 29).
6. **Pedir a Alan el registro de su herramienta de copia,** para confirmar los hashes que anotó (H01, fig. 8).
7. **Contrastar las horas con el horario real de Richard.** Este informe da el día y la hora de cada hecho de la P5; con el horario, InnovaTech puede saber cuáles caen en tiempo de trabajo (3.5).
8. **Reforzar la política con medidas técnicas.** Bloquear las memorias USB y la instalación de programas no autorizados evitaría depender solo de una norma escrita (H06, fig. 29; H10, fig. 39; H14, fig. 80).

### 7. Conclusiones

1. El 20/02/2023 Richard plantea a «Tom» una compensación y, poco después, se conecta por primera vez al equipo la memoria Kingston (H18, fig. 58; H07, fig. 1).
2. El martes 21/02, por la tarde, hay casi cinco horas de fútbol (H12, fig. 41).
3. En la madrugada del 22/02 le envía cuatro `pom.xml` de Social Query y después busca un vuelo (H18, fig. 62; H15, fig. 54).
4. Esa tarde le manda el enlace a un fichero llamado `social-query.7z`, probablemente el de la memoria, y la contraseña; después hay rock y la búsqueda de una película (H19, fig. 68 y 69; H20, fig. 70; H13 y H14, fig. 43).
5. No está probado quién tecleaba ni quién conectó la memoria, qué contiene el fichero, que Social Query sea de InnovaTech, quién es Tom ni que hubiera pago o descarga (H02, fig. 21; H18, fig. 63; H19, fig. 69; H20, fig. 70).

### 8. Glosario

| Término | Significado en este informe |
|---|---|
| Acceso directo (`.lnk`) y Jump List | Ficheros que Windows crea al abrir un documento o una carpeta. Guardan la ruta y las fechas del elemento abierto, aunque este ya no esté en el equipo |
| BAM | Parte del registro que anota la última ejecución de cada programa por usuario |
| Cadena de custodia | Registro de quién ha tenido la evidencia, cuándo y cómo, desde que se recibe hasta que se cierra el análisis |
| Caché del navegador | Copias que guarda el navegador de lo que muestra, para no descargarlo otra vez |
| Clave `Run` | Lista de programas que Windows abre al iniciar sesión un usuario |
| Colmena | Cada uno de los ficheros en que se guarda el registro de Windows |
| Evento 1006 | Anotación de Windows que recoge los datos de un disco cuando se conecta |
| Hash (MD5, SHA-1, SHA-256) | Huella digital de un fichero. Si cambia un solo bit, cambia por completo, y por eso sirve para comprobar que dos copias son idénticas |
| Imagen forense | Copia exacta, bit a bit, de un disco, incluidos los espacios que parecen vacíos. En formato raw se guarda sin datos añadidos, como la fecha en que se hizo |
| Maestra y copia de trabajo | La maestra es la imagen recibida, que se conserva sin abrir. El análisis se hace sobre copias de trabajo verificadas contra ella |
| Máquina virtual | Ordenador simulado por un programa dentro de otro ordenador, llamado anfitrión |
| Marcas de tiempo (MACB) | Fechas de modificación, acceso, cambio de entrada y creación que guarda el sistema para cada fichero |
| mbox | Formato en que Thunderbird guarda cada carpeta de correo: un solo fichero con todos los mensajes |
| `MountPoints2` | Parte del registro que anota las unidades montadas en la sesión de cada usuario |
| NTFS y `$MFT` | NTFS es el sistema de ficheros de Windows. La `$MFT` es su índice, con una entrada por fichero |
| `OpenSavePidlMRU` | Parte del registro que guarda los últimos ficheros elegidos en los cuadros de abrir o guardar |
| `pagefile.sys` | Fichero donde Windows guarda partes de la memoria. Puede conservar restos de lo que había en pantalla |
| `pom.xml` | Fichero de configuración de un proyecto Java gestionado con Maven. Describe el proyecto, sus módulos y sus dependencias; no contiene el código del programa |
| Prefetch | Ficheros que Windows crea al ejecutar un programa, con la hora y lo que utilizó al arrancar |
| Registro de eventos (`.evtx`) | Diario donde Windows anota inicios de sesión, arranques, conexiones de dispositivos y otros sucesos |
| Registro de Windows (SAM, SYSTEM, SOFTWARE, NTUSER.DAT) | Bases de datos de configuración: cuentas (SAM), equipo y dispositivos (SYSTEM), programas y versión (SOFTWARE) y preferencias de cada usuario (NTUSER.DAT) |
| Shellbags | Parte del registro que recuerda las carpetas abiertas en el Explorador |
| SID | Identificador con el que Windows distingue cada cuenta |
| SRUM | Registro de Windows con el uso de red y de recursos de cada programa, por intervalos de alrededor de una hora |
| `USBSTOR` | Parte del registro donde Windows anota las memorias USB que se han conectado |
| UTC y CET | UTC es la hora universal de referencia. CET es la hora peninsular española en invierno, una hora más |

### 9. Referencias

- Ley 1/2000, de 7 de enero, de Enjuiciamiento Civil, artículos 335.2 y 343.
- NIST SP 800-86, *Guide to Integrating Forensic Techniques into Incident Response*, 2006.
- Senturean (2019), entrada sobre análisis forense de memorias USB en Windows 10 (evento 1006 con capacidad 0 al retirar), https://www.senturean.com/posts/19_08_03_usb_storage_forensics_1/, leída en la copia de la Wayback Machine del 02/11/2024 (https://web.archive.org/web/20241102053024/https://www.senturean.com/posts/19_08_03_usb_storage_forensics_1/). Única fuente externa de la retirada de las 00:26:33 (3.4; H07).
- Autopsy 4.23.1, código fuente, fichero `DataSourceIntegrityIngestModule.java` (rama `autopsy-4.23.1` del repositorio oficial, https://github.com/sleuthkit/autopsy), líneas 254 y 267 (A.6).

---

## Anexo A. Detalle de custodia e integridad

*Desarrolla el apartado 2.2 y la nota sobre la contraseña de 3.2. Horas de las acciones de los peritos en UTC; entre paréntesis, la hora de España (CET, UTC+1 en diciembre de 2026).*

### A.1. Comprobaciones de cada soporte, con su hora

Cada celda dice qué algoritmos se calcularon, con qué herramienta y versión, y el resultado del cotejo con la maestra.

| Soporte | Quién y dónde | Al recibir o hacer la copia | Al cerrar |
|---|---|---|---|
| Maestra | Custodio, `E:\Casos\traidor\img\traidor.img` | 04/12, 11:16:39-12:00:14 UTC (12:16:39-13:00:14 CET): MD5, SHA-1 y SHA-256 con `Get-FileHash` (Windows PowerShell 5.1.26100.9818). SHA-256 también el 01/12 con `sha256sum` 8.32 (GNU coreutils, Git Bash): coinciden entre sí; con Alan, ver 3.1 | 18/12, 10:09:44-10:58:44 UTC (11:09:44-11:58:44 CET): los tres con `Get-FileHash` (Windows PowerShell 5.1.26100.9818), maestra y copia en una sola ejecución, con Autopsy cerrado: = 04/12. Hora de fin según `Get-History` (fig. 83 y 84) |
| Copia de Eduardo | `E:\Casos\traidor\trabajo\traidor-trabajo-eduardo.img` | 04/12, 12:39:34-13:03:51 UTC (13:39:34-14:03:51 CET): los tres con `Get-FileHash` (Windows PowerShell 5.1.26100.9818): = maestra. 05/12, 00:17:50-00:26:16 UTC (01:17:50-01:26:16 CET): los tres con Autopsy 4.23.1 (Data Source Integrity): = maestra; el módulo avisa de «failed» (A.6) | 18/12, 10:09:44-10:58:44 UTC (11:09:44-11:58:44 CET): los tres con `Get-FileHash` (Windows PowerShell 5.1.26100.9818), maestra y copia en una sola ejecución, con Autopsy cerrado: = 04/12. Hora de fin según `Get-History` (fig. 83 y 84) |
| Copia de Sergio | `D:\P03\autopsy\traidor.img\traidor.img` | 04/12, hacia 12:15-12:30:45 UTC (13:15-13:30:45 CET): MD5 y SHA-256 con `Get-FileHash` (Windows PowerShell 5.1.26100.9818): = maestra. SHA-1: solo con un script propio de Python 3.13.5 (`hashlib`), 04/12, 11:50:34-12:00:30 UTC (12:50:34-13:00:30 CET), sin captura; = maestra. 07/12, 12:22:52-12:30:39 UTC (13:22:52-13:30:39 CET): MD5 y SHA-256 con Autopsy 4.23.1 (Data Source Integrity): «verified» | 07/12, 16:26:57-16:50:11 UTC (17:26:57-17:50:11 CET): los tres con `Get-FileHash` (Windows PowerShell 5.1.26100.9818): = maestra; no cubre el trabajo con el caso de ese día de las 17:00 a las 17:32:54 UTC (18:00-18:32:54 CET), cuando el registro del caso anota el cierre de Autopsy. **Definitivo:** 16/12, 10:40:38-11:03:50 UTC (11:40:38-12:03:50 CET): los tres con `Get-FileHash` (Windows PowerShell 5.1): = maestra |
| Copia de Jesús | `E:\tago\ciber\AFI-P03\copia\traidor-jesus.img` | 05/12, hasta las 07:03 UTC (08:03 CET): los tres con `Get-FileHash` (PowerShell 5.1; compilación no anotada): = maestra. 06/12, 04:22:48-04:32:37 UTC (05:22:48-05:32:37 CET): los tres con Autopsy 4.23.1 (Data Source Integrity): = maestra; el módulo avisa de «failed» (A.6) | 06/12, 06:58:53-08:10:33 UTC (07:58:53-09:10:33 CET), con `Get-FileHash` (PowerShell 5.1): = maestra; repetido el 08/12, 14:08:22-14:24:05 UTC (15:08:22-15:24:05 CET), con el reloj visible |
| Copia de Mohammed | `E:\caso\traidor\traidor.img`, en su máquina virtual de análisis (VirtualBox 7.2.20, Windows 11 Enterprise Evaluation) | SHA-256 04/12, 17:57 UTC (18:57 CET); MD5 y SHA-1 09/12, 12:55 UTC (13:55 CET); con `Get-FileHash` (PowerShell 5.1; compilación no anotada): = maestra. No usó Data Source Integrity | **Definitivo:** 16/12, 09:07 UTC (10:07 CET), los tres con `Get-FileHash` (PowerShell 5.1): = maestra (el del 11/12, 16:27 UTC, no cubría el trabajo del 14/12) |

### A.2. Fuentes

H01; notas de Eduardo, secciones 0 y 3 (entradas tituladas, en CET, 07/12 18:23, 08/12 15:33, 10/12 09:16, 11/12 19:38, 16/12 10:40, 16/12 10:50, 16/12 12:12 y 18/12 11:09); notas de Sergio, secciones 1 («Primer cálculo de hashes (Python)» y «Verificación con `Get-FileHash`»), 4 (P1) y 5, y su entrada «16/12 · 11:40 – 12:05 · Cierre definitivo» (PR #6); notas de Jesús, «Preparación» y entrada del 06/12; notas de Mohammed, sección 1. Los valores completos y las capturas están en H01, en las notas de cada perito y en el registro de custodia.

### A.3. Alcance de las comprobaciones

**Cada comprobación de la tabla dio, en los algoritmos que calculó, los mismos valores que la maestra**: en esos momentos, cada copia era idéntica bit a bit a ella. Hay un matiz en la copia de Sergio: al recibirla, su SHA-1 solo se calculó con un script de Python, sin captura, y él mismo lo descarta como prueba en sus notas; su primer SHA-1 con captura es el del cierre del 07/12. Al cierre, la maestra y las cuatro copias tienen una comprobación de los tres hashes. La de cada copia es posterior al último trabajo con la imagen que consta en las notas de su perito.

### A.4. Desviaciones de método

Se registran tal como pasaron. En las comprobaciones hechas no han alterado el contenido de ninguna copia: sus hashes coinciden con los de la maestra, calculados antes y por separado, con el alcance que da A.3. Lo que afectan es la **trazabilidad**: lo que el registro puede demostrar sobre el recorrido de cada copia.

| Desviación | Copias | Riesgo | Cómo se habría evitado |
|---|---|---|---|
| La copia no se hizo a partir de la maestra, sino de una descarga propia del mismo enlace del cliente. La de Mohammed se descargó el 27/11, a las 11:38 UTC (12:38 CET), antes de que el custodio recibiera la evidencia, el 01/12 (notas de Mohammed, sección 1; notas de Eduardo, entrada del 10/12 09:16 CET) | Sergio, Jesús, Mohammed | El registro no puede mostrar una transferencia de la maestra a esa copia. La de Mohammed existía antes de abrirse la custodia, y su recorrido hasta su primer hash (04/12) queda fuera del registro | Pasar la copia desde la maestra, en mano, en lugar de descargarla otra vez |
| La imagen se abrió en Autopsy antes de tener sus tres hashes. Jesús: 04-05/12, antes de cualquier hash. Mohammed: caso de prueba del 04/12, con el SHA-256 calculado después de abrirlo, según la única captura de ese día (A.5), y el MD5 y el SHA-1, el 09/12 | Jesús, Mohammed | Su primer hash no demuestra por sí solo el estado previo a abrirla. Se compensa con el cotejo contra la maestra | Calcular los tres hashes antes de abrir la imagen en ninguna herramienta, como pide el procedimiento |
| Copia sin solo lectura, y sin hash al descomprimirla (27/11) | Mohammed | No hay barrera técnica frente a una escritura accidental, y hay un hueco entre la descompresión y el primer hash | Marcar la imagen como solo lectura y calcular el hash al terminar de descomprimir |
| SHA-1 de la copia al recibirla calculado con un script propio, sin captura | Sergio | Ese valor no se puede comprobar; el SHA-1 de su copia solo queda probado desde el cierre del 07/12 | Calcular los tres algoritmos con `Get-FileHash` y capturarlos, como pide el procedimiento |
| Trabajo con el caso después de un primer cierre | Mohammed y Sergio (los dos corregidos el 16/12) | Un cierre solo certifica lo hecho antes de él | Cerrar la custodia después de terminar todo el trabajo con el caso |
| Capturas de los hashes del 05/12 y del 06/12 sin el reloj de Windows | Jesús | Esas capturas no prueban por sí solas la hora | Capturar la pantalla completa con el reloj; resuelto con la comprobación del 08/12 |
| La captura del cierre definitivo que está en el repositorio no muestra el reloj de Windows; la hora la dan las líneas `Inicio` y `Fin` que escribe `Get-Date`. | Sergio | La captura del repositorio no prueba por sí sola la hora | Capturar la pantalla completa con el reloj |
| El reloj visible en las capturas de Mohammed es el de su máquina virtual | Mohammed | No se puede comprobar que estuviera en hora; encaja con su declaración y con la hora de sus commits | Capturar también el reloj del equipo anfitrión |

### A.5. Primer hash de la copia de Mohammed

El primer hash de su copia que tiene prueba es el SHA-256 del 04/12 a las 17:57 UTC (18:57 CET), y es posterior a abrir la imagen en un caso de prueba de Autopsy. La captura (fig. 15) lo muestra: justo antes del cálculo falla el borrado de la carpeta de ese caso, porque `autopsy.db` está en uso, y detrás se ve Autopsy abierto. De un cálculo anterior no hay captura, así que no se tiene en cuenta (notas de Mohammed, sección 1, «Diferencias con el procedimiento del enunciado», aclaración del 16/12).

La integridad de su copia no cambia: sus tres hashes coinciden con los de la maestra, calculados antes y por separado, al empezar y al cierre. Lo que falta es un hash anterior a abrirla en Autopsy.

### A.6. Avisos de Data Source Integrity, copia por copia

Este módulo de Autopsy calcula los hashes de la imagen y los compara con los que se le dieron al añadirla. Su resultado depende de qué valores se le dieron, así que se explica copia por copia:

| Copia | Valores que se le dieron | Resultado | Por qué |
|---|---|---|---|
| Eduardo (05/12) | Los de la maestra, en mayúsculas, como los da `Get-FileHash` | «failed integrity verification» | Los tres valores calculados son los de la maestra. Autopsy pasa a minúsculas el hash que calcula y lo compara con el texto introducido distinguiendo mayúsculas y minúsculas (código fuente de Autopsy 4.23.1, fichero `DataSourceIntegrityIngestModule.java`) (H01; notas de Eduardo, entrada del 05/12 01:34 CET) |
| Jesús (06/12) | Los de Alan, tal como vienen en el correo, a propósito, como segunda comprobación | «failed integrity verification» | Los tres valores calculados son los de la maestra. El MD5 y el SHA-256 de Alan tienen una errata cada uno (3.1); frente a Alan solo coincide el SHA-1 (notas de Jesús, «Preparación», 08:14, y entrada del 06/12, 05:22:48-05:38) |
| Sergio (07/12) | MD5 y SHA-256 de la maestra; el SHA-1 no se introdujo | «verified» | Los valores calculados coinciden con los introducidos (notas de Sergio, P1) |
| Mohammed | Ninguno | Módulo no usado | Calculó los hashes aparte con `Get-FileHash` (notas de Mohammed, sección 2) |

Las dos explicaciones del «failed» no compiten: cada una vale para su copia. En ninguna de las dos el aviso indica un cambio en la imagen, porque los valores que calcula Autopsy son los de la maestra.

### A.7. Flags de la cuenta `Richard` y contraseña (detalle de 3.2)

- **Dato.** En el SAM, el valor `F` de la clave `SAM\Domains\Account\Users\000003E9` (la cuenta `Richard`) tiene en el desplazamiento 0x38 los bytes `14 02`: flags 0x0214 = 0x0200 «la contraseña no caduca» + 0x0010 «cuenta normal» + 0x0004 «contraseña no obligatoria». Lo leyó Jesús con RegRipper (plugin `samparse`, dentro del módulo Recent Activity de Autopsy 4.23.1: «Password does not expire, Password not required») y decodificando a mano el valor `F` (fig. 25; notas de Jesús, P2, entradas de las 09:23 y 09:25). Los mismos bytes están en la salida de RECmd del valor `F` que recoge H02 (notas de Eduardo, entrada del 06/12 19:10 CET).
- **Qué significa.** 0x0004 indica que Windows no exigía que la cuenta tuviera contraseña. No indica que no la tuviera.
- **Datos en sentido contrario.** El registro de seguridad tiene tres eventos 4625 de inicio de sesión interactivo (tipo 2) contra `Richard` con contraseña incorrecta, el 20/02/2023 a las 18:38:35, 18:41:02 y 22:54:47 UTC (notas de Eduardo, entrada del 07/12 22:29 CET; H02; fig. 85). El SAM guarda ese último fallo en el campo 0x28 del valor `F`, «último intento fallido», 22:54:47.048 UTC, con 2 ms de diferencia (notas de Eduardo, entrada del 06/12 19:10 CET; H02). La cuenta tiene además un valor `ResetData` con preguntas de seguridad (misma entrada; la captura no se publica porque contiene datos de la cuenta ajenos al encargo).
- **Lectura.** Estos datos son compatibles con que la cuenta tuviera contraseña. En las notas no consta una comprobación de si la contraseña guardada estaba vacía, así que no se afirma ni una cosa ni la otra (H02).

---

## Anexo B. Índice de figuras

Todas las figuras están en la carpeta `capturas/` del repositorio del grupo.

| Fig. | Qué muestra | Captura |
|---|---|---|
| 1 | Eventos 1006 de la memoria Kingston | [`p4-37-terminal-1006-kingston.png`](capturas/p4-37-terminal-1006-kingston.png) |
| 2 | Dispositivos USB que lista Autopsy | [`p4-01-usb-device-attached.png`](capturas/p4-01-usb-device-attached.png) |
| 3 | Versión e instalación de Windows en el registro | [`p3-03-software-currentversion.png`](capturas/p3-03-software-currentversion.png) |
| 4 | Cierre de la última sesión y último apagado | [`evtxecmd-02-eventos-apagado.png`](capturas/evtxecmd-02-eventos-apagado.png) |
| 5 | SHA-256 del zip recibido | [`custodia-sha256-zip-verificacion.png`](capturas/custodia-sha256-zip-verificacion.png) |
| 6 | Nombre del equipo y sistema operativo en Autopsy | [`p3-01-os-information.png`](capturas/p3-01-os-information.png) |
| 7 | Zona horaria del equipo | [`autopsy-38-timezoneinformation.png`](capturas/autopsy-38-timezoneinformation.png) |
| 8 | MD5 y SHA-1 de la maestra | [`custodia-hashes-maestra.png`](capturas/custodia-hashes-maestra.png) |
| 9 | SHA-256 completo de la maestra | [`custodia-sha256-maestra.png`](capturas/custodia-sha256-maestra.png) |
| 10 | Los tres hashes de la copia de Eduardo | [`custodia-copia-trabajo-eduardo.png`](capturas/custodia-copia-trabajo-eduardo.png) |
| 11 | Hashes de la copia de Jesús al empezar | [`p0-hash-copia.png`](capturas/p0-hash-copia.png) |
| 12 | Hashes de cierre de la copia de Jesús | [`p0-hash-cierre-copia.png`](capturas/p0-hash-cierre-copia.png) |
| 13 | Hashes de la copia de Sergio al empezar | [`p1-hash-copia-sergio.png`](capturas/p1-hash-copia-sergio.png) |
| 14 | Cierre definitivo de la copia de Sergio | [`p1-hash-copia-sergio-cierre-definitivo.png`](capturas/p1-hash-copia-sergio-cierre-definitivo.png) |
| 15 | SHA-256 de la copia de Mohammed, 04/12 | [`p1-copia-sha256-moha.png`](capturas/p1-copia-sha256-moha.png) |
| 16 | MD5 y SHA-1 de la copia de Mohammed | [`p1-copia-md5-sha1-moha.png`](capturas/p1-copia-md5-sha1-moha.png) |
| 17 | Cierre definitivo de la copia de Mohammed | [`p1-cierre-hashes-copia-definitivo-moha.png`](capturas/p1-cierre-hashes-copia-definitivo-moha.png) |
| 18 | Comprobación de integridad en Autopsy | [`autopsy-40-integrity-caso-visible.png`](capturas/autopsy-40-integrity-caso-visible.png) |
| 19 | Cuenta Richard en Autopsy | [`p2-01-os-account-richard.png`](capturas/p2-01-os-account-richard.png) |
| 20 | Clave de la cuenta Richard en el SAM | [`p2-02-sam-000003e9.png`](capturas/p2-02-sam-000003e9.png) |
| 21 | Valor F completo de la cuenta, con RECmd | [`p2-05-recmd-sam-f.png`](capturas/p2-05-recmd-sam-f.png) |
| 22 | Nombres de las cuentas del SAM | [`p2-03-sam-names-richard.png`](capturas/p2-03-sam-names-richard.png) |
| 23 | Identificador ajeno terminado en 1032 | [`p2-06-os-account-sid-ajeno-1032.png`](capturas/p2-06-os-account-sid-ajeno-1032.png) |
| 24 | Fichero de sistema propiedad del identificador 1032 | [`p2-09-autopsy-sid-1032-regtrans-istat.png`](capturas/p2-09-autopsy-sid-1032-regtrans-istat.png) |
| 25 | Opciones de la cuenta Richard en el valor F (hora en CET) | [`p2-sam-richard-F.png`](capturas/p2-sam-richard-F.png) |
| 26 | Correo a Phy de las 14:25:57 UTC | [`p6-11-autopsy-email-me-las-piro-1425.png`](capturas/p6-11-autopsy-email-me-las-piro-1425.png) |
| 27 | Nombre del equipo en el registro | [`p3-04-autopsy-system-computername.png`](capturas/p3-04-autopsy-system-computername.png) |
| 28 | Conjunto de configuración en uso | [`p3-select-current-moha.png`](capturas/p3-select-current-moha.png) |
| 29 | Memoria Kingston en USBSTOR | [`p4-02-usbstor.png`](capturas/p4-02-usbstor.png) |
| 30 | Asignación de la unidad E: | [`p4-33-autopsy-mounteddevices.png`](capturas/p4-33-autopsy-mounteddevices.png) |
| 31 | Primera conexión en USBSTOR | [`p4-03-usbstor-0064.png`](capturas/p4-03-usbstor-0064.png) |
| 32 | Última conexión en USBSTOR | [`p4-04-usbstor-0066.png`](capturas/p4-04-usbstor-0066.png) |
| 33 | Memoria montada en la sesión de Richard | [`p4-35-autopsy-mountpoints2-kingston.png`](capturas/p4-35-autopsy-mountpoints2-kingston.png) |
| 34 | Documentos recientes en E: | [`p4-06-recent-documents.png`](capturas/p4-06-recent-documents.png) |
| 35 | Fechas y tamaños de los ficheros de E: | [`p4-38-terminal-lnk-jumplists-e.png`](capturas/p4-38-terminal-lnk-jumplists-e.png) |
| 36 | Cinco zips en la carpeta Proyectos | [`p4-36-autopsy-proyectos-zips.png`](capturas/p4-36-autopsy-proyectos-zips.png) |
| 37 | Búsqueda de zips y ficheros .7z en la $MFT | [`p4-39-terminal-mft-zips-7z.png`](capturas/p4-39-terminal-mft-zips-7z.png) |
| 38 | Fechas del acceso directo a E: | [`p4-16-e-lnk-fechas.png`](capturas/p4-16-e-lnk-fechas.png) |
| 39 | Final de la lista de rock y búsqueda de 7-Zip | [`p5-08-web-history-fin-rock-7zip.png`](capturas/p5-08-web-history-fin-rock-7zip.png) |
| 40 | Ejecuciones de 7-Zip | [`p4-40-terminal-pecmd-7z.png`](capturas/p4-40-terminal-pecmd-7z.png) |
| 41 | Fútbol del martes 21/02 | [`p5-03b-web-history-futbol-martes-completo.png`](capturas/p5-03b-web-history-futbol-martes-completo.png) |
| 42 | Tráfico de Opera el martes y la madrugada del 22/02 | [`p5-09-autopsy-srum-opera-martes-y-0047.png`](capturas/p5-09-autopsy-srum-opera-martes-y-0047.png) |
| 43 | Inicio del rock y búsqueda de la película | [`p5-04-web-history-rock-pelicula-miercoles.png`](capturas/p5-04-web-history-rock-pelicula-miercoles.png) |
| 44 | Reproductor en línea y lista de rock | [`p5-06-web-history-streaming-rock.png`](capturas/p5-06-web-history-streaming-rock.png) |
| 45 | Descarga de VLC y reproductor en línea | [`p5-05-web-history-vlc-streaming.png`](capturas/p5-05-web-history-vlc-streaming.png) |
| 46 | Ejecución de VLC | [`p5-01-run-programs-vlc.png`](capturas/p5-01-run-programs-vlc.png) |
| 47 | Noticias en Sport el miércoles | [`p5-07-web-history-rock-sport.png`](capturas/p5-07-web-history-rock-sport.png) |
| 48 | Búsqueda «mundo deportivo» del lunes 20/02 | [`p5-busquedas-futbol-1-moha.png`](capturas/p5-busquedas-futbol-1-moha.png) |
| 49 | Búsquedas de fútbol y rock del 20 y 21/02 | [`p5-autopsy-web-search-20-21feb.png`](capturas/p5-autopsy-web-search-20-21feb.png) |
| 50 | VLC sin vídeos recientes | [`p5-autopsy-vlc-sin-recientes.png`](capturas/p5-autopsy-vlc-sin-recientes.png) |
| 51 | Biblioteca de VLC vacía | [`p5-autopsy-vlc-biblioteca-vacia.png`](capturas/p5-autopsy-vlc-biblioteca-vacia.png) |
| 52 | Búsqueda de vuelo en eDreams | [`p6-07-autopsy-web-history-edreams.png`](capturas/p6-07-autopsy-web-history-edreams.png) |
| 53 | Vuelos y hoteles en Vueling | [`p6-08-autopsy-web-history-vueling.png`](capturas/p6-08-autopsy-web-history-vueling.png) |
| 54 | Trayecto y fechas en la dirección de eDreams | [`p6-12-autopsy-web-history-edreams-url.png`](capturas/p6-12-autopsy-web-history-edreams-url.png) |
| 55 | Correo a Phy de las 00:40:17 UTC | [`p6-10-autopsy-email-me-las-piro.png`](capturas/p6-10-autopsy-email-me-las-piro.png) |
| 56 | Clave Run de la cuenta Richard | [`p7-02-ntuser-run.png`](capturas/p7-02-ntuser-run.png) |
| 57 | Ruta completa del arranque de Opera | [`p7-06-autopsy-ntuser-text-launcher.png`](capturas/p7-06-autopsy-ntuser-text-launcher.png) |
| 58 | Richard plantea sueldo y compensación (hora en CET) | [`p8-correo-sobre-lo-que-hablamos-operacion-moha.png`](capturas/p8-correo-sobre-lo-que-hablamos-operacion-moha.png) |
| 59 | Respuesta de Tom del 20/02 (hora en CET) | [`p8-correo-re-sobre-lo-que-hablamos-tom-moha.png`](capturas/p8-correo-re-sobre-lo-que-hablamos-tom-moha.png) |
| 60 | Oferta de una muestra | [`p8-06b-email-cambios-limpia.png`](capturas/p8-06b-email-cambios-limpia.png) |
| 61 | Envío de la muestra | [`p8-03-email-re-cambios-texto.png`](capturas/p8-03-email-re-cambios-texto.png) |
| 62 | Adjunto pom.xml dentro del mensaje | [`p8-04-email-re-cambios-adjunto-pom.png`](capturas/p8-04-email-re-cambios-adjunto-pom.png) |
| 63 | Oferta de pago de Tom | [`p8-07-email-tom-100k-bitcoin.png`](capturas/p8-07-email-tom-100k-bitcoin.png) |
| 64 | Entrada en Google Drive de madrugada | [`p8-26-autopsy-web-history-drive-0024.png`](capturas/p8-26-autopsy-web-history-drive-0024.png) |
| 65 | Hora en que se eligió social-query.7z | [`p8-11-recmd-opensavepidlmru-7z.png`](capturas/p8-11-recmd-opensavepidlmru-7z.png) |
| 66 | social-query.7z elegido en un diálogo | [`p8-20-autopsy-opensavepidlmru-7z.png`](capturas/p8-20-autopsy-opensavepidlmru-7z.png) |
| 67 | Búsquedas web, incluidas las de bitcoin (hora en CET) | [`p8-web-search-monedero-bitcoin.png`](capturas/p8-web-search-monedero-bitcoin.png) |
| 68 | Correo con el enlace de Drive | [`p8-10-email-material-drive-bitcoin.png`](capturas/p8-10-email-material-drive-bitcoin.png) |
| 69 | Envío de la contraseña, tapada | [`p8-09-email-re-material-contrasena.png`](capturas/p8-09-email-re-material-contrasena.png) |
| 70 | Identificador y nombre del fichero en pagefile.sys | [`p8-19-autopsy-pagefile-id-nombre-drive.png`](capturas/p8-19-autopsy-pagefile-id-nombre-drive.png) |
| 71 | Sesión de Opera con Mi unidad | [`p8-18-autopsy-session-opera-drive-texto.png`](capturas/p8-18-autopsy-session-opera-drive-texto.png) |
| 72 | Resultados de buscar el identificador de Drive | [`p8-14-autopsy-keyword-id-drive.png`](capturas/p8-14-autopsy-keyword-id-drive.png) |
| 73 | Última carpeta usada por Opera | [`p8-21-autopsy-lastvisitedpidlmru-opera.png`](capturas/p8-21-autopsy-lastvisitedpidlmru-opera.png) |
| 74 | Destinatarios de la carpeta Enviados | [`p8-enviados-moha.png`](capturas/p8-enviados-moha.png) |
| 75 | Búsqueda de «ligueitor» sin resultados | [`p8-busqueda-ligueitor-moha.png`](capturas/p8-busqueda-ligueitor-moha.png) |
| 76 | Búsqueda de «palomitas» sin resultados | [`p8-busqueda-palomitas-moha.png`](capturas/p8-busqueda-palomitas-moha.png) |
| 77 | Tom pide la muestra | [`p8-08-email-tom-envia-muestra.png`](capturas/p8-08-email-tom-envia-muestra.png) |
| 78 | Diálogo de compartir en Drive | [`p8-01-web-history-drive-miercoles.png`](capturas/p8-01-web-history-drive-miercoles.png) |
| 79 | Página de registro de BTC Direct y pantalla de inicio de sesión de Drive (hora en CET) | [`p8-web-history-btc-direct.png`](capturas/p8-web-history-btc-direct.png) |
| 80 | Ejecución del instalador de VLC | [`p5-02-run-programs-instalador-vlc.png`](capturas/p5-02-run-programs-instalador-vlc.png) |
| 81 | Entrada en Drive y cierre de la sesión de Google | [`p8-02-web-history-e-7z-drive-logout.png`](capturas/p8-02-web-history-e-7z-drive-logout.png) |
| 82 | Búsqueda de «ligueitor» y «palomitas» en la `$MFT`, sin resultados | [`p8-mft-busqueda-ligueitor-palomitas.png`](capturas/p8-mft-busqueda-ligueitor-palomitas.png) |
| 83 | Hashes de cierre de la maestra y de la copia de Eduardo | [`custodia-cierre-maestra-copia-eduardo.png`](capturas/custodia-cierre-maestra-copia-eduardo.png) |
| 84 | Hora de inicio y de fin de ese cálculo | [`custodia-cierre-fin-get-history-eduardo.png`](capturas/custodia-cierre-fin-get-history-eduardo.png) |
| 85 | Reinicio del 22/02 a las 00:58 y los cuatro intentos de inicio de sesión fallidos (4625), en la salida de EvtxECmd | [`evtxecmd-reinicio-y-4625-eduardo.png`](capturas/evtxecmd-reinicio-y-4625-eduardo.png) |
