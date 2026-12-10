# Notas de trabajo · Mohammed Ghayat Zayoun

P03 · El empleado infiel · InnovaTech Solutions, S.L. (Ref. ITS-P03)

**Todas las horas están en UTC.** Las horas de las capturas son hora local de Madrid (UTC+1 en estas fechas); en estas notas ya están convertidas.

## Entorno

| Elemento | Detalle |
|---|---|
| Equipo anfitrión | Windows 11 Pro 10.0.26200, AMD Ryzen 7 PRO 5850U, 16 GB de RAM |
| Máquina forense | VM de Oracle VirtualBox 7.2.20 con Windows 11 Enterprise Evaluation (compilación 26100), 4 GB de RAM y 2 CPU |
| Disco de evidencias | Disco virtual aparte, `E:` (100 GB, NTFS) |
| Copia de trabajo | `E:\caso\traidor\traidor.img` |
| Caso de Autopsy | `AFI-MohammedGhayat-P03`, en `E:\caso\traidor\AFI-MohammedGhayat-P03` |

| Herramienta | Versión | Uso |
|---|---|---|
| PowerShell (`Get-FileHash`) | 5.1 | Hashes de la copia |
| 7-Zip | 26.06 | Descompresión de la imagen |
| Autopsy | 4.23.1 | Análisis de la imagen |
| MiTeC Windows Registry Recovery x64 (WRR64) | 3.1.3.0 | Lectura de las colmenas del registro exportadas con Autopsy |

---

## 1. Copia de trabajo

| Fecha y hora (UTC) | Paso | Resultado |
|---|---|---|
| 2026-11-27 11:38 | Descarga del enlace del cliente con mi cuenta, en el anfitrión (`Downloads\traidor.img.zip`) | 18.742.971.982 bytes |
| 2026-11-27 ≈12:24 | SHA-256 del zip en el anfitrión (`Get-FileHash`) | `B0F2F1D42FAF049C1587E493012E0CABE2546ABF58463977BF822BD9965593E9` |
| 2026-11-27 ≈12:50 | Copia del zip a la VM por carpeta compartida de VirtualBox en solo lectura (`Copy-Item Z:\traidor.img.zip E:\caso\`) y SHA-256 de la copia | Coincide con el del anfitrión |
| 2026-11-27 ≈13:10 | Descompresión: `7z x E:\caso\traidor.img.zip -oE:\caso\traidor` | `Everything is Ok`; `traidor.img` de 53.687.091.200 bytes |
| 2026-12-04 ≈10:27 | Borrado del zip de la VM, una vez comprobado que la imagen estaba entera | — |
| 2026-12-04 ≈17:57 | SHA-256 de `traidor.img` | Ver tabla de abajo |
| 2026-12-09 ≈12:55 | MD5 y SHA-1 de `traidor.img` | Ver tabla de abajo |

El 04/12, antes de tener el enunciado del P03, cargué la imagen en un caso de prueba de Autopsy que después borré. El caso del proyecto se creó el 09/12 a las 18:28 UTC, **después** de calcular los tres hashes. Autopsy solo lee la imagen.

### Comprobación con los hashes de Alan

| Algoritmo | Facilitado por Alan | Calculado sobre mi copia | Resultado |
|---|---|---|---|
| MD5 | `dfdfba2231e3fa409676b1b737474208` | `DFDFBA2231E3FA409676B1B737474288` | Difiere en el penúltimo carácter |
| SHA-1 | `f476a81089a10f9d5393aa8c2f8bbccdb87f7d3c` | `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` | **Coincide** |
| SHA-256 | `66d6ee7a61ea7a986e8f6bb54b9986f79d95b5a0278bef86678ed42ace320d96` | `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B` | Difiere en el último carácter |

**Conclusión.** El SHA-1 coincide entero. Si la imagen hubiera cambiado aunque fuera en un bit, los tres hashes serían completamente distintos, no habría un solo carácter cambiado en dos de ellos. Las diferencias del MD5 y del SHA-256 se atribuyen a **errores de transcripción** en el correo de Alan, y la copia se considera **íntegra**. Pendiente: comparar con los hashes de la maestra que calculó el custodio.

Capturas: [`p1-copia-md5-sha1-moha.png`](../capturas/p1-copia-md5-sha1-moha.png) y [`p1-copia-sha256-moha.png`](../capturas/p1-copia-sha256-moha.png).

---

## 2. Preparación de Autopsy

| Fecha y hora (UTC) | Paso | Resultado |
|---|---|---|
| 2026-12-09 18:28:40 | Caso `AFI-MohammedGhayat-P03`, fuente de datos *Disk Image* `E:\caso\traidor\traidor.img`, zona horaria de la fuente Europe/Paris (UTC+1, la misma que Madrid). Horas de visualización en UTC (*Tools → Options → View → Etc/GMT*) | Ingesta iniciada |
| 2026-12-10 05:49 | El portátil se había apagado durante la noche. *Data Sources Summary → Ingest History*: el trabajo figura como **Started**, sin hora de fin | Ingesta interrumpida |
| 2026-12-10 05:52 | Comparando con un análisis completo anterior, faltaban resultados de **Picture Analyzer** (EXIF Metadata 10 en lugar de 12). Se relanza solo ese módulo (*Run Ingest Modules*) | — |
| 2026-12-10 07:17 | Ingesta completa: EXIF Metadata (12) y User Content Suspected (12) | Análisis completo |

**Módulos activados:**

| Módulo | Por qué |
|---|---|
| Recent Activity | Navegadores, búsquedas, descargas, USB, programas y documentos recientes (P2, P4, P5, P6, P7) |
| File Type Identification | Tipo real de cada fichero; lo necesitan los demás módulos |
| Extension Mismatch Detector | Ficheros con la extensión cambiada para ocultarlos |
| Embedded File Extractor | Contenido de comprimidos y documentos (P8) |
| Picture Analyzer | Metadatos EXIF de las fotos |
| Encryption Detection | Ficheros cifrados o protegidos con contraseña |

**Desactivados:** PhotoRec Carver (recorre todo el espacio libre de 50 GB; tarda horas y llena el disco), Plaso (muy lento), Keyword Search (no hace falta por ahora) y Data Source Integrity (los hashes de la copia se calcularon aparte con `Get-FileHash`).

**Errores del Embedded File Extractor:** no pudo abrir dos comprimidos, `Users/Richard/Ubuntu/…/usr/share/doc/apg/php.tar.gz` y `Users/Richard/Ubuntu1804.zip`. Son el sistema de Ubuntu para WSL y su instalador; no afectan a las preguntas.

**Particiones de la imagen** (sectores de 512 bytes): vol2 NTFS de 50 MB (reservada del sistema), **vol3 NTFS de ~49,4 GB (Windows)** y vol5 de ~543 MB (recuperación de Windows).

Capturas: [`p0-caso-autopsy-p03-moha.png`](../capturas/p0-caso-autopsy-p03-moha.png), [`p0-ingesta-interrumpida-moha.png`](../capturas/p0-ingesta-interrumpida-moha.png), [`p0-relanzar-picture-analyzer-moha.png`](../capturas/p0-relanzar-picture-analyzer-moha.png) y [`p0-ingesta-completa-particiones-moha.png`](../capturas/p0-ingesta-completa-particiones-moha.png).

---

## 3. Zona horaria del equipo

**Artefacto:** `SYSTEM\ControlSet001\Control\TimeZoneInformation`, en la colmena `SYSTEM` exportada con Autopsy desde `vol3/Windows/System32/config/SYSTEM` y abierta con WRR64 3.1.3.0 (*Raw Data*). 2026-12-10 ≈07:54 UTC.

| Valor | Dato | Significado |
|---|---|---|
| `TimeZoneKeyName` | Romance Standard Time | Zona de Madrid, París y Bruselas |
| `Bias` | 4294967236 = `0xFFFFFFC4` = −60 | UTC+1 en horario de invierno (Windows guarda los minutos que hay que sumar a la hora local para obtener UTC) |
| `ActiveTimeBias` | `0xFFFFFFC4` = −60 | En el último apagado el equipo estaba en horario de invierno (UTC+1) |

**Decisión del grupo:** todas las horas se dan en **UTC**.

Capturas: [`p0-zona-horaria-keyname-moha.png`](../capturas/p0-zona-horaria-keyname-moha.png), [`p0-zona-horaria-bias-moha.png`](../capturas/p0-zona-horaria-bias-moha.png) y [`p0-zona-horaria-activetimebias-moha.png`](../capturas/p0-zona-horaria-activetimebias-moha.png).

---

## Pregunta 1 · ¿Es íntegra la imagen?

Sí. Ver la comprobación del apartado 1: el SHA-1 coincide con el de Alan, y las diferencias del MD5 y del SHA-256 son de un solo carácter, compatibles con errores al copiarlos en el correo.

## Pregunta 2 · Usuario de Richard y último inicio de sesión

**Artefactos:** vista *OS Accounts* de Autopsy y hive `SAM` (`vol3/Windows/System32/config/SAM`), clave `SAM\Domains\Account\Users\000003E9`.
**Herramientas:** Autopsy 4.23.1 y MiTeC Windows Registry Recovery 3.1.3.0.

**Paso 1 · Autopsy, OS Accounts.** La cuenta de Richard es `richard`, con SID `S-1-5-21-1553725313-1940681398-2383738127-1001` (RID 1001) y perfil en `C:/Users/Richard`. Autopsy no rellena último inicio de sesión ni fecha de creación.

Capturas: [`p2-os-accounts-tabla-moha.png`](../capturas/p2-os-accounts-tabla-moha.png) y [`p2-os-account-detalle-moha.png`](../capturas/p2-os-account-detalle-moha.png).

**Paso 2 · Exportar SAM y abrirla en WRR.** Exportada desde Autopsy con *Extract File(s)* a `C:\Users\Moha\Desktop\Exportar\Traidor\SAM` (80 claves). Hashes del archivo exportado según WRR:

| Algoritmo | Valor |
|---|---|
| MD5 | `B917D300B72F703C8514A84E97BFED8F` |
| SHA-1 | `97938CD27915319CDDBCCFD6FDA6C67F6446B3A7` |
| SHA-256 | `A8AC7A03B32C286BAC33A8E943A90B599FD2FC08D97F940A13BDCC9DDE058795` |

Captura: [`p2-sam-exportada-hashes-moha.png`](../capturas/p2-sam-exportada-hashes-moha.png).

**Paso 3 · SID del equipo.** En *SAM → General*, el Machine SID es `S-1-5-21-1553725313-1940681398-2383738127`, igual que la parte inicial del SID de Richard. Por tanto `richard` es una **cuenta local** de LADRONERA (Autopsy la etiqueta como «Domain» por ser un SID S-1-5-21, no porque pertenezca a un dominio).

Captura: [`p2-sam-machine-sid-moha.png`](../capturas/p2-sam-machine-sid-moha.png).

**Paso 4 · Datos de la cuenta en WRR** (*SAM → Groups and Users → Users → Richard*):

| Propiedad | Valor (UTC) |
|---|---|
| SID | `S-1-5-21-1553725313-1940681398-2383738127-1001` |
| Last logon | **2023-02-22 13:55:18** |
| Last password set | 2023-02-20 18:33:00 |
| Last incorrect password | 2023-02-20 22:54:47 |
| Account expiration | 1899-12-30 (valor vacío: la cuenta no caduca) |

Captura: [`p2-sam-richard-wrr-moha.png`](../capturas/p2-sam-richard-wrr-moha.png).

**Paso 5 · Segunda fuente y comprobación de la zona horaria.** En Autopsy (pestaña *Application* sobre el archivo `SAM`), la clave `000003E9` (0x3E9 = 1001, Richard) tiene *Modification Time* **2023-02-22 13:55:18 GMT+00:00**. Windows reescribe esta clave en cada inicio de sesión, y la hora coincide al segundo con el *Last logon* de WRR. Esto confirma el dato y que WRR muestra las horas en UTC. Encaja también con la instalación (2023-02-20 18:30:01 UTC): la contraseña se fijó tres minutos después.

Captura: [`p2-sam-000003e9-autopsy-moha.png`](../capturas/p2-sam-000003e9-autopsy-moha.png).

**Observación:** Autopsy lista un SID `…-2383738127-1000` sin nombre, pero en la SAM solo existen Administrador, Invitado, DefaultAccount, WDAGUtilityAccount y Richard. La cuenta con RID 1000 ya no existe en la SAM.

**Respuesta:** la cuenta de Richard es la cuenta local **`richard`** (SID `S-1-5-21-1553725313-1940681398-2383738127-1001`, perfil `C:\Users\Richard`). Su último inicio de sesión fue el **22/02/2023 a las 13:55:18 UTC**.

## Pregunta 3 · Nombre del equipo y versión del sistema operativo

**Nombre del equipo:** **`LADRONERA`**.
- Artefacto: `SYSTEM\ControlSet001\Control\ComputerName\ComputerName` → valor `ComputerName` (REG_SZ). WRR64 3.1.3.0, 2026-12-10 ≈08:08 UTC.
- Pendiente: comprobar en `SYSTEM\Select` → `Current` que el conjunto de control en uso es el 001.
- Nota: la colmena `SOFTWARE` exportada antes al escritorio solo cargaba 54 claves en WRR (fichero incorrecto o incompleto); se descartó y se leyó directamente en Autopsy.

**Sistema operativo:** **Windows 10 Pro Education N**, 64 bits (AMD64), instalado en `C:\Windows`.

**Segunda fuente (Autopsy):** *Data Artifacts → Operating System Information*, generado por el módulo Recent Activity a partir del registro (2026-12-10 08:20 UTC): nombre `LADRONERA`, programa `Windows 10 Pro Education N`, procesador `AMD64`, ruta `C:\Windows`, Product ID `00378-50000-00001-AA619` y propietario registrado `Richard`. Coincide con el nombre del equipo leído con WRR. *Data Sources Summary → Types* da el mismo sistema, en un disco de 54 GB.

**Versión exacta:** `SOFTWARE\Microsoft\Windows NT\CurrentVersion`, leída con el visor de registro de Autopsy (pestaña *Application* sobre `vol3/Windows/System32/config/SOFTWARE`), 2026-12-10 08:32 UTC:

| Valor | Dato | Significado |
|---|---|---|
| `ProductName` | Windows 10 Pro Education N | Nombre del sistema |
| `EditionID` | ProfessionalEducationN | Edición |
| `DisplayVersion` | **22H2** | Versión |
| `CurrentBuild` / `UBR` | 19045 / 2604 (`0xa2c`) | Compilación **19045.2604** |
| `CurrentMajorVersionNumber` / `CurrentMinorVersionNumber` | 10 / 0 | Windows 10.0 |
| `InstallDate` | `0x63f3bc29` = 1676917801 (Unix) | **2023-02-20 18:30:01 UTC** |
| `InstallTime` | 133213914018257991 (FILETIME) | 2023-02-20 18:30:01 UTC (confirma la anterior) |
| `RegisteredOwner` / `RegisteredOrganization` | Richard / (sin valor) | Propietario registrado al instalar |

La clave `CurrentVersion` se modificó por última vez el 2023-02-22 21:58:20 UTC.

**Respuesta:** el equipo se llama **LADRONERA** y tiene **Windows 10 Pro Education N, versión 22H2 (compilación 19045.2604), 64 bits**, instalado el 20/02/2023 a las 18:30:01 UTC.

Capturas: [`p3-nombre-equipo-registro-moha.png`](../capturas/p3-nombre-equipo-registro-moha.png), [`p3-os-info-autopsy-moha.png`](../capturas/p3-os-info-autopsy-moha.png), [`p3-currentversion-autopsy-moha.png`](../capturas/p3-currentversion-autopsy-moha.png), [`p3-currentversion-displayversion-moha.png`](../capturas/p3-currentversion-displayversion-moha.png) y [`p3-so-autopsy-moha.png`](../capturas/p3-so-autopsy-moha.png).

## Pregunta 4 · Memorias USB

**Artefactos:** *USB Device Attached* de Autopsy (módulo Recent Activity) y hive `SYSTEM`, clave `ControlSet001\Enum\USBSTOR`.
**Herramientas:** Autopsy 4.23.1 y MiTeC Windows Registry Recovery 3.1.3.0.

**Paso 1 · Autopsy, USB Device Attached.** Aparecen 3 dispositivos:

| Fecha (UTC) | Fabricante | Modelo | Device ID | Qué es |
|---|---|---|---|---|
| 2023-02-22 00:27:42 | Kingston Technology | DataTraveler 100 G3/G4/SE9 G2/50 | `002618525C8EF0B0E87D2853` | **Memoria USB** |
| 2023-02-22 21:58:13 | (vacío) | ROOT_HUB30 | `4&24054718&0&0` | Concentrador USB 3.0 interno |
| 2023-02-22 21:58:14 | VirtualBox | USB Tablet | `5&12c8f4c0&0&1` | Ratón virtual de VirtualBox |

Solo el Kingston es una memoria USB. Su Device ID es el número de serie real del dispositivo (si Windows lo generase, el segundo carácter sería `&`).

Capturas: [`p4-usb-autopsy-moha.png`](../capturas/p4-usb-autopsy-moha.png) y [`p4-usb-autopsy-deviceid-moha.png`](../capturas/p4-usb-autopsy-deviceid-moha.png).

**Paso 2 · USBSTOR en la hive SYSTEM (WRR, *Raw Data*).** Bajo `ControlSet001\Enum\USBSTOR` hay **un único dispositivo de almacenamiento**, `Disk&Ven_Kingston&Prod_DataTraveler_3.0&Rev_…`, con instancia `002618525C8EF0B0E87D2853&0`. Las fechas están en `Properties\{83da6326-97a6-4088-9453-a1923f573b29}`, en el valor por defecto de cada subclave (FILETIME de 8 bytes, little-endian):

| Subclave | Significado | Bytes | Fecha (UTC) |
|---|---|---|---|
| `0064` | Primera conexión (instalación) | `80 39 65 49 67 45 D9 01` | **2023-02-20 20:09:49** |
| `0066` | Última conexión | `40 81 30 7A 54 46 D9 01` | **2023-02-22 00:27:42** |
| `0067` | Última desconexión | sin valores | no registrada |

Las fechas se han calculado a partir de los bytes. El intérprete *Datetime → WIN FILE 64* de la ventana *Data View* de WRR muestra una hora más (21:09:49 y 01:27:42) porque convierte a la zona horaria de la VM de análisis (UTC+1), por lo que no se usa.

La subclave `0067` no tiene valores: no consta ninguna desconexión registrada (por ejemplo, si el pendrive se retiró sin que Windows llegara a registrarla o seguía conectado al apagar).

La última conexión (`0066`) coincide al segundo con la fecha que da Autopsy en el paso 1, que corresponde por tanto a la última conexión.

Capturas: [`p4-usbstor-0064-moha.png`](../capturas/p4-usbstor-0064-moha.png), [`p4-usbstor-0064-hex-moha.png`](../capturas/p4-usbstor-0064-hex-moha.png), [`p4-usbstor-0066-hex-moha.png`](../capturas/p4-usbstor-0066-hex-moha.png) y [`p4-usbstor-0067-vacia-moha.png`](../capturas/p4-usbstor-0067-vacia-moha.png).

**Respuesta:** se conectó **una sola memoria USB**, una **Kingston DataTraveler** (número de serie `002618525C8EF0B0E87D2853`). Se conectó por primera vez el **20/02/2023 a las 20:09:49 UTC** y por última vez el **22/02/2023 a las 00:27:42 UTC**. No hay registrada ninguna desconexión.

## Pregunta 5 · Uso personal en horario de trabajo

**Artefactos:** historiales de navegación del perfil de Richard:
- Opera: `Users/Richard/AppData/Roaming/Opera Software/Opera Stable/History`
- Edge: `Users/Richard/AppData/Local/Microsoft/Edge/User Data/Default/History`
- Firefox: `Users/Richard/AppData/Roaming/Mozilla/Firefox/Profiles/mt13hmmn.default-release/places.sqlite`

**Herramienta:** Autopsy 4.23.1 (módulo Recent Activity): *Web Search*, *Web History* y *Web Downloads*.

Fechas en UTC; entre paréntesis, hora local española (UTC+1, zona del equipo). 20/02/2023 fue lunes, 21/02 martes y 22/02 miércoles.

**Paso 1 · Búsquedas (*Web Search*).**

| Tema | Búsqueda | Navegador | Fecha UTC (local) |
|---|---|---|---|
| Fútbol | `mundo deportivo` (Google) | Opera | lun 20/02 18:43:30 (19:43) |
| Fútbol | `barsa` (Google) | Opera | mar 21/02 13:13:47 (14:13) |
| Fútbol | `spider cule` (YouTube) | Opera | mar 21/02 13:29:31 (14:29) |
| Fútbol | `elmundo deportivo` (Google) | Opera | mar 21/02 23:19:55 (mié 00:19) |
| Rock | `heavy metal classics` (YouTube) | Opera | lun 20/02 22:55:59 (23:55) |
| Rock | `classic rock playlist 60s 70s and 80…` (YouTube) | Opera | mié 22/02 00:09:14 (01:09) |
| Rock | `youtube` → `rock songs` → `rock playlist` | Opera | mié 22/02 14:11:02–14:11:26 (15:11) |
| Películas | `trabajo basura español download` (Google) | Firefox | mié 22/02 14:29:30 (15:29) |
| Películas | `vlc` (Bing) | Edge | mié 22/02 14:34:08 (15:34) |

*Trabajo basura* es el título en España de la película *Office Space* (1999).

Capturas: [`p5-busquedas-futbol-1-moha.png`](../capturas/p5-busquedas-futbol-1-moha.png), [`p5-busquedas-futbol-rock-2-moha.png`](../capturas/p5-busquedas-futbol-rock-2-moha.png), [`p5-busquedas-rock-3-moha.png`](../capturas/p5-busquedas-rock-3-moha.png) y [`p5-busquedas-pelicula-vlc-moha.png`](../capturas/p5-busquedas-pelicula-vlc-moha.png).

**Paso 2 · Película: secuencia en el historial de Firefox (*Web History*), mié 22/02:**

| UTC (local) | URL visitada |
|---|---|
| 14:29:30 (15:29) | Búsqueda en Google `trabajo basura español download` |
| 14:29:37 (15:29) | `rebeldemule.org/foro/filmoteca-ficcion/…` (foro de descargas eMule) |
| 14:29:41 (15:29) | **`cine24h.net/movie/trabajo-basura/`** |
| 14:34:08–14:34:10 (15:34) | Búsqueda de `vlc` en Bing, `videolan.org` y descarga de `vlc-3.0.18-win64.exe` (Edge) |
| 14:39:28–14:41:12 (15:39–15:41) | **`hqq.to/out.php?mode=main&c=ES#https://cine24h.net`**: reproductor de vídeo incrustado de cine24h, rodeado de redirecciones publicitarias (`phumpauk.com`, `etoro.com`, `donkeydeal.com`, `tradedoubler.com`) |

Es decir, Richard buscó la película, abrió su ficha en la web de streaming `cine24h.net` y cargó su reproductor (`hqq.to`). En *Web Downloads* no aparece ningún archivo de vídeo ni `.torrent`: lo que consta es visionado en streaming, no descarga.

Capturas: [`p5-historial-trabajo-basura-moha.png`](../capturas/p5-historial-trabajo-basura-moha.png), [`p5-historial-vlc-moha.png`](../capturas/p5-historial-vlc-moha.png), [`p5-descarga-vlc-moha.png`](../capturas/p5-descarga-vlc-moha.png) y [`p5-hqq-cine24h-moha.png`](../capturas/p5-hqq-cine24h-moha.png).

**Paso 3 · Música (*Web History*).** Tras las búsquedas de rock, el historial (archivo `History` de un navegador Chromium; pendiente de confirmar si es Opera o Edge) muestra reproducciones continuas de vídeos de YouTube (`youtube.com/watch?v=…&list=…`) el mié 22/02 de 14:11 a 14:20 UTC y, de nuevo, de 14:49 a 15:38 UTC (15:49–16:38 local).

**Paso 4 · Caché de Opera (segunda fuente para el fútbol).** En `Users/Richard/AppData/Local/Opera Software/Opera Stable/Cache/Cache_Data` (archivos marcados por el módulo de EXIF de Autopsy), `f_000170` y `f_000176` son imágenes de noticias deportivas (un comunicado oficial del Sevilla FC y una foto de motociclismo). Se guardaron el mar 21/02 a las 13:14:10 y 13:14:16 UTC, 23 segundos después de la búsqueda «barsa» (13:13:47). Esto confirma que Richard llegó a abrir páginas de prensa deportiva y no se quedó en la búsqueda.

Capturas: [`p5-cache-opera-f000170-moha.png`](../capturas/p5-cache-opera-f000170-moha.png) y [`p5-cache-opera-f000176-moha.png`](../capturas/p5-cache-opera-f000176-moha.png).

**Observación:** entre las 14:31 y las 14:37 UTC del 22/02 también navegó por `amazon.es` buscando discos duros de 10 TB y SSD NVMe de 4 TB. No es ninguno de los tres temas de la pregunta; se anota por si es relevante para la P8.

**Criterio de horario laboral.** El enunciado no indica el horario de trabajo de Richard. Se toma como referencia una jornada de oficina de **lunes a viernes de 09:00 a 18:00 hora local** (08:00–17:00 UTC). Este criterio está pendiente de acordar con el grupo. Si cambia, solo hay que reclasificar la tabla siguiente, porque las horas son las del registro.

| Fecha y hora local | Actividad | ¿Dentro de 09:00–18:00? |
|---|---|---|
| lun 20/02 19:43 | Mundo Deportivo | No |
| lun 20/02 23:55 | Heavy metal en YouTube | No |
| mar 21/02 14:13 y 14:29 | «barsa», «spider cule» | **Sí** (posible pausa de comida) |
| mié 22/02 00:19 y 01:09 | El Mundo Deportivo, rock clásico | No |
| mié 22/02 15:11–15:20 | Listas de rock en YouTube | **Sí** |
| mié 22/02 15:29–15:41 | Película *Trabajo basura* en cine24h.net | **Sí** |
| mié 22/02 15:49–16:38 | Vídeos de YouTube | **Sí** |

**Respuesta:** se puede afirmar que **Richard usó el portátil de la empresa para fines personales** en los tres temas: **fútbol** (Mundo Deportivo, Barça), **rock** (listas de rock y heavy metal en YouTube) y **películas** (*Trabajo basura*, vista en streaming en `cine24h.net`). **No se puede afirmar con certeza que fuera en horario de trabajo**, porque no se dispone de su horario. Lo que sí consta es que parte de esa actividad fue en días laborables y en horas habituales de oficina: el martes 21/02 a las 14:13 y 14:29, y el miércoles 22/02 de 15:11 a 16:38 (hora local). Si el cliente aporta el horario de Richard, la tabla anterior permite confirmarlo o descartarlo.

## Pregunta 6 · Planes de viaje

[PENDIENTE]

## Pregunta 7 · Navegador no Microsoft que se abre al iniciar sesión

**Artefacto:** hive de usuario `Users/Richard/NTUSER.DAT`, clave `Software\Microsoft\Windows\CurrentVersion\Run`. Los programas de esta clave se ejecutan cada vez que el usuario inicia sesión.
**Herramientas:** Autopsy 4.23.1 (pestaña *Application*) y MiTeC Windows Registry Recovery 3.1.3.0 sobre el `NTUSER.DAT` exportado (*Extract File(s)* a `C:\Users\Moha\Desktop\Exportar\Traidor\NTUSER.DAT`).

**Paso 1 · Autopsy.** La clave `Run` del `NTUSER.DAT` de Richard tiene 3 valores. Su última modificación fue el **2023-02-20 19:40:49 UTC**.

| Valor | Programa | ¿De Microsoft? |
|---|---|---|
| **Opera Stable** | **Navegador Opera** | **No** |
| OneDrive | OneDrive | Sí |
| MicrosoftEdgeAutoLaunch_E6E0F87A7AA9D36D919DF1D4B38CE2F3 | Microsoft Edge | Sí |

Captura: [`p7-run-ntuser-autopsy-moha.png`](../capturas/p7-run-ntuser-autopsy-moha.png).

**Paso 2 · WRR (segunda herramienta, valor completo).** En *Raw Data → Software → Microsoft → Windows → CurrentVersion → Run*, el valor `Opera Stable` (REG_SZ) es:

`C:\Users\Richard\AppData\Local\Programs\Opera\launcher.exe`

Captura: [`p7-run-opera-wrr-moha.png`](../capturas/p7-run-opera-wrr-moha.png).

**Contexto:** el instalador `OperaSetup.exe` se descargó en `C:\Users\Richard\Downloads` el 2023-02-20 18:40:20 UTC (*Web Downloads*, ver P5). Opera es además el navegador con el que Richard hizo la mayor parte de su navegación personal (P5).

**Respuesta:** el navegador es **Opera**. Está configurado para arrancar automáticamente al iniciar sesión Richard mediante el valor `Opera Stable` de la clave `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` de su usuario, que ejecuta `C:\Users\Richard\AppData\Local\Programs\Opera\launcher.exe`. La clave se modificó por última vez el 20/02/2023 a las 19:40:49 UTC.

## Pregunta 8 · Envío de información de la empresa por correo

[PENDIENTE]
