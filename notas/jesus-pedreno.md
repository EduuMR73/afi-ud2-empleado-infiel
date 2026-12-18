# Notas de trabajo · Jesús Alfonso Pedreño Domínguez · P03

Caso de Autopsy: `AFI-JesusPedreno-P03` · Custodio del grupo: Edu.

Equipo de análisis: sobremesa, Windows 11 Pro (10.0.26300). Horas del equipo de análisis en
**hora peninsular española (CET, UTC+1)** salvo que se indique otra cosa.

## Preparación

### 2026-12-03 · Recepción de la imagen

- ~18:37 · Descargado `traidor.img.zip` con la cuenta de educaand a `E:\tago\ciber\`.
  Tamaño: **18.742.971.982 bytes** (18,7 GB). _(Hora tomada de la fecha de modificación del fichero.)_
- 18:40 – 18:48 · Extraído `traidor.img` (**53.687.091.200 bytes**, 50 GiB) a
  `E:\tago\ciber\traidor.img\traidor.img`.
- Esta descarga es **mía**, no la maestra del custodio (Edu). El grupo ha decidido que cada
  integrante haga el proceso completo; mi copia de trabajo saldrá de esta imagen y sus hashes se
  compararán con los de Alan y con los que calcule Edu sobre la maestra.

### 2026-12-04/05 · Primer intento con Autopsy en máquina virtual (descartado)

- 16:27 (04/12) – 07:13 (05/12) · Ingesta en una VM de VMware Workstation 26.0.1 ("Windows 11 x64",
  2 vCPU, 4 GB RAM), leyendo la imagen desde la carpeta compartida `E:\tago\ciber` del anfitrión.
  Horas sacadas de `vmware.log` (en UTC: 15:27Z → 06:13Z).
- Resultado: tras ~15 h no dio resultados útiles. _(Pendiente: revisar el log de Autopsy de la VM.)_
- **Error de procedimiento:** la imagen abierta fue la única que había, es decir, la que hace de
  maestra, y antes de calcular sus hashes. Autopsy abre las imágenes en solo lectura, así que no
  debería haberla modificado. Confirmado a las 07:47: su SHA-256 coincide con el del 2026-12-01
  y el SHA-1 con el de Alan.
- Decisión: descartar la VM. Con 4 GB de RAM y la imagen leída por la carpeta compartida
  (HGFS, mucho más lenta que un disco local) la ingesta es inviable. Se repite en el anfitrión
  (32 GB de RAM, 24 hilos) con la copia de trabajo en disco local.

### 2026-12-05 · Comprobación y preparación de la evidencia

- 07:20 · Hash SHA-256 del zip con PowerShell 5.1:
  `Get-FileHash .\traidor.img.zip -Algorithm SHA256`
  → `B0F2F1D42FAF049C1587E493012E0CABE2546ABF58463977BF822BD9965593E9` · **coincide** con el
  valor de referencia de la guía. Captura: `capturas/p0-hash-zip-sobremesa.png`.
- 07:26 · Creada la estructura de trabajo:
  - `E:\tago\ciber\AFI-P03\maestra\`: imagen maestra (no se abre nunca)
  - `E:\tago\ciber\AFI-P03\copia\`: copia de trabajo (la única que abre Autopsy)
  - `E:\tago\ciber\AFI-P03\caso\`: caso de Autopsy
  - Repositorio del grupo, separado de la evidencia (con `.gitignore` para `*.img`, `*.zip`).
- 07:26 · Movida la maestra a `E:\tago\ciber\AFI-P03\maestra\traidor.img`. Es un movimiento
  dentro del mismo volumen (solo cambia la entrada de directorio; los datos no se reescriben).
  Tamaño tras mover: 53.687.091.200 bytes; fecha de modificación sin cambios (2026-12-03 18:48:07).
  Espacio libre en E: tras mover: 946 GB.
- ~07:40 – 07:47 · Hashes de la maestra con PowerShell 5.1, los tres en paralelo
  (`Start-Job` + `Get-FileHash`), antes de abrirla en ninguna herramienta del anfitrión.
  Captura: `capturas/p0-hash-maestra.png`.

| Algoritmo | Calculado (maestra) | Alan (correo) | ¿Coincide? |
|---|---|---|---|
| MD5 | `DFDFBA2231E3FA409676B1B7374742`**`8`**`8` | `dfdfba2231e3fa409676b1b7374742`**`0`**`8` | **No**: difiere 1 carácter (penúltimo: `8` / `0`) |
| SHA-1 | `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` | `f476a81089a10f9d5393aa8c2f8bbccdb87f7d3c` | **Sí** |
| SHA-256 | `66D6EE7A…ACE320D9`**`B`** | `66d6ee7a…ace320d9`**`6`** | **No**: difiere 1 carácter (último: `B` / `6`) |

  **Análisis de la discrepancia:**
  - Los hashes criptográficos tienen *efecto avalancha*: si cambia un solo bit de la imagen,
    cambia aproximadamente la mitad de los bits del resumen, es decir, casi todos los caracteres
    hexadecimales. Que un cambio real en los datos altere solo **un** carácter es prácticamente
    imposible.
  - Si la imagen hubiera cambiado, cambiarían **los tres** hashes, y el SHA-1 coincide entero.
  - Los pares que difieren son de caracteres que se confunden al copiar a mano: `8`↔`0` y `B`↔`6`.
  - Mi SHA-256 coincide con el que calculé el 2026-12-01 (`…ACE320D9B`) sobre otra descarga de la misma
    imagen, la del portátil, que después borré (corregido el 08/12: antes decía "sobre esta misma imagen").
  - **Conclusión:** la imagen es íntegra. Las diferencias son errores de transcripción de Alan
    en el MD5 y el SHA-256 de sus notas. Se deja constancia en el registro de custodia y se
    propone pedir a Alan que confirme sus valores originales.

- 07:47 · Maestra marcada como solo lectura (`Set-ItemProperty … IsReadOnly $true`).
- 07:47 – ~07:55 · Copia de trabajo: `Copy-Item` a `E:\tago\ciber\AFI-P03\copia\traidor-jesus.img`
  (53.687.091.200 bytes), marcada como solo lectura.
- ~07:55 – 08:03 · Hashes de la copia, mismo método. Captura: `capturas/p0-hash-copia.png`.
  MD5, SHA-1 y SHA-256 **idénticos a los de la maestra**: la copia es fiel.
- 08:06 · Comparación automática con los de Alan, para no depender de leerlos a ojo
  (`'<calculado>' -eq '<Alan>'`, que en PowerShell no distingue mayúsculas): MD5 `False`,
  SHA-1 `True`, SHA-256 `False`. Captura: `capturas/p0-comparacion-hashes-alan.png`.
- ~08:10 · Instalado Autopsy 4.23.1 (64 bits) en el anfitrión desde `autopsy-4.23.1-64bit.msi`.

## Autopsy

- 08:08 · Versión (Help > About): **Autopsy 4.23.1**, Sleuth Kit 4.15.0, Java 21.0.10.
  Captura: `capturas/p0-autopsy-version.png`.
- ~08:10 · Ajustes de rendimiento (Tools > Options), aplicados tras reiniciar Autopsy:
  - Application > Maximum JVM memory: **16 GB** (la mitad de los 32 GB del anfitrión).
  - Ingest > Number of threads for file ingest: **8**.
  - Motivo: el intento en la VM (4 GB y 2 vCPU) no terminó en 15 h.
- 08:13 · Caso nuevo: `AFI-JesusPedreno-P03`, Single-User, directorio
  `E:\tago\ciber\AFI-P03\caso`, número `ITS-P03`, examinador Jesús Alfonso Pedreño Domínguez.
  Captura: `capturas/p0-autopsy-caso.png`.
- 08:14 · Add Data Source > Disk Image or VM File > `E:\tago\ciber\AFI-P03\copia\traidor-jesus.img`
  (la copia de trabajo, nunca la maestra).
  - Time zone propuesta por Autopsy y aceptada: **(GMT+1:00) Europe/Madrid**.
  - Sector size: Auto Detect.
  - *Ignore orphan files in FAT file systems*: **desmarcado**. Solo afecta a FAT, y marcarlo
    haría que Autopsy no buscara ficheros borrados huérfanos. No se renuncia a evidencia por velocidad.
  - Hashes: los de **Alan tal cual vienen en el correo** (con los dos caracteres erróneos), para
    que el módulo Data Source Integrity haga una segunda comprobación con otra herramienta.
  - Captura: `capturas/p0-autopsy-fuente-hashes.png`.
- 08:19 · Lista de palabras clave `P03-encargo` (Global Keyword Search Settings):
  `Ligueitor`, `Social Query`, `InnovaTech`, `Richard`, `Warner` en **Exact Match**, para no meter
  ruido (p. ej. `Richard` en substring también daría `Richardson`), y `Palomitas` en **Substring
  Match**, porque puede ir pegada a otras palabras en nombres de fichero (`proyectoPalomitas.docx`).
  Solo términos del encargo: nada sobre la vida privada de Richard.
  Captura: `capturas/p0-autopsy-keywords.png`.
- 08:21 – 08:23 · Módulos de ingesta (sobre *All Files, Directories, and Unallocated Space*).
  Capturas: `capturas/p0-autopsy-modulos-jesus-1.png`, `p0-autopsy-modulos-jesus-2.png`,
  `p0-autopsy-central-repo-desmarcado.png`, `p0-autopsy-modulo-keywords.png`.

| Módulo | ¿Activo? | Motivo |
|---|---|---|
| Recent Activity | Sí | P2-P7: cuentas, SO, USB, historial web, programas, documentos recientes |
| Hash Lookup | Sí | MD5 de cada fichero para las fichas de hallazgo (sin bases cargadas) |
| File Type Identification | Sí | Tipo real de cada fichero (vídeos, hojas de cálculo, adjuntos) |
| Extension Mismatch Detector | Sí | Ficheros de la empresa renombrados para disimular |
| Embedded File Extractor | Sí | Contenido de zip/docx/xlsx: ficheros empaquetados antes de enviarlos |
| Picture Analyzer | Sí | EXIF de imágenes (capturas o billetes con fecha) |
| Keyword Search | Sí | Listas `P03-encargo`, Email Addresses, URLs (e IP Addresses). OCR desactivado por tiempo |
| Email Parser | Sí | P8: correos (PST, MBOX, EML) |
| Encryption Detection | Sí | Ficheros cifrados o con contraseña antes de sacarlos |
| Data Source Integrity | Sí | P1: compara con los hashes de Alan introducidos en la fuente |
| Central Repository | **No** | Correlaciona con casos anteriores; no hay ninguno. Venía marcado por defecto y lo desmarqué |
| Interesting Files Identifier | No | Sin reglas propias no aporta |
| PhotoRec Carver | No | Muy lento y con mucho ruido; los borrados de NTFS ya se ven sin él |
| Plaso | No | Puede tardar días; la línea temporal se hace con Timeline y los artefactos |
| Cyber Triage Malware Scanner | **No** | Envía hashes a un servicio externo: incompatible con que la evidencia no salga del equipo |
| Virtual Machine Extractor, Android (aLEAPP), iOS (iLEAPP), DJI Drone, GPX, YARA | No | No aplican a este equipo |

- **08:24:57** · Inicio de la ingesta, según el log del caso
  (`E:\tago\ciber\AFI-P03\caso\AFI-JesusPedreno-P03\Log\autopsy.log.0`: `Starting ingest job 0`).
  - Error corregido: en un primer momento anoté 08:38 de memoria. El log es la fuente fiable, y
    coincide con la hora de los avisos de Hash Lookup (08:24:57).
- 08:24:57 · Dos avisos (icono amarillo) de Hash Lookup: *No known hash set* y *No notable hash set*.
  Es lo esperado: no se cargaron bases de hashes, y el módulo se usa solo para calcular el MD5 de cada
  fichero. Captura: `capturas/p0-autopsy-avisos-hash.png`.
- Errores vistos en el log durante la ingesta (no bloquean): Tika *XML parse error* en algunos
  ficheros, `JLnkParserException` en algún `.lnk` dañado y `CoderMalfunctionError` de Keyword Search en
  ficheros de caché. Esos ficheros concretos pueden quedar sin indexar.
- 13:47 · **La barra lleva horas en 29 %.** Comprobé que **no está colgada**:
  - El proceso `autopsy64.exe` sigue consumiendo CPU: 10:34:14 → 10:35:26 de tiempo de CPU en menos de
    un minuto (más de un núcleo ocupado), con unos 3 GB de memoria.
  - `autopsy.db` se escribió a las 13:39 y Solr (índice de Keyword Search) sigue recibiendo
    actualizaciones (`%APPDATA%\autopsy\var\log\solr\solr.log`, la última a las 13:46 CET; ese log va en UTC).
  - Pero **va mucho más lento**. Actualizaciones de Solr por hora: unas 7.700 a las 09 CET, 2.220 a las
    11, 80 a las 12 y 259 a las 13.
  - Causa: el porcentaje cuenta **ficheros pendientes, no bytes**. Embedded File Extractor está
    descomprimiendo archivos grandes (`Ubuntu.zip`, `Ubuntu1804.zip` y el disco de WSL), y cada fichero
    extraído se **añade a la cola**, así que el total crece y el porcentaje no avanza. Los identificadores de
    objeto del log ya pasan de 1.070.000, y la carpeta `ModuleOutput\EFE` es tan grande que `du` no
    terminó en 2 minutos. Además, Keyword Search tiene que extraer el texto de cada fichero y meterlo en Solr.
- 14:05:23 · Aviso rojo en el área de notificaciones: *Error unpacking php.tar*
  (`Users/Richard/Ubuntu/rootfs/usr/share/doc/apg/php.tar.gz`, "Archive file can't be opened with none of the
  registered formats"). Lo da Embedded File Extractor al no poder abrir un `.tar` de la documentación de un paquete
  de Ubuntu. **Confirma el diagnóstico de la lentitud:** la ingesta está recorriendo el sistema de ficheros de la
  distribución WSL (`C:\Users\Richard\Ubuntu\rootfs`). El fichero no tiene relación con el caso, así que no afecta a
  las conclusiones. A las 14:07 la barra marcaba **31 %**: avanza. Captura: `capturas/p0-autopsy-error-php-tar.png`.
- Fin de la ingesta: 06/12 a las 05:32:37 (ver la entrada "06/12/2026 · Ingesta atascada al 100 %").

## Zona horaria del equipo

- 09:01 · Hive `SYSTEM`, clave `ControlSet001\Control\TimeZoneInformation` (última escritura:
  2023-02-20 18:27:25 UTC). Captura: `capturas/p0-registro-zona-horaria.png`.

| Valor | Dato | Interpretación |
|---|---|---|
| TimeZoneKeyName | Romance Standard Time | Zona de Windows de Bruselas, Copenhague, **Madrid** y París |
| Bias | 0xffffffc4 = −60 | UTC = hora local + Bias → local = **UTC+1** |
| StandardBias / DaylightBias | 0 / −60 | En horario de verano, −60 adicional → **UTC+2** |
| DaylightStart | mes 3, semana 5, domingo, 02:00 | Cambio a verano: último domingo de marzo |
| StandardStart | mes 10, semana 5, domingo, 03:00 | Cambio a invierno: último domingo de octubre |
| DynamicDaylightTimeDisabled | 0 | Cambio de hora automático activo |
| ActiveTimeBias | −60 | En el último apagado regía la hora de invierno (UTC+1) |

- **Conclusión:** el equipo estaba en hora peninsular española: **CET (UTC+1) / CEST (UTC+2)**,
  equivalente a `Europe/Madrid`. Coincide con la zona que propuso Autopsy al añadir la imagen.
- Zona de trabajo del grupo: _pendiente de acordar_ (propuesta: Europe/Madrid indicando el desfase
  en cada dato, porque la P5 pregunta por el "horario de trabajo", que es hora local).
- 08/12 · Eduardo y Sergio proponen **UTC** para el informe del grupo (puesta en común del 07/12). Estas notas
  siguen en CET (UTC+1), como se tomaron: para pasar una hora de estas notas a UTC hay que restar una hora.

## Preguntas

### 1. Integridad

- Hashes de la maestra y de la copia, comparación con los de Alan y explicación de las erratas: ver
  "2026-12-05 · Comprobación y preparación de la evidencia" (Preparación).
- Segunda fuente con otra herramienta (Data Source Integrity, 06/12 05:22:48–05:32:37) y hashes de cierre de la
  copia (06/12, 07:58:53–09:10:33): ver la entrada "06/12/2026 · Ingesta atascada al 100 %".

### 2. Usuario y último inicio de sesión

- 09:16 · Autopsy > *OS Accounts*: 9 cuentas. Captura: `capturas/p2-os-accounts-lista.png`.
  - Única cuenta de persona con nombre: login **richard**, SID
    `S-1-5-21-1553725313-1940681398-2383738127-1001`, Home Directory `C:/Users/Richard`.
    Captura: `capturas/p2-os-account-richard.png`.
  - Resto: cuentas de servicio (`S-1-5-18/19/20`, `S-1-5-80-…`), un SID `…-1000` sin nombre y un SID
    de **otra máquina** o dominio (`S-1-5-21-3933942852-…-1032`), probablemente propietario de ficheros
    traídos de otro equipo. _Pendiente de investigar si sale en algún hallazgo._
  - **Limitación:** Autopsy no muestra el último inicio de sesión, marca la cuenta como "Domain"
    con realm "Unknown" y no lista las cuentas integradas del SAM (Administrador, Invitado…).
    No ha fusionado los datos del SAM con las cuentas. Hay que ir al SAM.
- 09:25 · **Fuente 1: SAM** (`/img_traidor-jesus.img/vol_vol3/Windows/System32/config/SAM`),
  procesado por RegRipper (plugin `samparse`, incluido en Recent Activity). Salida en
  `…\caso\AFI-JesusPedreno-P03\ModuleOutput\RecentActivity\reg_0\SAM-regripper-634872-full.txt`:

| Campo | Richard [RID 1001] |
|---|---|
| Account Created | 2023-02-20 18:33:00 UTC |
| **Last Login Date** | **2023-02-22 13:55:18 UTC** (14:55:18 CET) |
| Login Count | 16 |
| Pwd Reset Date | 2023-02-20 18:33:00 UTC |
| Pwd Fail Date | 2023-02-20 22:54:47 UTC |
| Flags | Password does not expire, **Password not required** |

  Las cuentas integradas (Administrador 500, Invitado 501, DefaultAccount 503, WDAGUtilityAccount 504)
  están deshabilitadas y nunca iniciaron sesión. Richard es el único usuario real.
- ~09:20 · **Cambio de visualización en Autopsy a Europe/Madrid** (Tools > Options > View).
  Decisión: trabajo en hora peninsular (CET/CEST), indicando siempre la zona. Motivo: la P5 pregunta
  por el horario de trabajo, que es hora local, y el equipo estaba en Romance Standard Time.
  Las capturas anteriores a esta hora muestran UTC.
- 09:23 · **Fuente 1 verificada a mano en Autopsy**, hive SAM, visor Application:
  - `SAM\Domains\Account\Users\Names\Richard` existe (clave escrita el 2023-02-20 18:33:00 UTC, la
    creación de la cuenta). Captura: `capturas/p2-sam-names.png`.
  - `SAM\Domains\Account\Users\000003E9` (0x3E9 = RID 1001), valor **F**. Captura: `capturas/p2-sam-richard-F.png`.
    Decodificación manual (enteros little-endian, FILETIME = intervalos de 100 ns desde 1601-01-01 UTC):

| Offset | Bytes | Significado | Valor |
|---|---|---|---|
| 0x08 | `6A 1C 1E 4C C5 46 D9 01` | Último inicio de sesión | 0x01D946C54C1E1C6A → **2023-02-22 13:55:18 UTC (14:55:18 CET)** |
| 0x18 | `EE 52 E6 C2 59 45 D9 01` | Última fijación de contraseña | 2023-02-20 18:33:00 UTC |
| 0x20 | `FF … FF 7F` | Caducidad de la cuenta | Nunca |
| 0x28 | `24 2D 87 54 7E 45 D9 01` | Último fallo de contraseña | 2023-02-20 22:54:47 UTC |
| 0x30 | `E9 03 00 00` | RID | 1001 |
| 0x38 | `14 02` | Flags ACB 0x0214 | 0x0200 no caduca + 0x0010 cuenta normal + 0x0004 sin contraseña obligatoria |
| 0x42 | `10 00` | Número de inicios de sesión | **16** |

    Coincide en todo con la salida de RegRipper. Conversión hecha con
    `date -u -d @$(( 0x<FILETIME> / 10000000 - 11644473600 ))`.
- 09:25 · **Fuente 2: ProfileList** (hive SOFTWARE,
  `Microsoft\Windows NT\CurrentVersion\ProfileList\S-1-5-21-1553725313-1940681398-2383738127-1001`).
  Captura: `capturas/p2-profilelist-richard.png`.
  - ProfileImagePath `C:\Users\Richard`; última escritura de la clave 2023-02-22 21:56:41 UTC.
  - `LocalProfileLoadTimeHigh:Low` = 0x01D946C5:0x4C34C0C5 → **2023-02-22 13:55:18 UTC (14:55:18 CET)**:
    perfil cargado al iniciar sesión, **el mismo segundo que el SAM**.
  - `LocalProfileUnloadTimeHigh:Low` = 0x01D94708:0x8B905789 → **2023-02-22 21:56:41 UTC (22:56:41 CET)**:
    perfil descargado, es decir, cierre de sesión.
- Metadatos del hive SAM (visor en CET): tamaño 65.536 bytes; M 2023-02-22 22:58:05 CET,
  A 2023-02-22 23:00:00 CET, C 2023-02-20 19:26:45 CET, B 2019-12-07 10:03:44 CET. MD5 pendiente.
- **Conclusión P2:** Richard usaba la cuenta local **Richard** (login `richard`, RID 1001, SID
  `S-1-5-21-1553725313-1940681398-2383738127-1001`, perfil `C:\Users\Richard`), sin contraseña
  obligatoria y con 16 inicios de sesión. **Su último inicio de sesión fue el 22/02/2023 a las
  14:55:18 CET** (SAM y ProfileList coinciden al segundo). Cerró sesión a las 22:56:41 CET, y los hives
  SYSTEM, SOFTWARE y SECURITY se escribieron a las 23:00:00 CET (probable apagado).
- Límite: `Last Login Date` del SAM solo se actualiza con inicios de sesión interactivos locales;
  desbloquear la pantalla no lo cambia.
### 3. Nombre del equipo y versión del SO

- 08:55 · **Fuente 1:** Autopsy 4.23.1 > Data Artifacts > *Operating System Information*
  (generado por Recent Activity a partir del hive `SOFTWARE`, con la ingesta aún en curso).
  Captura: `capturas/p3-os-info-autopsy.png`.
  - Name (nombre del equipo): **LADRONERA**
  - Program Name: **Windows 10 Pro Education N**
  - Processor Architecture: AMD64 · Path: `C:\Windows` · Temp: `%SystemRoot%\TEMP`
  - Product ID: `00378-50000-00001-AA619` · Owner (registrado): **Richard**
- Precaución: Windows 11 sigue guardando `ProductName = "Windows 10 …"` en el registro, así que el
  nombre por sí solo no basta: lo que decide es `CurrentBuild` (≥ 22000 = Windows 11).
- 08:59 · **Fuente 2a:** hive `/img_traidor-jesus.img/vol_vol3/Windows/System32/config/SOFTWARE`,
  visor Application de Autopsy, clave `Microsoft\Windows NT\CurrentVersion`
  (última escritura de la clave: 2023-02-22 21:58:20 UTC). Captura: `capturas/p3-registro-currentversion.png`.

| Valor | Dato |
|---|---|
| ProductName | Windows 10 Pro Education N |
| EditionID | ProfessionalEducationN |
| DisplayVersion | **22H2** |
| CurrentBuild / UBR | **19045** / 2604 (0xa2c) → compilación **19045.2604** |
| BuildLabEx | 19041.1.amd64fre.vb_release.191206-1406 |
| InstallDate | 0x63f3bc29 = 1676917801 (epoch Unix) → **2023-02-20 18:30:01 UTC** |
| InstallTime | 133213914018257991 (FILETIME) → misma fecha, 2023-02-20 18:30:01 UTC |
| RegisteredOwner | Richard |
| ProductId | 00378-50000-00001-AA619 (igual que en la fuente 1) |

  Build 19045 < 22000 → es **Windows 10**, no 11. InstallDate convertido con `date -u -d @1676917801`.
- 09:00 · **Fuente 2b:** hive `SYSTEM` (misma carpeta), clave
  `ControlSet001\Control\ComputerName\ComputerName` → `ComputerName = LADRONERA`
  (última escritura de la clave: 2023-02-22 13:53:33 UTC). Captura: `capturas/p3-registro-computername.png`.
- 09:12 · Metadatos del hive `SYSTEM` (pestaña File Metadata). Capturas:
  `capturas/p3-system-metadata-1.png`, `p3-system-metadata-2.png`.
  - Tamaño 11.272.192 bytes · entrada MFT 98107 · MD5 aún sin calcular (Hash Lookup en curso).
  - $SI: B 2019-12-07 09:03:44 UTC · C 2023-02-20 18:26:47 · M y A 2023-02-22 22:00:00 UTC.
  - $FN: las cuatro marcas en 2023-02-20 18:26:47 UTC.
  - Observaciones:
    - La salida de `istat` en la misma pestaña muestra las horas en **CET** (la zona de la fuente
      de datos), mientras que las columnas de Autopsy van en **UTC** (opción de visualización).
      Ejemplo: 23:00:00 CET = 22:00:00 UTC. Hay que indicar la zona siempre.
    - Que la B de $SI (2019) sea anterior a la de $FN (2023-02-20) es normal en ficheros del sistema
      desplegados desde la imagen de instalación de Windows, y encaja con InstallDate
      2023-02-20 18:30 UTC. No es indicio de manipulación.
    - La M del hive (2023-02-22 22:00:00 UTC = 23:00 CET) indica la última vez que Windows lo
      escribió, normalmente al apagar. Es un dato para la línea temporal (¿último uso del equipo?),
      que habrá que contrastar con la P2.
- **Conclusión P3:** el equipo se llama **LADRONERA** y ejecuta **Windows 10 Pro Education N
  versión 22H2 (compilación 19045.2604), 64 bits**, instalado el 2023-02-20 18:30:01 UTC.
  Coinciden las dos fuentes (artefacto de Autopsy y lectura directa del registro).
### 4. USB

- 09:28 · **Fuente 1:** Autopsy > Data Artifacts > *USB Device Attached* (3 resultados, todos del
  hive SYSTEM). Captura: `capturas/p4-usb-autopsy.png`.

| Fecha/hora (CET) | Fabricante | Modelo | Device ID / n.º de serie | Interpretación |
|---|---|---|---|---|
| 2023-02-22 22:58:13 | — | ROOT_HUB30 | `4&240547188&0&0` | Concentrador USB 3.0 del propio equipo. No es una memoria |
| **2023-02-22 01:27:42** | **Kingston Technology** | **DataTraveler 100 G3/G4/SE9 G2/50** | **`002618525C8EF0B0E87D2853`** | **Memoria USB** |
| 2023-02-22 22:58:14 | VirtualBox | USB Tablet | `5&12c8f4c0&0&1` | Ratón/tableta virtual de VirtualBox. No es una memoria |

  - Observación: el "USB Tablet" de VirtualBox indica que el equipo analizado era (o se arrancó como)
    una máquina virtual VirtualBox. No afecta a las preguntas, pero se anota.
  - Ojo: la fecha de esta vista es una sola (última escritura de la clave), no la primera conexión.
    Las fechas exactas hay que sacarlas de USBSTOR.
- 09:33 – 09:35 · **Fuente 2: USBSTOR**, hive `SYSTEM`, visor Application:
  `ControlSet001\Enum\USBSTOR\Disk&Ven_Kingston&Prod_DataTraveler_3.0&Rev_\002618525C8EF0B0E87D2853&0`.
  Capturas: `capturas/p4-usbstor-arbol.png`, `capturas/p4-usbstor.png`.
  - FriendlyName `Kingston DataTraveler 3.0 USB Device`, Service `disk`, ClassGUID de unidad de disco.
    Es una **memoria de almacenamiento masivo**. El número de serie (`002618525C8EF0B0E87D2853`) coincide
    con el de la fuente 1. La "&0" final de la clave la añade Windows; no forma parte del serie.
  - Fechas en `Properties\{83da6326-97a6-4088-9453-a1923f573b29}` (FILETIME little-endian):

| Propiedad | Bytes | Significado | Fecha |
|---|---|---|---|
| 0064 | `80 39 65 49 67 45 D9 01` | Primera instalación | **2023-02-20 21:09:49 CET** (20:09:49 UTC) |
| 0066 | `40 81 30 7A 54 46 D9 01` | Última conexión | **2023-02-22 01:27:42 CET** (00:27:42 UTC) |
| 0067 | _(clave vacía, sin subclave 0000)_ | Última desconexión | **No registrada** |

    Capturas: `capturas/p4-usbstor-0064.png`, `p4-usbstor-0066.png`, `p4-usbstor-0067.png`.
  - **Lo raro de 0067:** la clave existe pero no tiene valor. Su última escritura es
    2023-02-22 00:27:42 UTC, **el mismo instante que la última conexión (0066)**. Al conectar el
    dispositivo, Windows borró el valor de desconexión anterior, y después no llegó a escribir uno
    nuevo. Explicaciones posibles: la memoria seguía conectada cuando se apagó el equipo, o se
    desconectó sin que Windows lo registrara (en una VM de VirtualBox, por ejemplo, al soltar el USB
    desde el anfitrión). **Límite:** con este artefacto no se puede fechar la desconexión.
  - Coincide con RegRipper (`usbstor`): First Install / First Inserted 2023-02-20 20:09:49Z,
    Last Inserted 2023-02-22 00:27:42Z.
- 09:40 · **Fuente 3: MountedDevices**, hive `SYSTEM`, clave raíz `MountedDevices`, valor
  `\DosDevices\E:` (REG_BIN, texto UTF-16LE):
  `_??_USBSTOR#Disk&Ven_Kingston&Prod_DataTraveler_3.0&Rev_#002618525C8EF0B0E87D2853&0#{53f56307-b6bf-11d0-94f2-00a0c91efb8b}`.
  El valor `\??\Volume{6ea50e59-b155-11ed-bd23-080027a836fe}` apunta al mismo dispositivo.
  → El Kingston se montó como **unidad E:**, con GUID de volumen `{6ea50e59-…}`.
  Captura: `capturas/p4-mounteddevices.png`.
- 09:42 · **Fuente 4: MountPoints2** en el `NTUSER.DAT` de Richard
  (`/img_traidor-jesus.img/vol_vol3/Users/Richard/NTUSER.DAT`), clave
  `Software\Microsoft\Windows\CurrentVersion\Explorer\MountPoints2\{6ea50e59-b155-11ed-bd23-080027a836fe}`:
  última escritura **2023-02-22 00:27:42 UTC (01:27:42 CET)**, el mismo segundo que la última conexión
  en USBSTOR. → El volumen del USB se montó **dentro de la sesión del usuario Richard**.
  Captura: `capturas/p4-mountpoints2-richard.png`.
  - Metadatos del `NTUSER.DAT` de Richard (visibles en la misma captura, CET): M 2023-02-22 22:56:41
    (**el mismo segundo que el LocalProfileUnloadTime de ProfileList**, lo que corrobora la P2),
    B 2023-02-20 19:33:01 (creación del perfil, un minuto después de crear la cuenta), tamaño 1.310.720 bytes.
- **Conclusión P4:** sí. Richard conectó una **memoria USB Kingston DataTraveler 3.0, n.º de serie
  `002618525C8EF0B0E87D2853`**, montada como **E:** en su sesión. Primera conexión: **20/02/2023
  21:09:49 CET**; última conexión: **22/02/2023 01:27:42 CET**; la desconexión no quedó registrada.
  Cuatro fuentes coinciden (artefacto de Autopsy, USBSTOR, MountedDevices, MountPoints2). La política de la
  empresa prohíbe conectar memorias USB. Qué ficheros pasaron a E: se investigará con los LNK, Shell
  Bags y Recent Documents.
- 15:45 · **Qué había en el USB: Data Artifacts → Recent Documents (55)**, ordenado por Path. Son los accesos directos
  `.lnk` que Windows crea al abrir ficheros y carpetas (carpeta `Recent` de Richard). Captura:
  `capturas/p4-recent-documents-1.png` (1/2; quedan filas por debajo).

| .lnk | Destino | Date Accessed (CET) |
|---|---|---|
| `Mantemento (E).lnk` | `E:\` | 22/02 01:28:06 |
| `E.lnk` | `E:\` | 22/02 18:04:55 |
| `social-query-model.lnk` | `E:\social-query-2.0\social-query-2.0\social-query-model` | 22/02 01:05:50 |
| `pom.lnk` | `E:\social-query-2.0\social-query-2.0\social-query-view\pom.xml` | 22/02 01:05:50 |
| `social-query-controller.lnk` | `E:\social-query-2.0\social-query-2.0\social-query-controller` | 22/02 01:06:30 |
| `social-query-view.lnk` | `E:\social-query-2.0\social-query-2.0\social-query-view` | 22/02 01:06:37 |
| `pom.xml.lnk` (×4) | `…\social-query-view\pom.xml`, `…\social-query-model\pom.xml`, `…\social-query-controller\pom.xml`, `…\social-query-2.0\pom.xml` | (sin fecha) |
| `social-query-2.0.lnk` (×2) | `E:\social-query-2.0\social-query-2.0`, `E:\social-query-2.0` | (sin fecha) |
| `social-query.lnk` / `social-query.7z.lnk` | **`E:\social-query.7z`** | 22/02 **18:05:58** / (sin fecha) |

  - **El USB tenía el proyecto Social Query**: `E:\social-query-2.0` con sus módulos model, view y controller y sus
    `pom.xml`. Es la misma estructura que los **cuatro `pom.xml`** enviados a Tom (raíz `social-query`, `-model`,
    `-controller` y `-view`).
  - **Encaje temporal:** abre las carpetas y los `pom.xml` del USB entre las 01:05:50 y las 01:06:37, y a las
    **01:06:44** envía "Ahí tienes" con los cuatro `pom.xml`. **Siete segundos después del último acceso.**
  - La etiqueta del volumen E: es **«Mantemento»** (gallego: "mantenimiento"), por `Mantemento (E).lnk`.
  - `E:\social-query.7z` (fichero comprimido) a las 18:05:58, 39 s después de descargar 7-Zip (18:05:19, Web Downloads)
    y 1 min después de abrir `E:\` (18:04:55). Es coherente con comprimir el proyecto en el USB, pero **no se sabe si es
    el "material" de Drive**: el enlace de Drive se envió a las 15:06, antes de instalar 7-Zip. Queda sin probar.
  - **Cabos que revisar antes de darlo por cerrado:**
    1. Qué fecha es exactamente *Date Accessed* en este artefacto. Comprobarlo con File Metadata de un `.lnk` (p. ej.
       `social-query.lnk`), mirando las marcas del propio `.lnk`.
    2. Los accesos a E: de las 01:05–01:06 son **anteriores** a la última conexión registrada (0066 = 01:27:42). Es
       coherente con que el USB ya estuviera conectado, se retirara y se volviera a conectar a las 01:27:42 (0066
       guarda solo la última llegada). Y el acceso de las 18:04–18:05, posterior, con que siguiera conectado (la
       desconexión no quedó registrada: 0067 vacía).
    3. Ver el resto de filas (captura 2/2).
- 15:51 · `social-query.7z.lnk` (la fila sin fecha) → Source File Metadata. Captura:
  `capturas/p4-lnk-jumplist-social-query-7z.png`.
  - Ruta: `…/Users/Richard/AppData/Roaming/Microsoft/Windows/Recent/AutomaticDestinations/556353beba95157c.automaticDestinations-ms/social-query.7z.lnk`.
    Type **Derived**, 334 bytes, MD5 `2f9d59ce8cf4edcd762b0e46b288ee0a`, las cuatro marcas a `0000-00-00`.
  - Es una entrada de una **Jump List** (la lista de recientes de un programa) que Autopsy extrajo del fichero
    `.automaticDestinations-ms`; por eso no tiene fechas propias. Explica las filas de Recent Documents con fecha
    `0000`: salen de Jump Lists. Las que tienen fecha son `.lnk` sueltos de la carpeta Recent.
  - Aporta que un programa de Richard tenía `E:\social-query.7z` entre sus recientes. **No identifico el programa** por
    el AppID `556353beba95157c` sin verificarlo en una fuente fiable.
  - Error mío de instrucción: pedí la metadata de `social-query.lnk` y se seleccionó la fila contigua
    (`social-query.7z.lnk`). Sigue pendiente la metadata del `.lnk` con fecha.
- 15:55 · **`social-query.lnk`** (el `.lnk` con fecha) → Source File Metadata. Capturas:
  `capturas/p4-lnk-social-query-metadata.png`, `capturas/p4-lnk-social-query-istat.png`.
  - `/img_traidor-jesus.img/vol_vol3/Users/Richard/AppData/Roaming/Microsoft/Windows/Recent/social-query.lnk`, 247 bytes,
    entrada MFT 127100, propietario `S-1-5-21-…-1001` (Richard). MD5 `9b3257420fda43a595ec620941bed37b` ·
    SHA-256 `1512bd53c3b89946142b17b2458d7e2719333c84358192e9f554f4e2405f6b00` (copiados de la captura: revisar).
  - $SI (CET): **B 2023-02-22 18:05:58** · M 18:06:55 · A 18:06:55 · C 18:06:55. $FN (nombre corto `SO29CF~1.LNK` y
    largo `social-query.lnk`): B 18:05:58, el resto 18:06:55.
  - **Resuelto el cabo 1:** la *Date Accessed* de Recent Documents (18:05:58) es la **fecha de creación del `.lnk`**, es
    decir, la primera apertura de `E:\social-query.7z`. La M (18:06:55) indica que se volvió a abrir. Las otras
    fechas de la tabla (01:05:50–01:06:37, 01:28:06, 18:04:55) se leen igual: primera apertura de cada destino.
- 15:58 · **Callejón: Analysis Results → Encryption Suspected (17).** Captura: `capturas/p8-encryption-suspected.png`.
  Los 17 son falsos positivos por entropía alta (7,98–7,99), propia de datos comprimidos: `mpenginedb.db` (Windows
  Defender), `LibreOffice_7.5.0_Win_x86-64.msi` y 15 paquetes `.snap` (snapd, lxd, core18) del Ubuntu de WSL.
  **No hay en el disco ningún `.7z`, `.zip` protegido ni otro fichero cifrado** que pueda ser el "material" de Drive.
  Es coherente con que estuviera en el USB (`E:\social-query.7z`) y en Google Drive, que no forman parte de la imagen.
  Límite: el contenido del "material" no se puede comprobar con esta evidencia.
- 15:51 · Recent Documents, resto de filas. Captura: `capturas/p4-recent-documents-2.png`.
  - **No hay más accesos a E:** que los de la captura 1.
  - `C:\Users\Richard\Proyectos\…` (selenium-master, reverb-master, mallet-2.0.8RC3, jpedal_lgpl, jgloss-2.1.1):
    abiertos el 22/02 entre las 00:51:56 y las 00:53:31, unos 12 minutos antes de abrir el proyecto del USB. Por el
    nombre no corresponden a Ligueitor, Social Query ni Palomitas; no consta su relación con el caso.
  - `Sin confirmar 517097.crdownload` en Descargas: descarga sin terminar de un navegador Chromium (Edge u Opera).
    Contenido y fecha desconocidos.
  - `Opera.lnk` → `C:\Users\Richard\AppData\Local\Programs\Opera`, 20/02 19:42:17. Cuadra con la instalación de Opera
    (P7: launcher.exe a las 19:42:09).
- Observación para más adelante (sin investigar todavía): en `C:\Users\Richard` hay `Ubuntu.zip`
  (231.829.509 bytes, creado el 22/02 a las 17:33 CET) y `Ubuntu1804.zip` (356.630.528 bytes, creado el 22/02 a las 02:05 CET).
### 5. Uso personal

- 13:45 · Autopsy > Data Artifacts > **Web Search (80)**, ordenado por *Date Accessed* (horas en CET).
  Fuentes: historial de Opera y Edge (`History`) y de Firefox (`places.sqlite`, *FireFox Analyzer*).
  Capturas: `capturas/p6-web-search-1.png`, `capturas/p6-web-search-2.png`.
- Calendario: el 20/02/2023 fue **lunes**, el 21 martes y el 22 miércoles, todos laborables. El
  enunciado no da el horario de Richard. **Supuesto:** jornada de oficina de lunes a viernes, de 9:00 a
  18:00. Además, la política de la empresa prohíbe usar el equipo para fines personales a cualquier hora.
- Búsquedas relacionadas con lo que pregunta el cliente (fútbol, rock, películas):

| Fecha y hora (CET) | Navegador | Búsqueda | Tema | ¿En horario? |
|---|---|---|---|---|
| 20/02 23:55:59 | Opera (YouTube) | heavy metal classics | Rock | No |
| **21/02 14:13:47** | Opera (Google) | barsa | Fútbol (FC Barcelona) | **Sí** |
| **21/02 14:29:31** | Opera (YouTube) | spider cule | Fútbol (canal de aficionados del Barça) | **Sí** |
| 22/02 00:19:55 | Opera (Google) | elmundo deportivo | Fútbol (diario deportivo) | No |
| 22/02 01:09:14 | Opera (YouTube) | classic rock playlist 60s 70s and 80s and 90s | Rock | No |
| **22/02 15:11:02** | Opera (Google) | youtube (varias entradas) | Acceso a YouTube | **Sí** |
| **22/02 15:11:19** | Opera (YouTube) | rock songs | Rock | **Sí** |
| **22/02 15:11:26** | Opera (YouTube) | rock playlist | Rock | **Sí** |
| **22/02 15:29:30** | Firefox (Google) | trabajo basura español download | Película: *Trabajo basura* es el título en España de *Office Space* (1999) | **Sí** |
| **22/02 15:34:08** | Edge (Bing) | vlc | Reproductor de vídeo, 4 minutos después | **Sí** |

- Lectura provisional: hay búsquedas de fútbol, de rock y de una película **dentro del horario
  supuesto** el 21 y el 22/02, y la secuencia del 22/02 (película a las 15:29 y reproductor VLC a las
  15:34) apunta a descargar una película y verla. **Falta la segunda fuente:** Web History (visitas
  reales), Web Downloads (¿se bajó la película?, ¿VLC?) y ficheros de vídeo o audio en File Types.
- Búsquedas de trabajo (no son uso personal): `stackoverflow java integer equals` y `eclipse download`
  (20/02), propias de un desarrollador.
- Búsquedas que **no** se describen en el informe porque no tienen que ver con el encargo (regla del
  cliente): se omiten aquí también. Quedan pendientes de valorar, por si se relacionan con la P8, dos
  búsquedas: `google drive` (22/02 01:24:08 CET, 3 minutos antes de la última conexión del USB, 01:27:42) y
  `thunderbird` (20/02 20:43:22 CET, cliente de correo). Contexto técnico: `7 zip español 64 bits`
  (22/02 18:05) y `vcxsrv` (22/02 22:30, servidor X para aplicaciones gráficas de Linux), coherentes con
  los `Ubuntu*.zip` y el artefacto *Windows Subsystem For Linux (1)*.

- 13:56 · **Segunda fuente: Web Downloads (154)**, ordenado por *Date Accessed*. Captura: `capturas/p5-web-downloads.png`.
  - `C:\Users\Richard\Downloads\vlc-3.0.18-win64.exe` (videolan.org / unizar.es), **22/02 15:34:19 CET**,
    desde Edge. Confirma que tras buscar `vlc` (15:34:08) **descargó el reproductor de vídeo** 11 s después.
  - Contexto (no es uso personal): OperaSetup.exe (20/02 19:40:20, cuadra con la instalación de Opera de P7),
    LibreOffice (19:43:13), Firefox Installer (19:44:35), Thunderbird Setup 102.8.0 (20:40–20:43, **para la P8**),
    Eclipse (21:23:46), 7-Zip (22/02 18:05:19), VcXsrv (22:37:24) y pulseaudio-1.1.zip (22:44–22:46).
- 13:58 · **Tercera fuente: Web History (496)**, ordenado por *Domain*.
  - **Película.** Firefox (`places.sqlite`), **22/02 15:29:37 CET**:
    `https://www.rebeldemule.org/foro/filmoteca-ficcion/…`, título **"Trabajo basura (Mike Judge, 1999) :
    Filmoteca de ficción"**, con referer en Google: llega desde la búsqueda de las 15:29:30. rebeldemule.org es
    un foro de enlaces de descarga de películas. Entre las 15:39 y las 15:41 hay redirecciones a `hqq.to` y
    `phumpauk.com`, típicas de webs de vídeo en streaming (y anuncios emergentes, como `etoro.com` a las 15:39).
    Captura: `capturas/p5-web-history-rebeldemule.png`.
  - **Fútbol.** Opera, `sport.es`: noticias del Barça, el PSG y la Champions (22/02 00:28) y, sobre todo,
    **22/02 de 17:26:50 a 17:31:28 CET** (portada "SPORT | Noticias del Barça…", lesión de Dembélé, Neymar…),
    dentro del horario supuesto. Además, `mundo deportivo` buscado en Google y la portada de *Mundo Deportivo*
    ("FC Barcelona: Última Hora…") el **20/02 a las 19:43–19:44**. Captura: `capturas/p5-web-history-sport.png`;
    Mundo Deportivo en `capturas/p6-web-history-vueling-2.png`.
  - **Rock.** Las búsquedas de YouTube de Web Search (22/02 15:11) aparecen también en el historial
    (`google.com/search?…q=youtube`, 15:11:02).
- **Conclusión P5 (provisional, a falta de ficheros de vídeo o audio en disco):** sí. Richard usaba el portátil para
  fines personales relacionados con lo que se comenta en el departamento:
  - **Fútbol:** búsquedas `barsa` y `spider cule` el martes 21/02 a las 14:13 y 14:29, y lectura de sport.es el
    miércoles 22/02 de 17:26 a 17:31.
  - **Rock:** YouTube el 22/02 a las 15:11.
  - **Películas:** el miércoles 22/02, búsqueda de *Trabajo basura* a las 15:29:30, visita a la ficha de la
    película en un foro de descargas a las 15:29:37 y descarga de VLC a las 15:34:19.

  Todo en horario laboral, y con más actividad del mismo tipo fuera de él. Fuentes: Web Search, Web History y
  Web Downloads, extraídos de los historiales de tres navegadores distintos.
- Pendiente para cerrar: File Types → Videos/Audio (¿el fichero de la película?), y la ruta, MACB y MD5 de los
  ficheros de historial para las fichas.
- 16:00–16:02 · **File Views → File Types → By Extension.**
  - **Videos (17)** (`capturas/p5-file-types-videos.png`): todos son animaciones de aplicaciones
    (`O365_Dialog_Animation.mp4`, `OneNoteFRE_Welcome.mp4`, `Magic_Select_*.mp4`, `people_*_motionAsset_*.mp4`…); el
    mayor ocupa 3.825.533 bytes. **No hay ningún fichero de película en el disco** (como fichero asignado con extensión de
    vídeo).
  - **Audio (395)** (`capturas/p5-file-types-audio-1.png`; segunda captura, casi repetida, solo en originales): en las
    filas vistas, sonidos del sistema (`ups.wav`, `wallewal.wav`, `SpeechOn.wav`) y pistas cortas
    `music_Neutral_01_*.wma` de una aplicación instalada el 21/02. Ninguna canción. **Revisión parcial** (unas 30 de 395).
    Pendiente: ordenar por tamaño para ver si hay canciones (3–10 MB).
  - 16:05 · Audio ordenado por **Size** descendente (`capturas/p5-file-types-audio-tamano.png`; continuación solo en
    originales): el mayor es `Import_Searching_For_Items.mp4` (3.825.533 bytes, animación de Office). Le siguen
    `Ring05.wav` (1.132.740), `Ring08.wav`, `Alarm05.wav`… (sonidos de Windows, de 2019) y `.ogg` (`Latin.ogg`,
    `Ubuntu.ogg`, `Soul.ogg`…) creados el 22/02 a las 22:20:56, durante la instalación del Ubuntu de WSL. **No hay
    canciones en el disco.** El rock (P5) consta solo por la navegación (YouTube, búsquedas), no por ficheros.
- 16:09–16:11 · **Metadatos de los historiales de Firefox y Edge** (Web History → fila → Source File Metadata).
  - **Firefox** `…/Mozilla/Firefox/Profiles/mt13hmmn.default-release/places.sqlite`: 5.242.880 bytes, MFT 119984,
    propietario Richard. MD5 `069c40b3140718f254b82fd73ac1c07a`. $SI (CET): B 20/02 19:51:56 · M 22/02 22:55:45 ·
    A 22:56:08 · C 22:55:45; $FN: las cuatro el 20/02 19:51:56. Capturas: `p5-firefox-places-metadata.png`,
    `p5-firefox-places-istat.png`.
    - **Nuevo para P5**, en la misma lista: `https://cine24h.net/movie/trabajo-basura/` ("Trabajo Basura (Office Space) –
      CINE24H | PELICULAS", 15:29:41) y `https://new.c.mi.com/th/post/1302967` ("[CUEVANA.HD] **Ver** Trabajo basura (1999)
      Película Co…", 15:29:44): webs para verla en streaming, a los pocos segundos de la ficha de rebeldemule (15:29:37).
      Refuerza la intención de verla y explica por qué no hay fichero, pero no prueba que la viera.
  - **Edge** `…/AppData/Local/Microsoft/Edge/User Data/Default/History`: 229.376 bytes, MFT 101640, propietario Richard.
    MD5 `2b8d1c4bb6ffe1fa4d2fe138e67f3abf`. $SI (CET): B 20/02 19:33:57 · M 22/02 22:55:50 · A 22:56:39 · C 22:55:50;
    $FN: las cuatro el 20/02 19:33:57. Se crea 57 s después de la contraseña de la cuenta (19:33:00) y del perfil (NTUSER
    B 19:33:01): primer inicio de sesión de Richard. Capturas: `p5-edge-history-metadata.png`, `p5-edge-history-istat.png`.
  - Los tres historiales (Opera, Firefox y Edge) se escriben por última vez entre las 22:41 y las 22:56 del 22/02, antes
    de cerrarse el perfil (22:56:41, P2).
  - Hashes copiados de las capturas: revisar al pasarlos al informe.
  - Lectura P5: la película se buscó (15:29:30), se abrió su ficha en un foro de descargas (15:29:37) y se descargó VLC
    (15:34:19), pero **no consta que la película llegara al disco**. Pudo verse en streaming (redirecciones a `hqq.to`
    15:39–15:41), borrarse o no completarse. Hay un `Sin confirmar 517097.crdownload` (descarga de Chromium sin
    terminar), de contenido desconocido. Esto no cambia la conclusión de uso personal en horario laboral (las
    búsquedas y visitas sí están probadas), pero el informe no debe decir que "vio" ni que "descargó" la película.

### 6. Viaje

- 13:45 · En Web Search (mismas capturas) **no aparece ninguna búsqueda de viaje** (destinos,
  billetes, vuelos, trenes, alojamiento).
- 13:57 · **Web History (496)**, ordenado por *Domain*: sí aparece, todo en Opera y en la madrugada del **22/02/2023**.
  Capturas: `capturas/p6-web-history-vueling.png`, `p6-web-history-vueling-2.png`, `p6-web-history-edreams.png`.

| Hora (CET) | URL / título | Qué indica |
|---|---|---|
| 01:32:01 | `vueling.com/es?utm_medium=affiliate…`: "Vueling: vuelos baratos a las principales ciudades europeas" (llega por enlaces de afiliados: `krxd.net`, `kqzyfj.com`, `kdukvh.com`, `soicos.com`) | Entra en la web de una **aerolínea** |
| 01:32:03 / 01:33:43 | `edreams.es/travel/#results/type=R;from=…`: "Ofertas de viajes…" | Compara vuelos en eDreams (`type=R` = ida y vuelta) |
| 01:32:36 | `tickets.vueling.com`: "Challenge Validation" | Control antibots de la web de reservas |
| 01:32:42 | `tickets.vueling.com/ScheduleSelectNew.aspx` | **Selección de vuelos y horarios** |
| 01:36:23 | `tickets.vueling.com/PassengersInformation.aspx` | **Datos de los pasajeros**: ya había elegido vuelo |
| 01:36:33–01:36:38 | `hotel.vueling.com/searchresults.html?…`: "Booking.com: Hoteles en **Las Palmas de Gran Canaria**" | Busca **hotel en Las Palmas de Gran Canaria** |

- Lectura: el 22/02, entre las 01:32 y las 01:37 CET, Richard buscó vuelos en eDreams y en Vueling, eligió un vuelo,
  llegó a la página de datos de los pasajeros y buscó hotel en **Las Palmas de Gran Canaria** desde la propia web
  de Vueling. Destino: **Gran Canaria**. Medio: **avión, con Vueling**.
- 14:11 · **URL completa de eDreams.** Web History → orden por Domain → fila `edreams.es` de las 01:33:43 → pestaña
  inferior *Data Artifacts*. Captura: `capturas/p6-edreams-url.png`.

  `https://www.edreams.es/travel/#results/type=R;from=VGO;to=LPA;dep=2023-03-11;ret=2023-03-18;adults=1;children=0;infants=0;buyPath=HOTTEST_DEALS;internalSearch=true`

| Parámetro | Valor | Significado |
|---|---|---|
| type | R | *Return*: ida y vuelta |
| from | VGO | Aeropuerto de **Vigo** (código IATA) |
| to | LPA | Aeropuerto de **Gran Canaria** (Las Palmas) |
| dep | 2023-03-11 | Ida el **sábado 11/03/2023** |
| ret | 2023-03-18 | Vuelta el **sábado 18/03/2023** |
| adults / children / infants | 1 / 0 / 0 | **Una persona**, viaja solo |

  - Fichero de origen (sección *Source* de la misma pestaña):
    `/img_traidor-jesus.img/vol_vol3/Users/Richard/AppData/Roaming/Opera Software/Opera Stable/History`.
  - La fila de las 01:32:03 (`capturas/p6-edreams-url-afiliado.png`) es la entrada en eDreams por un enlace de
    afiliados (`utm_source=affiliatewindow…utm_term=flights`): sin datos del vuelo, solo muestra cómo llegó.
  - Nota: en esta captura el árbol ya muestra *E-Mail Messages (90)* y *Communication Accounts (52)*. La ingesta sigue
    añadiendo resultados, y la barra está en **32 %**.
- 14:17 · Metadatos del fichero de origen: misma fila → pestaña inferior **Source File Metadata**.
  Capturas: `capturas/p6-opera-history-metadata.png`, `capturas/p6-opera-history-istat.png`.
  - `…/Users/Richard/AppData/Roaming/Opera Software/Opera Stable/History`: SQLite (`application/x-sqlite3`),
    262.144 bytes, entrada MFT 103573, propietario el SID de Richard (`…-1001`).
  - MD5 `b761c8a0804c04cbc45b10cb7186be45` · SHA-256 `88c45210c583fcc148ce26f4224c72cb660454831536c1c619da806326257661`.
    Hash Lookup: *UNKNOWN* (normal, no se cargaron bases de hashes). Hashes copiados a mano de la captura:
    revisar 8/0 y b/6 al pasarlos al informe.
  - $SI (CET): B 2023-02-20 19:42:16 · M 2023-02-22 22:41:19 · C 2023-02-22 22:41:19 · A 2023-02-22 22:55:44.
    $FN: las cuatro en 2023-02-20 19:42:16.
  - Coherencia: el historial se crea 7 s después de `launcher.exe` (19:42:09, P7), es decir, al abrir Opera por
    primera vez tras instalarlo. La última escritura (22:41:19) es anterior al cierre del perfil (22:56:41, P2).
  - Este mismo fichero sostiene H-05b (sport.es), H-06a (viaje) y H-08a (Google Drive).
- Límites: el historial no prueba que **pagara** la reserva (no hay página de confirmación). Llegó a la página de
  datos de los pasajeros de Vueling, que es el paso previo al pago. Pendiente: buscar en el correo (P8) y en Downloads
  una confirmación o una tarjeta de embarque.
- **Conclusión P6 (provisional):** sí. El 22/02/2023 entre las 01:32 y las 01:37 CET, Richard buscó un vuelo de ida
  y vuelta **Vigo → Gran Canaria** para **una persona**, del **11 al 18 de marzo de 2023** (eDreams), avanzó en la web
  de **Vueling** hasta los datos de los pasajeros y buscó **hotel en Las Palmas de Gran Canaria**. Pensaba ir a
  **Gran Canaria en avión**. Que comprara el billete está sin confirmar. Las búsquedas de viaje van **justo después** de la conexión del USB (01:27:42) y del acceso a
  Google Drive (01:24–01:25): todo en la misma sesión de madrugada.
### 7. Navegador al inicio

- 09:46 · **Fuente 1: Run del usuario**, `NTUSER.DAT` de Richard, clave
  `Software\Microsoft\Windows\CurrentVersion\Run` (última escritura 2023-02-20 19:40:49 UTC =
  **20:40:49 CET**). Captura: `capturas/p7-run-ntuser.png`. Tres valores:

| Valor | Dato | ¿Navegador no Microsoft? |
|---|---|---|
| **Opera Stable** | `C:\Users\Richard\AppData\Local\Programs\Opera\launcher.exe` | **Sí: Opera** |
| OneDrive | `"C:\Users\Richard\AppData\Local\Microsoft\OneDrive\OneDrive.exe" /background` | No (Microsoft, no es navegador) |
| MicrosoftEdgeAutoLaunch_E6E0… | `"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --no-startup-window --win-session-start /prefetch:5` | No (Edge es de Microsoft) |

  La ruta completa de Opera, truncada en la captura, sale de la salida de RegRipper (plugin `run`).
- 09:47 · `Explorer\StartupApproved\Run` (mismo NTUSER): **sin valores**. Ninguna entrada de Run
  está desactivada desde el Administrador de tareas, así que Opera **se ejecutaba** al iniciar sesión.
  Captura: `capturas/p7-startupapproved-ntuser.png`.
  - Observación: la clave se escribió por última vez el **2023-02-22 19:53:59 UTC (20:53:59 CET)**.
    Borrar un valor también cambia esa fecha, así que pudo haber una entrada desactivada que se
    volvió a activar o se eliminó ese día. Con el registro actual no se sabe cuál.
- 09:50 · Run del equipo, hive `SOFTWARE`, `Microsoft\Windows\CurrentVersion\Run` (última escritura
  2023-02-20 22:54:35 UTC): `SecurityHealth` (Windows Defender) y `VBoxTray` (VirtualBox Guest
  Additions). **Ningún navegador.** Captura: `capturas/p7-run-software.png`.
- Datos de contexto en RegRipper (NTUSER, plugin `userassist`): `C:\Users\Richard\Downloads\OperaSetup.exe`
  ejecutado 1 vez, y la aplicación Opera (`OperaSoftware.OperaWebBrowser.1676918514`) 30 veces. El
  sufijo 1676918514 es un epoch Unix: 2023-02-20 18:41:54 UTC, la instalación de Opera.
- 09:54 · **Fuente 2: el ejecutable existe.** `/img_traidor-jesus.img/vol_vol3/Users/Richard/AppData/Local/Programs/Opera/launcher.exe`
  (pestaña File Metadata). Capturas: `capturas/p7-opera-launcher.png`, `p7-opera-launcher-istat.png`.
  - Tamaño 2.635.208 bytes · MD5 `5cb367763221dbd12ccebb135df39001` ·
    SHA-256 `2041f38a5e4293dcc077a9b47f0057d7cfb68db5acd4f0788e00df058ba4cca2` · entrada MFT 103536.
  - $SI (CET): B 2023-02-20 19:42:09 · C 2023-02-20 19:42:09 · M 2023-02-15 09:28:43 · A 2023-02-22 22:48:54.
  - $FN: las cuatro en 2023-02-20 19:42:09 CET.
  - Propietario (Security ID) `S-1-5-21-…-1001` = **Richard**: lo instaló su usuario.
  - La M de $SI (15/02) es anterior a la B: es la fecha que trae el fichero del instalador de Opera,
    conservada al copiarlo. Normal, no indica manipulación. La B (instalación) cuadra con UserAssist
    (2023-02-20 18:41:54 UTC = 19:41:54 CET).
- 09:56 · **Fuente 3: se ejecutaba.** Autopsy > Data Artifacts > *Run Programs*, ordenado por Program
  Name: decenas de ejecuciones de `OPERA.EXE` según los Prefetch (`OPERA.EXE-58AB7365.pf`,
  `-58AB7366.pf`, `-58AB7367.pf`, `-58AB736D.pf`…; hay varios porque Opera lanza procesos con distintas
  rutas o argumentos), del 20/02 al 22/02. Captura: `capturas/p7-run-programs-opera.png`.
  - **Encaja con el arranque automático el 22/02:** Opera aparece a las 14:52:53–14:52:54 CET, la clave
    `ComputerName` (que Windows escribe al arrancar) es de las 14:53:33 CET, el inicio de sesión de
    las 14:55:18 CET (P2), y Opera vuelve a ejecutarse a las **14:56:00 CET**, 42 s después de iniciar
    sesión y sin que conste que el usuario lo abriera. Es coherente con un reinicio seguido del
    arranque de Opera desde la clave Run. Es una inferencia, no una prueba directa.
- **Conclusión P7:** sí. Richard tenía configurado **Opera** (navegador de Opera Software, no de
  Microsoft) para abrirse solo al iniciar sesión: valor `Opera Stable` en
  `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` de su NTUSER.DAT →
  `C:\Users\Richard\AppData\Local\Programs\Opera\launcher.exe`, no desactivado en StartupApproved.
  El ejecutable existe, lo instaló su usuario el 20/02/2023 a las 19:42 CET, y los Prefetch muestran que
  se ejecutaba. Las otras entradas de inicio son de Microsoft (Edge, OneDrive) o del sistema (Defender, VirtualBox).
- Al volver al árbol aparecen *E-Mail Messages (86)* y *Communication Accounts (44)*: Email Parser ya
  encontró correo. Se mirará en la P8.
### 8. Correo a terceros

- 13:59 · Observación previa (Web History, Opera; captura `capturas/p8-web-history-google-drive.png`).
  **No es correo**, pero es una vía para sacar información a una cuenta externa:
  - 22/02 01:24:08 CET: búsqueda `google drive`.
  - 01:24:24–01:24:46: inicio de sesión de Google (`signin/identifier`, `signin/challenge/pw`).
  - 01:24:59–01:25:00: entra en `drive.google.com/drive/`.
  - 01:27:42: última conexión del USB (P4).
  - Vuelve a `drive/my-drive` el 22/02 a las 17:26:36 (cierre de sesión `accounts.google.com/Logout` en ese
    mismo segundo) y a pantallas de inicio de sesión a las 21:27:50–21:27:52.
  - Qué cuenta usó y qué subió no se ve en el historial. Habrá que buscarlo en el correo, en
    Communication Accounts y en los ficheros que quedaron (Recent Documents, LNK).
- Thunderbird 102.8.0 se descargó el 20/02 entre las 20:40 y las 20:43 CET (`capturas/p5-web-downloads.png`):
  el cliente de correo en el que, previsiblemente, estarán los 88 correos de E-Mail Messages.
- 14:22 · Autopsy > Data Artifacts > **E-Mail Messages (90)** → cuenta `[Gmail] ([Borradores, Enviados, Importantes, P…])`,
  con las carpetas Borradores (1), **Enviados (11)**, Importantes (3), Papelera (9) y Todos (30), más una cuenta
  `Default`. Path de los mensajes: `/imap.gmail.com/[Gmail]/…`, la caché IMAP de Thunderbird de una cuenta de
  **Gmail**. Carpeta **Enviados**, ordenada por *Date Received*. Captura: `capturas/p8-email-enviados.png`.
  - Remitente de todos: **`proba1.seguridade@gmail.com`**, una cuenta personal externa: no es un dominio de InnovaTech.
  - Destinatarios: `proba2.seguridade@gmail.com` (el saludo lo llama "Tom") y `phy…@gmail.com` ("Phy"; dirección
    tapada por ser de un tercero ajeno al encargo).
    Ninguno es de la empresa.

| Fecha y hora (CET) | Para | Asunto | Inicio del texto |
|---|---|---|---|
| 20/02 20:53:11 | proba2 ("Tom") | Sobre lo que hablamos el o… | "Buenas tardes Tom: Sobre la de l…" (y una copia *multi-part*) |
| 20/02 21:16:49 | proba2 | Re: Sobre lo que hablamos… | *multi-part* |
| 22/02 00:58:55 | proba2 | **Cambios** | "Buenas noches Tom, Creo que p…" |
| 22/02 01:06:44 | proba2 | Re: Cambios | *multi-part* |
| 22/02 01:40:17 | Phy | **Me las piro** | "Opa tío, Parece ser que se viene…" |
| 22/02 15:06:09 | proba2 | **material** | "Hola Tom, Aquí tienes el **enlace**…" |
| 22/02 15:10:23 | proba2 | Re: material | *multi-part* |
| 22/02 15:25:57 | Phy | Me las piro | "Hola Phy: Al final ha estallado la…" |
| 2018-11-22 15:36 / 15:55 | proba1 / proba2 | Mesaxe cifrada e asinada | Sin texto (cifrado); de 2018, fuera del periodo del caso |

  - Lectura provisional: correos desde una cuenta personal a terceros, con asuntos como "Cambios" o "material" y un
    **enlace**. "Cambios" (00:58) y "material" (15:06) van en la misma franja que Google Drive (01:24 y la sesión de
    las 17:26) y el USB (01:27). Hay que leer el cuerpo y los adjuntos de cada uno antes de concluir. Los "Me las
    piro" pueden servir para la P6. Si resultan ser personales, no se describen.
- 14:26 · Con la fila "material" seleccionada, la pestaña inferior **Text → Extracted Text** muestra el texto de un
  correo del 20/02 ("Buenas tardes Tom: Sobre la de la que hablamos…"). **Ojo:** esa pestaña muestra el texto del
  **fichero de origen**, el buzón *Enviados* de Thunderbird, que guarda todos los enviados seguidos (formato mbox), y
  no solo el del mensaje seleccionado. Por eso es tan largo. Para ver un mensaje concreto hay que ir a la pestaña
  **Data Artifacts** (cabeceras y sub-pestañas Text / HTML / Attachments). Captura: `capturas/p8-enviados-mbox-texto-1.png`.
  - Contenido visible (correo a "Tom", firmado "Richard Eduardo Warner", "Enviado desde Correo para Windows 10"):
    Richard pide una subida salarial (las cifras no se transcriben: son un dato personal) y añade que, además,
    **"la operación que acordamos tendría que ser compensada"**. Es una negociación con un tercero
    sobre un puesto y una "operación" acordada. Hay que relacionarlo con el resto antes de concluir.
- Decisión: para no perder texto con capturas parciales, exporto la tabla de Enviados con **Save Table as CSV** a la
  carpeta `Export` del caso (fuera del repositorio). El CSV sirve para transcribir. **La prueba sigue siendo la
  captura**: el enunciado dice que un exportado acompaña, pero no sustituye.
- 14:29–14:30 · Exportadas las tablas de cuatro carpetas a
  `E:\tago\ciber\AFI-P03\caso\AFI-JesusPedreno-P03\Export\`: `[Gmail]_Enviados …csv`, `[Gmail]_Borradores …csv`,
  `[Gmail]_Importantes …csv` y `[Gmail]_Papelera …csv`.
  - **Límite del CSV:** la columna *Message (Plaintext)* sale **cortada** (unos 200 caracteres y "..."), igual que en
    la tabla. Sirve para el asunto exacto y el arranque de cada mensaje, no para el texto completo.
  - Asuntos completos: "**Sobre lo que hablamos el otro día**" (20/02 20:53:11), "Cambios", "material" y "Me las piro".
  - **Enviados, inicio de cada mensaje (transcripción literal del CSV):**
    - **20/02 20:53:11 · a proba2 ("Tom") · "Sobre lo que hablamos el otro día":** "Buenas tardes Tom: Sobre la de la que
      hablamos, […]". Pide una subida salarial (cifras no transcritas) y que "además la [operación que acordamos tendría que ser compensada]" (el final, de la captura del mbox).
    - **22/02 00:58:55 · a Tom · "Cambios":** "Buenas noches Tom, Creo que podemos llegar a un acuerdo. **Quizá te pueda
      enviar una muestra y ya me dices cuánto ofreces.** Pero tiene que ser rápido, el dinero..."
    - **22/02 01:40:17 · a "Phy" · "Me las piro":** "Opa tío, Parece ser que se viene movida gorda. Pero yo soy
      más listo que los cabrones estos y me las piro el primero. Ya sabes cómo funciona esto, los último..."
    - **22/02 15:06:09 · a Tom · "material":** "Hola Tom, Aquí tienes el enlace al material.
      `https://drive.google.com/file/d/1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0/view?usp=share_link` **Está protegido por
      contras**[eña]..."
    - **22/02 15:25:57 · a Phy · "Me las piro":** "Hola Phy: Al final ha estallado la caja de los truenos. **Acabo de ir a
      junto el jefe a decirle que me piraba.** Se me ha puesto a gritar como un energúmeno dura..."
    - Las respuestas (`Re: Sobre lo que hablamos…` 21:16:49, `Re: Cambios` 01:06:44, `Re: material` 15:10:23) salen
      como "This is a multi-part message in MIME format…": el CSV no muestra el texto.
  - **Papelera:** "Alerta de seguridad" de Google, **2023-02-20 20:45:50 CET**: "Se ha concedido el acceso a tu cuenta de
    Google a **Mozilla Thunderbird Email**". Corrobora que la cuenta `proba1.seguridade@gmail.com` se configuró en el
    Thunderbird del portátil 2–5 minutos después de descargarlo (20:40–20:43, Web Downloads).
  - El resto (Importantes, la mayoría de la Papelera y Borradores) son avisos de servicios de 2018 a 2022, sin relación
    con el encargo: **no se describen** (regla del cliente).
- 14:34 · El CSV no basta. Para leer el texto completo extraigo los buzones: clic derecho en un correo → *View Source File
  in Directory* → carpeta
  `/img_traidor-jesus.img/vol_vol3/Users/Richard/AppData/Roaming/Thunderbird/Profiles/tvtlv94f.default-release/ImapMail/imap.gmail.com/[Gmail].sbd/`
  (14 elementos: Borradores, Destacados, Enviados, Importantes, Papelera, Todos y sus `.msf`). Captura: `capturas/p8-thunderbird-buzones.png`.
  - Fichero **`Enviados`** (mbox): 147.483 bytes · M 2023-02-22 15:26:00 · C 15:26:00 · A 15:26:18 · B 2023-02-20 20:53:13
    (CET). MD5 en Autopsy `ad91206948c9ad39e4cbd5c8…`.
  - 14:35–14:36 · *Extract File(s)* de `Enviados` y `Todos` a `…\AFI-JesusPedreno-P03\Export\` (fuera del repositorio).
    Comprobación con `md5sum` (Git Bash) de las copias extraídas: `Enviados` = `ad91206948c9ad39e4cbd5c8c19101a5`, que
    **coincide con el MD5 de Autopsy** (extracción fiel); `Todos` = `0370097a00c34071e6bc95409456a80f` (721.317 bytes).
  - Lectura con Git Bash: `grep` de las cabeceras `Date/From/To/Subject`, y `awk` para quedarme con las partes
    `text/plain`. Los adjuntos van en base64 y se decodifican con `base64 -d`. Python no está instalado. Solo leo los
    mensajes de 2023, del 20 al 22/02. Los anteriores son avisos de servicios sin relación con el caso.

- **Hilo completo con "Tom" (`proba2.seguridade@gmail.com`), del buzón `Todos`.** Horas de la cabecera `Date`, ya en +0100 = CET:

| Fecha y hora (CET) | De → Para | Asunto | Contenido (literal, resumido solo en lo irrelevante) |
|---|---|---|---|
| 20/02 20:53:11 | Richard → Tom | Sobre lo que hablamos el otro día | Pide una subida salarial (cifras no transcritas) y que "además **la operación que acordamos tendría que ser compensada**." |
| 20/02 21:05:16 | **Tom → Richard** | Re: Sobre lo que hablamos… | "Por nuestra parte no hay problema en hacer la subida salarial que nos indicas. Ahora bien, lo de la operación, dependiendo de lo que puedas ofrecernos la compensación podría ser una u otra. […] primero necesitamos saber qué tienes disponible" |
| 20/02 21:16:49 | Richard → Tom | Re: Sobre lo que hablamos… | "Miraré lo que puedo hacer. Pero es que la situación no me gusta ni un pelo y no me acabo de fiar." |
| 22/02 00:58:55 | Richard → Tom | Cambios | "Creo que podemos llegar a un acuerdo. **Quizá te pueda enviar una muestra y ya me dices cuánto ofreces.** Pero tiene que ser rápido, **el dinero en mi cuenta mañana y el contrato listo para firmar. Tengo que irme de esta empresa cuanto antes.**" |
| 22/02 01:01 (citado) | **Tom → Richard** | Re: Cambios | "Sí, tú envía muestra que tendremos todo preparado." |
| **22/02 01:06:44** | Richard → Tom | Re: Cambios | "Ahí tienes." + **4 adjuntos `pom.xml`** (ver abajo) |
| **22/02 15:06:09** | Richard → Tom | material | "Aquí tienes el enlace al material. `https://drive.google.com/file/d/1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0/view?usp=share_link` **Está protegido por contraseña. En cuanto me hayas ingresado el dinero, te la doy.** `bitcoin:bc1qar0srrr7xfkvy5l643lydnw9re59gtzzwf5mdq`" |
| 22/02 15:08:59 | **Tom → Richard** | Re: material | "**Hecho.** Si todo está bien, por favor envía la contraseña." |
| **22/02 15:10:23** | Richard → Tom | Re: material | Envía la **contraseña** del fichero de Drive (no se transcribe) |

- **Adjuntos del "Re: Cambios" (01:06:44), la "muestra".** Cuatro ficheros `pom.xml` (Maven, la configuración de
  proyectos Java), decodificados del base64:
  - `social-query` 2.0, *"SocialQuery – A social search application with query exchange"*, módulos
    `social-query-model`, `-controller`, `-view` e `-inspector-controller`.
  - `social-query-model` (*"The model layer of social query"*).
  - `social-query-controller` (*"The controller layer of social query"*).
  - `social-query-view` (*"SocialQueryViewToolbar – The view layer of social query, as a toolbar"*).
  - **Social Query es uno de los tres proyectos de InnovaTech** que nombra el encargo (Ligueitor, Social Query y Palomitas).
- **Correos a "Phy" (`phy…@gmail.com`)**, relevantes por lo que dicen del caso:
  - 22/02 01:40:17: "me las piro el primero […] **me han hecho una oferta de esas que no se pueden rechazar.** Primero a
    ver si me tomo unas vacaciones a costa del jefe".
  - 22/02 15:25:57: "**Acabo de ir a junto el jefe a decirle que me piraba.** Se me ha puesto a gritar […] durante unos
    10 minutos […] voy a estar unos días desaparecido, y luego **me voy de vacaciones**."

  El resto (lenguaje y opiniones personales) no se reproduce en el informe.
- **Cabeceras `Received`** de los enviados: salen de `[10.0.2.15]`, la IP interna típica de la red NAT de VirtualBox,
  coherente con *VBoxTray* y el *VirtualBox USB Tablet* (P4 y P7). La IP pública es `213.60.97.59`
  (`…dynamic.reverse-mundo-r.com`, operador R, de Galicia). Es coherente con salir desde Vigo (P6), pero solo como indicio.
- **Relación con otros hallazgos:**
  - Bitcoin: las búsquedas `bitcoin wallet` y `bitcoin wallet btc direct` (22/02 01:30 y 14:59, Web Search/History),
    que antes había descartado como privadas, **sí tienen que ver con el caso**: prepara el cobro, y la dirección
    bitcoin aparece en el correo de las 15:06. Paso esas búsquedas a la P8.
  - Google Drive: entra a las 01:24–01:25 y comparte el fichero a las 15:06.
  - El "me piraba" de las 15:25 es la discusión con su responsable que cuenta el encargo, fechada el 22/02 poco antes de las 15:25.
- **Conclusión P8:** sí.
  - Desde una cuenta de Gmail personal (`proba1.seguridade@gmail.com`, configurada en el Thunderbird del portátil el
    20/02 a las 20:45), Richard negoció con un tercero ("Tom", `proba2.seguridade@gmail.com`, que habla en plural:
    "por nuestra parte", y ofrece subida salarial y contrato, o sea, otra empresa) un puesto y una compensación por
    "la operación".
  - Le envió como **muestra** cuatro ficheros de configuración del proyecto **Social Query** (22/02 01:06:44).
  - Le envió después un **enlace de Google Drive a un "material" protegido con contraseña**, a cambio de un pago en
    **bitcoin** (15:06:09).
  - Después de que Tom dijera "Hecho", le dio la **contraseña** (15:10:23).
  - Límites: el correo no prueba **qué contenía** el fichero de Drive, ni que el pago llegara (solo que Tom dijo "Hecho"),
    ni la identidad de Tom ni su empresa. Pendiente: buscar en el disco el fichero que se subió (*Encryption Suspected*,
    Recent Documents, LNK), y si coincide con lo que pasó por el USB.
- 14:45–14:47 · **Capturas de prueba de cada correo** (pestaña inferior Data Artifacts → sub-pestaña Text, o HTML
  cuando el Text sale en MIME crudo). Originales sin modificar en `capturas/originales/`:

| Captura | Correo | Carpeta | Qué prueba |
|---|---|---|---|
| `p8-email-tom-oferta.png` | Re: Sobre lo que hablamos… 20/02 21:16:49 (HTML) | Todos | Tom: "Por nuestra parte no hay problema en hacer la subida salarial…"; Richard: subida salarial y "la operación" (cifras tapadas) |
| `p8-email-cambios.png` | Cambios 22/02 00:58:55 | Enviados | Ofrece "una muestra" a cambio de dinero y contrato |
| `p8-email-muestra.png` | Re: Cambios 22/02 01:06:44 | Enviados | "Ahí tienes", respondiendo al "tú envía muestra" de Tom (01:01) |
| `p8-email-oferta-phy.png` | Me las piro 22/02 01:40:17 | Enviados | "me han hecho una oferta de esas que no se pueden rechazar" |
| `p8-email-material.png` | material 22/02 15:06:09 | Enviados | Enlace de Drive, contraseña tras el pago, dirección bitcoin |
| `p8-email-tom-hecho.png` | Re: material 22/02 15:10:23 (HTML) | Todos | Tom: "Hecho…"; Richard: la contraseña |
| `p8-email-contrasena.png` | Re: material 22/02 15:10:23 | Enviados | Richard envía la contraseña (tapada en la captura) |

  - **Callejón:** en "Re: Cambios", la sub-pestaña **Attachments sale como (0) y no se puede seleccionar**. El Email
    Parser de Autopsy no separó como adjuntos las cuatro partes `text/xml` (`Content-Disposition: attachment;
    filename="pom.xml"`) del mensaje `multipart/mixed`. Los adjuntos **sí están en el buzón**: los leí en la copia
    extraída de `Todos`. Hace falta una captura en Autopsy que los muestre (pendiente: búsqueda por palabra clave
    `social-query`, o la vista Text del fichero `Enviados`).
  - Faltan las capturas del correo a Phy de las 15:25:57 (el aviso al jefe) y de la respuesta de Tom de las 01:01, que
    aparece citada dentro de `p8-email-muestra.png`.
- 15:17 · **Callejón:** Keyword Search (búsqueda libre) de `social-query` → *"No files are in index yet. If Solr keyword
  search indexing was enabled, wait for ingest to complete"*. Durante la ingesta, el índice de Solr no tiene ficheros
  confirmados y la búsqueda libre no funciona. Se repetirá al terminar. Captura: `capturas/p8-keyword-error-indice.png`.
  - Alternativa sin índice: en la copia extraída de `Enviados` (MD5 idéntico al de Autopsy), los cuatro
    `filename="pom.xml"` están en los bytes 108.521, 112.238, 137.831 y 139.826, y la cabecera `Subject: Re: Cambios`
    en el 105.035, de un total de 147.483 bytes (entre el 71 % y el 95 % del fichero). Se buscan en Autopsy con la
    vista **Text → Strings** del fichero `Enviados`, en sus últimas páginas.
- 15:22–15:35 · Vista Strings del buzón:
  - Primer intento erróneo: entré en el nodo `Enviados (2)` del árbol, cuyos hijos son dos `smime.p7m`, los únicos
    adjuntos que separó el Email Parser (firmas de los correos de 2018), y no el buzón. Hay que seleccionar la carpeta
    `[Gmail].sbd` y, en la lista, el **fichero** `Enviados` (147.483 bytes).
  - Strings tiene 10 páginas. En la **7** está el correo "Re: Sobre lo que hablamos…" (byte 99.305), y debajo
    "Cambios" y **"Re: Cambios"**. En ese correo, `Subject:` va después de `Date:` y `User-Agent:`, y su
    `Content-Type` es `multipart/mixed` (lleva adjuntos), frente al `multipart/alternative` de los demás.
  - Captura: `capturas/p8-strings-re-cambios.png`: `Date: Wed, 22 Feb 2023 01:06:44 +0100`, `Subject: Re: Cambios`,
    `From: Richard Eduardo Warner <proba1.seguridade@gmail.com>`, "Hola Tom, Ahí tienes.", y citado "Sí, tú envía
    muestra que tendremos todo preparado." (Tom, 01:01).
  - 15:39 · Siguiendo en la página 7, tras el texto del correo: `--------------vgHCzQj10igZH26clGAm0vbe`,
    `Content-Type: text/xml; charset=UTF-8; name="pom.xml"`, `Content-Disposition: attachment; filename="pom.xml"`,
    `Content-Transfer-Encoding: base64` y el contenido en base64. Captura: `capturas/p8-strings-pom-xml.png`.
    - El separador `vgHCzQj10igZH26clGAm0vbe` es el `boundary` que declara la cabecera de "Re: Cambios", y aparece una
      sola vez como declaración en todo el buzón (`grep -c` = 1). El adjunto pertenece a ese correo.
    - La primera línea en base64 de la captura (`PHByb2plY3QgeG1sbnM9…`) se decodifica como
      `<project xmlns="http://maven.apache.org/POM/4.0.0"`: es un `pom.xml` de Maven. El contenido completo (proyecto
      `social-query`) está decodificado más arriba en estas notas. En Autopsy se verá con la búsqueda de `social-query`
      cuando termine la ingesta.
- 15:42 · Correo "Me las piro" a Phy, 22/02/2023 15:25:57 CET (Enviados → Data Artifacts → Text). Captura:
  `capturas/p8-email-aviso-jefe.png`. "Al final ha estallado la caja de los truenos. Acabo de ir a junto el jefe a
  decirle que me piraba. Se me ha puesto a gritar […] durante unos 10 minutos […] voy a estar unos días desaparecido, y
  luego me voy de vacaciones."
  - Fecha la discusión con su responsable que cuenta el encargo: el **22/02/2023, poco antes de las 15:25 CET**, unos
    15 minutos después de dar a Tom la contraseña (15:10:23). Refuerza la P6: piensa irse de vacaciones.
  - El lenguaje malsonante y las opiniones sobre el jefe no se reproducen en el informe: basta con el hecho.
  - Anotación de las capturas al estilo del grupo (recuadros, etiquetas y franja de pie, como el ejemplo
    `custodia-hashes-maestra-ejemplo.png`). Primer intento: un script propio de PowerShell, que no llegó a ejecutarse
    (el entorno bloqueó `-ExecutionPolicy Bypass`), con los originales en `capturas/originales/`. **Error corregido:**
    la skill del grupo `marcar-capturas` (de Edu) exige los originales **fuera del repositorio**, así que los saqué.
- 15:00 aprox. · **Marcado con la skill del grupo** `marcar-capturas` (`assets/marcar.py` y `assets/lineas.py`, Python + Pillow):
  - Originales sin tocar en `E:\tago\ciber\AFI-P03\capturas-originales\` (fuera del repo), con su **SHA-256 en
    `LEEME-hashes.txt`**: 62 capturas (las 55 que ya estaban en `capturas/` copiadas con `cp -p`, más las 7 de correo).
    La versión marcada sustituye a la del repo con el mismo nombre.
  - Problema del entorno: el Python de la máquina (`C:\Python313`) estaba **incompleto** (faltaba la carpeta `Lib`:
    `No module named 'encodings'`). Lo reparé con `winget install -e --id Python.Python.3.13 --source winget --force`
    (el origen `msstore` falla por certificado) → Python 3.13.17. Pillow 13.0.0 instalado en el site-packages del
    sistema, porque la skill ejecuta `py -I` (modo aislado), que ignora el site del usuario.
  - Coordenadas reales de cada línea de texto, con la lógica de `lineas.py` restringida a una zona (fondo claro de
    Autopsy), y no a ojo. Cada captura marcada se revisa al abrirla (regla 8 de la skill).
  - Hechas las 7 de correo de la P8. Siguen las demás, pregunta por pregunta.
- Hasta las 16:00 aprox. · **Marcadas las 62 capturas** (comprobado: ninguna del repo es ya idéntica a su original).
  Todas revisadas visualmente, y corregidas cuando las etiquetas se pisaban (USBSTOR 0064–0067, valor F del SAM, Run).
  - **Tapado (regla del cliente; el repositorio será público):** búsquedas y visitas privadas sin relación con el encargo:
    Twitter, prensa del corazón, compras y un vídeo de YouTube ajeno al caso, en `p6-web-search-1`,
    `p6-web-history-vueling`, `-vueling-2` y `-edreams`. Se indica en el pie de cada una. Lo relevante (fútbol, rock,
    película, viaje, Drive, bitcoin) no se tapa.
  - Pies verificados contra estas notas. Errores corregidos al revisar: en `p0-hash-maestra` quité "antes de abrirla",
    porque la maestra ya se había abierto en la VM; en las capturas de módulos había puesto minutos exactos que no
    constan en las notas, así que los cambié por el intervalo documentado (08:19–08:24).
  - Las capturas tomadas antes de cambiar la zona de visualización (P3 y la zona horaria) indican en el pie que sus
    horas van en UTC.
- ~~**Lectura provisional P8 (falta el texto completo y las respuestas de Tom):**~~ (sustituida por lo anterior)
  - 20/02: Richard negocia con "Tom" un sueldo y una "operación" que tendría que ser compensada.
  - 22/02 00:58: le ofrece **enviar una muestra** a cambio de dinero.
  - 22/02 01:24–01:25: entra en Google Drive.
  - 22/02 15:06: le manda un **enlace de Google Drive a un "material" protegido con contraseña**.
  - 22/02 15:25: cuenta a otro contacto que acaba de comunicar al jefe que se va, lo que encaja con la discusión del
    enunciado.

  Qué era el "material" y quién es Tom (¿competencia?) sigue sin probar. Pendiente: el texto completo, las respuestas
  recibidas (carpeta **Todos (30)**), los adjuntos (*Has Attachments*) y *Encryption Suspected (11)* (¿el fichero
  protegido?).

## Línea temporal

- 16:15 aprox. · Primer borrador de la línea temporal en `informe.md` (apartado 4), con los datos de estas notas: 46 filas (48 tras añadir BTC Direct y los vídeos de rock el 06/12)
  del 20/02 19:30 al 22/02 23:00, todas en CET, con artefacto, ruta y herramienta. Incluye el apartado de horas que no
  cuadran entre fuentes (USB antes de su "última conexión", significado de la fecha de Recent Documents, SAM frente a
  ProfileList, conversión de UTC). Pendiente: revisarlo, y añadir el resultado de Data Source Integrity y la búsqueda
  de `social-query` cuando termine la ingesta.
- 16:25 aprox. · Redactados en `informe.md` los apartados 1 (objeto y alcance), 2 (evidencia y método) y 3.1–3.8
  (resultados), cada uno con sus fuentes, la referencia a la ficha del anexo y sus límites. Error corregido al
  repasarlo: en 3.1 había escrito que el SHA-256 de Alan difería en "1–2 caracteres"; difiere solo en el último
  (`…d9b` / `…d96`). Pendiente: resumen ejecutivo, conclusiones (apartado 5) y lo que depende del fin de la ingesta.

## 06/12/2026 · Ingesta "atascada" al 100 %

- 00:40 · La barra de ficheros marca **100 %**, pero la ingesta no termina. El panel de progreso muestra dos fases más
  en curso: *Analyzing analysis results* y *Analyzing data artifacts*. La de ficheros sigue con los últimos
  (`System.ServiceModel.dll`).
- 00:41 · Comprobado que **no está colgada**: `autopsy64.exe` pasa de 30:59:29 a 30:59:43 de CPU en unos 6 s (más de dos
  núcleos ocupados), con 6,3 GB de memoria, y Solr recibe actualizaciones en ese mismo minuto (`solr.log`, 23:41 UTC =
  00:41 CET). Decisión: no cerrar Autopsy, porque se perdería lo indexado.
- 00:40 · Hallazgos nuevos en Web History (Opera), al revisar la lista. Captura: `capturas/p5-web-history-youtube-rock.png`.
  - 22/02 **17:31:42** `https://my.btcdirect.eu/es-es/inscribirse` ("Iniciar sesión"): registro en BTC Direct, plataforma
    de compraventa de bitcoin. Suma a P8 (cobro en bitcoin).
  - 22/02 **17:36:39–18:00:45**, vídeos de YouTube: "Foo Fighters - The Pretender" (17:36:39 y 17:36:43), "The Cure -
    Boys Don't Cry" (17:44:59), "No Doubt - Don't Speak" (17:47:52), "u2 - vertigo" (17:53:12), "Evanescence - Going
    Under" (17:56:51), "Rammstein - Engel (Making Of)" (18:00:45). **Rock en horario laboral**: ya no solo búsquedas,
    sino vídeos concretos. Añadido a 3.5, a la línea temporal y a H-05b.

- **05:32:37 · Fin de la ingesta**, según `Log/autopsy.log.0`: "Finished all ingest tasks for ingest job … Ingest job 0
  completed". Empezó el 05/12 a las 08:24:57: **21 h 7 min**. La última fase (tier 1) fue Data Source Integrity.
- 05:22:48–05:32:37 · **Data Source Integrity (P1, segunda fuente)**, en el log: "Total chunks = 1.638.400", "Hash
  calculated from traidor-jesus.img:" MD5 `dfdfba2231e3fa409676b1b737474288`, SHA-1
  `f476a81089a10f9d5393aa8c2f8bbccdb87f7d3c`, SHA-256 `66d6ee7a61ea7a986e8f6bb54b9986f79d95b5a0278bef86678ed42ace320d9b`.
  **Idénticos a los de `Get-FileHash`**: dos herramientas distintas dan los mismos hashes. Frente a los de Alan solo
  coincide el SHA-1 (erratas).
- 05:38 · **Ingest Inbox** (captura `capturas/p1-data-source-integrity.png`): "Data Source Integrity · traidor-jesus.img
  **failed integrity verification** · 2026/12/06 05:32:37". Es lo esperado: el módulo compara con los hashes de Alan
  introducidos tal cual, y el MD5 y el SHA-256 de Alan tienen una errata cada uno. No indica alteración de la imagen.
  - Otros mensajes del inbox: "Error unpacking Ubuntu1804.zip" (05/12 16:36:56, Embedded File Extractor; no se pudo
    descomprimir, ajeno al caso) y "Finished traidor-jesus.img - No errors reported" de Recent Activity (05/12 08:56:57).
- 05:35 · **Keyword Search `social-query`** (Exact Match): **93 resultados**. Captura: `capturas/p8-keyword-social-query.png`.
  - Buzones **`Enviados`** (147.483 bytes) y **`Todos`** (721.317 bytes), con la vista previa `dsi.ir «social-query» 2.0`:
    el `groupId` `jp.ku.dsi.ir`, el `artifactId` `social-query` y la versión `2.0` de los `pom.xml` adjuntos.
    Autopsy (Tika) decodificó los adjuntos en base64 al extraer el texto del mbox. **Es la prueba dentro de Autopsy de que
    la muestra enviada a Tom era Social Query.**
  - **Shell Bags** (`Path: My Computer\E:\social-query-2.0…`, `Computer\E:\social-query-2.0\social-query-2.0…`): segunda
    fuente, independiente de los `.lnk`, de que el proyecto estaba en el USB y se abrió con el Explorador.
  - **Web History** con `file:///E:/social-query-2.0/…` (incluido un `pom.xml`) y `file:///E:/social-query.7z`: ficheros
    del USB abiertos en un navegador.
  - **Jump Lists:** `5f7b5f1e01b83767.automaticDestinations-ms` (`Mantemento\E:\social-query-2.0\…`),
    `28c8b86deab549a1…` y `556353beba95157c…` (`E:\social-query.7z`).
  - También aparecen ficheros de `Windows/servicing` y `WinSxS` (`amd64_microsoft-windows-…`) con `E:\social-query-2.0` en
    su texto; no se han investigado.
  - Añadido a 3.4 y 3.8 del informe y a las fichas H-04d y H-08b. Quitado el pendiente de 3.8.

- 07:10 · **Callejón: el cierre del caso se cuelga.** Case → Close Case a las 05:39; el log se detiene a las 05:39:49
  (cierre de la galería de imágenes). A las 07:10, `autopsy64.exe` suma 1 s de CPU en 15 s y el Solr (`java.exe`, PID
  11912) ninguno: **colgado, no trabajando**. El análisis ya estaba guardado en la base del caso (ingesta terminada a
  las 05:32:37) y la evidencia es de solo lectura. Decisión: forzar el cierre desde el Administrador de tareas (hora:
  _pendiente de anotar_).
- 07:20 aprox. · **Informe reestructurado** con el formato del informe pericial del proyecto anterior del grupo (A2.4
  Drug trafficking): portada, índice, juramento, palabras clave, índice de figuras y tablas, resumen ejecutivo,
  introducción, fuentes, análisis (7.2.1–7.2.8 = las ocho preguntas, 7.3 línea temporal resumida), limitaciones,
  conclusiones y anexos (peritos, sumas de verificación, hallazgos, línea temporal detallada y glosario).
  - Adaptación: el juramento del ejemplo citaba la Ley de Enjuiciamiento **Criminal** (causa penal, encargo de un
    juzgado). Este es un dictamen de parte para una empresa, así que se usa el **art. 335.2 LEC** (juramento o promesa)
    y las causas de **tacha del art. 343 LEC**.
  - Error corregido al repasar: había escrito en Limitaciones que la cuenta estaba "protegida por contraseña" y que no
    había otras cuentas con actividad. No está verificado; de hecho, los flags del SAM (`0x0214`) indican que no exigía
    contraseña. Reescrito con lo que sí consta.

- 05:52:42 · Primer intento de **hashes de cierre** de la copia (`Get-FileHash` en tres `Start-Job`), lanzado mientras el
  cierre de Autopsy seguía colgado, y con una errata al final del comando (`Get-Dat`). A las 07:17 solo aparecía la hora
  de inicio: los tres procesos de los trabajos tenían la CPU detenida (1:06, 1:03 y 0:37, sin cambios entre dos
  muestras), insuficiente para leer 50 GB. Lo di por **trabado**. Decisión: cancelar, cerrar la ventana y repetir con
  Autopsy ya cerrado y el comando corregido.
  - **Error de diagnóstico (corregido a las 07:54):** las dos muestras de CPU se tomaron en el mismo segundo, así que no
    probaban nada. Un hash de un fichero grande pasa casi todo el tiempo esperando al disco, no usando CPU.
- 07:19:12 · Segundo intento, con Autopsy cerrado. A las 07:54 seguía sin resultado. Medido: el disco responde (lectura
  de la copia con `dd`: unos 75 MB/s), no queda ningún proceso de Autopsy ni Java, y los trabajos **avanzan, pero muy
  despacio** (uno pasa de 46 a 47 s de CPU en 28 s). El 05/12, el mismo comando tardó unos 7 minutos. Causa probable:
  los tres `Start-Job` leen el mismo fichero de 50 GB a la vez desde el mismo disco y se pisan entre sí; posible además
  otra actividad de disco (antivirus o indexador sobre la carpeta del caso), **no comprobada**. Propuesta: calcular los
  tres hashes uno detrás de otro (`Get-FileHash` secuencial), con la hora de cada uno.
- 07:58:53 · Tercer intento, **secuencial** (`'MD5','SHA1','SHA256' | % { Get-Date; Get-FileHash … }`). A las 08:20 aún
  sin el MD5. Causa encontrada: **los trabajos del intento de las 07:19 seguían vivos** (PID 15500, 33468 y 32680, CPU
  en aumento) aunque se cerró su ventana, porque `Start-Job` los ejecuta en procesos aparte. Había cuatro lecturas de
  50 GB a la vez sobre el mismo disco.
- 08:22:14 · Terminados con `taskkill /F` los tres procesos viejos (15500, 33468, 32680). Queda solo la ventana del
  cálculo secuencial (PID 21320). Lección: cancelar un `Start-Job` exige `Stop-Job`/`Remove-Job` o terminar sus
  procesos; cerrar la ventana no basta.
- **Hashes de cierre de la copia** (captura `capturas/p0-hash-cierre-copia.png`):

| Algoritmo | Inicio → fin (CET) | Hash | ¿Igual al del 05/12? |
|---|---|---|---|
| MD5 | 07:58:53 → 08:38:40 | `DFDFBA2231E3FA409676B1B737474288` | Sí |
| SHA1 | 08:38:40 → 08:55:33 | `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` | Sí |
| SHA256 | 08:55:33 → 09:10:33 | `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B` | Sí |

  - **La copia de trabajo no ha cambiado durante el análisis.** El MD5 tardó más (≈40 min) porque hasta las 08:22
    compartió el disco con los trabajos viejos; SHA1 y SHA256, ya solos, unos 15–17 minutos cada uno.
  - Para el registro de custodia: cierre de la copia `traidor-jesus.img` el 06/12/2026, 09:10:33, tres hashes iguales.
    Los de la maestra los calcula el custodio (Edu).

## 08/12/2026 · Revisión antes de subir las notas al repositorio del grupo

Hecho en el portátil, sobre la copia de esta carpeta. No se ha vuelto a abrir la evidencia.

- **Dirección de "Phy" tapada.** Aparecía en claro en estas notas (P8) y en nueve capturas de correo: la columna
  *E-Mail To* de los listados, el campo *To* de los dos correos a Phy y el pie de tres capturas
  (`p8-email-enviados.png`, `p8-email-oferta-phy.png`, `p8-email-aviso-jefe.png`, `p8-email-material.png`,
  `p8-email-cambios.png`, `p8-email-muestra.png`, `p8-email-contrasena.png`, `p8-email-tom-hecho.png`,
  `p8-enviados-mbox-texto-1.png`). Phy es un tercero ajeno al encargo, y el repositorio es público. Se tapa con un
  recuadro gris sobre la captura ya marcada y se dice en el pie. Los originales sin marcar no se han tocado (su SHA-256
  sigue en `LEEME-hashes.txt`).
- **Capturas renombradas:** `p0-autopsy-modulos-1.png` y `-2.png` pasan a `p0-autopsy-modulos-jesus-1.png` y `-2.png`,
  porque el PR de Sergio trae capturas con el mismo nombre.
- **Corrección (C1 de la puesta en común): qué significan las 18:05:58 de `social-query.lnk`.** Escribí que el
  `.lnk` se creó a las 18:05:58 y que es la primera apertura de `E:\social-query.7z` desde ese acceso directo. Eso
  sigue siendo cierto, pero en el informe saqué de ahí una conclusión que no se sostiene: que el enlace de Drive
  (15:06) se envió antes de que existiera el `.7z`. La fecha B del `.lnk` es cuándo se creó el acceso directo, no
  cuándo se creó el `.7z`. Un `.lnk` guarda aparte las fechas MACB del fichero de destino, y **yo no las leí**. Según
  las notas de Eduardo (ficha H20 del anexo v2), esas fechas son del 22/02 a las 00:27:21–26 UTC (01:27 CET), y el
  identificador de Drive aparece junto al nombre `social-query.7z` en `pagefile.sys` y en la sesión de Opera. **No lo
  he comprobado sobre mi copia.** Lo que escribí arriba se deja como estaba, porque el error tiene que verse.

## 16/12/2026 · Correcciones tras la revisión del PR

Hecho en el portátil, sobre la rama de mis notas. No se ha vuelto a abrir la evidencia.

- **Contraseña del fichero de Drive:** quitada de las notas y tapada en `p8-email-contrasena.png` y en
  `p8-email-tom-hecho.png` (cuerpo del correo y columna *Message* del listado). El hallazgo es que Richard la envió, no
  cuál era.
- **Cifras del sueldo de Richard:** quitadas de las notas y tapadas en `p8-email-tom-oferta.png`,
  `p8-enviados-mbox-texto-1.png` y `p8-thunderbird-buzones.png`. Son un dato personal y el hallazgo es que pide la subida.
- **Dirección de "Phy":** seguía en claro en `p8-keyword-error-indice.png`, que se me pasó el 08/12. Tapada.
- **El pago no consta.** Las anotaciones de `p8-email-contrasena.png` y `p8-email-tom-hecho.png` decían "confirma el
  pago". Lo único que se ve es que Tom dice "Hecho", así que ahora ponen eso.
- Se tapa con recuadro gris sobre la captura ya marcada y se dice en el pie. Los originales sin marcar no se han tocado.

## Al terminar la ingesta (lista preparada)

1. Anotar la **hora de fin** (aviso de Autopsy o `Log/autopsy.log.0`) y los errores de módulos que queden. Captura prevista: `p0-autopsy-fin-ingesta.png`.
2. **P1, segunda fuente:** Analysis Results → *Data Source Integrity* (o el aviso del módulo). Con los hashes de Alan tal
   cual, debe salir **fallo en MD5 y SHA-256 y acierto en SHA-1**, por las erratas. Captura: `p1-data-source-integrity.png`
   → completar 3.1 del informe y la ficha H-01a.
3. **P8:** Keyword Search → `social-query` (Exact Match) → seleccionar `Enviados` o `Todos` y ver el texto resaltado
   (contenido decodificado de los `pom.xml`). Captura: `p8-keyword-social-query.png` → completar 3.8 y la ficha H-08b.
4. Mirar los **resultados de la lista P03-encargo** (Keyword Hits: Ligueitor, Social Query, InnovaTech, Palomitas…), por
   si aparecen ficheros de otros proyectos. Solo se anota lo que tenga que ver con el encargo.
5. **Cierre de custodia:** volver a calcular los hashes de la copia (y el custodio, los de la maestra) con
   `Get-FileHash` y compararlos con los del principio. Captura: `p0-hash-cierre-copia.png` → registro de custodia.
6. Marcar las capturas nuevas con la skill (original y SHA-256 en `AFI-P03/capturas-originales`).
7. Quitar las marcas de pendiente de `informe.md` (3.1, 3.8 y 5) y repasar el informe entero.
8. Registro de custodia en PDF a partir de la plantilla de los apuntes (no la tengo en esta carpeta) y firmado.

Estado a 08/12: 1, 2, 3 y 5 hechos (entrada del 06/12; la hora de fin sale del log, sin captura aparte). 6 hecho. 8 lo lleva el custodio (Eduardo).

## Callejones sin salida y errores

- 04/12–05/12 · Ingesta en VM (2 vCPU, 4 GB, imagen por carpeta compartida) sin resultado tras
  ~15 h; además se abrió la maestra en vez de una copia de trabajo. Ver "Preparación".
