# Notas de trabajo · Sergio Estudillo Marabot

Papel en el grupo: **analista**. El custodio de la evidencia es Eduardo Moreno.

Este documento es el cuaderno de mi análisis. Recoge en orden, con la hora de cada paso, qué hice, qué vi, qué decidí y por qué, incluidos los errores.

**Zona horaria de estas notas**: las horas de **mis acciones** están en hora local del equipo de análisis, **CET (UTC+1)**. Las horas de los **artefactos de la imagen** se indican siempre con su zona, en UTC mientras el grupo no acuerde otra.

## Entorno de análisis

| Elemento | Valor |
|---|---|
| Equipo de análisis | Portátil personal, Windows 11 Home (10.0.26300) |
| Herramienta de hash | `Get-FileHash`, Windows PowerShell 5.1.26100.9818 |
| Herramienta de análisis | Autopsy 4.23.1 |
| Copia de trabajo | `D:\P03\autopsy\traidor.img\traidor.img` |
| Caso de Autopsy | `AFI-SergioEstudillo-P03`, con el directorio base en `D:\P03\autopsy\` |
| Capturas | Las de `capturas/` están anotadas (recuadros y pie). Los originales sin marcar se conservan fuera del repositorio, en `Pictures\Screenshots\P03 Forense\` (una carpeta por día) |

El caso y la copia van en `D:` porque en `C:` solo quedaban 25 GB libres, y la imagen ocupa 50 GB más los índices de Autopsy.

---

## 1. Recepción y copia de trabajo

### 04/12/2026 · 12:12 · Lectura del encargo

Leo el enunciado y el correo de InnovaTech (Ref. ITS-P03). Me quedo con estas reglas: la maestra no se abre, solo se analiza lo que se pregunta y no se sube nada de la evidencia.

Hashes que apuntó Alan (sistemas de InnovaTech):

| Algoritmo | Valor de Alan |
|---|---|
| MD5 | `dfdfba2231e3fa409676b1b737474208` |
| SHA-1 | `f476a81089a10f9d5393aa8c2f8bbccdb87f7d3c` |
| SHA-256 | `66d6ee7a61ea7a986e8f6bb54b9986f79d95b5a0278bef86678ed42ace320d96` |

### 12:17 – 12:36 · Copia de trabajo

- **Origen**: `D:\traidor.img.zip` (18 742 971 982 bytes), descargado con mi cuenta de educaand. El zip contiene un único fichero, `traidor.img`, de 53 687 091 200 bytes (50 GiB).
- Descomprimo `traidor.img` en `D:\P03\autopsy\traidor.img\`. La carpeta se crea a las 12:17:49 y el fichero termina de escribirse a las 12:36.
- **Decisión**: esta es mi copia de trabajo. La maestra la custodia Eduardo, que la verificó en su equipo (`E:\Casos\traidor\img\traidor.img`). Mi copia sale del mismo zip descargado, no de la maestra de Eduardo, así que la integridad la demuestro comparando hashes con los suyos (ver abajo).
- **Error de organización**: dejé la copia dentro de la carpeta base de Autopsy (`D:\P03\autopsy\`). No afecta al análisis, pero lo correcto habría sido separar la imagen del caso.

### 12:48 · Creación del caso en Autopsy

- *Case → New Case*. Nombre `AFI-SergioEstudillo-P03`, directorio base `D:\P03\autopsy\`, de tipo *Single-user*.
- En ese momento **no** añado todavía la imagen: primero verifico la copia.

### 12:50:34 – 13:00:30 · Primer cálculo de hashes (Python)

- Para no leer los 50 GB tres veces, calculo MD5, SHA-1 y SHA-256 en una sola pasada con un script de Python 3.13.5 (`hashlib`).
- Resultado:

| Algoritmo | Mi copia | Alan | ¿Coincide? |
|---|---|---|---|
| MD5 | `dfdfba2231e3fa409676b1b737474288` | `…737474208` | ❌ Difiere 1 carácter (posición 31: `0` → `8`) |
| SHA-1 | `f476a81089a10f9d5393aa8c2f8bbccdb87f7d3c` | igual | ✅ |
| SHA-256 | `66d6ee7a…ace320d9b` | `…ace320d96` | ❌ Difiere 1 carácter (el último: `6` → `b`) |

- **Interpretación**: un hash tiene **efecto avalancha**. Con que cambie un solo bit de la imagen, el hash cambia entero, no en un carácter. Además, el SHA-1 coincide exactamente. Que haya un carácter distinto en dos hashes y el tercero esté intacto es lo propio de **erratas al copiar los hashes a mano**, no de una imagen alterada.
- **Callejón sin salida**: este cálculo no vale como prueba, porque no tiene captura y no usa la herramienta que propone el enunciado. Lo repito con `Get-FileHash`.

### Comparación con la maestra de Eduardo (custodio)

Eduardo calculó los hashes de la maestra entre las 12:16:39 y las 13:00:14 con `Get-FileHash` (Windows PowerShell 5.1) y sacó una captura (`custodia-hashes-maestra.png`). Sus valores coinciden con los de mi copia:

| Algoritmo | Maestra (Eduardo) | Mi copia |
|---|---|---|
| MD5 | `DFDFBA2231E3FA409676B1B737474288` | idéntico |
| SHA-1 | `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` | idéntico |
| SHA-256 | `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B` | idéntico |

**Conclusión**: mi copia de trabajo es idéntica bit a bit a la maestra. Las diferencias con los hashes de Alan son erratas al apuntarlos. Se recomienda confirmarlo con Alan (queda recogido en el registro de custodia).

### ~13:15 – 13:30:45 · Verificación con `Get-FileHash` (con captura)

- Abro Windows PowerShell 5.1.26100.9818 (comprobado con `$PSVersionTable.PSVersion`).
- `Get-FileHash D:\P03\autopsy\traidor.img\traidor.img -Algorithm MD5` → `DFDFBA2231E3FA409676B1B737474288`.
  - **Error**: no ejecuté `Get-Date` antes del MD5, así que su hora de inicio es aproximada (~13:15). Terminó antes de las 13:22.
- `Get-Date; (Get-FileHash … -Algorithm SHA256).Hash; Get-Date` → inicio 13:22:52, `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B`, fin 13:30:45.
- **Decisión**: no repito el SHA-1 con `Get-FileHash`. El MD5 y el SHA-256 ya coinciden con la maestra, y el SHA-1 coincide con la maestra y con Alan en el cálculo de las 12:50. Así me ahorro una lectura de 50 GB (~8 min).
- Marco la captura con recuadros (verde: coincide con la maestra; rojo: horas y diferencias con Alan) y un pie explicativo. Guardo aparte el original sin marcar.

![Hashes de mi copia de trabajo](../capturas/p1-hash-copia-sergio.png)

**Resultado**: copia de trabajo verificada. MD5 y SHA-256 = maestra de Eduardo.

> **Nota sobre las horas**: este SHA-256 empezó el **04/12** a las 13:22:52, la misma hora exacta a la que empezó el *Data Source Integrity* del **07/12** (ver P1). Es una coincidencia, no un error de copia: la fecha de este cálculo sale de `Get-Date` en la captura, y la del 07/12, del log del caso (`2026-12-07 13:22:52.862`).

---

## 2. Repositorio del grupo

- **12:44**: Eduardo crea el repositorio `EduuMR73/afi-ud2-empleado-infiel` (público) con el ruleset «main: PR con 2 aprobaciones». Requiere PR, 2 aprobaciones, bloquea los *force push* y el borrado de la rama, y aplica a la rama por defecto.
- **12:53**: Eduardo abre el PR #1 con el esqueleto (README, informe, anexo, `notas/`, `capturas/` y un `.gitignore` que bloquea la evidencia).
- **12:58:42**: reviso el diff del PR #1 y lo apruebo. La estructura coincide con la del enunciado, el `.gitignore` no bloquea `*.png`, `*.pdf` ni `*.md`, y mis datos del README son correctos.
- Estas notas van en la rama `notas-sergio` y entran en `main` por PR.

---

## 3. Preparación de Autopsy

### 13:42 · Add Data Source

1. *Select Host*: «Generate new host name based on data source name».
2. *Select Data Source Type*: **Disk Image or VM File**.
3. *Select Data Source*: `D:\P03\autopsy\traidor.img\traidor.img`, con la zona horaria por defecto. En NTFS las marcas se guardan en UTC, así que este campo no las altera. Tamaño de sector: autodetección. Introduzco los hashes de la **maestra** (no los de Alan) para que *Data Source Integrity* los verifique. **Resultado** (07/12): «Integrity of traidor.img verified» (ver P1).

### 13:48 – 13:50 · Módulos de ingesta

Se ejecutan sobre «All Files, Directories, and Unallocated Space».

| Módulo | ¿Activo? | Por qué |
|---|---|---|
| Recent Activity | ✅ | Navegadores, USB, programas ejecutados, SO y cuentas (P2–P7) |
| Hash Lookup | ✅ | Calcula el MD5 de cada fichero, para las fichas del anexo (sin base de datos NSRL) |
| File Type Identification | ✅ | Tipo real de cada fichero; lo usan los demás módulos |
| Extension Mismatch Detector | ✅ | Ficheros con la extensión cambiada para ocultarlos |
| Embedded File Extractor | ✅ | Contenido de zip, docx o xlsx, y adjuntos (P8) |
| Picture Analyzer | ✅ | EXIF de las imágenes (P5, P6) |
| Keyword Search | ✅ | Indexa el texto. Lista *Email Addresses* activa; los nombres de los proyectos se buscarán después |
| Email Parser | ✅ | Correos PST/MBOX (P8) |
| Encryption Detection | ✅ | Ficheros cifrados (posible exfiltración protegida) |
| Interesting Files Identifier | ✅ | Ficheros señalados por reglas |
| Data Source Integrity | ✅ | Verifica los hashes introducidos (P1) |
| Central Repository | ❌ | Solo hay una evidencia; no hay nada con lo que correlacionar |
| PhotoRec Carver | ❌ | Muy lento. Se lanzará después si hace falta recuperar borrados |
| Virtual Machine Extractor | ❌ | No es el objeto del encargo |
| Android Analyzer (aLEAPP), DJI Drone, Cyber Triage, YARA | ❌ | No aplican a un portátil Windows o no los pide el encargo |
| Plaso | ❌ | Tarda horas; la línea temporal se construye con los artefactos |

**Cambio durante la configuración**: en la primera captura *Encryption Detection* está desmarcado. Lo activo antes de la segunda para detectar si Richard protegió con contraseña lo que se pudo llevar (con los valores por defecto: entropía mínima de 7,5 y tamaño mínimo de 5 MB).

![Módulos (1)](../capturas/p0-autopsy-modulos-1.png)

![Módulos (2)](../capturas/p0-autopsy-modulos-2.png)

### 13:53:38 · Comienza el procesado

- Empieza el *Add Data Source*, la fase en que se recorre el sistema de ficheros y se carga en la base de datos. Según el log del caso (`Log\autopsy.log.0`), la ingesta empieza a las 13:53:38 en *file streaming mode*: los módulos van analizando los ficheros a medida que se añaden. Yo había apuntado las 13:55, que es la hora de mi captura; me quedo con la hora del log.
- **Observación**: el estado muestra rutas `Users/Richard/Ubuntu/Ubuntu/rootfs/...`. Parece que hay una **distribución Linux (WSL)** dentro del perfil de Richard. Recent Activity solo analiza artefactos de Windows, así que lo que haya dentro de ese Linux (historial de bash, ficheros copiados) habrá que revisarlo a mano. [PENDIENTE]
- Autopsy muestra avisos en la bandeja de notificaciones (2). No los abrí en ese momento.
  - **07/12 · 18:05 · Callejón sin salida**: al reabrir el caso, la bandeja ya no tiene ningún aviso, porque Autopsy no los conserva al cerrar el caso. No sé qué decían exactamente.
  - **Lo que sí queda**: el log de esa sesión (`Log\autopsy.log.1`, 04/12) tiene 7 `SEVERE` y 309 `WARNING`. Ninguno afecta a las respuestas:
    - 4 × «Can't read current Jvm max memory setting»: configuración de memoria de Autopsy, no de la imagen.
    - 3 × *Keyword Search* falló con tres ficheros de caché. Es una limitación ya conocida: el índice está incompleto (ver «Vuelta al caso original»).
    - La mayoría de los `WARNING` son «Attachment has no file name»: adjuntos sin nombre a los que Autopsy pone uno genérico. Los adjuntos de P8 los contrasté con el MIME en bruto.
    - 3 × no se pudieron leer tablas de `global-messages-db.sqlite`, el índice de búsqueda de Thunderbird. No afecta, porque los correos los leo de los mbox.
  - **Lección**: revisar las notificaciones en la misma sesión, antes de cerrar el caso.

![Add Data Source en curso](../capturas/p0-autopsy-add-data-source.png)

### 14:16 · Termina el Add Data Source

- Autopsy indica «Data source has been added to the local database. Files are being analyzed.» y pulso *Finish*. Unos 23 minutos desde las 13:53:38. La ingesta de módulos sigue en segundo plano («Analyzing files from traidor.img», con 2 tareas más en cola).
- 14:19 · Reviso los 5 mensajes de la bandeja de ingesta:

| Módulo | Mensaje | Valoración |
|---|---|---|
| Hash Lookup | No notable hash set / No known hash set | Esperado: no cargué ninguna base de datos de hashes. El módulo solo calcula el MD5 de cada fichero |
| Interesting Files Identifier | Interesting File Match: Remote Monitoring M… | **Falsos positivos** (revisado el 07/12; ver «Interesting Items») |
| Encryption Detection | Encryption Suspected Match: `mpenginedb.db` | **Falso positivo**, confirmado por la ruta (revisado el 07/12; ver «*Encryption Suspected*») |
| Recent Activity | Started traidor.img | Ha empezado el módulo de artefactos de actividad |

- Todavía no hay mensaje de *Data Source Integrity*. Es un módulo de fuente de datos y queda en cola tras los demás. No llegó a ejecutarse en esta ingesta, porque la cancelé (ver «04/12 · ~20:42»). Lo lancé aparte el 07/12 y verificó la imagen (ver «07/12 · ~13:25» y P1).

### Pendiente de la preparación

- [x] **15:43** · Visualización fijada en UTC: *Tools → Options → View → When displaying times → Use another time zone → (GMT+0:00) UTC*. **Desde aquí, todas las horas de Autopsy en mis capturas están en UTC.** La ingesta va por el 4 %.

![Zona horaria UTC en Autopsy](../capturas/p0-autopsy-zona-utc.png)
- [x] Zona horaria del equipo sacada del registro (07/12, 13:52; ver abajo). [PENDIENTE: acordar con el grupo la zona del informe]
- [x] Revisar el resultado de *Data Source Integrity* (ver P1).

### 04/12 · ~20:42 · Primera ingesta cancelada (callejón sin salida)

- Tras casi 7 horas, la ingesta iba solo por el **26 %**. Cancelo la ingesta de ficheros (*Cancel*).
- El log del caso lo confirma: «File ingest cancelled… Keyword search ingest module instance 0 stopping due to ingest cancellation». El caso se cierra limpio a las 20:46.
- **Lo que sí terminó**: «Recent Activity analysis of traidor.img finished». Es el módulo que extrae los artefactos del registro, de los navegadores y de los USB.
- **Causa de la lentitud**: *Keyword Search*, que indexa el texto de unos 500 000 ficheros. Le siguen *Embedded File Extractor* y *Encryption Detection*.

### 07/12 · 02:09 – ~12:15 · Segundo intento en otro equipo (callejón sin salida)

- Para acabar antes, creo un segundo caso (`AFI-2-SergioEstudillo-P03`) en un ordenador de sobremesa más potente, con la misma copia de trabajo y los mismos módulos.
- Hacia el **77 %**, Autopsy se cierra sin terminar. La última escritura de `autopsy.db` es de las 09:12 y el log se corta a las 12:15 sin cierre ordenado.
- Al reabrirlo: «Error populating parent node cache», causado por `[SQLITE_CORRUPT] The database disk image is malformed`. **La base de datos del caso está corrupta.**
- **Decisión**: descarto ese caso. No intento repararlo, porque una base de datos reparada a mano no es fiable como fuente de pruebas. Tampoco repito la ingesta completa (más de 10 horas).

### 07/12 · 13:09 · Vuelta al caso original

- Abro `AFI-SergioEstudillo-P03` en el portátil: abre sin errores y conserva lo procesado hasta el 26 %. Ya tiene todo lo necesario para las preguntas:
  - Recent Activity completo: *Operating System Information*, *OS Accounts*, *USB Device Attached*, *Run Programs*, *Web History*, *Web Search*, *Recent Documents*, *Shell Bags* y *Windows Subsystem For Linux*.
  - *E-Mail Messages* (88).
- **Limitación**: el índice de *Keyword Search* está incompleto. Una búsqueda de palabras clave sin resultados **no prueba** que el término no exista. La sustituyo por la búsqueda por nombre (*Tools → File Search by Attributes*), que no necesita índice, y por la lectura directa de los ficheros (pestañas *Text* y *Application*).
- **Decisión sobre otras herramientas**: valoro FTK Imager y la descarto como herramienta principal. Previsualiza ficheros, pero no interpreta artefactos (registro, USB, navegadores, correo), y el enunciado exige que todas las capturas muestren el caso de Autopsy.

### 07/12 · ~13:25 · *Data Source Integrity*, solo ese módulo

- La primera ingesta se canceló antes de que este módulo se ejecutara: el log solo muestra que se cargó («Found ingest module factory: name = Data Source Integrity»).
- Lo lanzo solo: clic derecho en `traidor.img` → *Run Ingest Modules* → únicamente *Data Source Integrity*. Lee la imagen entera y compara su hash con los que introduje al añadirla.

### 07/12 · 13:52 – 13:53 · Zona horaria del equipo y conjunto de control activo

Colmena `/img_traidor.img/vol_vol3/Windows/System32/config/SYSTEM`, visor de registro de Autopsy 4.23.1 (pestaña *Application*).

1. **`Select`**: `Current` = 1, `Default` = 1, `LastKnownGood` = 1 y `Failed` = 0. El conjunto de control en uso es **`ControlSet001`**, así que lo que leo en él (nombre del equipo, zona horaria, USB) es la configuración activa.

![Clave Select](../capturas/p0-registro-system-select.png)

2. **`ControlSet001\Control\TimeZoneInformation`** (escrita el 2023-02-20 a las 18:27:25 UTC):

| Valor | Dato | Interpretación |
|---|---|---|
| `TimeZoneKeyName` | Romance Standard Time | Zona de Bruselas, Copenhague, Madrid y París |
| `Bias` | 0xffffffc4 = −60 | `UTC = hora local + Bias` → hora local = **UTC+1** |
| `DaylightBias` | −60 | En verano, 60 minutos más: **UTC+2** |
| `DaylightStart` / `StandardStart` | mes 3 / mes 10, último domingo | Cambio de hora de marzo y octubre (UE) |
| `DynamicDaylightTimeDisabled` | 0 | El cambio de hora automático está activado |
| `ActiveTimeBias` | −60 | Al escribirse la clave estaba en horario de invierno (CET) |

![Zona horaria](../capturas/p0-registro-system-zona-horaria.png)

**Conclusión**: el equipo de Richard usaba la hora peninsular española, **CET (UTC+1)** en invierno y **CEST (UTC+2)** desde el último domingo de marzo. Todos los artefactos de febrero de 2023 están en invierno: hora local = UTC + 1 h.

**Propuesta para el grupo**: seguir trabajando en **UTC**, que es como guarda NTFS las marcas de tiempo y como tengo configurado Autopsy, y en el informe dar al lado la hora local de Madrid cuando ayude a entender un hecho, por ejemplo si algo pasó en horario laboral. [PENDIENTE: confirmarlo con Eduardo, Jesús y Moha]

### 07/12 · 17:04 · *Interesting Items* (19): revisión

Consulta de `autopsy.db` en solo lectura (Python 3.13, `sqlite3` con `?mode=ro`), artefactos `TSK_INTERESTING_ITEM`. Las reglas de Autopsy marcan ficheros **por nombre**, no por contenido.

| Conjunto | Categoría | Ficheros | Ubicación |
|---|---|---|---|
| Remote Monitoring Management Programs | AnyDesk | 8 × `system.conf` / `user.conf` (y sus `PaxHeaders`) | `Users/Richard/Ubuntu/Ubuntu/rootfs/etc/systemd/` y `.../install.tar.gz/.../etc/systemd/`, `.../usr/share/dbus-1/` |
| Remote Monitoring Management Programs | Atera | 2 × `log.txt` | Documentación de la biblioteca `py-1.4.26` dentro de `Users/Richard/Proyectos/selenium-master` (carpeta y `.zip`) |
| Remote Monitoring Management Programs | TeamViewer | 1 × `.log` | `Users/Richard/AppData/Local/Temp/eoiB4CB.tmp/configuration/.metadata/` (metadatos de un instalador Eclipse) |
| Remote Monitoring Management Programs | Bluetrait | 1 × `config.json` | `ProgramData/Microsoft/Windows/OneSettings/` (configuración de Windows) |
| Encryption Programs | LUKS (Linux) | 5 × `luksformat` / `luksformat.8(.gz)` | Binario y página de manual dentro del `install.tar.gz` de Ubuntu (WSL) |
| Encryption Programs | Ecrypt (Linux) | 2 × `ecryptfs-migrate-home` | Autocompletado de bash dentro del mismo `install.tar.gz` |

**Comprobación de segunda fuente**: busco en `tsk_files` ficheros con `teamviewer`, `anydesk`, `atera`, `bluetrait`, `veracrypt` o `luks` en el nombre, fuera de WSL y de `selenium-master`: **0 resultados**. Ninguno de esos programas aparece tampoco en *Installed Programs* (33 entradas).

**Conclusión**: los 19 elementos son **falsos positivos**. Las reglas coinciden con nombres genéricos (`system.conf`, `log.txt`, `.log`, `config.json`) que esos programas también usan, o con utilidades estándar de la distribución Ubuntu de WSL. No hay software de acceso remoto ni de cifrado instalado en Windows, y no guardan relación con las preguntas del encargo.

![Interesting Items: falsos positivos](../capturas/p0-autopsy-interesting-items-falsos-positivos.png)

### 07/12 · ~17:40 · *Encryption Suspected* (5): revisión

Consulta de `autopsy.db` en solo lectura, artefactos `TSK_ENCRYPTION_SUSPECTED`. *Encryption Detection* marca los ficheros con **entropía alta** (cercana a 8 bits por byte). La tienen tanto los datos cifrados como los **comprimidos**, así que el criterio por sí solo no distingue unos de otros.

| Fichero | Tamaño | Entropía | Marcas (UTC) | Qué es |
|---|---|---|---|---|
| `/ProgramData/Microsoft/Windows Defender/Scans/mpenginedb.db` | 1 454 080 B | 7,992 | B 2023-02-20 18:28:07 · M 2023-02-22 21:59:59 | Base de datos del motor de Microsoft Defender |
| `/Users/Richard/Downloads/LibreOffice_7.5.0_Win_x86-64.msi` | 354 488 320 B | 7,990 | B 2023-02-20 18:43:13 · M 18:44:07 | Instalador de LibreOffice (paquete MSI, comprimido) |
| `…/Ubuntu/Ubuntu/install.tar.gz/install.tar/var/lib/snapd/seed/snaps/snapd_12704.snap` | 33 865 728 B | 7,9999 | M 2021-08-19 21:43:46 | Paquete *snap* de Ubuntu (imagen SquashFS comprimida) |
| `…/snaps/lxd_21029.snap` | 73 728 000 B | 7,9999 | M 2021-08-19 | Ídem |
| `…/snaps/core18_2128.snap` | 58 130 432 B | 7,9991 | M 2021-08-19 | Ídem |

**Conclusión**: los 5 son **falsos positivos**. Son ficheros de sistema o instaladores comprimidos, con origen y nombre reconocibles. Los *snap* llevan fechas de 2021, que son las de la propia distribución de Ubuntu, anteriores a la instalación del equipo. Ninguno es un contenedor cifrado creado por Richard. Esto encaja con los *Interesting Items*: no hay software de cifrado instalado.

En Autopsy (07/12, 18:00), *Analysis Results → Encryption Suspected (5)* muestra las mismas entropías, y *File Metadata* confirma la ruta, el tamaño y el SHA-256 de `mpenginedb.db`.

![Encryption Suspected: falsos positivos](../capturas/p0-autopsy-encryption-suspected-falsos-positivos.png)

---

## 4. Las ocho preguntas

Para cada pregunta: el artefacto, la herramienta y su versión, lo que hice, lo que salió y lo que concluyo.

### P1 · ¿La imagen es íntegra?

- **Primera fuente**: `Get-FileHash` sobre mi copia (sección 1). MD5 y SHA-256 idénticos a los de la maestra del custodio.
- **Segunda fuente**: *Data Source Integrity* de Autopsy 4.23.1. Lo ejecuto solo, de las **13:22:52 a las 13:30:39** del 07/12 (horas del log del caso, `Log\autopsy.log.0`): lee 1 638 400 bloques. Bandeja de mensajes de ingesta → «Integrity of traidor.img verified»:

| Algoritmo | Calculado por Autopsy | Almacenado (introducido) | Resultado |
|---|---|---|---|
| MD5 | `dfdfba2231e3fa409676b1b737474288` | `dfdfba2231e3fa409676b1b737474288` | ✅ verified |
| SHA-256 | `66d6ee7a…ace320d9b` | `66d6ee7a…ace320d9b` | ✅ verified |

  **Error**: mis primeras capturas (13:57) solo mostraban la ventana de mensajes, sin el caso. Las repito a las 13:58 con la ventana principal de Autopsy detrás.

![Integridad verificada por Autopsy](../capturas/p1-autopsy-integridad-verificada.png)
- **Aviso**: la pestaña *Summary → Container* de `traidor.img` muestra el MD5 y el SHA-256 de la maestra. Son los valores que **introduje yo** al añadir la fuente, no un cálculo de Autopsy (por eso el SHA-1 sale vacío). Solo prueban qué hashes se dieron como esperados (captura de las 13:19 CET).

![Hashes esperados en Container](../capturas/p1-autopsy-container-hashes-esperados.png)
- **Conclusión**: la imagen es íntegra. Las diferencias con Alan (un carácter en el MD5 y otro en el SHA-256, con el SHA-1 idéntico) son erratas al apuntarlos: una alteración real de la imagen cambiaría los tres hashes enteros.

### P2 · Usuario de Richard y último inicio de sesión

**07/12 · 14:01 · OS Accounts (Autopsy 4.23.1, Recent Activity)**

- En el árbol pulso *OS Accounts*: hay 9 cuentas. Las de sistema (`S-1-5-18` SYSTEM, `S-1-5-19` LOCAL SERVICE, `S-1-5-20` NETWORK SERVICE y las `S-1-5-80-…` de servicios) no son de personas.
- Selecciono la cuenta con login **`richard`** y abro la pestaña inferior *OS Account*:
  - SID: `S-1-5-21-1553725313-1940681398-2383738127-1001`. El RID **1001** es el que Windows da a la primera cuenta creada por una persona.
  - Carpeta de perfil: `C:/Users/Richard`.
- **Limitación**: Autopsy no muestra el último inicio de sesión (*Realm: Unknown*, sin fecha de creación). No ha cruzado la cuenta con la colmena SAM, así que voy a la fuente.

![OS Accounts](../capturas/p2-autopsy-os-accounts-richard.png)

**14:09 – 14:13 · Colmena SAM**

- Selecciono `/img_traidor.img/vol_vol3/Windows/System32/config/SAM` (65 536 bytes; modificado el 2023-02-22 a las 21:58:05 UTC) → pestaña *Application*.
- `SAM\Domains\Account\Users\Names` contiene 5 cuentas: `Administrador`, `DefaultAccount`, `Invitado`, `WDAGUtilityAccount` (las cuatro integradas en Windows) y **`Richard`**, la única creada por una persona.

![SAM Names](../capturas/p2-registro-sam-names.png)

- Richard tiene el RID 1001, que en hexadecimal es `0x3E9`, así que sus datos están en la clave **`Users\000003E9`**. El valor binario **`F`** guarda las marcas de la cuenta, y en los **bytes 8 a 15** está el **último inicio de sesión** en formato FILETIME (*little-endian*):
  - Bytes `6A 1C 1E 4C C5 46 D9 01` → `0x01D946C54C1E1C6A` = 133215477183683690 intervalos de 100 ns desde el 01/01/1601.
  - Decodificado con Python 3.13: **2023-02-22 13:55:18 UTC** (14:55:18 en Madrid, CET).
- **Segunda fuente**: la última escritura de la clave `000003E9` es **2023-02-22 13:55:18 UTC**, el mismo segundo. Windows reescribe `F` al iniciar sesión, así que las dos marcas se confirman entre sí.

![SAM: último inicio de sesión](../capturas/p2-registro-sam-ultimo-inicio-sesion.png)

**Conclusión de P2**: Richard usaba la cuenta local **`Richard`** (login `richard`, SID `…-1001`, perfil `C:\Users\Richard`), la única cuenta de persona del equipo. Su **último inicio de sesión fue el 22/02/2023 a las 13:55:18 UTC** (14:55:18 hora de Madrid).

**Para la línea temporal**: la clave `ComputerName` se escribió a las 13:53:33 UTC del mismo día. Es coherente con un arranque del equipo hacia las 13:53 y el inicio de sesión 2 minutos después. Las colmenas SYSTEM, SOFTWARE y SECURITY se escribieron por última vez a las 22:00:00 UTC, y SAM a las 21:58:05 UTC, lo que apunta a un apagado hacia las 22:00 UTC (23:00 en Madrid). [PENDIENTE: confirmarlo con otra fuente]

### P3 · Nombre del equipo y versión del sistema operativo

**07/12 · 13:27 · Operating System Information (Autopsy 4.23.1, Recent Activity)**

- *Data Artifacts → Operating System Information (1)*, selecciono la fila y abro la pestaña inferior *Data Artifacts*.
- Resultado:

| Campo | Valor |
|---|---|
| Name (nombre del equipo) | `LADRONERA` |
| Program Name | Windows 10 Pro Education N |
| Processor Architecture | AMD64 (64 bits) |
| Path | `C:\Windows` |
| Product ID | 00378-50000-00001-AA619 |
| Owner (propietario registrado) | Richard |

![Operating System Information](../capturas/p3-autopsy-os-information.png)

- **Falta**: «Windows 10 Pro Education N» es la **edición**, no la versión. La versión (`DisplayVersion`), el *build* (`CurrentBuild`, `UBR`) y la fecha de instalación (`InstallDate`) los busco en el registro como segunda fuente.

**13:30 · Segunda fuente: el registro**

- Particiones de `traidor.img`: `vol2` (NTFS, unos 50 MB, reservada del sistema), **`vol3` (NTFS, unos 49 GB, Windows)** y `vol5` (tipo 0x27, recuperación de Windows). Trabajo sobre `vol3`.
**13:36 – 13:39 · Clave `CurrentVersion` de la colmena SOFTWARE**

- Selecciono `/img_traidor.img/vol_vol3/Windows/System32/config/SOFTWARE` y abro la pestaña inferior *Application* (visor de registro de Autopsy). Navego a `Microsoft\Windows NT` y hago clic en `CurrentVersion`.
- **Error**: al principio solo desplegaba la clave y no veía los valores. Los valores no son subclaves: aparecen en el panel derecho al **seleccionar** la clave.
- Resultado (32 valores; última modificación de la clave: 2023-02-22 21:58:20 UTC):

| Valor | Dato | Interpretación |
|---|---|---|
| `ProductName` | Windows 10 Pro Education N | Edición |
| `EditionID` | ProfessionalEducationN | Edición (identificador interno) |
| `DisplayVersion` | 22H2 | **Versión** |
| `CurrentBuild` | 19045 | Compilación |
| `UBR` | 0x00000a2c (2604) | Revisión: compilación completa **19045.2604** |
| `InstallDate` | 0x63f3bc29 (1676917801) | Segundos desde 1970 (Unix): **2023-02-20 18:30:01 UTC** |
| `InstallTime` | 133213914018257991 | FILETIME: 2023-02-20 18:30:01 UTC; cuadra con `InstallDate` |
| `RegisteredOwner` | Richard | Propietario registrado |
| `ProductId` | 00378-50000-00001-AA619 | Igual que en *Operating System Information* |

- Las conversiones de `InstallDate` e `InstallTime` las hago con Python 3.13 (`datetime.fromtimestamp(…, timezone.utc)` y `datetime(1601,1,1) + timedelta(microseconds=valor // 10)`).

![Clave CurrentVersion](../capturas/p3-registro-software-currentversion.png)

**13:48 – 13:50 · Clave `ComputerName` de la colmena SYSTEM**

- Selecciono `/img_traidor.img/vol_vol3/Windows/System32/config/SYSTEM` (11 272 192 bytes; modificado el 2023-02-22 a las 22:00:00 UTC) → *Application* → `ControlSet001\Control\ComputerName\ComputerName`.
- **Error de interfaz**: al ampliar el visor, la tabla de ficheros quedó plegada y parecía que `config` estaba vacía. Lo resuelvo arrastrando la barra divisoria.
- Resultado: `ComputerName` = **LADRONERA** (REG_SZ). Última escritura de la clave: 2023-02-22 13:53:33 UTC.

![Clave ComputerName](../capturas/p3-registro-system-computername.png)

- `Select\Current` = 1: `ControlSet001` es el conjunto activo (ver la sección 3, «Zona horaria del equipo y conjunto de control activo»).

**Conclusión provisional de P3**: el equipo se llama **LADRONERA** y tiene **Windows 10 Pro Education N, versión 22H2 (compilación 19045.2604), de 64 bits**, instalado el 20/02/2023 a las 18:30:01 UTC con «Richard» como propietario registrado. La versión y la edición salen de la misma colmena por dos vías (el artefacto de Autopsy y la lectura directa de la clave).

### P4 · Memorias USB conectadas

**07/12 · 14:16 · USB Device Attached (Autopsy 4.23.1, Recent Activity)**

- *Data Artifacts → USB Device Attached (3)*. Fuente de los tres: `/img_traidor.img/vol_vol3/Windows/System32/config/SYSTEM`.
- **Error**: primero seleccioné la fila del resumen de *Data Artifacts* en vez de abrir el nodo. Hay que pulsar el nodo del árbol.

| Date/Time (UTC) | Fabricante | Modelo | Device ID | Valoración |
|---|---|---|---|---|
| 2023-02-22 21:58:13 | — | ROOT_HUB30 | `4&24054718&0&0` | Concentrador USB 3.0 interno, no es un dispositivo conectado |
| **2023-02-22 00:27:42** | **Kingston Technology** | **DataTraveler 100 G3/G4/SE9 G2/50** | **`002618525C8EF0B0E87D2853`** | **Memoria USB** |
| 2023-02-22 21:58:14 | VirtualBox | USB Tablet | `5&12c8f4c0&0&1` | Ratón virtual de VirtualBox: el equipo es una máquina virtual. No es un almacenamiento |

![USB Device Attached](../capturas/p4-autopsy-usb-device-attached.png)

- **Cuidado**: la columna *Date/Time* de Autopsy es la última escritura de la clave del dispositivo, no necesariamente la hora de conexión. Para saber cuándo se conectó, voy a las propiedades del dispositivo.

**14:23 – 14:25 · Segunda fuente: `USBSTOR` en la colmena SYSTEM**

- `SYSTEM` → *Application* → `ControlSet001\Enum\USBSTOR\Disk&Ven_Kingston&Prod_DataTraveler_3.0…\002618525C8EF0B0E87D2853&0`:
  - `FriendlyName` = **Kingston DataTraveler 3.0 USB Device**. `Service` = `disk`: es un almacenamiento masivo.
  - Número de serie `002618525C8EF0B0E87D2853`, el mismo que en *USB Device Attached*.
  - Última escritura de la clave: 2023-02-20 20:09:49 UTC.

![USBSTOR Kingston](../capturas/p4-registro-usbstor-kingston.png)

- `…\Properties\{83da6326-97a6-4088-9453-a1923f573b29}` guarda las fechas del dispositivo en FILETIME (decodificadas con Python 3.13):

| Propiedad | Significado | Bytes | UTC | Madrid (CET) |
|---|---|---|---|---|
| `0064` | Primera instalación (primera conexión) | `80 39 65 49 67 45 D9 01` | **2023-02-20 20:09:49** | 21:09:49 |
| `0066` | Última conexión | `40 81 30 7A 54 46 D9 01` | **2023-02-22 00:27:42** | 01:27:42 |
| `0067` | Última desconexión | *(sin valor)* | — | — |

![USBSTOR 0064](../capturas/p4-registro-usbstor-0064-primera-conexion.png)

![USBSTOR 0066](../capturas/p4-registro-usbstor-0066-ultima-conexion.png)

![USBSTOR 0067](../capturas/p4-registro-usbstor-0067-sin-desconexion.png)

- La subclave `0067` existe (escrita a las 2023-02-22 00:27:42 UTC), pero **no tiene ningún valor**: Windows no guardó la hora de la última desconexión. No puedo decir cuándo se retiró la memoria. Pudo quitarse con el equipo apagado o sin que Windows lo registrara.
- La hora de *USB Device Attached* (00:27:42) es la de la última conexión (`0066`): las dos fuentes cuadran.

**Conclusión de P4**: **sí**, se conectó una memoria USB **Kingston DataTraveler** (3.0 / 100 G3) con n.º de serie **`002618525C8EF0B0E87D2853`**. La primera vez fue el **20/02/2023 a las 20:09:49 UTC** (21:09 en Madrid) y la última conexión registrada, el **22/02/2023 a las 00:27:42 UTC** (01:27 en Madrid): la primera, un lunes por la noche, y la última, de madrugada. La política de InnovaTech prohíbe conectar memorias USB.

**07/12 · 16:58 – 17:00 · Letra de unidad de la Kingston**

- Callejón 1: `SOFTWARE\Microsoft\Windows Portable Devices` **no existe** en esta colmena.
- Callejón 2: `SOFTWARE\Microsoft\Windows NT\CurrentVersion\EMDMgmt` existe, pero tiene **0 subclaves** (última escritura: 2023-02-20 18:28:24 UTC). Es normal si Windows tiene desactivado ReadyBoost.
- `SYSTEM` → `MountedDevices` → valor **`\DosDevices\E:`** (REG_BINARY). Decodificado en UTF-16: `_??_USBSTOR#Disk&Ven_Kingston&Prod_DataTraveler_3.0&Rev_#002618525C8EF0B0E87D2853&0#{53f56307-b6bf-11d0-94f2-00a0c91efb8b}`. **La letra E: corresponde a la Kingston**: mismo número de serie que en USBSTOR.
- Etiqueta de volumen: **«Mantemento»**, según el LNK `Recent\Mantemento (E).lnk`, que se abrió a las **00:28:06 UTC del 22/02**, 24 segundos después de la última conexión (0066 = 00:27:42).
- Qué se abrió desde E:: el proyecto **Social Query** (ver P8).

![MountedDevices E: = Kingston](../capturas/p4-registro-system-mounteddevices-e-kingston.png)

### P5 · Uso personal en horario de trabajo

**07/12 · 16:35 – 16:48 · Búsquedas, historial y reproductor**

- **Herramientas**: Python 3.13.5 (`sqlite3`, en solo lectura, sobre `autopsy.db`) para filtrar, y Autopsy 4.23.1 (*Data Artifacts* del módulo *Recent Activity*) para comprobar y capturar.
- **Método**: primero filtro en solo lectura la base de datos del caso (*Web Search*, *Web History*, *Web Downloads*, ficheros de vídeo) por términos de fútbol, rock y cine. Después capturo en Autopsy las franjas que importan. Fuentes (módulo *Recent Activity*):
  - Opera: `/img_traidor.img/vol_vol3/Users/Richard/AppData/Roaming/Opera Software/Opera Stable/History`
  - Firefox: `places.sqlite` del perfil de Firefox de Richard
  - Edge: `History` del perfil de Edge
- ~~**Supuesto de horario**: el cliente **no indica el horario laboral**. Tomo como referencia de lunes a viernes, de 9:00 a 18:00, hora de Madrid. [PENDIENTE: que el cliente lo confirme; acordarlo con el grupo para el informe]~~
- **Corrección (18/12/2026)**: el grupo acuerda por Discord no suponer ningún horario. El encargo no da el de Richard, así que dejo el día y la hora de cada hecho, quito la columna «¿En horario laboral?» de la tabla y rehago la conclusión. En la conclusión de P4 cambio «Las dos fuera del horario laboral» por el día y el momento de cada conexión. Las horas y las capturas no cambian. Según InnovaTech, su política prohíbe el uso personal sin limitarlo a una franja horaria.
- Días de la semana: 20/02/2023 = lunes, 21/02 = martes, 22/02 = miércoles. Hora de Madrid = UTC+1.

| Cuándo, UTC (Madrid) | Navegador | Qué | Captura |
|---|---|---|---|
| Lun. 20/02 18:43-20:17 (19:43-21:17) | Opera | Mundo Deportivo, noticias del FC Barcelona y vídeos del Barça | `p5-autopsy-web-search-20-21feb` |
| Lun. 20/02 22:56 → mar. 21/02 01:37 (23:56-02:37) | Opera | Búsqueda «heavy metal classics» y lista de YouTube (Iron Maiden, Metallica, Black Sabbath, Judas Priest…) | `p5-autopsy-web-search-20-21feb` |
| Mar. 21/02 13:11-17:51 (14:11-18:51) | Opera | Búsquedas «barsa» y «spider cule», Marca, Sport y **lista de YouTube con 10 vídeos de entrevistas del Barça** | `p5-autopsy-web-history-futbol-martes` |
| Mar. 21/02 23:19-23:26 (00:19-00:26) | Opera | «elmundo deportivo» | `p5-autopsy-web-search-20-21feb` |
| Mié. 22/02 14:11-17:00 (15:11-18:00) | Opera | Búsquedas «rock songs» y «rock playlist» y **lista de rock en YouTube** (Nirvana, AC/DC, Bon Jovi, Pink Floyd, Metallica, Oasis…) | `p5-autopsy-web-search-22feb`, `p5-autopsy-web-history-rock-pelicula-miercoles` |
| Mié. 22/02 14:29:30-14:29:44 (15:29) | Firefox | Busca **«trabajo basura español download»** y entra en rebeldemule (foro de descargas), cine24h y cuevana (webs para ver películas gratis): ***Trabajo basura* (Office Space, 1999)** | `p5-autopsy-web-search-22feb`, `p5-autopsy-web-history-rock-pelicula-miercoles` |
| Mié. 22/02 14:34:08-14:34:19 (15:34) | Edge | Busca «vlc» y descarga `C:\Users\Richard\Downloads\vlc-3.0.18-win64.exe` | `p5-autopsy-web-history-rock-pelicula-miercoles` |

![Web Search 20-21/02](../capturas/p5-autopsy-web-search-20-21feb.png)

- **Corrección tras la revisión de Eduardo (07/12, ~19:00)**: en `p5-autopsy-web-search-20-21feb` tapo con un recuadro negro las filas que quedaban debajo de la selección, porque no son de P5 (búsquedas de trabajo, programas y una búsqueda personal ajena al encargo). Las filas de P5 siguen visibles.
![Web Search 22/02](../capturas/p5-autopsy-web-search-22feb.png)
![Fútbol el martes](../capturas/p5-autopsy-web-history-futbol-martes.png)
![Rock y película el miércoles](../capturas/p5-autopsy-web-history-rock-pelicula-miercoles.png)

**¿Llegó a ver la película?**

- VLC se abre por primera vez el 22/02 a las 16:25:01 UTC: es cuando se crea la carpeta `Users/Richard/AppData/Roaming/vlc`.
- `vlc-qt-interface.ini` (509 B): la sección `[RecentsMRL]` está **vacía** (`list=@Invalid()`).
- `ml.xspf` (312 B), la biblioteca de medios: `<trackList>` **vacío**.
- No hay ficheros de vídeo en el perfil de Richard. El único `.webm` es una figura de ayuda de GNOME dentro de WSL, ajena al caso.
- **Conclusión parcial**: consta que **buscó la película en webs para verla o descargarla**, pero **no consta que la viera ni que la descargara**, ni con VLC ni como fichero. Pudo verla en streaming en la web, pero el historial no lo prueba.

![VLC sin recientes](../capturas/p5-autopsy-vlc-sin-recientes.png)
![Biblioteca de VLC vacía](../capturas/p5-autopsy-vlc-biblioteca-vacia.png)

- **Contexto que hay que dar en el informe**: el miércoles 22/02 a las 14:25 UTC (15:25 en Madrid) Richard ya había comunicado al jefe que se iba (correo «Me las piro», P6). La actividad de esa tarde es posterior a la dimisión. La del **martes 21/02** es plenamente en un día laborable normal.
- **Observación (no es de P5)**: el 22/02 entre las 14:31:48 y las 14:33:40 UTC, en Firefox, busca en Amazon **discos duros externos de 10 TB** (Seagate, WD). No hay compra ni conexión de un disco así (P4 solo muestra la Kingston DataTraveler). Lo dejo anotado; no lo uso como hallazgo.

**Segunda fuente**: *Web Search*, que se extrae de las URL de búsqueda, coincide en hora con *Web History*, que registra las páginas visitadas, en todas las franjas. Para el reproductor, `vlc-qt-interface.ini` y `ml.xspf` coinciden entre sí.

**Conclusión de P5** (rehecha el 18/12, ver la corrección de arriba): **sí hubo uso personal** del portátil corporativo, en días laborables (horas de Madrid):
- **martes 21/02/2023, de 14:11 a 18:51**: vídeos y noticias de **fútbol (FC Barcelona)**;
- **miércoles 22/02/2023, de 15:11 a 18:00**: **música rock** en YouTube;
- **miércoles 22/02 a las 15:29**: buscó la película ***Trabajo basura*** en webs para verla o descargarla e instaló el reproductor VLC.

También hay uso personal por la noche y de madrugada (20 y 21/02). **No se puede determinar si fue en horario de trabajo**, porque el encargo no da el horario de Richard. No consta que llegara a reproducir la película.

### P6 · Planes de viaje tras dejar la empresa

**07/12 · 16:00 – 16:06 · Correos con «Phy»** (Autopsy 4.23.1, *Data Artifacts → E-Mail Messages*, módulo *Email Parser*; la misma fuente que P8: los mbox de Thunderbird)

| Fecha y hora UTC (Madrid) | De → A | Asunto | Contenido relevante | Captura |
|---|---|---|---|---|
| 22/02 00:40:17 (01:40) | Richard → un tercero («Phy») | Me las piro | Le han hecho «una oferta de esas que no se pueden rechazar»; «primero a ver si me tomo unas **vacaciones a costa del jefe**» | `p6-correo-me-las-piro-1` |
| 22/02 00:42:50 (01:42) | Phy → Richard | Re: Me las piro | «si tú consigues que **Roberto** te sufrague las vacaciones, pues mejor» | `p6-correo-phy-respuesta` |
| 22/02 14:25:57 (15:25) | Richard → Phy | Me las piro | «Acabo de ir a junto el jefe a decirle que me piraba»; «voy a estar unos días desaparecido, y **luego me voy de vacaciones**» | `p6-correo-me-las-piro-2` |

- Del resto de estos correos (opiniones e insultos sobre la empresa, comentarios personales de Phy) **no se describe nada más**: es vida privada de terceros o no responde a la pregunta.
- **Corrección (07/12, 18:30)**: la primera versión de la captura `p6-correo-phy-respuesta` dejaba leer dos líneas personales de Phy, ajenas al encargo. Las tapo con un recuadro negro («[Omitido: datos personales de terceros ajenos al encargo]»). Lo que prueba la captura (remitente, fecha, asunto y la frase sobre Roberto) queda intacto, y el texto completo sigue en la evidencia para quien tenga que verificarlo.
- **Lectura**: confirma que pensaba irse de vacaciones justo después de marcharse, «a costa del jefe», algo que el contexto relaciona con la venta (no consta que llegara a cobrar), y fija la hora de la discusión con su responsable poco antes de las 14:25 UTC del 22/02, 15 minutos después de enviar la contraseña a Tom.
- Los correos **no dicen el destino ni el medio de transporte**: hay que buscarlos en la navegación.

![Me las piro 1](../capturas/p6-correo-me-las-piro-1.png)
![Respuesta de Phy](../capturas/p6-correo-phy-respuesta.png)
![Me las piro 2](../capturas/p6-correo-me-las-piro-2.png)

**16:15 – 16:32 · Destino y transporte: historial de Opera**

- **Herramientas**: Python 3.13.5 (`sqlite3`, en solo lectura) para filtrar, y Autopsy 4.23.1 (*Web History*, módulo *Recent Activity*) para comprobar y capturar.
- **Método**: *Web History* tiene 496 filas. En vez de recorrerlas a ojo, filtro en solo lectura la base de datos del caso por términos de viaje (vuelo, Vueling, Iberia, Renfe, hotel, Booking, eDreams, aeropuerto…). *Web Search* (80) y *Web Bookmarks* (15) no dan nada de viajes; *Web History* sí.
- Fuente: `/img_traidor.img/vol_vol3/Users/Richard/AppData/Roaming/Opera Software/Opera Stable/History` (módulo *Recent Activity*, navegador **Opera**, el mismo de P7).

| Hora UTC (Madrid), 22/02/2023 | Sitio | Qué muestra |
|---|---|---|
| 00:30:01 – 00:30:19 (01:30) | Google, btcdirect.eu | Busca «bitcoin wallet» y «bitcoin wallet btc direct» (relacionado con P8) |
| 00:32:01 (01:32) | vueling.com | Entra en Vueling |
| 00:32:03 (01:32) | edreams.es | Entra en eDreams |
| 00:32:36 (01:32) | tickets.vueling.com | Búsqueda de ida y vuelta `departureStationCode1=VGO` → `arrivalStationCode1=LPA`, marzo de 2023, 1 adulto |
| 00:32:38 (01:32) | hotel.vueling.com / booking.com | «Hoteles en **Las Palmas de Gran Canaria**» (`iata=LPA`) |
| 00:32:42 (01:32) | tickets.vueling.com/ScheduleSelectNew.aspx | Selección de horarios |
| **00:33:43 (01:33)** | **edreams.es** | `type=R;from=VGO;to=LPA;dep=2023-03-11;ret=2023-03-18;adults=1`: **ida y vuelta Vigo → Gran Canaria del 11 al 18/03/2023** |
| **00:36:23 (01:36)** | tickets.vueling.com/**PassengersInformation.aspx** | Página de **datos del pasajero** del proceso de compra |
| 00:36:33 (01:36) | hotel.vueling.com | Vuelve a los hoteles de Las Palmas |
| **00:40:17 (01:40)** | Thunderbird | Envía «Me las piro» a Phy («me tomo unas vacaciones a costa del jefe») |

![Web History vuelos](../capturas/p6-autopsy-web-history-vuelos.png)
![eDreams VGO-LPA](../capturas/p6-autopsy-web-history-edreams-vgo-lpa.png)

- **Límite**: el historial llega a la página de datos del pasajero de Vueling, pero **no hay página de pago ni de confirmación**, ni correo de reserva en la bandeja. **No se puede afirmar que comprara el billete**, solo que lo estaba preparando. No busco en las cookies de los sitios (sesión, publicidad), porque no prueban la compra.
- **Segunda fuente**: los correos a Phy, enviados cuatro minutos después de la búsqueda (00:40:17) y a las 14:25:57 («luego me voy de vacaciones»). La hora de la búsqueda encaja con la de los correos y con la venta a Tom (dinero «a costa del jefe»).

**Conclusión de P6**: **sí**. Tras dejar la empresa, Richard pensaba irse de vacaciones a **Gran Canaria (Las Palmas)**, **en avión desde Vigo**: Vueling, con eDreams como comparador. Las fechas consultadas son del **11 al 18 de marzo de 2023**, y también miró hotel en Las Palmas. Lo preparó el 22/02/2023 entre las 00:32 y las 00:36 UTC (01:32-01:36 en Madrid), desde Opera en el portátil corporativo. No consta que llegara a completar la compra.

### P7 · Navegador no Microsoft que se abre al iniciar sesión

**Decisión**: no parto de *Run Programs* (2804 filas, casi todas de Prefetch), sino de la clave que lanza programas al iniciar sesión, en el registro **del propio usuario**.

**07/12 · 15:09 – 15:11 · Clave `Run` de Richard** (visor de registro de Autopsy 4.23.1, pestaña *Application*)

- Selecciono `/img_traidor.img/vol_vol3/Users/Richard/NTUSER.DAT` → pestaña *Application* → `Software\Microsoft\Windows\CurrentVersion\Run`. Última escritura de la clave: **2023-02-20 19:40:49 UTC**. Tiene 3 valores:

| Valor | Dato | ¿De Microsoft? |
|---|---|---|
| **`Opera Stable`** | `C:\Users\Richard\AppData\Local\Programs\Opera…` | **No: navegador Opera** |
| `OneDrive` | `"C:\Users\Richard\AppData\Local\Microsoft\One…"` | Sí |
| `MicrosoftEdgeAutoLaunch_E6E0F87A…` | `"C:\Program Files (x86)\Microsoft\Edge\Applic…"` | Sí (Edge) |

- **Limitación**: el visor de Autopsy corta el dato de `Opera Stable` aunque se ensanche la columna. La ruta completa del programa la confirmo en el sistema de ficheros (abajo).

![Clave Run](../capturas/p7-registro-ntuser-run-opera.png)

**15:14 · ¿Estaba desactivado? `StartupApproved\Run`**

- `NTUSER.DAT` → `Software\Microsoft\Windows\CurrentVersion\Explorer\StartupApproved\Run`: **0 valores**. Última escritura: 2023-02-22 19:53:59 UTC.
- Interpretación: Windows solo anota ahí los programas de inicio que se desactivan o reactivan desde el Administrador de tareas o desde Configuración. Si Opera estuviera desactivado, habría un valor `Opera Stable` que empezaría por `03`. **No lo hay: no consta que se desactivara.**

![StartupApproved Run](../capturas/p7-registro-ntuser-startupapproved-run.png)

**15:16 – 15:20 · Segunda fuente: la carpeta de Opera** (Autopsy 4.23.1, *Data Sources*, sistema de ficheros NTFS)

- `/img_traidor.img/vol_vol3/Users/Richard/AppData/Local/Programs/Opera` (14 elementos) contiene `launcher.exe`, `opera.exe`, la carpeta de versión **`95.0.4635.46`** y los ficheros del instalador:

| Elemento | Creado (UTC) | Último acceso (UTC) | Tamaño |
|---|---|---|---|
| Carpeta `Opera` | 2023-02-20 18:41:23 | 2023-02-22 21:55:42 | — |
| `95.0.4635.46` | 2023-02-20 18:41:23 | 2023-02-22 21:55:42 | — |
| `launcher.exe` | 2023-02-20 18:42:09 | 2023-02-22 21:48:54 | 2 635 208 bytes |
| `opera.exe` | 2023-02-20 18:42:09 | 2023-02-22 21:41:09 | 1 537 480 bytes |

![Carpeta de Opera](../capturas/p7-autopsy-carpeta-opera.png)

- **Coherencia temporal**: el perfil de Richard se crea el 20/02 a las 18:33 UTC, Opera se instala a las 18:41-18:42 UTC (dentro del perfil, sin permisos de administrador) y la clave `Run` se escribe a las 19:40:49 UTC.

**Conclusión de P7**: **sí**. El navegador **Opera** (versión 95.0.4635.46), instalado en el perfil de Richard el 20/02/2023 hacia las 18:42 UTC, estaba configurado para **abrirse solo al iniciar sesión** mediante el valor `Opera Stable` de la clave `Run` de su usuario, y no consta que se desactivara. Los otros dos programas de inicio (OneDrive y Edge) son de Microsoft.

**Observación para P5, P6 y P8**: en `AppData\Local` también hay carpetas de **Thunderbird** (cliente de correo) y **Mozilla**, y en el perfil hay carpetas **`Proyectos`** (creada el 2023-02-21 a las 23:40:04 UTC) y **`Ubuntu`** (creada el 2023-02-22 a las 01:04:02 UTC). Las reviso en esas preguntas.

### P8 · Envío de información de la empresa por correo

**07/12 · 15:20 – 16:06 · Correo de Thunderbird en Autopsy**

- *Data Artifacts* → *E-Mail Messages (88)*, generado por el módulo *Email Parser* a partir del perfil de Thunderbird de Richard: `/img_traidor.img/vol_vol3/Users/Richard/AppData/Roaming/Thunderbird/Profiles/tvtlv94f.default-release/ImapMail/imap.gmail.com/`. Es una cuenta IMAP de Gmail: **`proba1.seguridade@gmail.com`**, que firma «Richard Eduardo Warner».
- Árbol: `[Gmail]` → *Borradores, Enviados, Importantes, Papelera, Todos*; los recibidos (INBOX) aparecen en `Default ([Default])` → *Default (34)*.
- **Método**: para no abrir los 88 uno a uno, primero listo los correos leyendo en **solo lectura** la base de datos del caso (`autopsy.db`, con Python 3.13 y `sqlite3` en modo `ro`). Después capturo en Autopsy solo los que importan. Los correos de 2018 a 2022 (Google, Steam, Discord, XING…) **no tienen relación con el encargo y no se describen**.
- **Callejón**: abrí por error un correo de 2018 («Mesaxe cifrada e asinada») y saqué capturas repetidas de citas del primer correo. Las descarto: no aportan nada nuevo.
- **Error de la herramienta**: en *Enviados*, «Re: Cambios» muestra **Attachments (0)**, pero el mismo correo en *Todos* muestra **Attachments (4)**. Autopsy solo extrae los adjuntos de una de las copias. Me fío de *Todos* y lo contrasto con el MIME en bruto (ver segunda fuente).

**Interlocutores** (solo direcciones; no consta su identidad real):

| Dirección | Quién | Papel |
|---|---|---|
| `proba1.seguridade@gmail.com` | Richard | Remitente |
| `proba2.seguridade@gmail.com` | «Tom» | Comprador: habla en nombre de otra empresa («por nuestra parte», «te podemos pagar») |
| Dirección omitida (un tercero) | «Phy» | Amigo (relevante para P6) |

**Cronología de la venta** (UTC; entre paréntesis, hora de Madrid):

| Fecha y hora | De → A | Asunto | Contenido relevante | Captura |
|---|---|---|---|---|
| 20/02 19:53:11 (20:53) | Richard → Tom | Sobre lo que hablamos el otro día | Pide a Tom una subida de sueldo y que «la operación que acordamos» se compense | `p8-correo-1-negociacion-salario` |
| 20/02 20:05:16 (21:05) | Tom → Richard | Re: Sobre lo que hablamos… | Aceptan la subida; la compensación depende de «lo que puedas ofrecernos» | — |
| 20/02 20:16:49 (21:16) | Richard → Tom | Re: Sobre lo que hablamos… | «no me acabo de fiar» | — |
| 21/02 23:58:55 (22/02 00:58) | Richard → Tom | Cambios | Ofrece «una muestra»; dinero y contrato «mañana»; «tengo que irme de esta empresa cuanto antes» | `p8-correo-2-cambios-muestra` |
| 22/02 00:01:19 (01:01) | Tom → Richard | Re: Cambios | «tú envía muestra» | — |
| **22/02 00:06:44 (01:06)** | Richard → Tom | **Re: Cambios** | «Ahí tienes» + **4 adjuntos `pom.xml`** | `p8-correo-4-muestra-enviada`, `p8-correo-5-adjuntos-pom-social-query` |
| 22/02 00:22:41 (01:22) | Tom → Richard | Re: Cambios | «hasta 100K», pago **en bitcoin** para que no «cante», a cambio del «enlace con todo el código» | `p8-correo-3-tom-100k-bitcoin` |
| **22/02 14:06:09 (15:06)** | Richard → Tom | **material** | Enlace a **Google Drive** protegido con contraseña + dirección **bitcoin** para el cobro | `p8-correo-6-material-enlace-drive` |
| 22/02 14:08:59 (15:08) | Tom → Richard | Re: material | «Hecho. […] envía la contraseña». **No consta qué es el «Hecho»**: ni el pago ni el acceso al enlace se ven en la imagen | — |
| 22/02 14:10:23 (15:10) | Richard → Tom | Re: material | Envía la contraseña | `p8-correo-7-contrasena-enviada` |

- Enlace: `https://drive.google.com/file/d/1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0/view?usp=share_link`
- Dirección bitcoin: `bc1qar0srrr7xfkvy5l643lydnw9re59gtzzwf5mdq`
- **No accedo al enlace de Drive**: está fuera de la imagen y fuera del encargo. Lo dejo anotado para que el cliente decida (por ejemplo, pedir su conservación a Google por vía legal).

![Negociación](../capturas/p8-correo-1-negociacion-salario.png)
![Cambios](../capturas/p8-correo-2-cambios-muestra.png)
![Tom 100K](../capturas/p8-correo-3-tom-100k-bitcoin.png)
![Muestra enviada](../capturas/p8-correo-4-muestra-enviada.png)
![Adjuntos pom.xml](../capturas/p8-correo-5-adjuntos-pom-social-query.png)
![Enlace Drive](../capturas/p8-correo-6-material-enlace-drive.png)
![Contraseña](../capturas/p8-correo-7-contrasena-enviada.png)

- **Corrección tras la revisión de Eduardo (07/12, ~19:00)**: en el repositorio público, la contraseña y las cifras del sueldo no aportan nada a la prueba y no deben quedar a la vista. Las tapo con recuadros negros en `p8-correo-7` (contraseña) y en `p8-correo-1` (las dos cifras), y quito las cifras de la tabla. También cambio dos etiquetas que daban por hecho un pago que no consta: «tras el pago» pasa a «tras el "Hecho" de Tom», y el pie de `p6-correo-me-las-piro-2` («16 min después de cobrar») pasa a «15 min después de enviar la contraseña a Tom». Los datos completos siguen en la evidencia para quien tenga que verificarlos.
- **Corrección tras la segunda revisión de Eduardo (16/12)**: la dirección de correo de Phy es un dato personal de un tercero y no aporta nada a la prueba. La quito de las notas (cronología de la P6 y tabla de interlocutores) y la tapo con un recuadro «[tercero: omitido]» en las seis capturas donde aparecía: `p6-correo-me-las-piro-1`, `p6-correo-me-las-piro-2` y `p6-correo-phy-respuesta` (campo de remitente o destinatario, fila de la tabla y pie), y `p8-correo-2`, `p8-correo-6` y `p8-correo-7` (fila de la tabla). Los originales sin tapar se quedan en mi equipo, fuera del repositorio.

**Qué se envió: los 4 adjuntos de «Re: Cambios»**

Son ficheros `pom.xml` de Maven (Java) del proyecto **Social Query**, uno de los tres que cita el cliente:

| Adjunto | `artifactId` / nombre | Tamaño | SHA-256 |
|---|---|---|---|
| `pom.xml` | `social-query-model` · *SocialQueryModel* | 2 576 B | `85bc081a9c69ab235ec4072fbae72c7a348a0a8f7139a08eab03b073f9b12712` |
| `pom.xml` | padre `social-query` · *SocialQuery* («A social search application with query exchange») | 18 538 B | `1b1c0b74e2b9ef7375ad7d05e70d245f02b5a1250c004bb54378dbfb00e33541` |
| `pom.xml` | `social-query-controller` · *SocialQueryController* | 1 320 B | `63844b87560be27d7259ef0c484650e0788db22218a14b74800baa1703c4799e` |
| `pom.xml` | `social-query-view` · *SocialQueryViewToolbar* | 905 B | `1c38d23eabf463cad9cc88b16bd3cf0a7b053d9503d2b99a6014f181639b10e7` |

**Segunda fuente**:

1. **MIME en bruto**: el texto del correo contiene 4 partes `Content-Disposition: attachment; filename="pom.xml"` en base64. Las decodifico con Python 3.13 y obtengo los mismos tamaños y los **mismos SHA-256** que calcula Autopsy para los adjuntos extraídos. Son dos métodos independientes y coinciden byte a byte.
2. **Marcas de tiempo de los ficheros mbox de Thunderbird** (UTC): el fichero `Enviados` se modifica a las **14:26:00**, tres segundos después del último envío (14:25:57), y `INBOX` a las 14:28:51, justo después de la última respuesta recibida (14:28:44). Coherente con que Thunderbird estaba abierto en el equipo y sincronizando en esos momentos.

| Fichero (en `.../imap.gmail.com/`) | Tamaño | Creado (B) | Modificado (M) | SHA-256 |
|---|---|---|---|---|
| `[Gmail].sbd/Enviados` | 147 483 B | 2023-02-20 19:53:13 | 2023-02-22 14:26:00 | `fb18f6e21cb45f1f0a22771658ef7505a6e93bd78c4a6591a3c8817b53bb14fe` |
| `[Gmail].sbd/Todos` | 721 317 B | 2023-02-20 19:49:31 | 2023-02-22 14:26:03 | `042decdb9493260d8c95dd03e0262293097f62dfd255fbfe320dedaa162f6925` |
| `INBOX` | 1 582 348 B | 2023-02-20 19:45:56 | 2023-02-22 14:28:51 | `8c914595203c9067eb7777e82fb7c895270ab9c7eeb322be335390260f06a9fc` |

Los hashes y las marcas MACB salen de la base de datos del caso. Los confirmo en la pestaña *File Metadata* de Autopsy (07/12, 17:16): mismo tamaño, mismo SHA-256 y mismas marcas.

![File Metadata del mbox Enviados](../capturas/p8-autopsy-mbox-enviados-file-metadata.png)

En la misma pestaña, la salida de *istat* (The Sleuth Kit) da la entrada MFT 105207-5 y dos datos más (*istat* muestra la hora local, UTC+1):

- Propietario de `$STANDARD_INFORMATION`: SID `S-1-5-21-1553725313-1940681398-2383738127-1001`, el de **richard** (ver P2).
- `$SI` Created = `$FN` Created = 2023-02-20 20:53:13.873995700 hora local (19:53:13 UTC). Las marcas de los dos atributos son coherentes: no hay indicios de manipulación de fechas (*timestomping*).

![istat del mbox Enviados](../capturas/p8-autopsy-mbox-enviados-istat.png)

**Conclusión de P8**: **sí**. Desde la cuenta personal `proba1.seguridade@gmail.com`, configurada en el Thunderbird del portátil corporativo, Richard negoció con «Tom» (`proba2.seguridade@gmail.com`), que actuaba en nombre de otra empresa, una subida de sueldo y un pago de hasta 100K en bitcoin a cambio del código de la empresa. El 22/02/2023 a las 00:06:44 UTC le envió como muestra **4 ficheros `pom.xml` del proyecto Social Query**. A las 14:06:09 UTC le mandó un **enlace de Google Drive** con el «material» completo, protegido con contraseña, junto con una dirección bitcoin, y a las 14:10:23 UTC, tras la confirmación de Tom («Hecho»), le envió la contraseña. **Límite**: no consta en la imagen que Tom pagara ni qué contenía el enlace de Drive.

**07/12 · 16:50 – 17:00 · ¿De dónde salieron los `pom.xml`? (relación con P4)**

- Callejón: `Users/Richard/Proyectos` (creada el 21/02 a las 23:40:04 UTC) solo contiene proyectos de **código abierto** descargados en zip (jgloss, jpedal, mallet, reverb, selenium). **No contiene Social Query.** Busco en toda la imagen ficheros con el mismo MD5 que los 4 adjuntos: solo aparecen dentro del mbox de Thunderbird. El código no está copiado en el disco del portátil.
- *Recent Documents* (LNK de `.../AppData/Roaming/Microsoft/Windows/Recent/` y de las *jump lists* `AutomaticDestinations`) muestra que **lo abrió desde la unidad E:**, que es la **Kingston** (ver P4, `MountedDevices`):

| Hora UTC (Madrid), 22/02 | LNK | Destino |
|---|---|---|
| 00:05:50 (01:05) | `social-query-model.lnk`, `pom.lnk` | `E:\social-query-2.0\social-query-2.0\social-query-model` y `…\pom.xml` |
| 00:06:10 (01:06) | `social-query-2.0.lnk` | `E:\social-query-2.0\social-query-2.0` |
| 00:06:30 (01:06) | `social-query-controller.lnk` | `E:\social-query-2.0\social-query-2.0\social-query-controller` |
| 00:06:37 (01:06) | `social-query-view.lnk` | `E:\social-query-2.0\social-query-2.0\social-query-view` |
| — (*jump lists*) | `pom.xml.lnk` (×4) | `pom.xml` de la raíz, de model, de controller y de view |
| **00:06:44 (01:06)** | — | **Envía los 4 `pom.xml` a Tom** |
| 00:28:06 (01:28) | `Mantemento (E).lnk` | `E:\` |
| 17:04:55 (18:04) | `E.lnk` | `E:\` |
| **17:05:58 (18:05)** | `social-query.lnk`, `social-query.7z.lnk` | **`E:\social-query.7z`** (búsqueda de «7 zip» en Bing a las 17:05:13 UTC) |

![Recent Documents E:\social-query](../capturas/p8-autopsy-recent-documents-e-social-query.png)

- **Lectura**: Richard tenía el proyecto **Social Query 2.0** en la memoria Kingston (E:, «Mantemento»). Abrió sus carpetas y sus `pom.xml` entre las 00:05:50 y las 00:06:37 UTC, y **siete segundos después** se los envió a Tom. Esa tarde (17:05 UTC) **comprimió el proyecto** en `E:\social-query.7z`.
- **Error corregido** (17:02): al principio pensé que el `.7z` era el «material» de Drive. **No puede serlo**: el enlace se envió a las 14:06 UTC y el `.7z` se crea tres horas después, a las 17:05 UTC. Qué se subió a Drive y para qué hizo el `.7z` **no se puede saber desde la imagen**: ni el fichero ni la memoria están en el disco. Solo afirmo que el `.7z` existió en E: a esa hora.
- **Corrección (16/12, tras la puesta en común y la revisión de Eduardo; C1)**: las dos líneas anteriores están mal. Las 17:05:58 son la hora de creación del acceso directo `social-query.7z.lnk` en Recent, no la del `.7z`. El LNK guarda aparte las fechas del fichero al que apunta, y según esas fechas `social-query.7z` (27 386 000 B) aparece en E: el 22/02 entre las 00:27:21 y las 00:27:26 UTC (anexo del grupo, H09: LECmd y JLECmd). A las 17:05 la memoria no estaba conectada, porque no hay ningún evento 1006 de la Kingston después de las 00:27:42. Lo de las 17:04-17:06 es la descarga e instalación de 7-Zip y un intento de abrir el fichero sin la memoria (H10). Así que Richard no «comprimió el proyecto» esa tarde, y el `.7z` sí pudo ser el material de Drive: el anexo lo identifica con tres fuentes independientes (`pagefile.sys`, la sesión de Opera y su caché; H20). Me quedo con la lectura del anexo.

---

## 5. Cierre de la custodia de mi copia

### 07/12 · 17:25 – 17:56 · Hashes finales de la copia de trabajo

Antes cierro el caso en Autopsy (*Case → Close Case*), para que ningún otro programa lea el disco mientras calculo los hashes. Uso Windows PowerShell 5.1.26100.9818 (`$PSVersionTable.PSVersion`).

1. `Get-Item D:\P03\autopsy\traidor.img\traidor.img | Select-Object FullName, Length, LastWriteTime` → 53 687 091 200 bytes, última escritura **04/12/2026 12:36:19**. Es la hora en que terminó de descomprimirse: **la copia no se ha escrito desde entonces**.
2. **Error**: primero calculo los tres algoritmos con un bucle `foreach (...) { } | Format-Table`. PowerShell lo rechaza («No se permiten elementos de canalización vacíos», `EmptyPipeElement`): la salida de la instrucción `foreach` no se puede canalizar. No llega a calcular nada. Lo repito con `'MD5','SHA1','SHA256' | ForEach-Object { … } | Format-Table -AutoSize`, apuntando la hora de inicio y de fin de cada algoritmo con `Get-Date`.
3. **Error**: `Format-Table` recorta el SHA-256 para que quepa en la ventana (`…B5A027...`), y así no se puede comprobar. No lo recalculo: `ForEach-Object` ejecuta el bloque en la sesión actual, así que la variable `$h` conserva el último hash calculado, el SHA-256. A las 17:56:35 lo muestro completo con `"SHA256 = $h"; Get-Date`.

| Algoritmo | Inicio – fin (hora local) | Al cerrar (07/12) | Al empezar (04/12) y maestra de Eduardo | ¿Coincide? |
|---|---|---|---|---|
| MD5 | 17:26:57 – 17:34:44 | `DFDFBA2231E3FA409676B1B737474288` | `DFDFBA2231E3FA409676B1B737474288` | ✅ |
| SHA-1 | 17:34:44 – 17:42:28 | `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` | `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` | ✅ |
| SHA-256 | 17:42:28 – 17:50:11 | `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B` | `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B` | ✅ |

La captura junta las tres pantallas en orden: el `Get-Item` con el primer error, la tabla y el SHA-256 completo.

![Hashes de cierre de mi copia](../capturas/p1-hash-copia-sergio-cierre.png)

**Resultado**: mi copia de trabajo **no ha cambiado** durante el análisis. Los tres hashes coinciden con los del principio y con los de la maestra.

**Para el registro de custodia** (se los paso a Eduardo): copia de Sergio Estudillo, `D:\P03\autopsy\traidor.img\traidor.img`, verificada el 04/12 a las 13:30:45 y cerrada el 07/12 a las 17:50:11, con los hashes de la tabla. Enviado a Eduardo el 07/12: la registra tal cual, como «descargada del enlace del cliente y verificada contra la maestra», sin rehacerla. [PENDIENTE: firmar el registro]

### 16/12 · 11:40 – 12:05 · Cierre definitivo de la copia de trabajo

**Por qué el cierre anterior no basta** (lo señala Eduardo en la revisión del 16/12): un cierre solo cubre lo que se hizo antes de él. El del 07/12 terminó a las 17:50:11, pero después volví a trabajar con el caso abierto: a las 18:00 miré *Encryption Suspected* en Autopsy (sección 3) y a las 18:05 reabrí el caso para buscar los avisos de la bandeja (sección 3, «al reabrir el caso»). El log del caso (`D:\P03\autopsy\AFI-SergioEstudillo-P03\Log\autopsy.log.0`) registra el último cierre de Autopsy el 07/12 a las **18:32:54** (`Closing current case AFI-SergioEstudillo-P03`). Entre las 17:50:11 y las 18:32:54 Autopsy tuvo la imagen abierta, y ningún hash lo cubría. Autopsy abre la imagen en solo lectura, pero eso es lo que hay que comprobar, no darlo por supuesto.

**Antes de calcular**: Autopsy cerrado (no hay ningún proceso `autopsy64.exe`). Desde el 07/12 a las 18:32:54 no se ha vuelto a abrir: el log no tiene entradas posteriores y su última escritura es de esa hora. La fecha de modificación de `traidor.img` sigue siendo el 04/12 a las 12:36:19 (la de la copia).

**Cálculo**: Windows PowerShell 5.1, en una sola ejecución, con la hora del sistema antes y después:

```powershell
$p='D:\P03\autopsy\traidor.img\traidor.img'; "Inicio: $(Get-Date -Format 'dd/MM/yyyy HH:mm:ss') CET"; 'MD5','SHA1','SHA256' | ForEach-Object { Get-FileHash -Algorithm $_ -LiteralPath $p } | Format-List Algorithm,Hash,Path; "Fin: $(Get-Date -Format 'dd/MM/yyyy HH:mm:ss') CET"
```

| Algoritmo | 16/12 (11:40:38 – 12:03:50 CET) | Cierre del 07/12 | Al empezar (04/12) y maestra de Eduardo | ¿Coincide? |
|---|---|---|---|---|
| MD5 | `DFDFBA2231E3FA409676B1B737474288` | `DFDFBA2231E3FA409676B1B737474288` | `DFDFBA2231E3FA409676B1B737474288` | ✅ |
| SHA-1 | `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` | `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` | `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` | ✅ |
| SHA-256 | `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B` | `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B` | `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B` | ✅ |

![Cierre definitivo de mi copia](../capturas/p1-hash-copia-sergio-cierre-definitivo.png)

- La captura junta dos pantallas de la misma ejecución: arriba, la de las 11:53:43 (comando, `Inicio` y el MD5 ya calculado); abajo, la de las 12:05:27 (los tres hashes y `Fin`). **Límite**: no se ve el reloj de la barra de tareas; la hora la dan las líneas `Inicio` y `Fin`, que escribe `Get-Date` con el reloj del sistema.
- **Resultado**: la copia **no ha cambiado** desde el 04/12, tampoco por el trabajo de las 18:00-18:32 del 07/12. Este es el **cierre definitivo**; el del 07/12 se mantiene arriba tal como se hizo.

**Para el registro de custodia** (sustituye al dato de cierre anterior): copia de Sergio Estudillo, `D:\P03\autopsy\traidor.img\traidor.img`, verificada el 04/12 a las 13:30:45 y **cerrada definitivamente el 16/12/2026 a las 12:03:50 CET**, con los hashes de la tabla.

## 6. Comprobaciones finales

### 18/12 · 13:20 · No abrí el enlace de Google Drive de Richard

- **Pregunta**: P8 (el informe, apartado 3.9, dice que no se descargó el fichero de Drive ni se probó la contraseña, H19). El grupo pide que cada perito lo confirme.
- **Por qué**: el enlace está en un correo de la imagen, pero el fichero está en una cuenta personal de Richard, fuera de la evidencia, y el encargo no autoriza a acceder a ella. Abrirlo sería salir del alcance y dejaría rastro en una cuenta ajena.
- **Comprobación**: no me fío solo de la memoria. Copié a una carpeta temporal el historial (`History`) de todos los perfiles de navegador de mi equipo: Chrome (Default, Profile 1, Profile 3 y Profile 4), Edge (Default) y Opera GX (Default). Abrí las copias en solo lectura con Python (`sqlite3`, `mode=ro`) y busqué el identificador del fichero (`1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0`) y «social-query» en las URL, en los títulos y en las descargas.
- **Resultado** (18/12/2026, 13:20:49 CET): **0 coincidencias y 0 descargas** en 5 640 URL (Chrome 91 + 250 + 5 + 251, Edge 659, Opera GX 4 384).
- **Control positivo**: «github.com» da 432 coincidencias en las mismas copias, así que la búsqueda funciona.
- **Después**: borré las copias (13:20:56 CET).
- **Límite**: un historial se puede borrar, y no cubre el móvil ni otro equipo. Lo que consta es mi declaración y que en este equipo no hay rastro. Sin captura.
- **Declaración**: no abrí el enlace ni descargué el fichero.
