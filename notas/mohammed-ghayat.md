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

### Diferencias con el procedimiento del enunciado

Se declaran tal como ocurrieron. El custodio las recoge también en el registro de custodia:

1. **Origen de la copia.** No se hizo a partir de la maestra del custodio, sino de mi propia descarga del mismo enlace del cliente (27/11). El zip tiene el mismo tamaño y el mismo SHA-256 que el del custodio.
2. **Solo lectura.** `traidor.img` no se marcó como solo lectura después de descomprimirla.
3. **Hash al descomprimir.** El 27/11 solo se verificó el SHA-256 del zip, no el de la imagen. El primer hash de la imagen es el SHA-256 del 04/12 (≈17:57 UTC); el MD5 y el SHA-1 son del 09/12 (≈12:55 UTC).
4. **Caso de prueba en Autopsy.** El 04/12, antes de tener el enunciado del P03, cargué la imagen en un caso de prueba de Autopsy que después borré. El SHA-256 de ese día se calculó **antes** de abrir ese caso de prueba. El caso del proyecto, `AFI-MohammedGhayat-P03`, se creó el 09/12 a las 18:28 UTC, después de calcular los tres hashes.
   *Aclaración (16/12):* según recuerdo, el 04/12 calculé el SHA-256 de `traidor.img` antes de abrir la imagen en el caso de prueba, pero **de ese cálculo no hay captura**. La única captura de ese día, `p1-copia-sha256-moha.png` (17:57 UTC), es posterior a abrir el caso de prueba: justo antes del hash, el `Remove-Item` de la carpeta del caso falla porque `autopsy.db` está en uso, y detrás se ve Autopsy abierto. Por tanto, el primer hash de mi copia **con prueba** es posterior a abrirla en Autopsy.

**Efecto sobre la evidencia: ninguno.** Los tres hashes de mi copia coinciden con los de la maestra y no cambiaron hasta el cierre (ver «Cierre de la custodia de mi copia»), así que la copia es idéntica bit a bit a la maestra. Lo que se pierde con estas diferencias es trazabilidad (no hay hash de la imagen entre el 27/11 y el 04/12), no integridad.

### Comprobación con los hashes de Alan

| Algoritmo | Facilitado por Alan | Calculado sobre mi copia | Resultado |
|---|---|---|---|
| MD5 | `dfdfba2231e3fa409676b1b737474208` | `DFDFBA2231E3FA409676B1B737474288` | Difiere en el penúltimo carácter |
| SHA-1 | `f476a81089a10f9d5393aa8c2f8bbccdb87f7d3c` | `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` | **Coincide** |
| SHA-256 | `66d6ee7a61ea7a986e8f6bb54b9986f79d95b5a0278bef86678ed42ace320d96` | `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B` | Difiere en el último carácter |

**Conclusión.** El SHA-1 coincide entero. Si la imagen hubiera cambiado aunque fuera en un bit, los tres hashes serían completamente distintos, no habría un solo carácter cambiado en dos de ellos. Las diferencias del MD5 y del SHA-256 se atribuyen a **errores de transcripción** en el correo de Alan, y la copia se considera **íntegra**. **Comparación con la maestra:** los tres hashes de mi copia coinciden carácter a carácter con los de la imagen maestra que calculó el custodio, Eduardo Moreno, el 04/12 con `Get-FileHash` (MD5 `DFDFBA2231E3FA409676B1B737474288`, SHA-1 `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C`, SHA-256 `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B`). El custodio lo comprobó y lo registró el 10/12. Mi copia es idéntica bit a bit a la maestra.

Capturas: [`p1-copia-md5-sha1-moha.png`](../capturas/p1-copia-md5-sha1-moha.png) y [`p1-copia-sha256-moha.png`](../capturas/p1-copia-sha256-moha.png).

### Cierre de la custodia de mi copia

**Cierre definitivo: 2026-12-16 09:07 UTC** (hora a la que terminó el cálculo; reloj de la VM en la captura, 10:07 hora local del 16/12/2026). Se hizo después de terminar todo el trabajo con el caso, con Autopsy cerrado. Comando, en una sola ejecución y en Windows PowerShell 5.1:

`"MD5","SHA1","SHA256" | ForEach-Object { Get-FileHash E:\caso\traidor\traidor.img -Algorithm $_ } | Format-List Algorithm, Hash`

| Algoritmo | Al empezar | Cierre definitivo (16/12) | Resultado |
|---|---|---|---|
| MD5 | `DFDFBA2231E3FA409676B1B737474288` | `DFDFBA2231E3FA409676B1B737474288` | Coincide |
| SHA-1 | `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` | `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` | Coincide |
| SHA-256 | `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B` | `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B` | Coincide |

Los tres hashes coinciden con los del principio, con los de la maestra y con los del cierre anterior. El análisis no ha modificado la copia de trabajo. La captura muestra a la vez la ruta, los tres hashes y el reloj. Captura: [`p1-cierre-hashes-copia-definitivo-moha.png`](../capturas/p1-cierre-hashes-copia-definitivo-moha.png).

**Cierre anterior: 2026-12-11 16:27 UTC** (reloj de la VM en la captura, 17:27 hora local), con el mismo comando y los mismos tres hashes. **No cubre todo el trabajo**: el 14/12, entre las 18:12 y las 18:53 UTC, volví a abrir el caso de Autopsy sobre la imagen (`Select`, `ComputerName`, *Web History*, `LastVisitedPidlMRU` y carpeta Enviados). Por eso se repitió el cálculo el 16/12, y el cierre válido es el definitivo. Captura: [`p1-cierre-hashes-copia-moha.png`](../capturas/p1-cierre-hashes-copia-moha.png).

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

**Horas de trabajo (UTC):** 10/12 07:53–07:54: `TimeZoneKeyName`, `Bias` y `ActiveTimeBias` en WRR (hive SYSTEM exportada).

**Artefacto:** `SYSTEM\ControlSet001\Control\TimeZoneInformation`, en la colmena `SYSTEM` exportada con Autopsy desde `vol3/Windows/System32/config/SYSTEM` y abierta con WRR64 3.1.3.0 (*Raw Data*). 2026-12-10 ≈07:54 UTC.

| Valor | Dato | Significado |
|---|---|---|
| `TimeZoneKeyName` | Romance Standard Time | Zona de Madrid, París y Bruselas |
| `Bias` | 4294967236 = `0xFFFFFFC4` = −60 | UTC+1 en horario de invierno (Windows guarda los minutos que hay que sumar a la hora local para obtener UTC) |
| `ActiveTimeBias` | `0xFFFFFFC4` = −60 | En el último apagado el equipo estaba en horario de invierno (UTC+1) |

**Decisión del grupo:** todas las horas se dan en **UTC**.

Capturas: [`p0-zona-horaria-keyname-moha.png`](../capturas/p0-zona-horaria-keyname-moha.png), [`p0-zona-horaria-bias-moha.png`](../capturas/p0-zona-horaria-bias-moha.png) y [`p0-zona-horaria-activetimebias-moha.png`](../capturas/p0-zona-horaria-activetimebias-moha.png).

---

> **Horas de cada paso.** Las horas de trabajo de cada pregunta están en UTC. Salen del reloj de Windows de la VM de análisis, que se ve en cada captura y está en hora local (UTC+1). Por eso se resta una hora.

## Pregunta 1 · ¿Es íntegra la imagen?

Sí. Ver la comprobación del apartado 1: el SHA-1 coincide con el de Alan, y las diferencias del MD5 y del SHA-256 son de un solo carácter, compatibles con errores al copiarlos en el correo.

## Pregunta 2 · Usuario de Richard y último inicio de sesión

**Horas de trabajo (UTC):** 10/12 08:36 tabla de *OS Accounts* · 08:38 detalle de la cuenta `richard` · 08:44 SAM exportada y abierta en WRR · 08:45 Machine SID · 08:47 ficha de Richard en WRR · 08:57 clave `000003E9` en el visor de registro de Autopsy.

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

**Horas de trabajo (UTC):** 10/12 05:49 primera vista de *Operating System Information* · 08:08 `ComputerName` en WRR (SYSTEM) · 08:20 *Operating System Information* (captura definitiva) · 08:32 `CurrentVersion` en el visor de Autopsy · 08:34 `DisplayVersion`. 14/12 18:26 `Select` y 18:40 `ComputerName` en el visor de Autopsy.

**Nombre del equipo:** **`LADRONERA`**.
- Artefacto: `SYSTEM\ControlSet001\Control\ComputerName\ComputerName` → valor `ComputerName` (REG_SZ). WRR64 3.1.3.0, 2026-12-10 ≈08:08 UTC.
- **Con el caso de Autopsy visible** (visor de registro sobre `vol3/Windows/System32/config/SYSTEM`, 14/12 18:40 UTC): el valor `ComputerName` (REG_SZ) es `LADRONERA`. La clave `ComputerName\ComputerName` se modificó por última vez el **2023-02-22 13:53:33 GMT+00:00**, dos minutos antes del último inicio de sesión de Richard (13:55:18, P2). Es decir, el nombre se fijó en ese reinicio. Según el anexo del grupo (H04, Eduardo), el nombre anterior era `DESKTOP-DSPL6QV`; no lo he comprobado en mi copia. Captura: [`p3-computername-autopsy-moha.png`](../capturas/p3-computername-autopsy-moha.png).
- **Conjunto de control en uso** (`SYSTEM\Select`, 14/12 18:26 UTC): `Current` = 1, `Default` = 1, `LastKnownGood` = 1 y `Failed` = 0. El conjunto en uso era `ControlSet001`, así que las lecturas de `ControlSet001` de estas notas (zona horaria, USBSTOR y nombre del equipo) son las vigentes. Captura: [`p3-select-current-moha.png`](../capturas/p3-select-current-moha.png).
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

**Horas de trabajo (UTC):** 10/12 09:04 *USB Device Attached* · 09:07 columna *Device ID* · 09:12 USBSTOR `0064` en WRR · 09:13 `0066` · 09:15 `0067`.

**Artefactos:** *USB Device Attached* de Autopsy (módulo Recent Activity) y hive `SYSTEM`, clave `ControlSet001\Enum\USBSTOR`.
**Herramientas:** Autopsy 4.23.1 y MiTeC Windows Registry Recovery 3.1.3.0.

**Paso 1 · Autopsy, USB Device Attached.** Aparecen 3 dispositivos:

| Fecha (UTC) | Fabricante | Modelo | Device ID | Qué es |
|---|---|---|---|---|
| 2023-02-22 00:27:42 | Kingston Technology | DataTraveler 100 G3/G4/SE9 G2/50 | `002618525C8EF0B0E87D2853` | **Memoria USB** |
| 2023-02-22 21:58:13 | (vacío) | ROOT_HUB30 | `4&24054718&0&0` | Concentrador USB 3.0 interno |
| 2023-02-22 21:58:14 | VirtualBox | USB Tablet | `5&12c8f4c0&0&1` | Ratón virtual de VirtualBox |

Solo el Kingston es una memoria USB. Su Device ID es el número de serie real del dispositivo (si Windows lo generase, el segundo carácter sería `&`). El modelo que muestra Autopsy («DataTraveler 100 G3/G4/SE9 G2/50») no sale de la imagen: Autopsy lo traduce a partir del identificador de fabricante y producto (VID/PID) con su propia base de datos. El nombre que el dispositivo dio a Windows es el de USBSTOR, «DataTraveler_3.0» (paso 2). Los dos se refieren al mismo pendrive, porque tienen el mismo número de serie.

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

**Paso 3 · Mismos datos con el caso de Autopsy visible, y letra y usuario** (visor de registro de Autopsy, pestaña *Application*). Horas de trabajo: 11/12 15:05–15:18 UTC.

- **USBSTOR en Autopsy** (`SYSTEM`): la subclave `0066` del Kingston tiene el valor `40 81 30 7A 54 46 D9 01`, el mismo que en WRR (2023-02-22 00:27:42 UTC). La *Modification Time* de la subclave es también **2023-02-22 00:27:42 GMT+00:00**. Captura: [`p4-usbstor-0066-autopsy-moha.png`](../capturas/p4-usbstor-0066-autopsy-moha.png).
- **Letra de unidad** (`SYSTEM\MountedDevices`): los valores `\DosDevices\E:` y `\??\Volume{6ea50e59-b155-11ed-bd23-080027a836fe}` tienen los mismos datos. Leídos en UTF-16, son `_??_USBSTOR#Disk&Ven_Kingston&Prod_DataTraveler_3.0&Rev_…` seguido del número de serie `002618525C8EF0B…`. Es decir, el Kingston se montaba como **E:**, con el volumen `{6ea50e59-…}`. Capturas: [`p4-mounteddevices-e-moha.png`](../capturas/p4-mounteddevices-e-moha.png) y [`p4-mounteddevices-volume-guid-moha.png`](../capturas/p4-mounteddevices-volume-guid-moha.png).
- **Usuario que lo montó** (`Users/Richard/NTUSER.DAT`, `Software\Microsoft\Windows\CurrentVersion\Explorer\MountPoints2\{6ea50e59-b155-11ed-bd23-080027a836fe}`): *Modification Time* **2023-02-22 00:27:42 GMT+00:00**. El volumen del Kingston se montó en la **sesión de Richard**, y la última vez coincide al segundo con la última conexión. Captura: [`p4-mountpoints2-ntuser-moha.png`](../capturas/p4-mountpoints2-ntuser-moha.png).

Con esto, la última conexión consta en tres artefactos distintos: *USB Device Attached*, USBSTOR `0066` y `MountPoints2` de Richard.

**Respuesta:** se conectó **una sola memoria USB**, una **Kingston DataTraveler** (número de serie `002618525C8EF0B0E87D2853`). Se conectó por primera vez el **20/02/2023 a las 20:09:49 UTC** y por última vez el **22/02/2023 a las 00:27:42 UTC**, montada como **E:** en la sesión de Richard. No hay registrada ninguna desconexión en USBSTOR.

## Pregunta 5 · Uso personal en horario de trabajo

**Horas de trabajo (UTC):** 10/12 09:20–09:22 *Web Search* · 09:27 *Web Downloads* (VLC) · 09:34–09:36 *Web History* (cine24h.net, hqq.to, VLC) · 11:51–11:57 decisión sobre el horario laboral (el enunciado no lo da) · 12:34 caché de Opera (`f_000170`, `f_000176`). 14/12 18:45–18:53 bloques completos del martes y del miércoles en *Web History*; se adopta el criterio de horario del anexo del grupo.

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

Es decir, Richard buscó la película, abrió su ficha en la web de streaming `cine24h.net` y pasó por su reproductor (`hqq.to/out.php`), que redirige a publicidad. En *Web Downloads* no aparece ningún archivo de vídeo ni `.torrent`, así que no consta que la descargara. **Tampoco consta que llegara a verla:** el historial registra visitas, no reproducciones.

Capturas: [`p5-historial-trabajo-basura-moha.png`](../capturas/p5-historial-trabajo-basura-moha.png), [`p5-historial-vlc-moha.png`](../capturas/p5-historial-vlc-moha.png), [`p5-descarga-vlc-moha.png`](../capturas/p5-descarga-vlc-moha.png) y [`p5-hqq-cine24h-moha.png`](../capturas/p5-hqq-cine24h-moha.png).

**Paso 3 · Bloques de navegación completos (*Web History*, columnas *Date Accessed*, *Title* y *Program Name*).** Horas de trabajo: 14/12 18:45–18:53 UTC.

*Fútbol, martes 21/02, todo en **Opera**:*

| UTC (local) | Visita (título de la página) |
|---|---|
| 13:11:19 (14:11) | YouTube: «ENTRENANDO con PORCINOS FC…» (fútbol 7, Kings League) |
| 13:13:47 | Google: búsqueda «barsa» |
| 13:13:57 | Marca: «FC Barcelona: Llegó el momento de tirar de la manta» |
| 13:16:20–13:26:43 | Sport: portada y noticias del Barça |
| 13:29:31–13:29:40 | YouTube: búsqueda «spider cule» y canal SpiderCule |
| 13:29:54 → **17:51:57** (14:29 → **18:51**) | Lista de vídeos del Barça (entrevistas, «Atlético de Madrid 0 Barça 1», «¿Griezmann al Barça?»…), con una visita cada 20–50 min |

Capturas: [`p5-historial-futbol-martes-1-moha.png`](../capturas/p5-historial-futbol-martes-1-moha.png), [`p5-historial-futbol-martes-2-moha.png`](../capturas/p5-historial-futbol-martes-2-moha.png), [`p5-historial-futbol-martes-titulos-1-moha.png`](../capturas/p5-historial-futbol-martes-titulos-1-moha.png) y [`p5-historial-futbol-martes-titulos-2-moha.png`](../capturas/p5-historial-futbol-martes-titulos-2-moha.png).

*Rock, miércoles 22/02, todo en **Opera**:* empieza a las **14:11:02** UTC (15:11 local) con la búsqueda «youtube» y sigue con listas de rock en YouTube hasta las **17:00:45** UTC (18:00 local): The Cure, No Doubt, U2, Evanescence y, la última, Rammstein. Capturas: [`p5-historial-rock-miercoles-inicio-moha.png`](../capturas/p5-historial-rock-miercoles-inicio-moha.png), [`p5-historial-rock-miercoles-inicio-navegador-moha.png`](../capturas/p5-historial-rock-miercoles-inicio-navegador-moha.png), [`p5-historial-rock-miercoles-fin-moha.png`](../capturas/p5-historial-rock-miercoles-fin-moha.png) y [`p5-historial-rock-miercoles-fin-navegador-moha.png`](../capturas/p5-historial-rock-miercoles-fin-navegador-moha.png).

El historial registra **visitas**, no si los vídeos se vieron o escucharon enteros.

**Paso 4 · Caché de Opera (segunda fuente para el fútbol).** En `Users/Richard/AppData/Local/Opera Software/Opera Stable/Cache/Cache_Data` (archivos marcados por el módulo de EXIF de Autopsy), `f_000170` y `f_000176` son imágenes de noticias deportivas (un comunicado oficial del Sevilla FC y una foto de motociclismo). Se guardaron el mar 21/02 a las 13:14:10 y 13:14:16 UTC, 23 segundos después de la búsqueda «barsa» (13:13:47). Esto confirma que Richard llegó a abrir páginas de prensa deportiva y no se quedó en la búsqueda.

Capturas: [`p5-cache-opera-f000170-moha.png`](../capturas/p5-cache-opera-f000170-moha.png) y [`p5-cache-opera-f000176-moha.png`](../capturas/p5-cache-opera-f000176-moha.png).

**Observación:** entre las 14:31 y las 14:37 UTC del 22/02 también navegó por `amazon.es` buscando discos duros de 10 TB y SSD NVMe de 4 TB. No es ninguno de los tres temas de la pregunta; se anota por si es relevante para la P8.

**Criterio de horario laboral (acordado con el anexo del grupo).** El enunciado no da el horario de Richard. Se evalúan dos jornadas habituales de lunes a viernes, en hora local: **intensiva de 08:00 a 15:00** y **partida de 09:00 a 18:00 con comida de 14:00 a 15:00**. Si InnovaTech aporta el horario real, solo hay que reclasificar esta tabla.

| Hora local | Actividad | Jornada intensiva (08–15) | Jornada partida (09–18, comida 14–15) |
|---|---|---|---|
| lun 20/02 19:43 y 23:55 | Mundo Deportivo; heavy metal en YouTube | Fuera | Fuera |
| mar 21/02 14:11–18:51 | Fútbol: Marca, Sport y vídeos del Barça (casi 5 h) | **Dentro de 14:11 a 15:00** | Comida de 14:11 a 15:00; **dentro de 15:00 a 18:00**; fuera después |
| mié 22/02 00:19 y 01:09 | El Mundo Deportivo; rock clásico | Fuera | Fuera |
| mié 22/02 15:11–18:00 | Rock en YouTube (casi 3 h) | Fuera | **Dentro** |
| mié 22/02 15:29–15:41 | Búsqueda de la película, ficha en cine24h.net, VLC | Fuera | **Dentro** |

**Matiz:** a las 15:25:57 hora local del miércoles (14:25:57 UTC), Richard escribe que acaba de decirle al jefe que se va (P6). Casi todo el rock y la película son posteriores, y no consta si después de eso seguía trabajando. El dato más sólido de uso personal en horario de trabajo es el del **martes por la tarde**.

**Respuesta:** **Richard usó el portátil de la empresa para fines personales** en los tres temas: **fútbol** (prensa deportiva y vídeos del Barça), **rock** (listas de rock y heavy metal en YouTube) y **películas** (buscó *Trabajo basura* para descargarla o verla en línea, abrió su ficha en `cine24h.net` e instaló VLC; no consta que la viera). Toda la navegación personal se hizo con **Opera**, salvo la película, que buscó con Firefox (y VLC con Edge). Como no se dispone de su horario, no se puede afirmar con certeza que fuera en horario de trabajo. Pero con cualquiera de las dos jornadas habituales, **el martes 21/02 dedicó entre 49 min y 3 h de horario laboral al fútbol**. Con jornada partida, el miércoles 22/02 también dedicó al rock y a la película casi toda la tarde, en su mayoría después de anunciar que se iba.

## Pregunta 6 · Planes de viaje

**Horas de trabajo (UTC):** 10/12 12:23 *Web Search* sin resultados de viaje · 12:24 *Web Bookmarks* (solo los de serie) · 12:25–12:26 *Web Form Autofill* y *Recent Documents* (nada de viaje) · 12:32–12:34 *EXIF Metadata* y caché (nada de viaje) · 12:46 se lanza el Email Parser · 17:42 ingesta terminada. 11/12 10:12–10:15 *Web History* de Vueling, eDreams y Booking y URL completa de eDreams · 10:21 buzón `Todos` · 10:26–10:32 correos «Me las piro».

**Artefactos:**
- Historial de Opera: `Users/Richard/AppData/Roaming/Opera Software/Opera Stable/History`.
- Buzón de Gmail de Richard en Thunderbird (cuenta `proba1.seguridade@gmail.com`, carpeta `[Gmail]/Todos`).

**Herramienta:** Autopsy 4.23.1: *Web History* (módulo Recent Activity) y *E-Mail Messages*. Para los correos se lanzó después el módulo **Email Parser**, que no estaba en la ingesta inicial (*Run Ingest Modules* solo con Email Parser; terminado el 10/12/2026 por la tarde). Tras la ingesta aparecen *E-Mail Messages (98)* y *Communication Accounts*.

Captura: [`p0-email-parser-moha.png`](../capturas/p0-email-parser-moha.png).

**Paso 1 · Navegación en Opera, mié 22/02/2023 (UTC):**

| Hora UTC | Página |
|---|---|
| 00:30:19 | `btcdirect.eu` (compra de criptomonedas; viene de la búsqueda «bitcoin wallet btc direct») |
| 00:32:01 | `vueling.com`, «vuelos baratos» |
| 00:32:03 | `edreams.es` |
| 00:32:38 | `hotel.vueling.com` / Booking: **«Hoteles en Las Palmas de Gran Canaria»** |
| 00:32:42 | `tickets.vueling.com/ScheduleSelect…` (selección de vuelos) |
| 00:33:43 | `edreams.es/travel/#results…` (resultados de la búsqueda) |
| 00:36:23 | `tickets.vueling.com/PassengersInformation…` (datos del pasajero) |
| 00:36:33 | Hoteles en Las Palmas de Gran Canaria |

Capturas: [`p6-historial-vueling-edreams-1-moha.png`](../capturas/p6-historial-vueling-edreams-1-moha.png) y [`p6-historial-vueling-edreams-2-moha.png`](../capturas/p6-historial-vueling-edreams-2-moha.png).

**Paso 2 · URL completa de eDreams** (fila de las 00:33:43 → pestaña *Data Artifacts*; en la tabla sale cortada):

`https://www.edreams.es/travel/#results/type=R;from=VGO;to=LPA;dep=2023-03-11;ret=2023-03-18;adults=1;children=0;infants=0;buyPath=HOTTEST_DEALS;internalSearch=true`

| Parámetro | Significado |
|---|---|
| `type=R` | Ida y vuelta |
| `from=VGO` | Aeropuerto de Vigo |
| `to=LPA` | Aeropuerto de Gran Canaria (Las Palmas) |
| `dep=2023-03-11` | Ida el 11/03/2023 |
| `ret=2023-03-18` | Vuelta el 18/03/2023 |
| `adults=1;children=0;infants=0` | Un adulto |

Capturas: [`p6-edreams-url-moha.png`](../capturas/p6-edreams-url-moha.png) y [`p6-edreams-url-completa-moha.png`](../capturas/p6-edreams-url-completa-moha.png).

**Paso 3 · Correos «Me las piro»** de `proba1.seguridade@gmail.com` (firma «Ri») a un tercero (Phy). El visor de correo de Autopsy muestra la fecha en **CET (UTC+1)** aunque el caso esté en UTC; aquí se da convertida a UTC.

| Fecha UTC (Autopsy, CET) | Contenido relevante |
|---|---|
| **2023-02-22 00:40:17** (01:40:17 CET) | Dice que le han hecho «una oferta de esas que no se pueden rechazar» y que primero quiere tomarse «unas vacaciones a costa del jefe». Es 4 minutos después de la página de datos del pasajero de Vueling (00:36:23). |
| **2023-02-22 14:25:57** (15:25:57 CET) | Cuenta que ha comunicado al jefe que se va y que va a estar «unos días desaparecido, y luego me voy de vacaciones». |

Capturas: [`p6-buzon-todos-moha.png`](../capturas/p6-buzon-todos-moha.png), [`p6-correo-me-las-piro-1-cabecera-moha.png`](../capturas/p6-correo-me-las-piro-1-cabecera-moha.png), [`p6-correo-me-las-piro-1-vacaciones-moha.png`](../capturas/p6-correo-me-las-piro-1-vacaciones-moha.png), [`p6-correo-me-las-piro-2-cabecera-moha.png`](../capturas/p6-correo-me-las-piro-2-cabecera-moha.png) y [`p6-correo-me-las-piro-2-vacaciones-moha.png`](../capturas/p6-correo-me-las-piro-2-vacaciones-moha.png).

**Lo que no consta:** que llegara a reservar. En el historial, después de la página de datos del pasajero (00:36:23) no hay página de pago ni de confirmación de Vueling, eDreams ni Booking. *Web Form Autofill* no contiene datos de pasajero ni de pago, solo el correo `proba1.seguridade@gmail.com`. En `[Gmail]/Todos` no hay correos de Vueling, eDreams ni Booking.

**Respuesta:** Richard planeaba irse **de vacaciones a Gran Canaria en avión**. Buscó un vuelo de ida y vuelta **Vigo (VGO) → Las Palmas de Gran Canaria (LPA)**, con ida el **11/03/2023** y vuelta el **18/03/2023**, para un adulto. También miró hoteles en Las Palmas y llegó a la página de datos del pasajero de Vueling (22/02/2023, 00:32–00:36 UTC). Cuatro minutos después escribió a un tercero que le habían hecho una oferta y que primero se tomaría unas vacaciones, y lo repitió en otro correo a las 14:25 UTC. **No consta que llegara a hacer la reserva.**

## Pregunta 7 · Navegador no Microsoft que se abre al iniciar sesión

**Horas de trabajo (UTC):** 10/12 12:52 clave `Run` del `NTUSER.DAT` en Autopsy · 12:57 valor completo en WRR (`NTUSER.DAT` exportado) · 12:58 captura definitiva en Autopsy con el `NTUSER.DAT` seleccionado.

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

**Paso 3 · Ejecuciones (fuente independiente: Prefetch).** *Run Programs* de Autopsy (módulo Recent Activity), que lee `C:\Windows\Prefetch\`. Hora de trabajo: 11/12 15:22–15:23 UTC. Los ficheros Prefetch guardan las últimas ejecuciones de cada programa:

| Programa | Ejecución (UTC) | Relación con el inicio de sesión |
|---|---|---|
| `MICROSOFT.SHAREPOINT.EXE` (OneDrive, otro valor de la misma clave `Run`) | 2023-02-22 **13:55:59** | 41 s después del último inicio de sesión de Richard (13:55:18, P2) |
| `OPERA.EXE` | 2023-02-22 **13:56:00** | 1 s después que OneDrive |
| `OPERA.EXE` | 2023-02-22 13:57:43 | Uso posterior |
| `LAUNCHER.EXE` (Opera) | 2023-02-22 13:52:53 y 14:06:04, entre otras | — |

Opera arranca **en el mismo segundo que OneDrive**, otro programa de la clave `Run`, y 42 s después del último inicio de sesión. Es lo que se espera de un programa que arranca solo al iniciar sesión. Prefetch no dice qué proceso lanzó a Opera, así que esto **corrobora** la clave `Run`, pero no la sustituye. Captura: [`p7-run-programs-launcher-onedrive-moha.png`](../capturas/p7-run-programs-launcher-onedrive-moha.png) y [`p7-run-programs-opera-moha.png`](../capturas/p7-run-programs-opera-moha.png).

**Contexto:** el instalador `OperaSetup.exe` se descargó en `C:\Users\Richard\Downloads` el 2023-02-20 18:40:20 UTC (*Web Downloads*, ver P5). Opera es además el navegador con el que Richard hizo la mayor parte de su navegación personal (P5).

**Respuesta:** el navegador es **Opera**. Está configurado para arrancar automáticamente al iniciar sesión Richard mediante el valor `Opera Stable` de la clave `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` de su usuario, que ejecuta `C:\Users\Richard\AppData\Local\Programs\Opera\launcher.exe`. La clave se modificó por última vez el 20/02/2023 a las 19:40:49 UTC.

## Pregunta 8 · Envío de información de la empresa por correo

**Horas de trabajo (UTC):** 10/12 12:25 *Web Form Autofill* (`proba1.seguridade@gmail.com`) · 12:26 *Recent Documents* (`E:\social-query…`). 11/12 10:35–10:36 correo «material» · 10:40 «Sobre lo que hablamos el otro día» · 10:43 y 10:46 sus respuestas · 10:47–10:49 «Cambios» y «Re: Cambios» · 10:55 sus 4 adjuntos · 10:58–11:04 contenido de los 4 `pom.xml` · 11:07–11:08 «Re: material» · 11:12–11:16 correos S/MIME de 2018 · 11:17 Papelera · 11:18 Borradores · 11:20–11:28 búsqueda de `ligueitor` y `palomitas`.

**Artefactos:**
- Buzón IMAP de Gmail en Thunderbird: `Users/Richard/AppData/Roaming/Thunderbird/Profiles/tvtlv94f.default-release/ImapMail/imap.gmail.com/[Gmail].sbd/` (carpetas `Todos`, `Papelera`, `Borradores`).
- *Recent Documents* (accesos directos `.lnk`).
- *Web Search*, *Web History* y *Web Form Autofill* de Opera.
- USBSTOR (P4).

**Herramienta:** Autopsy 4.23.1: *E-Mail Messages* (módulo Email Parser), visor de adjuntos y *File Search by Attributes*.

**Nota sobre las horas:** la cabecera del visor de correo de Autopsy muestra la fecha en **CET (UTC+1)**, mientras que la columna *Date Received* de la tabla la da en GMT. Se comprobó con el mismo mensaje en las dos vistas: 15:57:40 CET = 14:57:40 GMT. Captura: [`p8-borradores-gmt-moha.png`](../capturas/p8-borradores-gmt-moha.png). En esta sección todas las horas están convertidas a **UTC**.

**Cuentas.** Richard usa la cuenta personal de Gmail **`proba1.seguridade@gmail.com`**; firma los correos como «Richard» o «Richard Eduardo Warner». El tercero es **`proba2.seguridade@gmail.com`**, que firma «Tom» y habla en nombre de una organización («por nuestra parte», «tendremos todo preparado»). No es una cuenta de InnovaTech.

### Paso 1 · Conversación con Tom (carpeta `Todos`)

| Fecha UTC | De → Para | Asunto | Contenido relevante |
|---|---|---|---|
| 20/02 19:53:11 | Richard → Tom | Sobre lo que hablamos el otro día | Pone condiciones para irse con ellos: una mejora salarial y que «la operación que acordamos» sea **compensada**. |
| 20/02 20:05:16 | Tom → Richard | Re: Sobre lo que hablamos… | Aceptan la mejora salarial; la compensación por «la operación» dependerá de lo que Richard pueda ofrecer: «primero necesitamos saber qué tienes disponible». |
| 20/02 20:16:49 | Richard → Tom | Re: Sobre lo que hablamos… | «Miraré lo que puedo hacer»; «a ver si mañana puedo decirte algo». |
| 21/02 23:58:55 | Richard → Tom | Cambios | «Creo que podemos llegar a un acuerdo»; «quizá te pueda enviar una **muestra**»; quiere el dinero al día siguiente y el contrato listo. |
| 22/02 00:01 | Tom → Richard | (citado en «Re: Cambios») | «Sí, tú envía muestra que tendremos todo preparado». |
| **22/02 00:06:44** | Richard → Tom | **Re: Cambios** | «Ahí tienes.» **con 4 adjuntos** (`pom.xml`, ver paso 2). |
| **22/02 14:06:09** | Richard → Tom | **material** | «Aquí tienes el enlace al material»: **enlace de Google Drive** `https://drive.google.com/file/d/1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0/view?usp=share_link`. El archivo está protegido con contraseña, que dará cuando cobre. Indica una **dirección de bitcoin** para el pago: `bc1qar0srrr7xfkvy5l643lydnw9re59gtzzwf5mdq`. Sin adjuntos. |
| 22/02 14:08:59 | Tom → Richard | Re: material | «Hecho. Si todo está bien, por favor envía la contraseña.» Tom afirma haber pagado; el pago no se puede comprobar desde la imagen. |
| **22/02 14:10:23** | Richard → Tom | Re: material | Envía la **contraseña** del archivo en texto plano (tapada en la captura). |

En el correo del 20/02 19:53 Richard menciona cifras salariales. Son datos personales que no hacen falta para responder a la pregunta, así que se han tapado en la captura y no se transcriben.

Capturas: [`p8-correo-sobre-lo-que-hablamos-moha.png`](../capturas/p8-correo-sobre-lo-que-hablamos-moha.png), [`p8-correo-sobre-lo-que-hablamos-operacion-moha.png`](../capturas/p8-correo-sobre-lo-que-hablamos-operacion-moha.png), [`p8-correo-sobre-lo-que-hablamos-firma-moha.png`](../capturas/p8-correo-sobre-lo-que-hablamos-firma-moha.png), [`p8-correo-re-sobre-lo-que-hablamos-tom-moha.png`](../capturas/p8-correo-re-sobre-lo-que-hablamos-tom-moha.png), [`p8-correo-re-sobre-lo-que-hablamos-richard-moha.png`](../capturas/p8-correo-re-sobre-lo-que-hablamos-richard-moha.png), [`p8-correo-cambios-muestra-moha.png`](../capturas/p8-correo-cambios-muestra-moha.png), [`p8-correo-re-cambios-respuesta-tom-moha.png`](../capturas/p8-correo-re-cambios-respuesta-tom-moha.png), [`p8-correo-re-cambios-adjuntos-moha.png`](../capturas/p8-correo-re-cambios-adjuntos-moha.png), [`p8-correo-material-cabecera-moha.png`](../capturas/p8-correo-material-cabecera-moha.png), [`p8-correo-material-enlace-drive-moha.png`](../capturas/p8-correo-material-enlace-drive-moha.png), [`p8-correo-material-bitcoin-moha.png`](../capturas/p8-correo-material-bitcoin-moha.png), [`p8-correo-material-completo-moha.png`](../capturas/p8-correo-material-completo-moha.png), [`p8-correo-re-material-tom-moha.png`](../capturas/p8-correo-re-material-tom-moha.png) y [`p8-correo-re-material-contrasena-moha.png`](../capturas/p8-correo-re-material-contrasena-moha.png).

### Paso 2 · Adjuntos de «Re: Cambios»: proyecto Social Query

Los 4 adjuntos son ficheros `pom.xml` (configuración de proyectos Java/Maven), extraídos por Autopsy del buzón `Todos`:

| Tamaño (bytes) | `artifactId` | `name` | Descripción |
|---|---|---|---|
| 18.538 | `social-query` (versión 2.0, `groupId` `jp.ku.dsi.ir`) | SocialQuery | «A social search application with query exchange»; módulos `social-query-model`, `-controller` y `-view` |
| 2.576 | `social-query-model` | SocialQueryModel | «The model layer of social query»; padre `social-query` 2.0 |
| 1.320 | `social-query-controller` | SocialQueryController | «The controller layer of social query»; padre `social-query` 2.0 |
| 905 | `social-query-view` | SocialQueryViewToolbar | «The view layer of social query, as a toolbar»; padre `social-query` 2.0 |

Los cuatro adjuntos se ven en el árbol de Autopsy como ficheros derivados del buzón `[Gmail].sbd/Todos`. Cada uno se seleccionó en la ventana principal (caso visible) y se leyó en la pestaña *Text*; en cada captura salen la fila con el tamaño y el `artifactId`. Horas de trabajo: 11/12 15:38–15:41 UTC. Captura de los cuatro adjuntos: [`p8-adjuntos-todos-pom-xml-moha.png`](../capturas/p8-adjuntos-todos-pom-xml-moha.png).

Capturas: [`p8-correo-re-cambios-4-pom-xml-moha.png`](../capturas/p8-correo-re-cambios-4-pom-xml-moha.png), [`p8-adjunto-pom-socialquery-padre-moha.png`](../capturas/p8-adjunto-pom-socialquery-padre-moha.png), [`p8-adjunto-pom-model-moha.png`](../capturas/p8-adjunto-pom-model-moha.png), [`p8-adjunto-pom-view-moha.png`](../capturas/p8-adjunto-pom-view-moha.png) y [`p8-adjunto-pom-controller-moha.png`](../capturas/p8-adjunto-pom-controller-moha.png).

### Paso 3 · Social Query en el pendrive y actividad previa al envío del material

- *Recent Documents* tiene accesos directos a `E:\` (volumen «Mantemento (E)»), a **`E:\social-query.7z`** y a la carpeta **`E:\social-query-2.0\`** con sus módulos (`social-query-view`, `-model`, `-controller` y sus `pom.xml`). La única memoria USB conectada es la Kingston DataTraveler (P4). Capturas: [`p8-recientes-usb-socialquery-1-moha.png`](../capturas/p8-recientes-usb-socialquery-1-moha.png) y [`p8-recientes-usb-socialquery-2-moha.png`](../capturas/p8-recientes-usb-socialquery-2-moha.png).
- 22/02 00:24:08 UTC: búsqueda «google drive» en Opera (P5).
- 22/02 00:24:47 UTC: *Web Form Autofill* de Opera registra `proba1.seguridade@gmail.com` (inicio de sesión en la cuenta de Google). Captura: [`p8-autofill-gmail-moha.png`](../capturas/p8-autofill-gmail-moha.png).
- 22/02 00:27:42 UTC: última conexión del pendrive Kingston (P4).
- **22/02 00:28:05 UTC: se elige `E:\social-query.7z` en un diálogo de Windows.** En el `NTUSER.DAT` de Richard, la clave `Software\Microsoft\Windows\CurrentVersion\Explorer\ComDlg32\OpenSavePidlMRU\7z` guarda los últimos `.7z` elegidos en un diálogo de «Abrir» o «Guardar». Su *Modification Time* es **2023-02-22 00:28:05 GMT+00:00** y tiene un único elemento, el valor `0` (REG_BIN). En sus bytes se leen `/E:\` y **`social-query.7z`**, en ASCII y en UTF-16. Fue 23 s después de la última conexión del pendrive y 3 min después de entrar en Google Drive. Que el diálogo fuera el de subida de Opera a Drive es una inferencia: la clave no dice qué programa lo abrió. Horas de trabajo: 11/12 15:28 y 15:46–15:48 UTC. Capturas: [`p8-opensavepidlmru-7z-moha.png`](../capturas/p8-opensavepidlmru-7z-moha.png) y [`p8-opensavepidlmru-7z-valor-moha.png`](../capturas/p8-opensavepidlmru-7z-valor-moha.png).
- **Los adjuntos de Thunderbird se eligieron desde el pendrive.** En el `NTUSER.DAT` de Richard, la clave `Software\Microsoft\Windows\CurrentVersion\Explorer\ComDlg32\LastVisitedPidlMRU` guarda, para cada programa, la última carpeta que se usó en un diálogo de «Abrir» o «Guardar». *Modification Time*: 2023-02-22 17:05:58 GMT+00:00. Tiene 4 valores (leídos de sus bytes):

  | Valor | Programa (UTF-16) | Última carpeta |
  |---|---|---|
  | `3` | `OpenWith.exe` | `C:\PROGRA~1\…` (Archivos de programa) |
  | `2` | `opera.exe` | **`E:\`** |
  | `1` | **`thunderbird.exe`** | **`E:\social-query-2.0…`** |
  | `0` | `eclipse.exe` | No decodificada (no afecta a la P8) |

  Según `MRUListEx` (`03 00 00 00 02 00 00 00 01 00 00 00 00 00 00 00`), el orden de más reciente a más antiguo es 3, 2, 1, 0. **La última carpeta desde la que Thunderbird eligió un archivo es la del proyecto Social Query en el pendrive (E:).** Es lo esperable si los cuatro `pom.xml` adjuntos a «Re: Cambios» (00:06:44) se cogieron de ahí. Opera, por su parte, se quedó en la raíz `E:\`, que es donde estaba `social-query.7z` (ver el punto anterior). La clave no guarda la hora de cada valor, solo el orden. Horas de trabajo: 14/12 18:12–18:13 UTC. Capturas: [`p8-lastvisitedpidlmru-moha.png`](../capturas/p8-lastvisitedpidlmru-moha.png), [`p8-lastvisitedpidlmru-thunderbird-moha.png`](../capturas/p8-lastvisitedpidlmru-thunderbird-moha.png) y [`p8-lastvisitedpidlmru-opera-moha.png`](../capturas/p8-lastvisitedpidlmru-opera-moha.png).
- 22/02 00:30 y 13:59 UTC: búsquedas «bitcoin wallet» / «bitcoin wallet btc direct» y visita a `btcdirect.eu` (P5, P6).

El enlace de Drive apunta a un recurso externo que no está en la imagen, así que **no se puede comprobar su contenido**. Que fuera `social-query.7z` u otro archivo del proyecto es una **inferencia**, por la coincidencia de nombres, fechas y el contexto. No es un hecho probado.

### Paso 4 · Otras carpetas y proyectos

- **Correos «Mensaxe cifrada e asinada» / «Mesaxe asinada»** (3 en `Todos` y 1 en `Borradores`): son del **22/11/2018**, entre las 14:36 y las 14:57 UTC, más de cuatro años antes de instalar Windows en el equipo (20/02/2023). Contienen solo un `smime.p7m` (cifrado) o un `smime.p7s` (firma). Son pruebas S/MIME de la cuenta y se descartan; su contenido no se puede leer sin la clave privada. Capturas: [`p8-correo-cifrado-2018-moha.png`](../capturas/p8-correo-cifrado-2018-moha.png), [`p8-correo-cifrado-2018-b-moha.png`](../capturas/p8-correo-cifrado-2018-b-moha.png), [`p8-correo-cifrado-2018-c-moha.png`](../capturas/p8-correo-cifrado-2018-c-moha.png) y [`p8-correo-firmado-2018-moha.png`](../capturas/p8-correo-firmado-2018-moha.png).
- **Enviados (11):** todos los mensajes salen de `proba1.seguridade@gmail.com` y solo van a tres destinatarios: `proba2.seguridade@gmail.com` (Tom), un tercero, Phy (los dos «Me las piro») y la propia `proba1` (una prueba S/MIME de 2018). **No hay envíos a ninguna otra dirección**, ni de InnovaTech ni de terceros. Horas de trabajo: 14/12 18:22 UTC. Captura: [`p8-enviados-moha.png`](../capturas/p8-enviados-moha.png).
- **Papelera (9):** solo correos automáticos (Google, XING, Comodo, Discord, Steam); ninguno con Tom. Captura: [`p8-papelera-moha.png`](../capturas/p8-papelera-moha.png).
- **Ligueitor y Palomitas:** *Tools → File Search by Attributes*, por nombre (sin distinguir mayúsculas y en cualquier parte del nombre): **sin resultados** para `ligueitor` ni para `palomitas`. Tampoco aparecen en ningún asunto ni adjunto del buzón. Capturas: [`p8-busqueda-ligueitor-criterio-moha.png`](../capturas/p8-busqueda-ligueitor-criterio-moha.png), [`p8-busqueda-ligueitor-moha.png`](../capturas/p8-busqueda-ligueitor-moha.png) y [`p8-busqueda-palomitas-moha.png`](../capturas/p8-busqueda-palomitas-moha.png).

**Respuesta:** **sí.** Richard envió información de la empresa a un tercero, **«Tom» (`proba2.seguridade@gmail.com`)**, que actuaba en nombre de otra organización con la que negociaba su contratación y una compensación por «la operación». Lo hizo desde su cuenta personal `proba1.seguridade@gmail.com`:
1. El **22/02/2023 a las 00:06:44 UTC** le mandó como «muestra» los **4 `pom.xml` del proyecto Social Query 2.0** como adjuntos.
2. El **22/02/2023 a las 14:06:09 UTC** le mandó un **enlace de Google Drive** a un archivo protegido con contraseña («el material»), a cambio de un **pago en bitcoin**. A las 14:08:59 Tom responde «Hecho» (afirma haber pagado; el pago no puede comprobarse desde la imagen) y a las 14:10:23 UTC Richard le envía la contraseña.

El proyecto afectado que consta es **Social Query**. **No hay rastro de Ligueitor ni de Palomitas** en los correos ni en los nombres de archivo del equipo. El contenido del archivo de Drive no puede verificarse desde la imagen.

---

## Callejones sin salida, errores y límites

| Cuándo (UTC) | Qué pasó | Cómo se resolvió |
|---|---|---|
| 04/12 | En el caso de prueba (anterior al enunciado), Autopsy autocompletó la ruta de otra imagen (`AFI_W.E01`, de otra práctica) | Se añadió la imagen correcta, `traidor.img`. El caso de prueba se borró y el del proyecto se creó el 09/12 con el nombre que pide el enunciado |
| 10/12 05:49 | La ingesta inicial quedó interrumpida porque el portátil se apagó durante la noche | Se identificó el módulo que faltaba (Picture Analyzer) y se relanzó solo ese (apartado 2) |
| 10/12 ≈08:00 | La colmena `SOFTWARE` exportada al principio solo cargaba 54 claves en WRR (fichero incompleto) | Se descartó y `SOFTWARE` se leyó directamente en el visor de registro de Autopsy (P3) |
| 10/12 09:12 | El intérprete de fechas de WRR (*Data View → WIN FILE 64*) suma una hora a los FILETIME de USBSTOR, porque convierte a la zona de la VM | Las fechas se calcularon a partir de los bytes y se comprobaron con Autopsy (P4) |
| 10/12 12:46 | El módulo Email Parser no estaba en la ingesta inicial, así que no aparecían los correos | Se lanzó solo ese módulo (*Run Ingest Modules*); terminó a las 17:42 (P6) |
| 11/12 | La cabecera del visor de correo de Autopsy muestra la hora en CET aunque el caso esté en UTC | Se comprobó con *Date Received* (GMT) del mismo mensaje y se restó una hora (P8) |
| 11/12 | Al principio emparejé mal los tamaños de tres `pom.xml` con sus módulos | Se corrigió abriendo cada adjunto desde la ventana principal (P8, paso 2) |
| 11/12 | Las capturas de los `pom.xml` hechas con *View in New Window* no mostraban el caso de Autopsy | Se repitieron desde la ventana principal (P8, paso 2) |
| — | El módulo Keyword Search da «Error initializing Keyword Search module» | No se usó |

**Límites de este análisis:**
- Ligueitor y Palomitas se buscaron **solo por nombre de fichero** (*File Search by Attributes*), no por contenido, porque el módulo Keyword Search no se usó.
- El contenido del fichero enlazado en Google Drive no está en la imagen y no se ha podido ver.
- No consta si Richard llegó a ver la película, a reservar el viaje ni a cobrar el pago.
- Las capturas de WRR no muestran el caso de Autopsy. Sirven como verificación con una segunda herramienta; la prueba de cada hallazgo es la captura de Autopsy.
