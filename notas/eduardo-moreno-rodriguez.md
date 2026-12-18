# Notas de trabajo · Eduardo Moreno Rodríguez

P03 · El empleado infiel (InnovaTech Solutions, S.L. · Ref. ITS-P03) · **custodio de la evidencia** del Grupo 4

- **Encargo:** responder a las **ocho preguntas** del correo de Laura Ortega Pinzón sobre el portátil corporativo de Richard Eduardo Warner. Nada más.
- **Límite del cliente:** el análisis se limita a las sospechas. Lo que vea de la vida privada de Richard que no tenga que ver con el encargo **no se describe** aquí ni en el informe (saltárselo = 0).
- **Evidencia:** una sola, la imagen `traidor.img`. La **maestra** (`E:\Casos\traidor\img\traidor.img`) no se abre nunca; trabajo sobre mi **copia de trabajo** verificada (`E:\Casos\traidor\trabajo\traidor-trabajo-eduardo.img`). Nada de la imagen se sube al repositorio (subirla = 0).
- **Estación de análisis:** mi portátil, Windows 11 (25H2, build 26200), con la evidencia en el disco USB externo `E:`. Motivo: la imagen ocupa 50 GiB y la VM `Windows11-Investigado` no tiene sitio; Autopsy solo lee la imagen y escribe en la carpeta del caso.
- **Caso de Autopsy:** `AFI-EduardoMoreno-P03`, visible en todas mis capturas de Autopsy.

> Cada entrada lleva: **cuándo · pregunta o fase · qué esperaba · qué hice (comando exacto o ruta en la herramienta) · qué salió · evidencia · por qué importa · siguiente paso**.
> Cada dato del informe tiene que poder rastrearse hasta una entrada de aquí, una captura de `capturas/` y una ficha de `anexo-hallazgos.md`.

**Horas.** Mis acciones van en **hora local de España, CET (UTC+1)**: es la que dan `Get-Date` y las marcas de los ficheros de mi equipo. Los datos que salen **de la imagen** van en la zona que se indique en cada caso (la del grupo, cuando se acuerde). Nunca una hora sin zona.

## Progreso

Recepción y custodia
- [x] Descarga de la evidencia, hash del zip y extracción de la imagen (01/12)
- [x] Comprobación de los tres hashes de Alan sobre la maestra, con captura (04/12)
- [x] Diferencias con Alan detectadas y explicadas
- [x] Copia de trabajo y sus tres hashes, con captura
- [x] Hashes de las copias de Jesús, Sergio y Mohammed en el registro (líneas cerradas el 08/12, el 07/12 y el 11/12)
- [x] Hashes de cierre de Mohammed: cierre definitivo el 16/12 a las 09:07 UTC (nota del 16/12 a las 10:40)
- [x] Hashes de cierre de Sergio: el del 07/12 a las 17:50:11 no cubre su trabajo de las 18:00 y las 18:05 (nota del 16/12 a las 10:50); cierre definitivo el 16/12 a las 12:03:50 CET (nota del 16/12 a las 12:12)
- [x] Fecha de adquisición de la imagen: no consta en el correo; se acota por los relojes (nota del 06/12 a las 18:20)

Preparación del análisis
- [x] Caso de Autopsy `AFI-EduardoMoreno-P03` sobre la copia de trabajo, con los módulos y por qué (notas del 04/12 a las 14:24 y 15:33)
- [x] Zona horaria del equipo (registro) y zona de trabajo del grupo: UTC (notas del 06/12 a las 18:26, 18:38 y 18:45)

Parte 1 · Las ocho preguntas (actualizado el 07/12 a las 17:50; antes ponía «16:10», una hora que todavía no había pasado)
- Revisión contra la rúbrica (07/12): hechos INF-1, 2, 3, 4, 5, 6, 7 (P4 y P6), 8, 9, 11, 12 y 13. Falta INF-14 (cierre de la custodia).
- [x] P1 · ¿La imagen es íntegra? · nota del 04/12
- [x] P2 · Usuario de Richard y último inicio de sesión · notas del 06/12 a las 19:10 y 19:13
- [x] P3 · Nombre del equipo y versión del sistema operativo · notas del 06/12 a las 19:17 y 19:22
- [x] P4 · Memorias USB: cuál y cuándo · notas del 06/12 de 19:30 a 21:18 y del 07/12 de 15:45 (conclusión) a 16:27 [falta: capturas del resultado (INF-7)]
- [x] P5 · Uso personal en horario de trabajo (fútbol, rock, películas) · nota de las 22:05 · sin horario supuesto (decisión del grupo, entrada del 18/12)
- [x] P6 · ¿Tenía previsto ir a algún sitio y cómo? · nota del 06/12 a las 21:12
- [x] P7 · Navegador no Microsoft que se abre al iniciar sesión · notas del 06/12 de 20:57 a 21:04
- [x] P8 · ¿Envió información de la empresa por correo? · notas del 06/12 a las 22:55 y del 07/12 a las 14:10 y 15:30 (versión final)

Cierre
- [ ] Puesta en común con el grupo
- [ ] Cierre de la custodia: hashes finales de la maestra y de mi copia

## Formato de cada entrada

`````
### AAAA-MM-DD HH:MM CET · <título>

- **Pregunta:** P? (o Custodia / Preparación)
- **Esperaba:** <hipótesis antes de mirar: qué artefacto debería responderlo y qué debería salir>

```
$ <comando exacto>                      (PowerShell, Git Bash...)
> <Herramienta versión › menú › nodo>   (ruta dentro de una herramienta gráfica)
-> <resultado resumido>
-> Captura: capturas/<archivo>.png · Hallazgo: H??
```

**Por qué cada parte** (la primera vez que sale cada herramienta o artefacto): tabla opción → qué hace.

- **Por qué importa:** <qué prueba y qué no; segunda fuente>
- **Siguiente:** <qué hacer con lo encontrado>
`````

En el bloque de código, el comando y lo que salió (líneas de menos de 100 caracteres, sin scroll). Fuera, en texto, la explicación.

## Herramientas

| Herramienta | Versión | Para qué |
|---|---|---|
| Google Chrome | 158.0.8127.88 (64 bits) | Descargar la evidencia del enlace del cliente |
| 7-Zip | 26.05 (x64) | Descomprimir `traidor.img.zip` |
| `sha256sum` (GNU coreutils, Git Bash) | 8.32 | SHA-256 del zip y de la imagen (01/12) |
| Windows PowerShell (`Get-FileHash`, `Copy-Item`) | 5.1.26100.9818 | Hashes MD5, SHA-1 y SHA-256 y copia de trabajo (04/12) |
| Autopsy | 4.23.1 | Análisis de la copia de trabajo |
| RegRipper (módulo Recent Activity de Autopsy) | la que trae Autopsy 4.23.1 (plugin `shellbags` v.20200831) | Shellbags de `UsrClass.dat` (07/12) |
| EvtxECmd (Eric Zimmerman, en KAPE) | 1.0.0.1 | Registros de eventos: System, Security, Partition/Diagnostic, Kernel-PnP |
| RECmd (KAPE, `Modules\bin\RECmd`) | 2.0.0.0 | Segunda fuente del registro: SYSTEM, SAM, SOFTWARE, NTUSER.DAT |
| LECmd | 1.5.0.0 | Accesos directos (.lnk) de `Recent` |
| JLECmd | 1.5.0.0 | Jump Lists (`AutomaticDestinations`, `CustomDestinations`) |
| MFTECmd | 1.2.2.1 | `$MFT` de C: |
| PECmd | 1.5.0.0 | Prefetch |
| SBECmd | 2.0.0.0 | Shellbags (segunda herramienta, 07/12) |
| Python | 3.12.0 (módulo `sqlite3` con SQLite 3.42.0) | Scripts propios (tabla de abajo) y lectura de bases SQLite del navegador |

*Corrección (07/12, INF-3): la fila de FTK Imager se quitó porque no se llegó a usar. Las colmenas, los eventos y los demás ficheros se exportaron con «Extract File(s)» de Autopsy. Las versiones de las herramientas EZ salen de `<herramienta>.exe --version`, ejecutado el 07/12.*

**Scripts propios** (`E:\Casos\traidor\scripts\`; solo leen copias exportadas o la imagen en solo lectura; SHA-256 calculado el 07/12/2026 a las 17:35 CET):

| Script | Para qué | SHA-256 |
|---|---|---|
| `buscar_en_imagen.py` | Buscar un texto (ASCII y UTF-16LE) en la imagen raw entera | `e9edbc038c525f0804c0ddfae76d8d6abf9d6c8628fdfcd915d62b98c5607c02` |
| `mft_cluster_dueno.py` | Qué fichero ocupa un clúster (data runs de la `$MFT`) | `aa44a03aa19856ce70904b742f1761740a7bcefb71d4da1e1a76af8806a9f055` |
| `eventos_apagado.py` | Eventos de arranque, apagado y sesión de un CSV de EvtxECmd (custodia) | `c6c7efa726eccd4ebf0d557347954b36ced676a836b424617995723cf1e84f13` |
| `evtx_1006_kingston.py` | Todos los campos de los 1006 de la Kingston | `a3d903501d02fea3bbb44b9b7d8cdf3b881bfcc092f38e1d83697b425557940a` |
| `resumen_p4.py` | Resumen en pantalla de 1006, LNK y MFT para las capturas p4-37 a p4-39 | `1ededfbfec47fa27bae7b62bea2e43a1d33d96f550bd16fcd1013d00f46358c0` |
| `mft_buscar_social.py` | Nombres con «social», comprimidos y tamaño del 7z en la MFT | `86e75d65e3a7719c43c7bf3b07b1ff04af5aad01dd325b2c7e6c5c76fc5f5de1` |
| `mft_franja_usb.py` | Ficheros creados en la franja de la conexión USB | `dd1bfd66b5677d906cea23a0bb15b8fab1860e5dd1702b917f9d2f5db0aeacf8` |
| `mft_compresores.py` | 7-Zip, WinRAR y Opera en Prefetch y cualquier .7z | `98ef699bcf0dc87c2329bdcf50c16ece36bbef16039e9ecb89aeead9cbd0c361` |
| `mft_origen_zips.py` | Flujos alternativos de Downloads y Proyectos; Guest Additions | `1c0f798173bd78c161cc8870ba2fedab38311fcabaa54cb70b512b4615b35e99` |
| `mft_arranque.py` | Ficheros de las carpetas Inicio y de las tareas programadas, desde la MFT (P7) | `c4d5fc3fc2b018948cc593bfef138f20a2c26b9c0e0ca1d460605f724420f33b` |
| `sbecmd_filtrar.py` | Filtro de la salida de SBECmd | `45b67fb7b7b7ea80e850b9dedc72f27cce07c95714c7e0f4d601bbd8b5c15fc8` |
| `leer_mbox.py` | Leer el correo de Thunderbird exportado (mbox) | `205d549be9e50e4ee1a28f645b4b61759a64bca5aa42f0556a7d70faad2812e1` |
| `leveldb_strings.py` | Textos de las bases LevelDB/IndexedDB de Opera | `c1f3331530de00e550d99679be348d34386a30b09992a504c47d59bece2437d4` |
| `marcar.py` | Marcar las capturas (recuadros, etiquetas y pie) | `565d47bdc74e4b0395efcff646709a9539c4bb5246edc582ba923dc4e4d807db` |
| `lineas.py` | Coordenadas de las líneas de texto de una captura | `dfe23bb74fa0f1257a40fa83090ad53e504a90b91810d05298abbf5d0e4be0bb` |
| `rellenar_custodia.py` | Rellenar el registro de custodia | `910c32606e6b94c46c7df10b757b6310a648ddf792e722b949dcadcff75b552f` |
| `leer_cache_chromium.py` (v1.1) | Leer entradas de la caché de bloques de Chromium/Opera (clave, hora de creación, cabeceras y cuerpo) · *añadido el 07/12 a las 19:01 CET, ver la nota de esa hora* | `b636a0c8c400bc2f5269448ae37f3d1a9b7ab1ec8de7fe3fd58dbc06478ebcbc` |
| `cajas.py` | Detectar los recuadros rojos y verdes de una captura marcada, para volver a marcarla · *copiado del directorio temporal el 07/12 a las 18:59 CET* | `177ff445a370bccffe33c0a1d99f5433009b7c9fab94f355dd69cea6a432a03a` |

---

## 0 · Recepción y custodia

Estas entradas no abren la imagen en ninguna herramienta de análisis.

Las del 01/12 se lanzaron desde **Git Bash** y su salida se guardó en el momento en dos ficheros, conservados con sus fechas originales en `E:\Casos\traidor\hashes\salidas-2026-12-01\` (SHA-256 en su `LEEME-hashes.txt`). Los comandos de abajo son **literales**; las horas de lanzamiento salen del registro de la sesión (en UTC, convertidas a CET).

Ese día **todavía no se conocían los hashes de Alan**: el enunciado con el correo del cliente se publicó el 02/12. Por eso el 01/12 solo se calcularon hashes propios de referencia.

### 2026-12-01 18:24 CET · Descarga de la evidencia

- **Pregunta:** Custodia (recepción).
- **Esperaba:** un único fichero `traidor.img.zip` de unos 18,7 GB, según el correo del profesor del 23/11.

```
> Google Chrome 158.0.8127.88 › enlace de Google Drive del correo del profesor (cuenta educaand)
-> Destino: E:\Casos\traidor\zip\traidor.img.zip
-> Inicio 18:24:40 (creación del fichero) · fin 18:42:41 (última modificación)
-> 18 742 971 982 bytes
```

- **Por qué importa:** es la recepción de la evidencia. Las horas salen de las marcas de tiempo del propio fichero en `E:`, no de memoria. La versión de Chrome está comprobada: su carpeta de versión es la única que hay y se instaló el 23/11 a las 23:01:51, antes de la descarga.
- **Siguiente:** calcular el hash del zip en cuanto termine la descarga.

### 2026-12-01 18:27 CET · Espera de la descarga y SHA-256 del zip

- **Pregunta:** Custodia.
- **Esperaba:** un hash de referencia propio del zip (en el correo del 23/11 no había hashes).

```
$ D=/e/casos/traidor; F=$D/zip/traidor.img.zip
$ while [ ! -f "$F" ] || ls $D/zip/*.crdownload >/dev/null 2>&1; do sleep 30; done
$ { echo "Archivo: traidor.img.zip"; echo "Tamaño: $(stat -c %s "$F") bytes";
    echo "Descarga terminada (aprox.): $(date '+%Y-%m-%d %H:%M:%S')";
    echo "Origen: Google Drive, enlace del profesor (cuenta educaand)";
    echo "SHA256: $(sha256sum "$F" | cut -d' ' -f1)";
    echo "Hash calculado: $(date '+%Y-%m-%d %H:%M:%S')"; } | tee $D/hashes/traidor.img.zip.sha256.txt
-> Tamaño: 18742971982 bytes
-> Descarga terminada (aprox.): 2026-12-01 18:43:00
-> SHA256: b0f2f1d42faf049c1587e493012e0cabe2546abf58463977bf822bd9965593e9
-> Hash calculado: 2026-12-01 18:54:26
-> Salida guardada: hashes/salidas-2026-12-01/01-descarga-y-hash-zip.txt
```

| Parte | Qué hace |
|---|---|
| `while … do sleep 30; done` | Espera a que Chrome termine: mientras exista un `.crdownload`, la descarga no ha acabado |
| `sha256sum "$F" \| cut -d' ' -f1` | Calcula el SHA-256 y se queda solo con el valor |
| `\| tee fichero` | Muestra la salida y la guarda a la vez en el fichero de hashes |

- **Por qué importa:** fija el estado del zip antes de descomprimirlo. La hora de fin de descarga es aproximada (se toma al salir de la espera, con hasta 30 s de retraso); la exacta es la de modificación del fichero, 18:42:41.
- **Siguiente:** descomprimir.

### 2026-12-01 22:40 CET · Extracción de la imagen y hashes

- **Pregunta:** Custodia.
- **Esperaba:** un único fichero `.img` de unos 50 GiB dentro del zip, y el mismo hash del zip después de extraer.

```
$ "/c/Program Files/7-Zip/7z.exe" l "E:\casos\traidor\zip\traidor.img.zip" | tail -8
-> 2023-02-22 23:22:58 .....  53687091200  18742971694  traidor.img      (1 files)
$ "/c/Program Files/7-Zip/7z.exe" x "E:\casos\traidor\zip\traidor.img.zip" -o"E:\casos\traidor\img" -bso0 -bsp0
-> Inicio descompresión: 2026-12-01 22:40:41 · Fin descompresión: 2026-12-01 22:59:12
$ sha256sum $D/zip/traidor.img.zip
-> b0f2f1d4…5593e9 · ZIP INTACTO: coincide con el de las 18:54
$ sha256sum $D/img/traidor.img
-> 66d6ee7a61ea7a986e8f6bb54b9986f79d95b5a0278bef86678ed42ace320d9b · calculado 2026-12-01 23:15:27
-> Salida guardada: hashes/salidas-2026-12-01/02-extraccion-y-hash-img.txt
```

| Parte | Qué hace |
|---|---|
| `7z l` | Lista el contenido del zip sin extraer: comprueba que hay un solo fichero y su fecha interna |
| `7z x … -o"destino"` | Extrae a la carpeta indicada, conservando la fecha interna del fichero |
| `-bso0 -bsp0` | Sin mensajes ni barra de progreso, para que la salida guardada sea limpia |

- **Por qué importa:**
  - 7-Zip 26.05 (x64). El zip no cambió al extraer: su hash es el mismo antes y después.
  - La **fecha interna**, 22/02/2023 23:22:58, es la pista más directa de cuándo terminó Alan la imagen (no consta en el correo).
  - El profesor pidió no **abrir** la imagen antes de clase. Descomprimir el zip no es abrirla con una herramienta de análisis, pero lo dejo anotado.
  - Excluí `E:\Casos` del análisis de Microsoft Defender para que no ponga en cuarentena ningún fichero de la evidencia.
- **Siguiente:** comparar con los hashes de Alan cuando se conozcan y el grupo elija custodio.

### 2026-12-04 ~12:15 CET · El grupo me elige custodio

- **Pregunta:** Custodia.
- **Qué pasó:** cada integrante había descargado la imagen por su cuenta. Mi descarga es la única con el hash calculado antes de abrirla, así que queda como **maestra** y yo como custodio. No anoté la hora exacta.
- **Por qué importa:** hay **un solo registro de custodia**. Las descargas de los demás se tratarán como copias de trabajo, verificadas contra los hashes de la maestra.
- **Siguiente:** los tres hashes de la maestra antes de abrirla.

### 2026-12-04 12:16 CET · Los tres hashes de la maestra

- **Pregunta:** P1 · integridad.
- **Esperaba:** los tres hashes de Alan. Al leer el enunciado (02/12) ya vi que su SHA-256 termina en `…d96` y el mío del 01/12 en `…d9b`.

```
$ Get-Date; Get-FileHash E:\Casos\traidor\img\traidor.img -Algorithm MD5   (y SHA1, SHA256); Get-Date
-> 12:16:39 → 12:40:20
-> MD5     DFDFBA2231E3FA409676B1B737474288   Alan: …474208   ✗ un carácter
-> SHA1    F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C   ✓ idéntico
-> SHA256  66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED...   (cortado en pantalla)
-> Captura: capturas/custodia-hashes-maestra.png
```

| Parte | Qué hace |
|---|---|
| `Get-Date` antes y después | Deja en la misma captura cuándo empezó y cuándo acabó |
| `Get-FileHash -Algorithm` | Calcula el hash del fichero completo (lo lee entero: unos 8 minutos por algoritmo desde el USB) |

- **Por qué importa:** el SHA-1 coincide entero. El MD5 difiere en **un solo carácter**, como el SHA-256 del 01/12.
- **⚠️ Error:** PowerShell cortó el SHA-256 con `...` porque no cabía en la tabla. Un hash cortado no sirve para el registro. Lección: pedir solo el valor con `(Get-FileHash …).Hash`.
- **Siguiente:** repetir el SHA-256 completo.

### 2026-12-04 12:52 CET · SHA-256 completo de la maestra

- **Pregunta:** P1 · integridad.
- **Esperaba:** `…320d9b`, como el 01/12 con `sha256sum`.

```
$ Get-Date; (Get-FileHash E:\Casos\traidor\img\traidor.img -Algorithm SHA256).Hash; Get-Date
-> 12:52:18 → 13:00:14
-> 66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B
-> Captura: capturas/custodia-sha256-maestra.png
```

- **Por qué importa:** **conclusión de P1.** La maestra es íntegra:
  - El SHA-1 coincide entero con el de Alan.
  - El SHA-256 da lo mismo con **dos herramientas distintas en dos días distintos** (`sha256sum` el 01/12, `Get-FileHash` el 04/12).
  - El MD5 y el SHA-256 difieren del de Alan en **un solo carácter** cada uno. Por el efecto avalancha, cambiar un solo bit de la imagen cambiaría los tres hashes por completo: son **errores de Alan al apuntarlos** («los hashes que nos dejó apuntados»).
  - **Recomendación para el informe:** pedir al cliente que confirme los valores originales (el log de la herramienta con la que Alan hizo la imagen).
- **Siguiente:** copia de trabajo.

### 2026-12-04 13:20 CET · Copia de trabajo y sus tres hashes

- **Pregunta:** Custodia (copia de trabajo).
- **Esperaba:** los mismos tres hashes que la maestra.

```
$ New-Item -ItemType Directory E:\Casos\traidor\trabajo -Force | Out-Null; Get-Date;
  Copy-Item E:\Casos\traidor\img\traidor.img E:\Casos\traidor\trabajo\traidor-trabajo-eduardo.img;
  Get-Date; "MD5    " + (Get-FileHash <copia> -Algorithm MD5).Hash;
  "SHA1   " + (Get-FileHash <copia> -Algorithm SHA1).Hash;
  "SHA256 " + (Get-FileHash <copia> -Algorithm SHA256).Hash; Get-Date
-> Copia: 13:20:12 → 13:39:34 · Hashes: 13:39:34 → 14:03:51
-> MD5     DFDFBA2231E3FA409676B1B737474288                                   = maestra
-> SHA1    F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C                           = maestra = Alan
-> SHA256  66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B   = maestra
-> Captura: capturas/custodia-copia-trabajo-eduardo.png
```

| Parte | Qué hace |
|---|---|
| `New-Item -ItemType Directory … -Force` | Crea la carpeta de trabajo (sin error si ya existe) |
| `Copy-Item` | Copia el fichero; la maestra solo se lee |
| `(Get-FileHash …).Hash` | Solo el valor, entero: así PowerShell no lo corta como pasó a las 12:16 |

- **Por qué importa:** la copia es **idéntica bit a bit** a la maestra. Desde aquí, todo el análisis se hace sobre la copia, y la maestra queda guardada sin abrir. `Copy-Item` conserva la fecha de modificación del original (22/02/2023 23:22:58), así que la copia la muestra igual: es normal, no es un cambio.
- **Siguiente:** verificar yo mismo el hash del zip del 01/12 y crear el caso de Autopsy sobre la copia.

### 2026-12-04 14:07 CET · Verificación del zip recibido

- **Pregunta:** Custodia.
- **Esperaba:** `b0f2f1d4…5593e9`, el SHA-256 del zip calculado el 01/12 con `sha256sum`.

```
$ Get-Date; (Get-FileHash E:\Casos\traidor\zip\traidor.img.zip -Algorithm SHA256).Hash; Get-Date
-> 14:07:01 → 14:15:27
-> B0F2F1D42FAF049C1587E493012E0CABE2546ABF58463977BF822BD9965593E9   = 01/12
-> Captura: capturas/custodia-sha256-zip-verificacion.png
```

- **Por qué importa:** el zip tal como se recibió sigue intacto, comprobado con otra herramienta y otro día. Con esto, los hashes del 01/12 quedan confirmados por mí con captura: el del zip aquí y el de la imagen a las 12:52.
- **Siguiente:** crear el caso de Autopsy sobre la copia de trabajo.

---

## 1 · Preparación del análisis

### 2026-12-04 14:24 CET · Caso de Autopsy

- **Pregunta:** Preparación.
- **Esperaba:** un caso vacío con el nombre que pide el enunciado, guardado junto a la evidencia.

```
> Autopsy 4.23.1 › New Case
-> Case Name: AFI-EduardoMoreno-P03 · Base Directory: E:\Casos\traidor\autopsy · Single-User
-> Case Number: ITS-P03 · Examiner: Eduardo Francisco Moreno Rodríguez (sin teléfono, correo ni notas)
-> Creado a las 14:28:18 (fecha de creación de AFI-EduardoMoreno-P03.aut)
-> Add Data Source: cancelado (ver la entrada siguiente)
-> Capturas: capturas/autopsy-01-caso-nuevo.png, autopsy-02-caso-datos-examinador.png, autopsy-03-caso-creado.png
```

| Campo | Por qué |
|---|---|
| Case Name | El enunciado lo fija: `AFI-NombreApellido-P03`, sin tildes, eñes ni espacios. Se ve en todas mis capturas de Autopsy |
| Base Directory en `E:` | El caso crece varios GB; en `C:` no hay sitio. Va junto a la evidencia, pero en otra carpeta: Autopsy nunca escribe en la imagen |
| Case Number `ITS-P03` | Es la referencia del cliente: une el caso de Autopsy con el encargo |
| Sin datos de contacto | No hacen falta, y las capturas van a un repositorio público |

- **Por qué importa:** el caso queda identificado con mi nombre y con el encargo antes de añadir nada.
- **Siguiente:** añadir la copia de trabajo y elegir los módulos.

### 2026-12-04 14:30 CET · Pausa antes de la ingesta

- **Qué decidí:** no añado todavía la imagen. El equipo de análisis está ocupado con otra tarea que consume CPU y memoria (81 % de la RAM en uso), y la ingesta de Autopsy sobre 50 GiB tarda horas y usa procesador, memoria y disco todo ese tiempo. Espero a que el equipo quede libre para que la ingesta no compita por recursos.
- **La evidencia mientras tanto:** la maestra y la copia de trabajo siguen en `E:` sin que nada las abra. Autopsy queda cerrado.
- **Siguiente:** cuando el equipo quede libre, añadir la copia de trabajo (zona horaria, comprobación del hash en Autopsy y módulos).

### 2026-12-04 15:30 CET · Lista de palabras clave

- **Pregunta:** Preparación (sirve sobre todo a P8).
- **Esperaba:** una lista con los tres nombres de proyecto del enunciado, creada antes de la ingesta.

```
> El equipo quedó libre a las 15:21; reabro el caso AFI-EduardoMoreno-P03 (15:26)
> Autopsy 4.23.1 › Tools › Options › Keyword Search › Lists › New List
-> Lista: P03-Empleado-infiel
-> Términos (Exact Match): Ligueitor · Social Query · Palomitas
-> Captura: capturas/autopsy-04-lista-palabras-clave.png
```

| Decisión | Por qué |
|---|---|
| Crear la lista antes de añadir la imagen | El módulo Keyword Search busca durante la ingesta en las listas que existen y están marcadas en ese momento |
| Exact Match | Busca la palabra entera: menos ruido. Encuentra `Ligueitor.exe`, pero no `LigueitorSetup`; eso se cubre después con búsquedas Substring a mano |

- **Por qué importa:** los tres proyectos son lo que Richard Warner podría haber sacado de la empresa; cualquier fichero o correo que los nombre es candidato para P8.
- **Siguiente:** Add Data Source con la copia de trabajo.

### 2026-12-04 15:33 CET · Añadir la copia de trabajo y elegir los módulos

- **Pregunta:** Preparación.
- **Esperaba:** la copia de trabajo añadida al caso, con los hashes de la maestra para que Autopsy los compruebe y solo los módulos que sirven a las preguntas.

```
> Autopsy 4.23.1 › Add Data Source
-> 1. Host: «Generate new host name based on data source name» (15:33)
-> 2. Tipo: Disk Image or VM File
-> 3. Path: E:\Casos\traidor\trabajo\traidor-trabajo-eduardo.img · Time zone: (GMT+0:00) UTC · Sector size: Auto Detect
      MD5 DFDFBA2231E3FA409676B1B737474288 · SHA-1 F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C
      SHA-256 66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B (los de la maestra) (15:36)
-> 4. Módulos (15:38-15:42): ver la tabla · Keyword Search solo con la lista P03-Empleado-infiel, sin OCR, «Add text to Solr Index» marcado
-> 5. «Processing data source and adding it to a local database» (15:43)
-> «Data source has been added to the local database. Files are being analyzed.» (ya en pantalla a las 16:01) › Finish
-> Avisos de Autopsy, 12/04/26 15:43:42 CET (hora de inicio de la ingesta según Autopsy): «No known hash set» y «No notable hash set»
   Esperados: no he cargado bases de hashes (NSRL ni de ficheros sospechosos). Hash Lookup sigue calculando el MD5 de cada fichero
-> Capturas: autopsy-05-host, autopsy-06-fuente-datos, autopsy-07-modulos-por-defecto-1/2, autopsy-08-modulos-elegidos-1/2, autopsy-09-keyword-search-lista, autopsy-10-anadiendo-fuente, autopsy-11-fuente-anadida, autopsy-12-ingesta-en-curso, autopsy-13-avisos-hash-lookup
```

| Decisión | Por qué |
|---|---|
| Host por defecto | Es una etiqueta interna del caso. El nombre real del equipo es la P3 y todavía no lo sé: ponerlo ahora sería suponer |
| Zona UTC (no UCT, su alias) | Aún no sé la zona del equipo, que sale del registro (`SYSTEM\…\TimeZoneInformation`), así que no supongo ninguna. Ojo: esta zona solo la usa Autopsy para interpretar las horas que el sistema de ficheros guarda en hora local (FAT); NTFS ya las guarda en UTC. La zona en que Autopsy **muestra** las horas es otro ajuste (Tools › Options › View), que por defecto es la del equipo de análisis (CET), como advierte el enunciado. Corregido a las 16:27: al principio creí que este campo decidía cómo se muestran |
| Hashes de la maestra | Autopsy avisa de que no los valida al añadir la imagen: los compara el módulo Data Source Integrity durante la ingesta. Es la tercera comprobación de la copia, con otra herramienta |
| Módulos que dejo (los de fábrica) | Recent Activity, Hash Lookup, File Type Identification, Extension Mismatch Detector, Embedded File Extractor, Picture Analyzer, Email Parser, Encryption Detection, Interesting Files Identifier, Data Source Integrity |
| Keyword Search: lo marco | Venía desmarcado. Busca los tres proyectos (P8) e indexa el texto para buscar después a mano |
| Central Repository: lo quito | Cruza datos entre casos; aquí hay uno solo |
| PhotoRec Carver: lo quito | Recupera ficheros del espacio no asignado; en 50 GiB tarda horas. Si una pregunta lo necesita, se lanza aparte |
| YARA Analyzer: lo quito | Busca malware con reglas que no tengo; no es lo que pide el caso |
| GPX Parser: lo quito | Lee rutas GPS; nada que ver con el PC de una oficina |
| Los demás desmarcados (Plaso, Android, iOS, drones, máquinas virtuales, Cyber Triage) | Venían así y no aplican; Plaso duplica la línea de tiempo y tarda mucho |

- **Por qué importa:** cada módulo quitado es tiempo de ingesta que no se gasta en nada que pidan las preguntas, y queda escrito por qué, por si el profesor pregunta.
- **Siguiente:** esperar a que termine la ingesta y comprobar el resultado de Data Source Integrity.

### 2026-12-04 17:19 CET · Zona de trabajo: UTC

- **Pregunta:** Preparación (afecta a todas las horas del informe y a la línea temporal).
- **Esperaba:** que Autopsy muestre las horas en la misma zona en que las escribirá el grupo.

```
> Autopsy 4.23.1 › Tools › Options › View › When displaying times
-> Antes: la zona del equipo de análisis (CET)
-> Ahora: «Use another time zone» › (GMT+0:00) Etc/UTC
-> Captura: capturas/autopsy-14-zona-visualizacion-utc.png
```

| Decisión | Por qué |
|---|---|
| Trabajar en UTC | Es la referencia habitual en informes periciales, no cambia con el horario de verano (no hay horas repetidas ni que falten) y es como NTFS guarda las horas. El enunciado pide una sola zona para todo el grupo, siempre indicada |
| Cambiarlo en View | Es el ajuste que decide cómo se **muestran** las horas; el de Add Data Source no (ver la corrección de la entrada de las 15:33) |

- **Por qué importa:** sin esto, cada hora copiada de Autopsy estaría en CET y la línea temporal quedaría desplazada respecto a la del resto del grupo.
- **Durante la ingesta (visto a las 18:56, al 45 %):** aviso rojo de Autopsy, «12/04/26 17:42:46 CET Error unpacking php.tar»: el módulo Embedded File Extractor no pudo abrir `\Users\Richard\Ubuntu\Ubuntu\rootfs\usr\share\doc\apg\php.tar.gz` («Archive file can't be opened with none of the registered formats»). Es documentación de un paquete de Linux, sin relación con las sospechas, y la ingesta sigue. Lo que sí apunto para después: en el perfil hay una distribución de **WSL (Ubuntu)**, que también sale en Data Artifacts › Windows Subsystem For Linux, y lo que se hiciera dentro de ella Autopsy no lo interpreta como actividad de Windows. Captura: `autopsy-16-error-php-tar.png`. Los avisos de Autopsy van con la hora del equipo de análisis (CET), no con la zona de View.
- **Durante la ingesta (visto a las 20:49, al 88 %):** segundo aviso rojo, «12/04/26 19:20:46 CET Error unpacking Ubuntu1804.zip»: Embedded File Extractor no pudo abrir `\Users\Richard\Ubuntu1804.zip` («Archive file can't be opened with none of the registered codecs»). Encaja con la pista de WSL: un `Ubuntu1804.zip` junto a una carpeta `Ubuntu\…\rootfs` es la forma de instalar WSL a mano (descargar el paquete de la distribución y descomprimirlo). [Hipótesis: comprobar qué contiene el zip y sus fechas.] Impacto en el análisis: bajo, porque lo descomprimido ya está en la carpeta `Ubuntu`, que Autopsy sí recorre. Captura: `autopsy-17-error-ubuntu1804-zip.png`.
- **Barra parada en el 88 % (21:08):** Help › Get Ingest Progress Snapshot. 812 523 ficheros procesados, 52 045 en cola; dos hilos llevaban 5 min 44 s en Embedded File Extractor con `mandb.8.gz` y `nologin.8.gz` (páginas de manual del Ubuntu de WSL) y los otros tres, libres. Embedded File Extractor ocupa el 38 % del tiempo de la ingesta (3 h 30 min), en buena parte por los miles de `.gz` de la distribución WSL. No estaba colgada: después siguió avanzando (95 % a las 21:24). Captura: `autopsy-18-snapshot-ingesta.png`.
- **100 % a las 22:01, pero sin terminar:** la barra sigue con «(3 more...)». A las 22:27, desplegadas: «Analyzing analysis results», «Analyzing data artifacts» (sin porcentaje) y «Analyzing files» al 100 % pero todavía con un fichero en curso (`umpo.dll`). El 100 % está redondeado: quedan ficheros y tareas posteriores. Dejo la ingesta corriendo toda la noche (portátil enchufado, suspensión desactivada). Capturas: `autopsy-19-ingesta-100.png`, `autopsy-20-ingesta-100-ventana-completa.png`, `autopsy-21-tareas-finales.png`.
- **Fin del procesamiento de ficheros (tier 0): 2026-12-05 00:19:08 CET**, según el registro del caso (`Log\autopsy.log.0`): «Finished all ingest tasks for tier 0 of ingest job (data source = traidor-trabajo-eduardo.img…)»; Keyword Search se cierra a las 00:19:21 y 00:19:24. Lo leo a las 00:49 porque la ventana de Autopsy estaba en negro (fallo de dibujado ya visto a las 17:29). **No es el fin del trabajo de ingesta:** a las 00:54, ya redibujada, la ventana sigue mostrando «Analyzing analysis results» y «Analyzing data artifacts» en marcha, y en el registro no hay un mensaje de fin del trabajo completo. A las 01:01, Help › Get Ingest Progress Snapshot: los 5 hilos IDLE desde las 00:19:08 como muy tarde, todas las colas a 0, trabajo 0 en «Tier 0 shut down» con 1 295 831 ficheros procesados (captura `autopsy-22-snapshot-final.png`). A las 01:22 la barra muestra **«Data Source Integrity for traidor-trabajo-eduardo.img» al 57 %** (captura `autopsy-23-data-source-integrity-57.png`): la comprobación de los hashes corre en una fase posterior, después de procesar los ficheros, y no antes como yo suponía. 
- **Fin de la ingesta: 2026-12-05 01:26:16 CET** («Finished all ingest tasks for ingest job» y «Ingest job 0 completed», `Log\autopsy.log.0`). Duración total: 9 h 42 min 34 s desde las 15:43:42.

### 2026-12-05 01:34 CET · Resultado de Data Source Integrity

- **Pregunta:** Custodia (tercera comprobación de la copia de trabajo, con otra herramienta).
- **Esperaba:** «verified», porque Get-FileHash ya dio los tres hashes de la copia iguales a la maestra (04/12, 14:03:51).

```
> Ingest Inbox: «traidor-trabajo-eduardo.img failed integrity verification» (01:26:16)
> Log\autopsy.log.0, líneas 8073-8080:
-> 01:17:50.692  Starting hash verification of traidor-trabajo-eduardo.img
-> 01:26:16.225  Hash calculated: dfdfba2231e3fa409676b1b737474288                                   (MD5)
-> 01:26:16.225  Hash calculated: f476a81089a10f9d5393aa8c2f8bbccdb87f7d3c                           (SHA-1)
-> 01:26:16.225  Hash calculated: 66d6ee7a61ea7a986e8f6bb54b9986f79d95b5a0278bef86678ed42ace320d9b   (SHA-256)
> Comparación con los de la maestra que pegué (en mayúsculas, como los da Get-FileHash):
-> texto idéntico: no, no, no · iguales sin distinguir mayúsculas: SÍ, SÍ, SÍ
-> Capturas: autopsy-24-integrity-failed.png, autopsy-25-ingest-inbox.png, autopsy-28-detalle-integrity.png (detalle del mensaje: calculado y guardado de cada hash, marcada)
```

- **Por qué dice «failed»:** en el código fuente de Autopsy 4.23.1 (`DataSourceIntegrityIngestModule.java`, rama `autopsy-4.23.1`), la línea 254 pasa el hash calculado a minúsculas (`.toLowerCase()`) y la línea 267 lo compara con el introducido con `equals`, que distingue mayúsculas; el introducido no se normaliza. Pegué los valores en mayúsculas, así que la comparación de texto falla aunque los valores sean los mismos.
- **Conclusión:** la copia de trabajo es íntegra: los tres hashes que calcula Autopsy son los de la maestra. Es la tercera comprobación, con una tercera herramienta (sha256sum el 01/12, Get-FileHash el 04/12, Autopsy el 05/12).
- **Lección:** en Autopsy, pegar los hashes en minúsculas. Avisar al grupo antes de que añadan sus copias.
- **Por qué importa:** un «failed integrity verification» sin explicar invalidaría la cadena de custodia ante cualquier revisor; explicado con el código y los valores, demuestra lo contrario. Últimos avisos antes del final: Tika no pudo extraer texto de algunos ficheros de sistema (`imagehlp.dll`, `MSFT_NetEventWFPCaptureProvider.format.ps1xml`), sin relación con las sospechas.
- **Pendiente:** la zona del propio equipo de Richard (`SYSTEM\…\TimeZoneInformation`), para traducir a su hora local lo que haga falta (P5, horario de trabajo). [Pendiente: que el grupo confirme UTC y que cada uno lo configure en su Autopsy.] Las horas de estas notas siguen en CET (hora del equipo de análisis), como dice la cabecera.

### 2026-12-06 17:01 CET · Particiones del disco

- **Pregunta:** Custodia (fecha de adquisición de Alan, que no consta en el correo) y P3 (estructura del equipo). Antes de leer el registro hay que saber en qué volumen está Windows, sin darlo por supuesto.
- **Esperaba:** un esquema típico de Windows con una partición pequeña de arranque, la del sistema y una de recuperación.

```
> Autopsy 4.23.1 › Case › Open Recent Case › AFI-EduardoMoreno-P03 (16:45; la ventana se quedó en negro mientras cargaba, fallo de dibujado ya visto el 04/12; el registro del caso seguía escribiendo a las 16:47:40)
-> Captura: capturas/autopsy-29-caso-abierto-resumen.png (vista de conjunto: categorías y número de resultados)
> Data Sources › traidor-trabajo-eduardo.img_1 Host › traidor-trabajo-eduardo.img
-> vol1  sin asignar  0-2047
-> vol2  NTFS (0x07)  2048-104447            50 MiB     carpeta Boot (reservada del sistema)
-> vol3  NTFS (0x07)  104448-103740428       49,4 GiB   Windows, Users, Program Files…
-> vol4  sin asignar  103740429-103741439
-> vol5  tipo 0x27    103741440-104853503    543 MiB    Recovery (entorno de recuperación)
-> vol6  sin asignar  104853504-104857599
-> Captura: capturas/autopsy-30-particiones-volumenes.png (marcada)
$ python: leer el sector 0 de la copia de trabajo (solo lectura) y decodificar las 4 entradas de la tabla MBR (offset 446)
-> firma 55AA · 1) 0x80 activa, 0x07, LBA 2048, 102400 sectores · 2) 0x07, LBA 104448, 103635981 sectores · 3) 0x27, LBA 103741440, 1112064 sectores · 4) vacía
```

| Dato | Por qué |
|---|---|
| Tabla MBR, no GPT | Los tipos son bytes de MBR (0x07, 0x27) y no hay entrada 0xEE de GPT protectora |
| vol3 es la partición de Windows | Contiene `Windows` y `Users`; las colmenas del registro y los eventos están ahí |
| vol5 (0x27) | Tipo de partición oculta de recuperación de Windows (WinRE); contiene `Recovery` |
| Segunda fuente | El sector 0 leído a mano coincide con lo que muestra Autopsy: inicios, tamaños y tipos |

- **Por qué importa:** fija dónde se busca todo lo demás y documenta la estructura del disco para el informe. La letra de unidad (C:) [Pendiente: comprobar en `SYSTEM\MountedDevices`], no se da por supuesta.
- **Siguiente:** en vol3, `Windows\System32\config\SYSTEM`: primero `Select\Current` (qué ControlSet usaba el equipo) y después `ShutdownTime`.

### 2026-12-06 17:10 CET · Fechas de las colmenas del registro

- **Pregunta:** Custodia (fecha de adquisición de Alan). Segunda fuente del último apagado.
- **Esperaba:** que las colmenas del sistema tengan como fecha de modificación el último apagado, porque Windows las escribe al apagarse (en la A2.4 coincidió al segundo con `ShutdownTime`).

```
> Autopsy › vol3 › Windows › System32 › config (57 elementos; horas en UTC)
-> SYSTEM     M 2023-02-22 22:00:00   A 2023-02-22 22:00:00   C(MFT) 2023-02-20 18:26:47   B 2019-12-07 09:03:44
-> SOFTWARE   M 2023-02-22 22:00:00   A 2023-02-22 22:00:00
-> SECURITY   M 2023-02-22 22:00:00   A 2023-02-22 22:00:00
-> SAM        M 2023-02-22 21:58:05   A 2023-02-22 22:00:00
-> [current folder] (config)  M 2023-02-22 21:59:58 · TxR  M 2023-02-22 21:57:36
-> Captura: capturas/autopsy-31-colmenas-config-fechas.png (marcada)
```

- **Lectura:** la última escritura en las colmenas es del **2023-02-22 a las 22:00:00 UTC**. [Hipótesis: es el último apagado; se confirma con `ShutdownTime` y con los eventos de apagado.] El segundo exacto (22:00:00) llama la atención: no se da por bueno hasta ver si las otras fuentes coinciden.
- **Cota superior provisional:** la fecha interna de `traidor.img` en el zip, 2023-02-22 23:22:58, la mostró 7-Zip en la hora local del portátil (CET = UTC+1 en febrero), es decir, 22:22:58 UTC. Comprobado a las 17:16:

```
$ "/c/Program Files/7-Zip/7z.exe" l -slt zip/traidor.img.zip
-> Path = traidor.img · Modified = 2023-02-22 23:22:58 · Characteristics = Zip64 UT:MA:1 ux · Host OS = Unix
$ python -I (zipfile + struct): leer el campo extra 0x5455 (UT, hora Unix en UTC) de la entrada traidor.img
-> hora DOS (local de quien creó el zip): 2023-02-22 23:22:58 · UT mtime 1677104578 = 2023-02-22 22:22:58 UTC
```

  El campo UT guarda la hora en UTC: **`traidor.img` se modificó por última vez el 2023-02-22 a las 22:22:58 UTC**. La hora DOS va una hora por delante, así que el equipo que creó el zip (Unix) estaba en UTC+1. La imagen se terminó, como muy tarde, unos 23 minutos después de la última escritura en las colmenas. [Pendiente: confirmar el último apagado con `ShutdownTime` y los eventos.]
- **Por qué importa:** es la segunda fuente independiente del registro para fijar cuándo dejó de usarse el equipo, la cota inferior de la adquisición.
- **Siguiente:** abrir SYSTEM en la pestaña Application: `Select\Current` y luego `ControlSet00X\Control\Windows\ShutdownTime`.

### 2026-12-06 17:15 CET · Qué ControlSet usaba el equipo

- **Pregunta:** Custodia (fecha de adquisición) y P3. Antes de leer `ShutdownTime` hay que saber en qué ControlSet buscarlo.
- **Esperaba:** `Current = 1`, lo normal, pero sin darlo por supuesto.

```
> Autopsy › config › SYSTEM › pestaña Application (visor del registro)
-> Raíz: ActivationBroker, ControlSet001, DriverDatabase, HardwareConfig, Input, Keyboard Layout, Maps, MountedDevices, ResourceManager, ResourcePolicyStore, RNG, Select, Setup, Software, State, WaaS, WPA
-> Solo existe ControlSet001
-> Captura: capturas/autopsy-32-system-visor-raiz.png (marcada)
> ROOT › Select (4 valores; última escritura de la clave 2019-12-07 09:14:30 UTC)
-> Current        REG_DWORD 0x00000001 (1)
-> Default        REG_DWORD 0x00000001 (1)
-> Failed         REG_DWORD 0x00000000 (0)
-> LastKnownGood  REG_DWORD 0x00000001 (1)
-> Captura: capturas/autopsy-33-system-select-current.png (marcada)
```

| Valor | Qué significa |
|---|---|
| Current = 1 | El equipo arrancaba con `ControlSet001`; lo que en el sistema vivo es `CurrentControlSet` aquí es `ControlSet001` |
| Failed = 0 | No consta ningún arranque fallido que hiciera cambiar de ControlSet |
| Fecha de la clave (2019-12-07) | Coincide con la fecha de creación de las colmenas. [Hipótesis: es la fecha de la plantilla de Windows de Microsoft, no la de instalación en este equipo; la instalación se comprueba en `SOFTWARE\Microsoft\Windows NT\CurrentVersion` (InstallDate) para P3.] La clave no ha cambiado desde entonces |

- **Por qué importa:** todas las rutas `CurrentControlSet` de los apuntes (zona horaria, nombre del equipo, último apagado, USB) se leen en `ControlSet001`.
- **Siguiente:** `ControlSet001\Control\Windows` › valor `ShutdownTime`.

### 2026-12-06 17:34 CET · Último apagado: ShutdownTime

- **Pregunta:** Custodia (cota inferior de la adquisición de Alan) y cota final de la línea temporal.
- **Esperaba:** una hora justo antes de la última escritura de las colmenas (22:00:00 UTC).

```
> Autopsy › SYSTEM › Application › ROOT › ControlSet001 › Control › Windows (11 valores; última escritura de la clave 2023-02-22 21:59:59 UTC)
-> ShutdownTime  REG_BIN  A3 B1 02 02 09 47 D9 01
$ python -I: struct.unpack('<Q', bytes) -> FILETIME (intervalos de 100 ns desde 1601-01-01 UTC)
-> 133215767998149027 = 2023-02-22 21:59:59.8149027 UTC
-> Captura: capturas/autopsy-34-system-shutdowntime.png (marcada)
```

| Fuente | Hora (UTC) |
|---|---|
| `ShutdownTime` (SYSTEM) | 2023-02-22 21:59:59.8149027 |
| Última escritura de la clave `Control\Windows` | 2023-02-22 21:59:59 |
| Última modificación de SYSTEM, SOFTWARE y SECURITY (NTFS) | 2023-02-22 22:00:00 |
| Última modificación de `traidor.img` (campo UT del zip) | 2023-02-22 22:22:58 |

- **Lectura:** el último apagado registrado es el **2023-02-22 a las 21:59:59 UTC**. Las colmenas se escriben una fracción de segundo después, al cerrarse: por eso marcan 22:00:00. El segundo «redondo» que llamaba la atención a las 17:10 queda explicado: Autopsy muestra las horas NTFS sin decimales, y el apagado empezó 0,19 s antes.
- **Ventana provisional de la adquisición:** entre las 21:59:59 y las 22:22:58 UTC del 22/02/2023. [Pendiente: tercera fuente, los eventos de apagado de `System.evtx` (1074, 6006) y de `Security.evtx` (4647), y comprobar que no hay arranques posteriores, es decir, que Alan no encendió el equipo antes de hacer la imagen.]
- **Por qué importa:** cierra la línea temporal («hasta el último día de Richard en el equipo») y rellena el campo «Adquirida por» del registro de custodia con una cota justificada, a falta del dato del cliente.
- **Siguiente:** `System.evtx` en vol3 › Windows › System32 › winevt › Logs.

### 2026-12-06 17:44 CET · Fechas de los registros de eventos

- **Pregunta:** Custodia (¿hubo actividad después del último apagado?).
- **Esperaba:** ningún `.evtx` posterior a las 21:59:59 UTC.

```
> Autopsy › vol3 › Windows › System32 › winevt › Logs (150 ficheros)
-> Orden ascendente por Modified Time (17:41): los más antiguos, 2023-02-20 18:27-18:29 UTC (creación de los registros)
-> Orden descendente (17:44): los más recientes, Application.evtx y decenas más, M/C/A = 2023-02-22 21:59:59 UTC
-> Captura: capturas/autopsy-35-evtx-mas-recientes.png (marcada)
```

- **Lectura:** los registros de eventos se escribieron por última vez en el mismo segundo que `ShutdownTime`: el servicio de eventos los cierra al apagar. Ninguno tiene fecha posterior.
- ⚠️ **Corrección (17:44):** a las 17:41 dije que Windows no actualiza bien la fecha de modificación de los `.evtx` y lo deduje de la lista en orden ascendente, que solo mostraba los más antiguos. Era una conclusión precipitada: en orden descendente se ve que sí se actualizan al cerrarse. Lo que sigue siendo cierto es que la fecha del fichero no dice qué eventos contiene; para eso hay que leerlos.
- **Por qué importa:** es la cuarta fuente que sitúa el final de la actividad a las 21:59:59 UTC, y la primera que dice que nada escribió en los registros después.
- **Siguiente:** exportar `System.evtx` y `Security.evtx` y leerlos con EvtxECmd: últimos eventos (1074, 6006, 6008, 4647, 4624) y ningún arranque (6005, 12) posterior.

### 2026-12-06 17:50 CET · Últimos eventos del equipo (EvtxECmd)

- **Pregunta:** Custodia (¿qué pasó al final y hubo actividad después del apagado?). Segunda herramienta, independiente de Autopsy.
- **Esperaba:** un apagado hacia las 21:59:59 UTC y nada después.

```
> Autopsy › winevt › Logs › System.evtx y Security.evtx › clic derecho › Extract File(s) › E:\Casos\traidor\export\evtx\ (17:49)
-> Captura: capturas/autopsy-36-extraer-evtx.png
-> Captura: capturas/autopsy-37-carpeta-export-evtx.png (17:49:58, diálogo Save de Autopsy en export\evtx: System, Security y SHA256SUMS; los .evtx no se sobrescribieron: fechas 17:49:07 y 17:49:15 y sha256sum -c OK)
$ md5sum / sha256sum (export\evtx\SHA256SUMS.txt)
-> System.evtx    1118208 B  MD5 68766ef1c469f0b36a135bfdcc4dca81  SHA-256 a0b71004bb00aa5daf0e72cf045bed650d32cca62893d2a87d65cfaeacc79e8f
-> Security.evtx  5312512 B  MD5 ecea0732413eeab5efa922aa5953cb6f  SHA-256 cf4ddf6bcfec09488796f6b94dc8e187eab1689206764d65d4d37baabec60ab1
$ E:\windows\triaje\Kape\Modules\bin\EvtxECmd\EvtxECmd.exe -d E:\Casos\traidor\export\evtx --csv E:\Casos\traidor\salidas\evtxecmd --csvf eventos-system-security.csv
-> Processed 2 files in 7,9187 seconds · 7275 eventos, del 2023-02-20 18:27:25 al 2023-02-22 21:59:59.020 UTC
$ python -I E:\Casos\traidor\scripts\eventos_apagado.py salidas\evtxecmd\eventos-system-security.csv
-> 21:56:38.724  System    1074  Reinicio · «Otros (no planeado)» · LADRONERA\Richard · RuntimeBroker.exe
-> 21:56:40.911  Security  4647  Cierre de sesión · LADRONERA\Richard
-> 21:58:04.172  Security  1100 / System 6006  servicio de registro detenido
-> 21:58:05.896  System    13    Sistema operativo apagado
-> 21:58:11.761  System    12    Sistema operativo iniciado (arranque tras el reinicio)
-> 21:58:21.315  System    6005  Servicio de registro iniciado
-> 21:59:58.556  System    1074  Apagar · código 0x500ff · NT AUTHORITY\SYSTEM · winlogon.exe
-> 21:59:59.017  System    6006  Servicio de registro detenido (último evento de System)
-> Inicios de sesión interactivos de un usuario después del arranque de las 21:58:11: 0
```

- **Lectura (hechos):**
  1. **La última sesión de Richard termina el 2023-02-22 a las 21:56:40 UTC**: pide un reinicio desde su sesión (21:56:38, «no planeado») y cierra sesión.
  2. El equipo reinicia y arranca a las 21:58:11. **Nadie inicia sesión después**: solo cuentas del sistema (SYSTEM, servicios, DWM, UMFD).
  3. A las 21:59:58 se **apaga** (tipo «Apagar») desde `winlogon.exe` como SYSTEM, sin usuario con sesión iniciada. A las 21:59:59.017 se detiene el registro, y a las 21:59:59.81 Windows escribe `ShutdownTime`.
  4. No hay ningún evento posterior en System ni en Security.
- [Hipótesis: un apagado pedido por winlogon como SYSTEM sin sesión abierta suele ser el botón de apagado de la pantalla de inicio de sesión o el botón físico. Quién lo pulsó (Richard o Alan antes de la adquisición) no se puede saber con estos eventos.]
- **Conclusión para la custodia:** el equipo **no se volvió a encender** después del apagado de las 21:59:59 UTC. La adquisición de Alan es **posterior a 2023-02-22 21:59:59 UTC** y la imagen se terminó de escribir **a las 22:22:58 UTC** (campo UT del zip). [Pendiente: pedir al cliente el registro de adquisición de Alan para la hora exacta de inicio.]
- **Pistas para otras preguntas (no analizadas todavía):** el nombre del equipo pasa de `DESKTOP-DSPL6QV` a `LADRONERA` entre las 13:53:40 y las 13:53:57 del 22/02 (P3); el evento 6013 da la zona del equipo, «60, -60 Hora estándar romance» (UTC+1, pendiente de `TimeZoneInformation`); el usuario es `LADRONERA\Richard`, SID `S-1-5-21-1553725313-1940681398-2383738127-1001` (P2).
- **Por qué importa:** es la tercera fuente, con otra herramienta, y la única que dice qué pasó en los últimos minutos y que nadie usó el equipo después.
- ⚠️ **17:55:** repetí el comando en mi Git Bash (captura `evtxecmd-01-eventos-apagado-recortado.png`). La salida coincide, pero el script cortaba el detalle a 110 caracteres y no se veía `winlogon.exe` en el 1074 de las 21:59:58. Quitado el recorte del script; se repite la captura.
- **18:09:** segunda ejecución con el detalle completo: se ven `RuntimeBroker.exe` (21:56:38) y `winlogon.exe` (21:59:58). Captura: `capturas/evtxecmd-02-eventos-apagado.png` (marcada).
- **Siguiente:** rellenar el campo «Adquirida por» del registro de custodia con la ventana y sus fuentes.

### 2026-12-06 18:20 CET · ¿Se puede saber cuándo empezó la adquisición? Fiabilidad de los relojes

- **Pregunta:** Custodia (¿hay alguna forma de fijar la hora de inicio de la adquisición?).
- **Esperaba:** que no: una imagen raw no guarda metadatos, y con el equipo apagado no queda nada en el disco.

```
$ python -I (zipfile + struct) sobre zip/traidor.img.zip
-> 1 entrada (traidor.img), sin comentario de zip ni de entrada
-> cabecera local, campo UT (flags 3): mtime 2023-02-22 22:22:58 UTC · atime 2023-03-15 18:19:54 UTC
$ python -I sobre salidas/evtxecmd/eventos-system-security.csv: eventos de Microsoft-Windows-Time-Service y Kernel-General 1
-> 2023-02-22 19:54:02 (37) y 19:54:16 (35): sincronización con time.windows.com
-> 2023-02-22 19:54:16.646 Kernel-General 1: OldTime 19:54:16.6377282 → NewTime 19:54:16.6460414 (corrección de unos 8 ms)
```

- **Lectura:**
  1. El inicio exacto de la adquisición **no se puede averiguar** en la evidencia: `traidor.img` es raw (sin cabecera; un E01 sí guardaría fecha y examinador) y el equipo estaba apagado. Solo lo sabe Alan.
  2. **El reloj del portátil era fiable:** se sincronizó por NTP 2 h 6 min antes del último apagado, con una corrección de unos 8 ms. Las horas del equipo de ese día se pueden tomar como buenas.
  3. **Límite:** el 22:22:58 UTC del zip sale del reloj del equipo de Alan, que no se puede comprobar.
  4. [Hipótesis: el atime 2023-03-15 18:19:54 UTC es cuando se leyó `traidor.img` para comprimirlo, es decir, cuando se creó el zip, casi tres semanas después de la adquisición. No cambia la ventana, pero es un dato de la custodia antes de la entrega.]
- **Por qué importa:** un revisor preguntaría «¿y si el reloj estaba mal?». La sincronización NTP lo responde para el portátil; para el equipo de Alan queda declarado como límite.
- **Siguiente:** rellenar «Adquirida por» con la ventana, sus fuentes y los límites (texto propuesto al usuario a las 18:20).
- **Hecho (18:30):** texto aprobado. Campo «Adquirida por» actualizado en `custodia-borrador.md` y en `registro-custodia-P03.docx` (regenerado con `E:\Casos\traidor\scripts\rellenar_custodia.py`, 49 celdas, y comprobado leyendo el XML). El punto crítico de la fecha de adquisición queda cerrado con cota.

### 2026-12-06 18:26 CET · Zona de trabajo confirmada por el grupo

- Jesús Pedreño y Sergio Estudillo dan el visto bueno a trabajar en **UTC** (me lo confirman hoy). Mohammed Ghayat no ha respondido. La decisión de las 17:19 del 04/12 queda como la del grupo.
- **Siguiente:** zona del propio equipo de Richard en `SYSTEM\ControlSet001\Control\TimeZoneInformation`.

### 2026-12-06 18:38 CET · Zona horaria del equipo de Richard

- **Pregunta:** Preparación, punto 6 («Averiguad la zona horaria del equipo en el registro»). Sirve para traducir a la hora local de Richard lo que haga falta (P5, horario de trabajo).
- **Esperaba:** UTC+1 (Madrid), por la pista del evento 6013 (17:50): «60, -60 Hora estándar romance».

```
> Autopsy › config › SYSTEM › Application › ROOT › ControlSet001 › Control › TimeZoneInformation (10 valores; última escritura de la clave 2023-02-20 18:27:25 UTC)
-> Bias                         REG_DWORD  0xffffffc4 (-60)
-> DaylightBias                 REG_DWORD  0xffffffc4 (-60)
-> DaylightName                 REG_SZ     @tzres.dll,-301
-> DaylightStart                REG_BIN    00 00 03 00 05 00 02 00 00 00 00 00 00 00 00 00
-> StandardBias                 REG_DWORD  0x00000000 (0)
-> StandardName                 REG_SZ     @tzres.dll,-302
-> StandardStart                REG_BIN    00 00 0A 00 05 00 03 00 00 00 00 00 00 00 00 00
-> TimeZoneKeyName              REG_SZ     Romance Standard Time
-> DynamicDaylightTimeDisabled  REG_DWORD  0x00000000 (0)
-> ActiveTimeBias               REG_DWORD  0xffffffc4 (-60)
-> Captura: capturas/autopsy-38-timezoneinformation.png (marcada)
```

| Valor | Qué significa |
|---|---|
| TimeZoneKeyName = Romance Standard Time | Zona de Windows de Madrid, París, Bruselas y Copenhague |
| Bias = -60 | Windows calcula UTC = hora local + Bias: la hora estándar es UTC+1 |
| DaylightBias = -60 | En horario de verano, otra hora más: UTC+2 |
| ActiveTimeBias = -60 | Desfase en vigor cuando se escribió por última vez: UTC+1 (horario de invierno, normal en febrero) |
| DynamicDaylightTimeDisabled = 0 | El cambio de hora automático está activado |
| Fecha de la clave (2023-02-20 18:27:25) | Se escribió al instalar Windows y no se ha cambiado después |

- **Conclusión:** el portátil de Richard estaba en **Romance Standard Time (UTC+1; UTC+2 en verano)**. En febrero de 2023, hora local = UTC + 1 h. Segunda fuente: el evento 6013 de System.evtx (EvtxECmd, 17:50) dice lo mismo.
- [Pendiente: `DaylightStart` y `StandardStart` (fechas del cambio de hora). Leídos como SYSTEMTIME, los bytes que muestra Autopsy no me cuadran con el orden de campos que conozco; no los interpreto hasta comprobarlos con RECmd (plugin TimeZoneInformation).]
- **Por qué importa:** el grupo trabaja en UTC, pero para P5 («horario de trabajo») hay que saber qué hora era para Richard: las 09:00 locales de febrero son las 08:00 UTC.
- **Siguiente:** segunda fuente con RECmd sobre la colmena SYSTEM exportada.

### 2026-12-06 18:45 CET · Zona horaria con RECmd (segunda herramienta)

```
> Autopsy › config › SYSTEM, SYSTEM.LOG1 y SYSTEM.LOG2 › clic derecho › Extract File(s) › E:\Casos\traidor\export\registro\ (18:43)
-> Captura: capturas/autopsy-39-carpeta-export-registro.png
-> Tamaños iguales a los que muestra Autopsy: SYSTEM 11272192 · SYSTEM.LOG1 0 · SYSTEM.LOG2 2691072 (SHA-256 en export\registro\SHA256SUMS.txt)
$ E:\windows\triaje\Kape\Modules\bin\RECmd\RECmd.exe -f E:\Casos\traidor\export\registro\SYSTEM --kn ControlSet001\Control\TimeZoneInformation
-> RECmd version 2.0.0.0 · sin aviso de colmena sucia (no hizo falta aplicar los .LOG)
-> Last write time: 2023-02-20 18:27:25.5425417 · 10 valores
-> Bias, DaylightBias y ActiveTimeBias = 4294967236 (0xFFFFFFC4 = -60) · StandardBias = 0
-> DaylightStart 00-00-03-00-05-00-02-00-00-00-00-00-00-00-00-00 · StandardStart 00-00-0A-00-05-00-03-00-00-00-00-00-00-00-00-00
-> TimeZoneKeyName = Romance Standard Time · DynamicDaylightTimeDisabled = 0
-> Salida completa: E:\Casos\traidor\salidas\recmd\timezoneinformation.txt
```

- **Resultado:** RECmd da los mismos valores que Autopsy. La zona del equipo queda confirmada con **tres fuentes y dos herramientas**: la clave en Autopsy, la misma clave en RECmd y el evento 6013 (EvtxECmd).
- **Cambio de hora:** RECmd muestra los mismos bytes que Autopsy, así que no es un fallo de visualización. [Hipótesis: contienen el mes (03 = marzo, 0A = octubre), la semana (05 = la última) y la hora (02 y 03), es decir, la regla europea: último domingo de marzo a las 02:00 y último domingo de octubre a las 03:00. No lo confirmo campo a campo porque no coincide con el orden de SYSTEMTIME que esperaba. No afecta a febrero de 2023, que es horario de invierno sin duda.]
- **18:45:** repetí el comando de RECmd en mi Git Bash: misma salida. Captura: `capturas/recmd-01-timezoneinformation.png` (marcada).
- **Punto 6 de «Antes de empezar» cerrado:** zona del equipo = Romance Standard Time (UTC+1 en febrero de 2023); zona de trabajo del grupo = UTC (confirmada a las 18:26).

---

## 2 · Las ocho preguntas

Mapa de partida (de la pregunta al artefacto, según los apuntes de la UD2). Se corrige con lo que se encuentre.

| Pregunta | Artefactos donde buscar | Segunda fuente |
|---|---|---|
| P2 · Usuario y último inicio de sesión | `SAM` (Users), `SOFTWARE\…\ProfileList` | `Security.evtx` (4624) |
| P3 · Nombre del equipo y versión | `SYSTEM\…\ComputerName`, `SOFTWARE\…\CurrentVersion` (ojo: Windows 11 dice «Windows 10» en ProductName; mirar CurrentBuild ≥ 22000) | Otra clave o el informe de Autopsy |
| P4 · Memorias USB | `SYSTEM\…\USBSTOR`, `Enum\USB`, `MountedDevices`, propiedades 0064/0066/0067 | `setupapi.dev.log`, `NTUSER\…\MountPoints2` |
| P5 · Uso personal en horario de trabajo | Historial del navegador, UserAssist, Prefetch, LNK y Jump Lists | Otra de las fuentes de la izquierda |
| P6 · Planes de viaje | Búsquedas y descargas del navegador, correo | Documentos o reservas |
| P7 · Navegador que arranca solo | `Run`/`RunOnce` de `NTUSER` y `HKLM`, carpeta `Startup`, tareas programadas | Prefetch del navegador |
| P8 · Envío de información por correo | Cliente de correo (PST/OST, Thunderbird), webmail; palabras clave *Ligueitor*, *Social Query*, *Palomitas* | Adjuntos y ficheros de los proyectos |

[Las entradas de cada pregunta se añaden aquí, en orden, con el formato de arriba.]

### 2026-12-06 18:50 CET · P2 · La cuenta de Richard (Autopsy, OS Accounts)

- **Pregunta:** P2 («Qué usuario usaba Richard en el equipo y cuándo inició sesión por última vez»).
- **Esperaba:** una cuenta local `Richard`, por los eventos ya leídos (17:50): `LADRONERA\Richard`, SID terminado en -1001.

```
> Autopsy › OS Accounts (9 cuentas) › fila S-1-5-21-1553725313-1940681398-2383738127-1001 › pestaña OS Account
-> Login: richard · Address (SID): S-1-5-21-1553725313-1940681398-2383738127-1001 · Object ID 358
-> Home Directory: C:/Users/Richard · Realm S-1-5-21-1553725313-1940681398-2383738127 (Scope: Domain, Confidence: Known)
-> Creation Date: vacío · sin último inicio de sesión
-> Captura: capturas/p2-01-os-account-richard.png (marcada)
```

- **Lectura:** el usuario de Richard es la cuenta local **`Richard`**, RID 1001 (la primera cuenta creada a mano después de instalar Windows), con el perfil en `C:\Users\Richard`.
- ⚠️ Autopsy 4.23.1 no muestra en OS Accounts ni la fecha de creación ni el último inicio de sesión: hay que leerlos en el SAM (`SAM\Domains\Account\Users\000003E9`, valor `F`) y contrastarlos con Security.evtx.
- [Pendiente de revisar: hay otra cuenta con SID de otro dominio, S-1-5-21-3933942852-973373972-2766786355-103…, y otra del mismo equipo terminada en -10… que no se ve entera. Identificarlas antes de cerrar P2.]
- **Adelanto de Security.evtx (EvtxECmd, 17:50; segunda fuente):** la cuenta `Richard` se crea el 2023-02-20 a las 18:33:00 UTC (4720); su último inicio de sesión interactivo (4624, tipo 2) es el **2023-02-22 a las 13:55:18 UTC** como `LADRONERA\Richard`, y lo cierra a las 21:56:40 UTC (4647).
- **Siguiente:** SAM en el visor de registro de Autopsy.

### 2026-12-06 18:55 CET · P2 · Último inicio de sesión en el SAM

- **Pregunta:** P2 (último inicio de sesión de Richard).
- **Esperaba:** el 2023-02-22 a las 13:55:18 UTC, como dice el 4624 de Security.evtx.

```
> Autopsy › vol3 › Windows › System32 › config › SAM › Application › ROOT › SAM › Domains › Account › Users
-> Subclaves: 000001F4 (500, Administrador), 000001F5 (501, Invitado), 000001F7 (503, DefaultAccount), 000001F8 (504, WDAGUtilityAccount), 000003E9 (1001)
> Users › 000003E9 (5 valores; última escritura de la clave 2023-02-22 13:55:18 UTC)
-> F  REG_BINARY  03 00 01 00 00 00 00 00 6A 1C 1E 4C C5 46 D9 01 … (Autopsy no muestra el valor entero)
$ python -I: struct.unpack('<Q', bytes 8-15) -> FILETIME
-> 133215477183683690 = 2023-02-22 13:55:18.3683690 UTC
-> Captura: capturas/p2-02-sam-000003e9.png (marcada)
```

| Fuente | Último inicio de sesión de Richard (UTC) |
|---|---|
| SAM, `000003E9\F`, bytes 8-15 | 2023-02-22 13:55:18.368 |
| Última escritura de la clave `000003E9` | 2023-02-22 13:55:18 |
| Security.evtx, 4624 tipo 2, `LADRONERA\Richard` (EvtxECmd) | 2023-02-22 13:55:18.408 |

- **Lectura:** las tres fuentes coinciden en 40 ms. El último inicio de sesión de Richard fue el **2023-02-22 a las 13:55:18 UTC** (14:55:18 hora local del equipo, UTC+1), y la sesión duró hasta las 21:56:40 UTC (22:56:40 hora local).
- [Pendiente: comprobar en `Users\Names` que el RID 1001 se llama `Richard`; leer el valor `F` entero (número de inicios de sesión en el offset 0x42) con RECmd; identificar las otras dos cuentas que lista Autopsy en OS Accounts.]
- **Siguiente:** `Users › Names`.

### 2026-12-06 19:05 CET · P2 · Nombres de las cuentas en el SAM

```
> Autopsy › SAM › Application › SAM › Domains › Account › Users › Names
-> Administrador, DefaultAccount, Invitado, Richard, WDAGUtilityAccount
> Names › Richard (1 valor, (Default), tipo «REG_BI…» cortado; última escritura 2023-02-20 18:33:00 UTC)
-> Capturas: capturas/p2-03-sam-names-richard.png (marcada) y p2-03b-sam-names-richard-desplegado.png (la misma con Richard desplegado; no añade nada)
```

- **Lectura:** cinco cuentas locales; cuatro las crea Windows siempre (500, 501, 503 y 504). **Richard es la única cuenta de una persona.** La clave `Names\Richard` se escribió el 2023-02-20 a las 18:33:00 UTC, el mismo segundo que el evento 4720 («A new account was created», `DESKTOP-DSPL6QV\Richard`, 18:33:00.774): es la **fecha de creación de la cuenta**.
- El SAM guarda el RID de cada nombre en el **tipo** del valor `(Default)` (aquí debería ser 0x3E9) y Autopsy lo muestra cortado. [Pendiente: comprobarlo con RECmd, junto con el valor `F` entero y el número de inicios de sesión.]
- **Siguiente:** exportar SAM, SAM.LOG1 y SAM.LOG2 y leerlos con RECmd.

### 2026-12-06 19:10 CET · P2 · El valor F entero con RECmd (segunda herramienta)

```
> Autopsy › config › SAM, SAM.LOG1 y SAM.LOG2 › Extract File(s) › E:\Casos\traidor\export\registro\ (19:06-19:07)
-> Captura: capturas/p2-04-carpeta-export-sam.png · tamaños 65536 / 65536 / 49152, iguales a Autopsy · SHA-256 añadidos a export\registro\SHA256SUMS.txt (los de SYSTEM siguen OK)
$ RECmd.exe -f E:\Casos\traidor\export\registro\SAM --kn SAM\Domains\Account\Users\000003E9   (salida: salidas\recmd\sam-000003e9.txt)
-> Last write time: 2023-02-22 13:55:18.3683690 · 5 valores
-> F: 03-00-01-00-00-00-00-00-6A-1C-1E-4C-C5-46-D9-01-00-00-00-00-00-00-00-00-EE-52-E6-C2-59-45-D9-01-FF-FF-FF-FF-FF-FF-FF-7F-24-2D-87-54-7E-45-D9-01-E9-03-00-00-01-02-00-00-14-02-00-00-00-00-00-00-00-00-10-00-01-00-00-00-00-00-00-00-00-00-00-00 (80 bytes)
$ RECmd.exe -f …\SAM --kn SAM\Domains\Account\Users\Names\Richard   (salida: salidas\recmd\sam-names-richard.txt)
-> Last write time: 2023-02-20 18:33:00.7640952 · (default) (RegUnknown) 00-00-00-00
$ python -I: decodificar F (offsets de la estructura F del SAM)
```

| Offset de F | Campo | Valor |
|---|---|---|
| 0x08 | Último inicio de sesión | 2023-02-22 13:55:18.368 UTC |
| 0x18 | Último cambio de contraseña | 2023-02-20 18:33:00.842 UTC (al crear la cuenta) |
| 0x20 | Caducidad de la cuenta | sin límite (0x7FFFFFFFFFFFFFFF) |
| 0x28 | Último intento fallido | 2023-02-20 22:54:47.048 UTC |
| 0x30 | RID | 1001 |
| 0x42 | Número de inicios de sesión | **16** |

- **Contraste con Security.evtx (EvtxECmd):** hay **16** inicios de sesión interactivos distintos (4624 tipo 2) de Richard, del 2023-02-20 18:33:01 al 2023-02-22 13:55:18: **el mismo número que guarda el SAM**. El último fallo (4625, 2023-02-20 22:54:47.050) coincide con el campo 0x28 en 2 ms. Hay otros dos 4625 de Richard (2023-02-20 18:38:35 y 18:41:02): contraseña equivocada al teclear.
- El RID 1001 está dentro de `F` (0x30), así que no hace falta el tipo del valor de `Names\Richard` (RECmd lo da como «RegUnknown», sin el número).
- **Respuesta a P2:** el usuario de Richard era la cuenta local **`Richard`** (SID …-1001), la única cuenta de una persona en el equipo, creada el 2023-02-20 a las 18:33:00 UTC. Inició sesión 16 veces, y la última fue el **2023-02-22 a las 13:55:18 UTC (14:55:18 hora local)**; la cerró a las 21:56:40 UTC. Fuentes: SAM (Autopsy y RECmd) y Security.evtx (EvtxECmd).
- **Pista nueva, sin analizar:** un 4625 de red (tipo 3) contra la cuenta **`Invitado`** el 2023-02-22 a las 13:53:00 UTC, justo cuando el equipo se renombra a LADRONERA. [Pendiente: de dónde vino (dirección de origen) y si tiene relación con P8.] → Resuelto el 07/12 a las 22:29 (entrada de esa hora): sale de `explorer.exe` en la sesión de Richard, sin dirección remota, y `Invitado` está deshabilitada. No tiene relación con la P8.
- [Pendiente: identificar las otras dos cuentas que lista Autopsy en OS Accounts.] → Hecho a las 19:13 (entrada siguiente).
- **19:09:** repetí el comando de RECmd en mi Git Bash: misma salida. Captura `capturas/p2-05-recmd-sam-f.png` (marcada). Hice otras dos con el resto de la salida (`p2-05b`, `SupplementalCredentials`, y `p2-05c`, `ResetData`): se guardan con su hash pero **no se publican**, porque contienen credenciales cifradas y las preguntas de seguridad de la cuenta, que no responden a nada del encargo.

### 2026-12-06 19:13 CET · P2 · Las otras dos cuentas de OS Accounts

- **Pregunta:** P2 (¿Richard era el único usuario del equipo?).

```
> Autopsy › OS Accounts › S-1-5-21-3933942852-973373972-2766786355-1032 › OS Account
-> Sin login, sin nombre, sin perfil · Object ID 636960 · realm S-1-5-21-3933942852-973373972-2766786355 (no es el del equipo)
-> Captura: capturas/p2-06-os-account-sid-ajeno-1032.png (marcada)
$ rg 3933942852 en salidas\evtxecmd\eventos-system-security.csv, salidas\recmd\*.txt y export\ -> sin resultados
> Autopsy › OS Accounts › S-1-5-21-1553725313-1940681398-2383738127-1000 › OS Account
-> Sin login, sin nombre, sin perfil · Object ID 249862 · mismo realm que Richard
-> Captura: capturas/p2-07-os-account-rid-1000.png (marcada)
$ python -I sobre el CSV de EvtxECmd: eventos con el SID …-1000 y borrados de cuentas (4726)
-> 2023-02-20 18:29:45.486 4720 se crea DESKTOP-DSPL6QV\defaultuser0 · 18:30:10 7001 inicio de sesión · 18:33:45.850 4725 deshabilitada · 18:33:46 7002 cierre · 18:38:52.664 4726 borrada
```

| Cuenta | Qué es | Pruebas |
|---|---|---|
| …-1000 | `defaultuser0`, la cuenta temporal que crea Windows durante la instalación (OOBE) y que borra después | Security.evtx: 4720, 4725 y 4726 del 2023-02-20; no está en el SAM (Names solo tiene 5 nombres) |
| S-1-5-21-3933942852-…-1032 | SID de otro equipo o dominio; no inició sesión en este | No aparece en Security.evtx ni en el SAM. [Hipótesis: Autopsy crea una cuenta por cada SID propietario de ficheros en NTFS; serían ficheros creados en otro equipo Windows. Pendiente: averiguar qué ficheros son; si fueran documentos de los proyectos de InnovaTech, importaría para P8] |

- **Conclusión de P2:** Richard es la **única persona** con cuenta y sesiones en el equipo. Las demás cuentas son de Windows (500, 501, 503, 504 y defaultuser0, ya borrada) o un SID ajeno que no inició sesión.

### 2026-12-06 19:17 CET · P3 · Nombre del equipo

- **Pregunta:** P3 («El nombre del equipo y la versión del sistema operativo»).
- **Esperaba:** LADRONERA, renombrado desde DESKTOP-DSPL6QV el 22/02 hacia las 13:53 (pista de los eventos 6005/6006, 17:50).

```
> Autopsy › Data Artifacts › Operating System Information (1) › fila traidor-trabajo-eduardo.img › pestaña Data Artifacts
-> Name LADRONERA · Program Name «Windows 10 Pro Education N» · AMD64 · Path C:\Windows · Product ID 00378-50000-00001-AA619 · Owner Richard (fuente: Recent Activity)
-> Captura: capturas/p3-01-os-information.png (marcada)
$ RECmd.exe -f E:\Casos\traidor\export\registro\SYSTEM --kn ControlSet001\Control\ComputerName\ComputerName   (salida: salidas\recmd\computername.txt)
-> Last write time: 2023-02-22 13:53:33.1743918
-> ComputerName (RegSz) = LADRONERA · Slack: 50-00-4C-00-36-00-51-00-56-00-00-00-C0-88-5B-00
```

- **Lectura:** el equipo se llama **LADRONERA**. La clave se escribió por última vez a las 13:53:33 UTC del 22/02, en el reinicio de las 13:53 (1074 a las 13:53:38). En el **slack** del valor quedan los bytes UTF-16 «PL6QV», que son el final del nombre anterior, `DESKTOP-DSPL6QV`: un resto del nombre viejo dentro de la propia celda. Los eventos dicen lo mismo: `Computer: DESKTOP-DSPL6QV` hasta las 13:53:40 y `Ladronera` desde las 13:53:57 (6005).
- [Hipótesis: el nombre «LADRONERA» lo puso alguien con permisos de administrador desde la sesión de Richard (la única); falta ver si hay rastro de quién lo hizo (evento 4624/4688 o actividad de la sesión). Que Richard eligiera ese nombre dice algo, pero no es una prueba de nada por sí solo.]
- **Siguiente:** la versión: `SOFTWARE\Microsoft\Windows NT\CurrentVersion` (CurrentBuild, DisplayVersion, UBR, EditionID, InstallDate).

### 2026-12-06 19:22 CET · P3 · Versión de Windows

- **Esperaba:** «Windows 10» en ProductName, que en Windows 11 también aparece; la versión real la da CurrentBuild (22000 o más = Windows 11).

```
> Autopsy › config › SOFTWARE › Application › Microsoft › Windows NT › CurrentVersion (32 valores; última escritura 2023-02-22 21:58:20 UTC)
-> CurrentBuild 19045 · CurrentBuildNumber 19045 · DisplayVersion 22H2 · UBR 0xa2c (2604) · CurrentMajorVersionNumber 10 · CurrentMinorVersionNumber 0
-> EditionID ProfessionalEducationN · CompositionEditionID EnterpriseN · ProductName «Windows 10 Pro Education N» · InstallationType Client
-> BuildLab 19041.vb_release.191206-1406 · ReleaseId 2009 · ProductId 00378-50000-00001-AA619 · RegisteredOwner Richard
-> InstallDate 0x63f3bc29 (1676917801) · InstallTime 0x01d9455958329c47 (133213914018257991)
-> Capturas: capturas/p3-02-software-currentversion-1.png y p3-03-software-currentversion-2.png (la segunda, marcada)
$ python -I: InstallDate (segundos Unix) y InstallTime (FILETIME)
-> InstallDate 2023-02-20 18:30:01 UTC · InstallTime 2023-02-20 18:30:01.8257991 UTC
$ python -I sobre el CSV de EvtxECmd: eventos 6009 (versión del sistema en cada arranque), 12 en total
-> el último, 2023-02-22 21:58:21: «10.00., 19045, Multiprocessor Free, 0»
```

- **Lectura:** **Windows 10 Pro Education N, versión 22H2, compilación 19045.2604, 64 bits (AMD64)**. CurrentBuild 19045 es menor que 22000, así que es Windows 10 de verdad: la trampa de ProductName no aplica aquí, pero había que comprobarlo. Segunda fuente: el evento 6009 de System.evtx da la misma compilación (19045) en cada arranque.
- **Fecha de instalación de Windows: 2023-02-20 18:30:01 UTC** (InstallDate e InstallTime coinciden), tres minutos antes de crearse la cuenta de Richard (18:33:00). El sistema se instaló dos días antes del último día de Richard. [Pendiente para la línea temporal: si es una reinstalación del portátil corporativo y por qué, con qué datos de antes (si hay alguno).]
- **Respuesta a P3:** el equipo se llama **LADRONERA** (antes **DESKTOP-DSPL6QV**; renombrado el 2023-02-22 a las 13:53 UTC) y tiene **Windows 10 Pro Education N 22H2 (compilación 19045.2604, 64 bits)**, instalado el 2023-02-20 a las 18:30:01 UTC.

### 2026-12-06 19:30 CET · P4 · Dispositivos USB en Autopsy

- **Pregunta:** P4 («Si conectó alguna memoria USB, cuál y cuándo»).
- **Esperaba:** alguna memoria en USBSTOR, sin saber cuál.

```
> Autopsy › Data Artifacts › USB Device Attached (3) (fuente: SYSTEM)
-> 2023-02-22 21:58:13 UTC · (sin fabricante) · ROOT_HUB30 · 4&24054718&0&0
-> 2023-02-22 00:27:42 UTC · Kingston Technology · DataTraveler 100 G3/G4/SE9 G2/50 · 002618525C8EF0B0E87D2853
-> 2023-02-22 21:58:14 UTC · VirtualBox · USB Tablet · 5&12c8f4c0&0&1
-> Captura: capturas/p4-01-usb-device-attached.png (marcada)
```

- **Lectura:** solo uno es una memoria: **Kingston DataTraveler 100 G3/G4/SE9 G2/50, n.º de serie 002618525C8EF0B0E87D2853**. ROOT_HUB30 es el concentrador USB raíz y «VirtualBox USB Tablet» es el dispositivo de entrada que emula VirtualBox. **El equipo analizado es una máquina virtual de VirtualBox**, lo que se declara como observación en el informe (no cambia el método, pero explica dispositivos y fechas de instalación).
- La fecha de Autopsy (2023-02-22 00:27:42 UTC = 01:27:42 hora local) es la última escritura de una clave, no necesariamente la conexión. [Pendiente: USBSTOR, propiedades 0064 (primera instalación), 0066 (última conexión) y 0067 (última retirada); letra de unidad y nombre de volumen (MountedDevices, Windows Portable Devices, EMDMgmt); usuario (MountPoints2 en NTUSER.DAT de Richard); `setupapi.dev.log`; y qué ficheros se abrieron desde la memoria (LNK, Jump Lists, Shellbags).]

### 2026-12-06 19:40 CET · P4 · USBSTOR y fechas de conexión de la Kingston

```
> Autopsy › SYSTEM › Application › ControlSet001 › Enum › USBSTOR (1 subclave; última escritura 2023-02-20 20:09:49 UTC)
-> Disk&Ven_Kingston&Prod_DataTraveler_3.0&Rev_ (única)
-> Captura: capturas/p4-02-usbstor.png (marcada)
$ RECmd.exe -f export\registro\SYSTEM --sk 002618525C8EF0B0E87D2853   -> 9 claves con el n.º de serie: Enum\USBSTOR, Enum\USB\VID_0951&PID_1666, Enum\STORAGE\Volume y 6 en Control\DeviceClasses
$ RECmd.exe … --kn …\USBSTOR\Disk&Ven_Kingston&Prod_DataTraveler_3.0&Rev_\002618525C8EF0B0E87D2853&0\Properties\{83da6326-97a6-4088-9453-a1923f573b29}\00XX   (lanzado desde python con subprocess: en Git Bash las llaves y el & rompían el argumento; salidas en salidas\recmd\usbstor-kingston-00XX.txt)
-> 0064 (primera instalación)   RegFileTime 20/02/2023 20:09:49 +00:00
-> 0066 (última conexión)       RegFileTime 22/02/2023 0:27:42 +00:00
-> 0067 (última retirada)       sin valor (la clave existe, escrita a las 00:27:42.53, con 0 valores)
```

| Hecho | UTC | Hora local (UTC+1) |
|---|---|---|
| Primera conexión de la Kingston (0064) | 2023-02-20 20:09:49 | 21:09:49 |
| Última conexión (0066) | 2023-02-22 00:27:42 | 01:27:42 |
| Última retirada (0067) | no consta | — |

- **Lectura:** la memoria Kingston DataTraveler (VID 0951, PID 1666, serie 002618525C8EF0B0E87D2853) se conectó por primera vez el **20/02 a las 20:09:49 UTC**, menos de dos horas después de instalarse Windows, y por última vez el **22/02 a las 00:27:42 UTC (01:27 de la madrugada, hora local)**. No consta la retirada. [Hipótesis: se desconectó con el equipo apagado, o al quitarla de la máquina virtual; no se puede saber con esto.] Las dos conexiones son fuera del horario de trabajo. **→ Corregido el 07/12 a las 15:45 (nota «Conclusión de la P4»):** 0064 y 0066 son la **primera y la última** conexión, no las únicas: los 1006 muestran al menos dos más (21/02 23:39:16 y 22/02 00:04:11). Y el enunciado no fija el horario de trabajo de Richard (ver la P5), así que «fuera del horario» no se puede afirmar. Solo se puede decir que fueron de noche y de madrugada, en hora local.
- **19:38 · Confirmado en Autopsy:** 0064 = `80 39 65 49 67 45 D9 01` = 2023-02-20 20:09:49.946 UTC; 0066 = `40 81 30 7A 54 46 D9 01` = 2023-02-22 00:27:42.534 UTC; 0067 sin valores (escrita a las 00:27:42 UTC). Capturas `p4-03-usbstor-0064.png`, `p4-04-usbstor-0066.png` y `p4-05-usbstor-0067.png` (marcadas). Coinciden con RECmd.
- **19:40 · Letra de unidad:** `RECmd.exe -f export\registro\SYSTEM --kn MountedDevices` (salida `salidas\recmd\mounteddevices.txt`): `\DosDevices\E:` y `\??\Volume{6ea50e59-b155-11ed-bd23-080027a836fe}` apuntan a `USBSTOR#Disk&Ven_Kingston&Prod_DataTraveler_3.0&Rev_#002618525C8EF0B0E87D2853&0`. **La memoria fue la unidad E:.** (`D:` es el CD-ROM virtual de VirtualBox, `VBOX CD-ROM`; el GUID del volumen termina en 080027…, el prefijo de MAC de VirtualBox.)

### 2026-12-06 19:42 CET · P4 · Qué se abrió desde E: (Recent Documents)

```
> Autopsy › Data Artifacts › Recent Documents (55) › ordenado por Path
-> E:\social-query.7z                                                        social-query.lnk            2023-02-22 17:05:58 UTC
-> E:\social-query.7z                                                        social-query.7z.lnk         0000-00-00
-> E:\social-query-2.0\social-query-2.0\social-query-view\… (pom.xml)        pom.lnk                     2023-02-22 00:05:50 UTC
-> E:\social-query-2.0\social-query-2.0\social-query-view                    social-query-view.lnk       2023-02-22 00:06:37 UTC
-> E:\social-query-2.0\social-query-2.0\social-query-model…                  social-query-model.lnk      2023-02-22 00:05:50 UTC
-> E:\social-query-2.0\social-query-2.0\social-query-contr…                  social-query-controller.lnk 2023-02-22 00:06:30 UTC
-> E:\social-query-2.0\social-query-2.0\pom.xml, …\social-query-2.0, E:\social-query-2.0  (sin fecha)
-> E:\   E.lnk 2023-02-22 17:04:55 UTC · .lnk (sin fecha) · «Mantemento (E).lnk» 2023-02-22 00:28:06 UTC
-> Capturas: capturas/p4-06-recent-documents-1.png (marcada como p4-06-recent-documents.png) y p4-07-recent-documents-2.png (resto de la lista: C:\Users\Richard\Proyectos\…, Downloads\pulseaudio-1.1, Ubuntu…)
```

- **Lectura (hechos):** en el perfil de Richard hay accesos directos a ficheros y carpetas de la unidad **E:** (la Kingston, según MountedDevices), con etiqueta de volumen **«Mantemento»**: una carpeta **`social-query-2.0`** con la estructura de un proyecto Maven (módulos view, model y controller, `pom.xml`) y un comprimido **`E:\social-query.7z`**. **Social Query es uno de los tres proyectos de InnovaTech que nombra el cliente.**
- ⚠️ **Contradicción por resolver:** la última conexión registrada (0066) es a las 00:27:42 UTC, pero hay accesos a `E:\` a las 17:04:55 y a `social-query.7z` a las 17:05:58, y los del proyecto (00:05-00:06) son anteriores a esa conexión. [Hipótesis A: la memoria siguió conectada desde la madrugada hasta la tarde (la VM puede mantener el USB entre reinicios). Hipótesis B: «Date Accessed» de Autopsy no es el acceso al fichero de destino. No se elige hasta leer los LNK con LECmd y los eventos de conexión.]
- [Pendiente: exportar la carpeta Recent de Richard y leerla con LECmd (fechas del destino, serie y etiqueta del volumen, tamaño de social-query.7z); eventos de conexión USB (Microsoft-Windows-Partition%4Diagnostic.evtx, 1006; Kernel-PnP); Shellbags de E:; y si `social-query.7z` se creó en el equipo (¿se comprimió en C: y se copió a E:?). Esto conecta P4 con P8.]
- [Pendiente (sustituye al anterior): captura de MountedDevices en Autopsy; letra de unidad y nombre del volumen; si se usó desde la sesión de Richard (MountPoints2); qué ficheros se abrieron o copiaron desde o hacia la memoria (LNK, Jump Lists, Shellbags, `setupapi.dev.log`).]

### 2026-12-06 19:58 CET · P4 · Conexiones de la Kingston en los registros de eventos (Partition y Kernel-PnP)

- **Pregunta:** P4, y resolver la contradicción de las 19:42 (0066 a las 00:27:42 frente a accesos a `E:` a las 17:04-17:05).
- **Esperaba:** eventos 1006 con el n.º de serie de la Kingston; si la hipótesis A fuera cierta, alguna conexión durante el día 22.

```
> Autopsy › Windows › System32 › winevt › Logs › Microsoft-Windows-Partition%4Diagnostic.evtx (1 118 208 B) › Extract File(s) › E:\Casos\traidor\export\evtx\ (19:53:31)
-> Captura: capturas/p4-08-partition-diagnostic.png
> ⚠️ Error (19:54): extraje Microsoft-Windows-Kernel-PnP%4Driver Watchdog.evtx en lugar de %4Configuration (están seguidos en la lista). Pesa 69 632 B y Extracted Text solo muestra ElfFile/ElfChnk: está vacío. Se deja en export\evtx (no se borra) y no se usa.
-> Capturas: capturas/p4-09-pnp-driver-watchdog-error.png, capturas/p4-10-save-driver-watchdog-error.png
> Autopsy › … › Microsoft-Windows-Kernel-PnP%4Configuration.evtx (1 052 672 B) › Extract File(s) › export\evtx\ (19:57)
-> Capturas: capturas/p4-11-pnp-configuration.png, capturas/p4-12-save-pnp-configuration.png
$ sha256sum / md5sum (añadidos a export\evtx\SHA256SUMS.txt)
-> Partition%4Diagnostic.evtx       MD5 84db4abfe3efee05a9797cc375ac8c1b  SHA-256 d18ec388155d24e578278b42ea80e12ea6575c6a1059b1f7994dea734e88925c
-> Kernel-PnP%4Configuration.evtx   MD5 776086ee8ca210054e0cc2e3b2b8156e  SHA-256 5904e0e578befc645743fd5b21d2684f7adeed97e7b80673125e8aa8a77ebaf1
-> Kernel-PnP%4Driver Watchdog.evtx MD5 1f83dae35478669aef357fe90594264a  SHA-256 f5f9e97a6b1ec8d46a9bd5b9d4ccae96521b85517b0337b248814d2e974a968b (el erróneo)
$ EvtxECmd.exe -f export\evtx\Microsoft-Windows-Partition%4Diagnostic.evtx --csv salidas\evtxecmd --csvf partition-diagnostic.csv
-> 18 eventos, todos 1006
$ EvtxECmd.exe -f export\evtx\Microsoft-Windows-Kernel-PnP%4Configuration.evtx --csv salidas\evtxecmd --csvf kernel-pnp-configuration.csv
-> 133 eventos (400, 410, 420, 430)
```

Eventos 1006 de la Kingston (Model `DataTraveler 3.0`, Manufacturer `Kingston`, ParentId `USB\VID_0951&PID_1666\002618525C8EF0B0E87D2853`, RegistryId `6ea50e58-b155-11ed-bd23-080027a836fe`):

| EventRecordId | UTC | Hora local | Capacity |
|---|---|---|---|
| 5 | 2023-02-20 20:09:49.966 | 21:09:49 | 15 472 047 104 |
| 6 | 2023-02-20 20:10:13.574 | 21:10:13 | 15 472 047 104 |
| 10 | 2023-02-21 23:39:16.309 | 00:39:16 (día 22) | 15 472 047 104 |
| 12 | 2023-02-22 00:04:11.007 | 01:04:11 | 15 472 047 104 |
| 13 | 2023-02-22 00:26:33.093 | 01:26:33 | **0** |
| 14 | 2023-02-22 00:27:42.562 | 01:27:42 | 15 472 047 104 |

Los otros 12 eventos 1006 son el disco `VBOX HARDDISK` (50 GiB) y salen cada vez que arranca el equipo (horas UTC): 18:27, 18:29, 18:38, 19:33 y 22:54 del 20/02; 13:10, 23:18 y 23:45 del 21/02; 00:59:19, 13:52:20, 13:53:49 y 21:58:12 del 22/02. Coinciden con los eventos 12 (arranque) de System.evtx.

Kernel-PnP: a las 2023-02-20 20:09:49.93 UTC Windows instala la pila de la memoria por primera vez (400/410 `USBSTOR` → 400/410 `disk` con ParentDeviceInstanceId `USB\VID_0951&PID_1666\002618525C8EF0B0E87D2853` → 400/410 `volume`). No hay más eventos PnP de la Kingston (los demás son de la VM).

- **Lectura (hechos):**
  - **Tres fuentes independientes coinciden en la primera conexión: 2023-02-20 20:09:49 UTC** (0064 del USBSTOR, 1006 n.º 5 y la instalación del controlador en Kernel-PnP).
  - **El último 1006 de la Kingston (00:27:42.56) coincide con el 0066 del USBSTOR (00:27:42.53).** Dos fuentes para la última conexión.
  - **Después de las 00:27:42 del 22/02 no hay ningún evento de la Kingston**, aunque el equipo arrancó cuatro veces más (00:59, 13:52, 13:53 y 21:58) y en cada arranque se registra el disco de la VM.
  - Los accesos al proyecto (`pom.lnk` 00:05:50, `social-query-controller.lnk` 00:06:30, `social-query-view.lnk` 00:06:37) son de **justo después de la conexión de las 00:04:11**, y `Mantemento (E).lnk` (00:28:06) es de 24 segundos después de la de las 00:27:42. Encajan.
- **Contradicción de las 19:42, en parte resuelta:** la **hipótesis A** («la memoria siguió conectada hasta la tarde») **queda descartada para los arranques**: si hubiera estado conectada al arrancar a las 00:59, 13:52, 13:53 o 21:58, Windows la habría vuelto a enumerar y habría un 1006, como pasa con el disco de la VM. [Inferencia, con esa premisa: la memoria se quitó entre las 00:27:42 y el apagado de las 00:58:56 del 22/02.] Queda sin explicar qué son las horas de las 17:04:55 (`E.lnk`) y 17:05:58 (`social-query.lnk`): a esas horas la memoria no estaba conectada según estos registros. [Hipótesis B, que ahora es la principal: son fechas del propio acceso directo (por ejemplo, Richard intentó abrir `E:\` y `social-query.7z` sin la memoria, o se modificó el .lnk) y no accesos al destino. Se comprueba con LECmd.]
- [Hipótesis: el 1006 con Capacity 0 de las 00:26:33 corresponde a una retirada o a un cambio del medio, y la memoria se volvió a conectar 69 s después. No lo afirmo sin una fuente que explique ese campo.]
- **Dato para la P3:** en los primeros eventos de Kernel-PnP (y en System.evtx, 6005 y 1074 de las 18:27-18:29 del 20/02) el equipo se llama **`WIN-GCKAOQM51UM`**: es el nombre que pone la instalación de Windows antes de `DESKTOP-DSPL6QV`. Secuencia de nombres: WIN-GCKAOQM51UM → DESKTOP-DSPL6QV (20/02, 18:29) → LADRONERA (22/02, 13:53).
- **Siguiente:** exportar `C:\Users\Richard\AppData\Roaming\Microsoft\Windows\Recent` (con `AutomaticDestinations`) y pasar LECmd/JLECmd para ver qué son las horas de las 17:04-17:05, el n.º de serie y la etiqueta del volumen dentro de los LNK y el tamaño de `social-query.7z`.

### 2026-12-06 20:04 CET · P4 · Accesos directos y Jump Lists de Richard (LECmd y JLECmd)

- **Pregunta:** P4. Qué se hizo con la memoria y qué son las horas de las 17:04-17:06 del 22/02.
- **Esperaba:** en los LNK, la serie y la etiqueta del volumen y las fechas del destino; en los de las 17:04, quizá sin datos del destino si la memoria no estaba.

```
> Autopsy › Users › Richard › AppData › Roaming › Microsoft › Windows › Recent (38) › clic derecho › Extract File(s) › E:\Casos\traidor\export\ (20:02)
-> Capturas: capturas/p4-13-extraer-recent.png, capturas/p4-14-save-recent.png, capturas/p4-15-contenido-recent.png
-> 98 ficheros (33 .lnk, 41 «-slack» que Autopsy añade con el espacio sobrante del clúster, AutomaticDestinations y CustomDestinations)
$ sha256sum de los 98 -> export\Recent-SHA256SUMS.txt (SHA-256 del listado: 28398fec2a782a881cb03da11557036a26d54d15aca850ecb05f355b80a7c82d)
$ E:\windows\triaje\Kape\Modules\bin\LECmd.exe -d E:\Casos\traidor\export\Recent --csv E:\Casos\traidor\salidas\lecmd --csvf lnk-recent.csv -q
-> Processed 33 out of 33 files · SHA-256 12396fa4cfa1090c2debdad843f24210c047dbf1dbb2d7cab253ee8851e2697f
$ E:\windows\triaje\Kape\Modules\bin\JLECmd.exe -d E:\Casos\traidor\export\Recent --csv E:\Casos\traidor\salidas\lecmd -q
-> 20261206190408_AutomaticDestinations.csv (SHA-256 36318fc2…5553992) y 20261206190408_CustomDestinations.csv (SHA-256 085ef4bd…bb6974)
```

Nota: en LECmd, «SourceCreated/Modified/Accessed» son las fechas de la COPIA exportada (06/12/2026) y no sirven. Las fechas útiles son las del destino (Target…), que el .lnk guarda dentro, y las de las entradas de las Jump Lists.

Lo que guardan los LNK y las Jump Lists sobre la memoria (todas con **DriveType Removable, VolumeSerialNumber 527AA3DB, VolumeLabel «Mantemento»**):

| Destino | Creado en E: (UTC) | Modificado | Accedido | Tamaño | Fuente |
|---|---|---|---|---|---|
| `E:\` (raíz del volumen) | 2022-02-06 16:06:45 | 2023-02-22 00:27:21 | 00:28:06 | — | `Mantemento (E).lnk` |
| `E:\social-query-2.0` | **2023-02-22 00:04:56** | 00:04:57 | 00:05:54 | — | Jump List del Explorador |
| `E:\social-query-2.0\social-query-2.0` | **2023-02-22 00:04:57** | 00:05:54 | 00:06:20 | — | `social-query-2.0.lnk` y Jump List |
| `…\social-query-model` | 00:04:57 | 00:05:11 | 00:05:49 | — | `social-query-model.lnk` y Jump List |
| `…\social-query-view` | 00:05:11 | 00:05:21 | 00:06:37 | — | Jump List del Explorador |
| `…\social-query-controller` | 00:05:43 | 00:05:46 | 00:06:30 | — | `social-query-controller.lnk` y Jump List |
| `…\pom.xml` (4: raíz, model, view, controller) | 2013-05-08 a 2015-09-12 | igual | igual | 905 a 18 538 B | Quick Access |
| **`E:\social-query.7z`** | **2023-02-22 00:27:21** | **00:27:26** | 00:27:21 | **27 386 000 B** | Quick Access (4 interacciones) |

Las entradas de las 17:04-17:06 del 22/02 son distintas: `E.lnk`, `social-query.lnk`, `pom.lnk` y `social-query-view.lnk` (LECmd) y las entradas de Jump List de Internet Explorer (17:06:40), Bloc de notas (17:06:46) y una AppId desconocida (17:06:55) tienen **DriveType (None), sin serie, sin etiqueta y sin fechas del destino**: solo la ruta `My Computer\E:\…`. La de Quick Access de `social-query.7z` se actualizó por última vez a las 17:06:55.

- **Lectura (hechos):**
  - **La memoria es la misma en todo:** volumen con n.º de serie **527AA3DB** y etiqueta **«Mantemento»**. Es el número de serie del sistema de ficheros (cambia si se formatea), no el de hardware `002618525C8EF0B0E87D2853`. La relación entre los dos la da que `E:` era la Kingston (MountedDevices, nota de las 19:40).
  - **La carpeta `social-query-2.0` se creó EN la memoria el 22/02 entre las 00:04:56 y las 00:05:46**, 45 segundos después de la conexión de las 00:04:11. Los `pom.xml` conservan fechas de 2013 y 2015, que son las del proyecto original.
  - **`social-query.7z` (27 386 000 B, unos 26 MiB) se creó en la memoria el 22/02 a las 00:27:21 y se terminó de escribir a las 00:27:26.** La raíz `E:\` cambió a las 00:27:21, la misma hora.
  - Las entradas de las 17:04-17:06 no tienen datos del destino. Encaja con que **a esa hora la memoria no estaba conectada** (ningún 1006 después de las 00:27:42) y Windows no pudo leer el destino. [Interpretación: Richard intentó volver a abrir `E:\`, `social-query.7z` y un `pom.xml` desde los recientes, con Internet Explorer y el Bloc de notas, entre las 17:04 y las 17:06, sin la memoria puesta. Falta ver las fechas del propio .lnk en la imagen (Autopsy) para cerrarlo.]
- ⚠️ **Corrección de mi hipótesis de las 19:58:** dije que el 1006 con Capacity 0 de las 00:26:33 podía ser una retirada. **No cuadra**: `social-query.7z` se escribió en E: a las 00:27:21, entre ese evento (00:26:33) y el siguiente (00:27:42). Si la memoria se hubiera retirado a las 00:26:33, no se habría podido escribir en ella a las 00:27:21. Ese evento queda sin explicar. [Hipótesis nueva, sin comprobar: el 1006 se registra también cuando cambia algo en la tabla de particiones o el volumen, no solo al conectar.] **→ Superado el 07/12 a las 16:37 (nota «Fuente: el 1006 con Capacity 0 es una retirada»):** según Senturean, un 1006 con Capacity 0 **sí** es una retirada. Este razonamiento suponía que el `.7z` se escribió en este equipo. Con la retirada a las 00:26:33 y la reconexión a las 00:27:42, la lectura pasa a ser la contraria: el `.7z` (00:27:21-00:27:26) se escribió con la memoria **fuera** de este equipo [inferencia: en otro equipo].
- **Dato aparte:** la raíz del volumen se creó el 2022-02-06 16:06:45 UTC, un año antes de instalarse Windows. La memoria ya estaba formateada y en uso antes de este equipo. [`Mantemento (E).lnk` tiene TrackerCreatedOn 2022-04-29 15:23:55 con MachineID desktop-dspl6qv; no lo interpreto sin leer cómo se forma ese campo.]
- **20:09 · Fechas de `E.lnk` en la imagen (Autopsy, carpeta Recent):** Created **2023-02-22 17:04:55 UTC**, Modified/Change/Access **17:06:55 UTC**, 129 B; Extracted Text solo contiene `/E:\`. Captura `capturas/p4-16-e-lnk-fechas.png`. El acceso directo a `E:\` se creó a las 17:04:55, cuando la memoria llevaba más de 16 horas sin conectarse (último 1006 a las 00:27:42), y por eso solo guarda la ruta. Su modificación (17:06:55) coincide al segundo con la última actualización de las entradas de Jump List de `E:\` y `social-query.7z`. **Dos fuentes (fechas del .lnk en la imagen y Jump Lists) para la actividad de las 17:04-17:06 sobre rutas de E: sin la memoria conectada.**
- **20:22 · Búsqueda de `social-query` en toda la imagen:** `Tools › File Search by Attributes › Name = social-query` (sin otros filtros; incluye borrados y asignados). Capturas `capturas/p4-17-busqueda-nombre.png` y `capturas/p4-18-resultados-social-query.png`. **15 resultados, y TODOS son accesos directos (.lnk y su «-slack»)**: 8 con fecha (5 .lnk de `Recent` y 3 «-slack», de las 00:05:50 a las 17:06:55 del 22/02) y 7 con fechas 0000-00-00. [Hipótesis: esos 7 son los LNK que Autopsy saca de dentro de las Jump Lists, que no tienen fechas propias; comprobarlo con la ruta en File Metadata.] **No aparece ninguna carpeta ni fichero llamado `social-query*` fuera de los accesos directos: ni el proyecto ni `social-query.7z` en C:, ni en la distribución WSL, ni borrados con el nombre intacto.**
  - **Límites de esta búsqueda:** solo mira el nombre. No encuentra copias con otro nombre, ficheros dentro de comprimidos ni borrados cuya entrada de la MFT ya se reutilizó. Que no aparezca no prueba que nunca estuvo en el disco.
  - [Hipótesis para la P8: el proyecto llegó a la memoria desde fuera del disco C: (otra unidad, la red o la propia memoria, comprimido), o estuvo en C: con otro nombre. Siguientes fuentes: $MFT/$UsnJrnl de C: (MFTECmd) buscando `social-query` y `.7z` del 22/02 entre las 00:00 y las 00:30, y el historial de 7-Zip en NTUSER (`Software\7-Zip`).]

### 2026-12-06 20:30 CET · P4 · ¿Pasó Social Query por C:? ($MFT con MFTECmd)

- **Pregunta:** P4 (y P8). Si el proyecto o `social-query.7z` estuvieron en C: con otro nombre, y con qué se creó el 7z.
- **Esperaba:** si el 7z se hizo en el equipo, un `.7z` en C: (o borrado) y la ejecución de un compresor hacia las 00:27 del 22/02.

```
> Autopsy › vol3 (NTFS, el C: con Users y Windows) › $MFT (425 984 000 B) › Extract File(s) › E:\Casos\traidor\export\ntfs\ (20:27:34)
-> Capturas: capturas/p4-19-mft-seleccionado.png, capturas/p4-20-mft-exportado.png
$ sha256sum / md5sum (export\ntfs\SHA256SUMS.txt)
-> $MFT  425 984 000 B  MD5 4be0da0dc81e697e25fed7e4ae6be1a3  SHA-256 b1bfdc52b834eb29779f8406aec97e8f83e29fe0cb3fd31f2ed31ba1be1c3f97
$ E:\windows\triaje\Kape\Modules\bin\MFTECmd.exe -f E:\Casos\traidor\export\ntfs\$MFT --csv E:\Casos\traidor\salidas\mftecmd --csvf mft.csv
-> FILE records found: 415.087 (Free records: 722) · 9,5 s · mft.csv SHA-256 f3b94fd190cbed0e9af611520b36a94fd8e8d266a492b8150c40b8845f885fb9
$ python -I -X utf8 E:\Casos\traidor\scripts\mft_buscar_social.py salidas\mftecmd\mft.csv     (nombres con «social», comprimidos, tamaño 27 386 000, creados entre 23:55 y 00:35)
$ python -I -X utf8 E:\Casos\traidor\scripts\mft_franja_usb.py salidas\mftecmd\mft.csv        (Prefetch, Descargas, Temp, Recent… creados entre 23:35 y 00:40)
$ python -I -X utf8 E:\Casos\traidor\scripts\mft_compresores.py salidas\mftecmd\mft.csv       (7-Zip, WinRAR, Opera en Prefetch y cualquier .7z)
```

Resultados (fechas $STANDARD_INFORMATION de la MFT, UTC):

| Hecho | UTC |
|---|---|
| «social» en nombres de C: | solo los 5 accesos directos de `Recent` (y ficheros de Windows, Edge y Firefox que no tienen que ver: `socialapis.dll`, listas de rastreo «social-track») |
| Ficheros `.7z` en C: (en uso o borrados con entrada en la MFT) | **ninguno** |
| Fichero de 27 386 000 B en C: | **ninguno** |
| Opera crea la base de datos de `https://drive.google.com` (IndexedDB: LOCK, CURRENT, MANIFEST) | **2023-02-22 00:25:00** |
| Opera guarda 9 blobs de `drive.google.com` (81 a 614 KB) | 00:25:03-00:25:04 |
| `social-query.7z` aparece en E: (LNK/Jump List, nota de las 20:04) | 00:27:21 |
| Carpeta `C:\Program Files\7-Zip` y sus ficheros creados (7z.exe, 7zG.exe, 7zFM.exe; versión de 2022-07-15) | **2023-02-22 17:05:28** |
| Prefetch del instalador `7Z2201-X64.EXE` | 17:05:36 |
| Prefetch de `7Z.EXE` (creado / modificado) | **17:05:59 / 17:06:55** |

- **Lectura (hechos):**
  - **En C: no hay ni hubo (con entrada en la MFT) ningún `.7z`, ni ningún fichero del tamaño de `social-query.7z`, ni carpetas `social-query`.**
  - **7-Zip no estaba instalado cuando apareció `social-query.7z` en la memoria (00:27:21).** Se instaló el 22/02 a las 17:05:28 (instalador `7z2201-x64.exe`, 7-Zip 22.01) y `7z.exe` se ejecutó entre las 17:05:59 y las 17:06:55.
  - Esas horas **coinciden al segundo con las entradas de E: sin datos del destino**: `social-query.lnk` creado a las 17:05:58, `E.lnk` modificado y la entrada de Jump List de la «AppId desconocida» a las 17:06:55.
  - Dos minutos antes de que apareciera el 7z en la memoria, Opera abrió por primera vez `drive.google.com`.
- [Hipótesis 1, la principal: `social-query.7z` **no se creó en este equipo**: no había 7-Zip a esa hora ni queda rastro del 7z en C:. Encaja con que se **descargara de Google Drive con Opera directamente a E:** entre las 00:25 y las 00:27. Se comprueba con el historial de descargas de Opera (`History`, tabla `downloads`), que es de la P8.] **→ Superada el 07/12:** la P8 (notas de las 14:10 y 15:30) mostró que el `.7z` se **subió** a Drive hacia las 00:28, no que se descargara de ahí. La nota de las 16:37 (1006 con Capacity 0 = retirada) da otra explicación: el `.7z` se escribió mientras la memoria estaba fuera de este equipo [inferencia: en otro equipo]. Se mantiene la primera mitad, que el `.7z` no se creó en este equipo.
- [Hipótesis 2: a las 17:05 Richard instaló 7-Zip para abrir `E:\social-query.7z` (desde los recientes), sin la memoria conectada. Se comprueba con el Prefetch de `7Z.EXE` (PECmd), que guarda los ficheros que abrió el programa.]
- **Límites:** la MFT no guarda entradas que ya se reutilizaron, y un 7-Zip portátil no deja carpeta en Program Files. Que no aparezca no prueba que no existiera; por eso lo confirmo con Prefetch y con el historial de Opera.

### 2026-12-06 20:42 CET · P4 · Prefetch de 7-Zip (PECmd)

```
> Autopsy › vol3 › Windows › Prefetch › clic derecho › Extract File(s) › E:\Casos\traidor\export\ (20:40:25)
-> 411 ficheros · SHA-256 de cada uno en export\Prefetch-SHA256SUMS.txt (SHA-256 del listado cfc2e6dd280122d0bb4f8eb2a7f947b39fbc83ea7da697919aee7d23d470fc4c)
-> Captura: capturas/p4-21-prefetch-exportado.png
$ E:\windows\triaje\Kape\Modules\bin\PECmd.exe -f E:/Casos/traidor/export/Prefetch/7Z.EXE-E3EC114E.pf          > salidas\pecmd\7Z.EXE-E3EC114E.pf.txt (SHA-256 36f655c2…53ada1)
-> Run count: 4 · Last run: 2023-02-22 17:06:55 · Other run times: 17:06:09, 17:06:02, 17:05:58   (PECmd da las horas en UTC)
-> Un solo volumen: \VOLUME{01d94558806ac703-4480ad5c} (serie 4480AD5C = C:) · 21 ficheros: 7Z.EXE y DLL del sistema; ninguno de E:
$ PECmd.exe -f E:/Casos/traidor/export/Prefetch/7Z2201-X64.EXE-0D7F78EE.pf  > salidas\pecmd\7Z2201-X64.EXE-0D7F78EE.pf.txt (SHA-256 37a1db6b…70c22)
-> Run count: 1 · Last run: 2023-02-22 17:05:26 UTC · ejecutable C:\USERS\RICHARD\DOWNLOADS\7Z2201-X64.EXE · escribe en PROGRAM FILES\7-ZIP y en el menú Inicio
$ rg -i 7z2201 salidas\mftecmd\mft.csv
-> C:\Users\Richard\Downloads\7z2201-x64.exe · 1 575 742 B · creado 2023-02-22 17:05:19 UTC · con flujo alternativo :SmartScreen (Windows lo comprobó al ejecutarlo)
```

- **Lectura (hechos):** secuencia del 22/02 por la tarde, en UTC: **17:04:55** se crea `E.lnk` (acceso a `E:\`, sin datos del volumen) → **17:05:19** se descarga `7z2201-x64.exe` en Descargas → **17:05:26** se ejecuta el instalador → **17:05:28** 7-Zip queda instalado → **17:05:58** se crea `social-query.lnk` y **en el mismo segundo** se ejecuta `7z.exe` por primera vez → `7z.exe` se ejecuta tres veces más (17:06:02, 17:06:09 y 17:06:55) → **17:06:55** se actualizan `E.lnk` y la entrada de Jump List de `social-query.7z`.
- El Prefetch de `7z.exe` **no referencia ningún fichero de E:**, solo del volumen C:. [Interpretación: encaja con que la memoria no estaba conectada (ningún 1006 después de las 00:27:42) y `7z.exe` no pudo abrir el fichero. Ojo: el Prefetch solo guarda lo que el programa tocó en sus primeros segundos, así que la ausencia por sí sola no lo prueba.]
- [Hipótesis 2 de las 20:30, ahora más fuerte: a las 17:04-17:06 Richard quiso abrir `E:\social-query.7z` desde los recientes, Windows no tenía programa para .7z, descargó e instaló 7-Zip y lo intentó cuatro veces con `7z.exe`, sin la memoria. No se puede saber si lo abrió con éxito; los indicios dicen que no.]
### 2026-12-06 20:44 CET · P4 · Descargas web (Autopsy, Web Downloads)

```
> Autopsy › Data Artifacts › Web Downloads (154) › Save Table as CSV
-> Se guardó en la carpeta Export del caso: E:\Casos\traidor\autopsy\AFI-EduardoMoreno-P03\Export\web-downloads.csv (no en export\, que era lo previsto; se deja ahí) · SHA-256 dc52286a751a6a23566d8f48a7dc2e90a7dc812ee896d65e28d26778e0815ebb
-> Capturas: capturas/p4-22-web-downloads.png, capturas/p4-23-web-downloads-csv.png, capturas/p4-24-web-downloads-csv-carpeta.png
$ python (filtro del CSV: rutas con E:, «social», drive.google, googleusercontent, .7z y fechas del 21/02 a las 23 h y del 22/02 a las 00 h)
-> ninguna fila
-> descargas desde el 21/02 (horas UTC, como las muestra Autopsy): vlc (22/02 14:34:19), 7z2201-x64.exe desde https://www.7-zip.org/a/7z2201-x64.exe (22/02 17:05:19), vcxsrv (21:37:24), pulseaudio-1.1.zip (21:44-21:46)
```

- **Lectura (hechos):** **7-Zip se descargó de la web oficial (`www.7-zip.org`) el 22/02 a las 17:05:19 UTC**: segunda fuente, con la MFT, para la descarga del instalador. **Ninguna descarga registrada por los navegadores va a E:, viene de Google Drive o se llama `social-query`**, y no hay ninguna descarga entre el 21/02 a las 23:00 y el 22/02 a las 01:00.
- ⚠️ **La hipótesis 1 de las 20:30 (`social-query.7z` bajado de Drive a E:) se debilita:** no hay rastro de esa descarga en el historial que lee Autopsy. [No la descarto del todo: Autopsy pone «Program Name» vacío en 125 de las 154 filas, así que no sé si leyó bien el `History` de Opera; y una descarga se puede borrar del historial. Falta mirar las visitas a `drive.google.com` hacia las 00:25 (Web History) y, si hace falta, el `History` de Opera directamente.]
### 2026-12-06 20:47 CET · P4 · Historial de navegación (Autopsy, Web History)

```
> Autopsy › Data Artifacts › Web History (496) › Save Table as CSV › E:\Casos\traidor\autopsy\AFI-EduardoMoreno-P03\Export\web-history.csv
-> SHA-256 3f0114bee5969c684597c1abade85cf854ae860aa9dc32b43b691c114616c3c4
-> Capturas: capturas/p4-25-web-history.png, capturas/p4-26-web-history-csv.png
$ python (filtro: visitas entre el 21/02 23:30 y el 22/02 01:00, y cualquier URL con drive.google o «social»)
```

Visitas de **Opera** (UTC):

| UTC | Qué |
|---|---|
| 22/02 00:09:14 | YouTube: «classic rock playlist» |
| **00:24:08** | Google: búsqueda **«google drive»** |
| **00:24:24-00:24:46** | `accounts.google.com`: inicio de sesión (identificador y **contraseña**, `signin/challenge/pwd`) |
| **00:24:59-00:25:00** | **Entra en `drive.google.com/drive/`** («Mi unidad») |
| *00:27:21* | *(`social-query.7z` aparece en E:, nota de las 20:04)* |
| 00:30:01-00:30:19 | Google: «bitcoin wallet», «bitcoin wallet btc direct» → `btcdirect.eu` |
| 00:32:01-00:36:33 | Vuelos y hotel: Vueling, eDreams (**VGO → LPA, ida 2023-03-11, vuelta 2023-03-18**, 1 adulto), `tickets.vueling.com/PassengersInformation.aspx`, hoteles en Las Palmas de Gran Canaria |
| 00:43-00:50 | YouTube (AC/DC, Aerosmith) |
| **14:01:28 y 14:01:49** | **`drive.google.com/sharing/boq/driveshare?id=1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0`** («Mi unidad»): **diálogo para compartir un elemento de Drive** |
| 16:26:36 | `accounts.google.com/Logout`: **cierra la sesión de Google** |
| 20:27:50-20:27:52 | vuelve a la pantalla de inicio de sesión de Drive |

Visitas `file:///` que Autopsy atribuye a «Microsoft Edge Analyzer»: `E:/social-query-2.0/…/social-query-model/pom.xml` (21/02 23:05:50), `…/pom.xml` (23:06:10), `…/social-query-controller/pom.xml` (23:06:30), `…/social-query-view/pom.xml` (22/02 16:06:40) y **`file:///E:/social-query.7z` (22/02 16:06:55)**.

- ⚠️ **Las horas del «Microsoft Edge Analyzer» van 1 hora por detrás** de las demás fuentes: los mismos accesos están a las 00:05:50, 00:06:10, 00:06:30, 17:06:40 y 17:06:55 en las Jump Lists, los LNK y la MFT. [Hipótesis: esa fuente (la caché de Internet Explorer/Edge, WebCacheV01.dat) guarda hora local y Autopsy la trata como UTC, o al revés. Para este informe se usan las horas de las otras fuentes y se declara la diferencia.] Corregidas, coinciden al segundo con la apertura de los `pom.xml` (00:05-00:06) y con el intento de abrir `E:\social-query.7z` (17:06:55).
- **Lectura (hechos):**
  - **Richard inició sesión en una cuenta de Google y entró en su Google Drive el 22/02 entre las 00:24:08 y las 00:25:00 UTC**, con la memoria conectada y **dos minutos antes de que `social-query.7z` apareciera en ella** (00:27:21).
  - **Ese mismo día a las 14:01 abrió el diálogo de compartir de un elemento de su Drive** (id `1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0`) y **a las 16:26 cerró la sesión de Google**.
  - Entre medias de la madrugada buscó carteras de bitcoin y un vuelo Vigo → Gran Canaria del 11 al 18 de marzo.
- [Hipótesis para la P8, sin comprobar: el proyecto Social Query o el 7z se subió a Google Drive y se compartió con alguien a las 14:01. Con el historial no se ve qué fichero ni con quién: hace falta el `History` de Opera (tabla `downloads`, `visits` con transiciones) y, si se puede, la caché o el IndexedDB de Drive (blobs de las 00:25:03-04, nota de las 20:30).]
- [Del 7z sigue sin saberse cómo se creó: no hay descarga registrada (nota de las 20:44) ni 7-Zip instalado a esa hora (nota de las 20:30).]
- [Pendiente: (1) hecho a las 20:09 (ver arriba); (2) búsqueda por nombre hecha a las 20:22, $MFT a las 20:30, Prefetch a las 20:42, descargas a las 20:44 e historial a las 20:47 (ver arriba); queda $UsnJrnl si hace falta; `History` de Opera (¿`social-query.7z` bajado de Google Drive a E: hacia las 00:25-00:27?); ¿de dónde salió `social-query-2.0`? En los LNK de `C:\Users\Richard\Proyectos` hay jgloss, jpedal, mallet, reverb y selenium, pero no social-query: buscar `social-query` en C: (MFT o búsqueda por nombre en Autopsy); (3) ¿`social-query.7z` se comprimió en C: y se copió, o se creó directamente en E:? Esto es la P8.]

### 2026-12-06 20:57 CET · P7 · Clave Run del usuario Richard (Autopsy)

- **Pregunta:** P7 («Qué navegador que no es de Microsoft se abre solo al iniciar sesión Richard»). El orden P5 → P7 se cambió porque el enunciado (Moodle caído) no está disponible para saber el horario de la P5.
- **Esperaba:** una entrada de autoarranque de un navegador en `NTUSER.DAT\Software\Microsoft\Windows\CurrentVersion\Run`; candidato Opera (instalado el 20/02, notas de las 20:30 y 20:44), sin darlo por hecho.

```
> Autopsy › vol3 › Users › Richard › NTUSER.DAT (1 310 720 B, modificado 2023-02-22 21:56:41 UTC) › Application › ROOT
-> Captura: capturas/p7-01-ntuser-richard.png
> … › Software › Microsoft › Windows › CurrentVersion › Run (clic en el nombre)
-> Subclaves 0 · valores 3 · Modification Time 2023-02-20 19:40:49 UTC
-> Opera Stable                       REG_SZ  C:\Users\Richard\AppData\Local\Programs\Opera…   (texto cortado en pantalla)
-> OneDrive                           REG_SZ  "C:\Users\Richard\AppData\Local\Microsoft\One…
-> MicrosoftEdgeAutoLaunch_E6E0F87A…  REG_SZ  "C:\Program Files (x86)\Microsoft\Edge\Applic…
-> Captura: capturas/p7-02-ntuser-run.png
```

- **Lectura (hechos):** en el `Run` de Richard hay tres programas que arrancan al iniciar su sesión. Dos son de Microsoft (OneDrive y Edge). **El que no es de Microsoft es Opera** (valor «Opera Stable», en el perfil de Richard). La clave se escribió por última vez el 2023-02-20 19:40:49 UTC.
- [Pendiente: (1) el valor completo con RECmd (segunda herramienta), porque Autopsy lo corta; (2) comprobar en `…\Explorer\StartupApproved\Run` que la entrada de Opera no está desactivada (Windows guarda ahí si el usuario la apagó en el Administrador de tareas); (3) confirmar que Opera se ejecutó al iniciar sesión (Prefetch de OPERA.EXE frente a los inicios de sesión 4624 de Richard); (4) mirar también el `Run` del equipo (SOFTWARE), la carpeta Inicio y las tareas programadas, para descartar otros navegadores.]

### 2026-12-06 21:00 CET · P7 · Run con RECmd, StartupApproved y Prefetch de Opera

```
> Autopsy › Users › Richard › NTUSER.DAT › Extract File(s) › E:\Casos\traidor\export\registro\ (20:59:04)
-> Captura: capturas/p7-03-ntuser-exportado.png
-> NTUSER.DAT 1 310 720 B (igual que en Autopsy) · MD5 4956416f6dafb7bdeea2a0016a85920e · SHA-256 adfac101cc5d7877ea4788c6774c7e6fde747f58bd344f6433c20ee6c29c5202
-> No se exportaron ntuser.dat.LOG1/LOG2; RECmd no avisó de colmena sucia.
$ RECmd.exe -f E:\Casos\traidor\export\registro\NTUSER.DAT --kn Software\Microsoft\Windows\CurrentVersion\Run   > salidas\recmd\ntuser-run.txt (SHA-256 8d7846ce…a19c2)
-> Last write time: 2023-02-20 19:40:49.1768406 · 3 valores
-> Opera Stable (RegSz): C:\Users\Richard\AppData\Local\Programs\Opera\launcher.exe
-> OneDrive (RegSz): "C:\Users\Richard\AppData\Local\Microsoft\OneDrive\OneDrive.exe" /background
-> MicrosoftEdgeAutoLaunch_E6E0F87A7AA9D36D919DF1D4B38CE2F3 (RegSz): "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --no-startup-window --win-session-start /prefetch:5
$ RECmd.exe … --kn Software\Microsoft\Windows\CurrentVersion\Explorer\StartupApproved\Run   > salidas\recmd\ntuser-startupapproved-run.txt (SHA-256 72939ea2…5a8282)
-> Last write time: 2023-02-22 19:53:59.9867645 · 0 valores
$ RECmd.exe … --kn Software\Microsoft\Windows\CurrentVersion\RunOnce   -> 0 valores (última escritura 2023-02-21 23:46:28)
$ PECmd.exe -f export\Prefetch\LAUNCHER.EXE-03CB09B4.pf  -> C:\USERS\RICHARD\APPDATA\LOCAL\PROGRAMS\OPERA\LAUNCHER.EXE · 20 ejecuciones · últimas: 22/02 14:06:04, 13:52:53, 01:11:24, 00:53:38, 00:43:19, 00:36:13, 00:06:58, 21/02 23:56:38
$ PECmd.exe -f export\Prefetch\OPERA.EXE-58AB7365.pf     -> 11 ejecuciones (horas UTC) · 22/02 13:52:53, 01:01:00, 00:36:13, 21/02 23:56:38, 13:11:04, 20/02 22:55:08, 20:51:53, 20:32:32
   (OPERA.EXE tiene otros tres Prefetch, -58AB7366/-7367/-736D, con el mismo ejecutable; [hipótesis, sin comprobar: son procesos auxiliares del navegador lanzados con otra línea de órdenes])
$ python (4624 de Richard en salidas\evtxecmd\eventos-system-security.csv, LogonType 2)
```

Inicio de sesión de Richard (4624, tipo 2) frente al primer arranque de Opera después (Prefetch), en UTC:

| Inicio de sesión | Opera arranca | Diferencia |
|---|---|---|
| 20/02 22:54:51 | 22:55:08 (opera.exe) | 17 s |
| 21/02 13:10:27 | 13:11:04 (opera.exe) | 37 s |
| 22/02 01:00:41 | 01:01:00 (opera.exe) | 19 s |
| 22/02 13:52:39 | 13:52:53 (launcher.exe y opera.exe a la vez) | 14 s |
| 22/02 **13:55:18** (el último; añadido el 07/12, INF-4) | 13:56:00 (opera.exe, Prefetch `-58AB736D`); `launcher.exe` no se ejecuta hasta las 14:06:04 | 42 s (opera.exe) |

*Añadido el 07/12 a las 17:40 CET (INF-4). `PECmd.exe -f` sobre los nueve Prefetch de Opera y del launcher (`export\Prefetch\`, PECmd 1.5.0.0): `LAUNCHER.EXE-03CB09B4.pf` → 14:06:04, 13:52:53, 01:11:24, 00:53:38, 00:43:19, 00:36:13, 00:06:58 y 21/02 23:56:38; `OPERA.EXE-58AB736D.pf` → 18:21:42, 13:59:58, **13:56:00**…; `OPERA.EXE-58AB7367.pf` → 13:57:43, 13:52:54…; `OPERA.EXE-58AB7365.pf` → la última es 13:52:53.*

- **Lectura del último inicio de sesión (13:55:18):** hay un proceso `opera.exe` 42 s después, pero el Prefetch no registra `launcher.exe` (el programa de la clave Run) hasta las 14:06:04, 10 min 46 s después. [No lo explico: puede que el Prefetch del launcher no se actualizara en ese arranque, o que Opera arrancara por otro camino. No cambia la respuesta a la P7, porque la clave Run sigue ahí y en los otros cuatro inicios de sesión el arranque coincide, pero lo declaro.]
- **Límite añadido:** `launcher.exe` también se ejecuta sin inicio de sesión (por ejemplo, a las 00:06:58, 00:43:19, 00:53:38 y 01:11:24 del 22/02), [probablemente porque el acceso directo de Opera también apunta a `launcher.exe`; no lo he comprobado en los .lnk]. Lo que prueba el arranque automático es la **coincidencia con el 4624**, no la ejecución del launcher por sí sola.

- **Lectura (hechos):**
  - **El navegador que no es de Microsoft y arranca solo al iniciar sesión Richard es Opera**: valor «Opera Stable» en `HKCU\Software\Microsoft\Windows\CurrentVersion\Run` del NTUSER.DAT de Richard, que ejecuta **`C:\Users\Richard\AppData\Local\Programs\Opera\launcher.exe`**. Dos herramientas (Autopsy y RECmd).
  - **No está desactivado:** `StartupApproved\Run` no tiene ningún valor, así que no consta que se apagara ninguna entrada desde el Administrador de tareas.
  - **Se ejecutó de verdad al iniciar sesión:** en los cinco inicios de sesión que caben en la ventana del Prefetch, `opera.exe` arranca entre 14 y 42 segundos después. El 22/02 a las 13:52:53, `launcher.exe` (el programa de la clave Run) y `opera.exe` arrancan en el mismo segundo, 14 s después del inicio de sesión. En el último, el de las 13:55:18, `launcher.exe` no consta hasta las 14:06:04 (límite declarado arriba). Es la tercera fuente.
  - *Corrección del 07/12 a las 18:14 CET: esta lectura decía «cuatro inicios de sesión», «entre 14 y 37 segundos» y daba launcher y opera a la vez sin excepción. No se actualizó cuando el mismo 07/12 a las 17:40 se añadió la quinta fila de la tabla (INF-4).*
- [Límites: el Prefetch guarda solo las 8 últimas ejecuciones de cada programa, así que no cubre todos los inicios de sesión. `StartupApproved\Run` se escribió el 22/02 a las 19:53:59 y está vacía; no sé qué cambió a esa hora (pudo borrarse un valor), no lo interpreto.]
- [Hipótesis: la clave Run se escribió por última vez el 20/02 a las 19:40:49, una hora después de instalarse Opera (18:41-18:42). Pudo ser cualquiera de los tres valores (también Edge u OneDrive); la última escritura es de la clave, no de un valor concreto.]
- [Pendiente: `Run` del equipo (SOFTWARE), carpeta Inicio de Richard y de todos los usuarios, y tareas programadas (`Windows\System32\Tasks`), para descartar otro navegador que arranque al iniciar sesión.]

### 2026-12-06 21:04 CET · P7 · Descartar otros arranques (Run del equipo, carpeta Inicio y tareas programadas)

- **Esperaba:** ningún otro navegador; quizá tareas de actualización de Opera y Firefox, que no abren el navegador.

```
> Autopsy › vol3 › Windows › System32 › config › SOFTWARE › Extract File(s) › export\registro\ (21:01:58)
-> Captura: capturas/p7-04-software-exportado.png
-> SOFTWARE 72 351 744 B · MD5 9600d7ab5a46cbecfb0f157be1522ca0 · SHA-256 916bdc88020b29b4e3b822e4aba928b54e774832e738e06ac088406b2e9a331d (sin .LOG1/.LOG2)
$ RECmd.exe -f export\registro\SOFTWARE --kn <clave>   (4 claves; salida en salidas\recmd\software-run.txt, SHA-256 68daa68f…01c75b)
-> Microsoft\Windows\CurrentVersion\Run (última escritura 2023-02-20 22:54:35): SecurityHealth = %windir%\system32\SecurityHealthSystray.exe · VBoxTray = %SystemRoot%\system32\VBoxTray.exe
-> Microsoft\Windows\CurrentVersion\RunOnce: 0 valores · WOW6432Node\…\Run: 0 valores
-> Microsoft\Windows\CurrentVersion\Explorer\StartupApproved\Run: SecurityHealth = 04-00-… 
$ python -I -X utf8 E:\Casos\traidor\scripts\mft_arranque.py salidas\mftecmd\mft.csv   (carpetas Startup y Windows\System32\Tasks desde la MFT)
-> Startup de Richard: solo desktop.ini (174 B) · Startup común (ProgramData): ningún fichero
-> Tareas que no son de Microsoft: Mozilla\Firefox Background Update 308046B0AF4A39CB, Mozilla\Firefox Default Browser Agent 308046B0AF4A39CB, Opera scheduled Autoupdate 1676918514, OneDrive Reporting Task-…-1001, OneDrive Standalone Update Task-…-1001
> Autopsy › vol3 › Windows › System32 › Tasks › Extract File(s) › export\ (21:04)
-> Captura: capturas/p7-05-tasks-exportado.png · 408 ficheros, SHA-256 de cada uno en export\Tasks-SHA256SUMS.txt (SHA-256 del listado 523d5cbe7d29e23b431c33e531a485ecf5a5812e87dd6e4de3d4f569c2397229)
$ python (lee <Triggers>, <Actions> y <Enabled> de las 5 tareas)
```

| Tarea | Disparador | Acción |
|---|---|---|
| Opera scheduled Autoupdate 1676918514 | diario (desde 2023-02-20 19:42:10) **y al iniciar sesión `DESKTOP-DSPL6QV\Richard`, con 5 min de retraso** | `C:\Users\Richard\AppData\Local\Programs\Opera\launcher.exe --scheduledautoupdate $(Arg0)` |
| Firefox Background Update | cada 7 h (PT25200S) desde 2023-02-21 02:29:29 UTC | `firefox.exe … --backgroundtask backgroundupdate` |
| Firefox Default Browser Agent | diario | `default-browser-agent.exe do-task …` |
| OneDrive (2 tareas) | diario | `OneDriveStandaloneUpdater.exe` |

- **Lectura (hechos):** en el `Run` del equipo no hay ningún navegador (solo Windows Defender y la herramienta de VirtualBox) y en las carpetas Inicio no hay programas. Las tareas de terceros son de actualización: **la de Firefox se dispara por tiempo (cada 7 horas), no al iniciar sesión**, y la de Opera sí tiene un disparador al iniciar sesión, pero ejecuta `launcher.exe` con `--scheduledautoupdate`, que por el nombre del argumento es la comprobación de actualizaciones, 5 minutos después.
- **Conclusión de la P7:** **el navegador que no es de Microsoft y se abre al iniciar sesión Richard es Opera**, por la entrada «Opera Stable» de su clave `Run` (`launcher.exe`, sin argumentos). Fuentes: Autopsy, RECmd (Run y StartupApproved) y Prefetch frente a los 4624. Se descartan los demás sitios de arranque (Run del equipo, RunOnce, carpetas Inicio y tareas programadas).
- [Límite: el comportamiento de `--scheduledautoupdate` no lo he comprobado en la documentación de Opera; lo describo por el nombre del argumento. No cambia la respuesta, porque la entrada de `Run` ya arranca Opera sin argumentos.]

### 2026-12-06 21:12 CET · P6 (y P8) · Viaje en el historial y correo de Thunderbird

- **Pregunta:** P6 («Planes de viaje tras dejar la empresa»). Lo que sale del correo para la P8 se anota aquí como hechos y se analiza en su entrada.
- **Esperaba:** búsquedas de vuelos u hoteles y, si reservó, un correo de confirmación.

```
$ python (filtro de web-history.csv por vuelos, hoteles, agencias y destinos; ver nota de las 20:47)
> Autopsy › Data Artifacts › E-Mail Messages (98) › Save Table as CSV › Export\email-messages .csv   (el nombre quedó con un espacio; solo tiene la lista de carpetas: Name, [Gmail], Default) · SHA-256 56aac40c…0627ea
-> Capturas: capturas/p6-01-email-csv-carpetas.png, capturas/p6-02-email-arbol.png
-> Árbol: [Gmail] (Borradores 1, Enviados 11, Importantes 3, Papelera 9, Todos 30) y Default (Default 44)
> … › [Gmail] › Todos (30) › Save Table as CSV › Export\email-todos.csv · SHA-256 731548d95fd4c4f6beef4d432da688c54f4a9ea4fbcbe3a7457aa018c1cfacfa
-> Captura: capturas/p6-03-email-todos-csv.png · Autopsy corta el texto de los mensajes con «...»
$ (MFT) perfil de Thunderbird: C:\Users\Richard\AppData\Roaming\Thunderbird\Profiles\tvtlv94f.default-release\ImapMail\imap.gmail.com\ (INBOX 1 582 348 B, [Gmail].sbd\Todos 721 317 B, [Gmail].sbd\Enviados 147 483 B…)
> Autopsy › … › ImapMail › imap.gmail.com › Extract File(s) › E:\Casos\traidor\export\ (21:11)
-> Captura: capturas/p6-04-imap-exportado.png · 41 ficheros, tamaños iguales a la MFT · SHA-256 de cada uno en export\imap-SHA256SUMS.txt (SHA-256 del listado 6f657297fad372c472070a5d5e9544701a9a5c45c16e9a1e04d3a438731042fa)
$ python -I -X utf8 E:\Casos\traidor\scripts\leer_mbox.py "export\imap.gmail.com\[Gmail].sbd\Todos" 2023   (script SHA-256 205d549b…2812e1; biblioteca estándar mailbox; no extrae ni abre adjuntos)
$ python (busca vueling, edreams, booking, reserva, vuelo, localizador, billete, canaria, las palmas, vigo, hotel, tarjeta de embarque, itinerario en INBOX, Todos, Enviados, Importantes, Papelera y Borradores)
-> 0 correos de reservas; las únicas coincidencias son falsos positivos (Steam y avisos de Google de 2020-2022)
```

Cuenta de correo: **`proba1.seguridade@gmail.com`**, nombre «**Richard Eduardo Warner**», en Thunderbird por IMAP.

Mensajes de 2023 de personas (no avisos de Google), en UTC, del mbox `[Gmail].sbd\Todos`:

| UTC | De → Para | Asunto | Contenido (literal, resumido) |
|---|---|---|---|
| 20/02 19:53:11 | Richard → `proba2.seguridade@gmail.com` («Tom») | Sobre lo que hablamos el otro día | pide una subida de sueldo (las cifras no se transcriben: dato personal) y añade: «además la operación que acordamos tendría que ser compensada» |
| 20/02 20:05:16 | Tom → Richard | Re: | «no hay problema en hacer la subida salarial… primero necesitamos saber qué tienes disponible» |
| 20/02 20:16:49 | Richard → Tom | Re: | «Miraré lo que puedo hacer… no me acabo de fiar» |
| 21/02 23:58:55 | Richard → Tom | Cambios | «Quizá te pueda enviar una muestra… el dinero en mi cuenta mañana y el contrato listo para firmar. **Tengo que irme de esta empresa cuanto antes**» |
| 22/02 00:06:44 | Richard → Tom | Re: Cambios | «Ahí tienes.» · **4 adjuntos `pom.xml`: 2 576, 18 538, 1 320 y 905 B** |
| **22/02 00:40:17** | Richard → `phy…@gmail.com` | **Me las piro** | «se viene movida gorda… me las piro el primero… me han hecho una oferta de esas que no se pueden rechazar. **Primero a ver si me tomo unas vacaciones a costa del jefe**» |
| 22/02 14:06:09 | Richard → Tom | material | enlace `https://drive.google.com/file/d/1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0/view?usp=share_link` · «Está protegido por contraseña. En cuanto me hayas ingresado el dinero, te la doy.» · `bitcoin:bc1qar0srrr7xfkvy5l643lydnw9re59gtzzwf5mdq` |
| 22/02 14:08:59 | Tom → Richard | Re: material | «Hecho. Si todo está bien, por favor envía la contraseña.» |
| 22/02 14:10:23 | Richard → Tom | Re: material | Envía la contraseña del fichero de Drive (no se transcribe; está en el mensaje) |
| **22/02 14:25:57** | Richard → `phy…@gmail.com` | **Me las piro** | «Acabo de ir a junto el jefe a decirle que me piraba… voy a estar unos días desaparecido, **y luego me voy de vacaciones**… Creo que ya tengo algo amañado para la vuelta.» |

- **Lectura P6 (hechos):**
  - **Richard buscó un viaje a Gran Canaria**: Vueling y eDreams, **Vigo (VGO) → Las Palmas de Gran Canaria (LPA), ida 11/03/2023, vuelta 18/03/2023, 1 adulto**, y hoteles en Las Palmas; llegó a la página de datos del pasajero de Vueling (22/02, 00:32-00:36 UTC, Opera).
  - **Cuatro minutos después (00:40:17) escribió a `phy…@gmail.com`: «Primero a ver si me tomo unas vacaciones a costa del jefe»**, y a las 14:25:57, tras decir al jefe que se iba: «voy a estar unos días desaparecido, y luego me voy de vacaciones». Dos fuentes independientes (navegador y correo) para el plan de viaje.
  - **No consta que reservara:** no hay página de pago ni de confirmación en el historial, ni ningún correo de Vueling, eDreams o Booking en ninguna carpeta del Gmail.
- [Pendiente P6 (hecho a las 21:17, ver abajo): la carpeta «Default (44)» de Autopsy (otra cuenta o el Correo de Windows: el primer mensaje dice «Enviado desde Correo para Windows 10»), Web Form Autofill (3) por si rellenó datos del pasajero, y la caché de Opera de `tickets.vueling.com`.]
- **21:17 · Cabos sueltos de la P6, cerrados:**
  - `Autopsy › Data Artifacts › Web Form Autofill (3)` (captura `capturas/p6-05-web-form-autofill.png`): Opera, campo `identifier` = **`proba1.seguridade@gmail.com`** (22/02 00:24:47 UTC); Firefox, búsquedas «trabajo basura español download» (14:29:30) y «you» (21:41:39). **Ningún dato de pasajero ni de pago.**
  - `… › E-Mail Messages › Default (44) › Save Table as CSV › Export\email-default.csv` (SHA-256 bb90b1a4a687cddf767323b8a04b2dd65e1299a6ba36adc8bd9a769cb7ad83c3; captura `capturas/p6-06-email-default-csv.png`): es la **INBOX** de Gmail (32 mensajes, ruta `/imap.gmail.com/INBOX`) y 12 falsos positivos (`USAGE`, un texto de GNU de 1999). Ninguna reserva. Leída entera con `leer_mbox.py export\imap.gmail.com\INBOX 2023`; trae respuestas que no están en `Todos`:

| UTC | De → Para | Asunto | Contenido (literal, resumido) |
|---|---|---|---|
| 22/02 00:01:19 | Tom → Richard | Re: Cambios | «Sí, tú envía muestra que tendremos todo preparado.» |
| 22/02 00:22:41 | Tom → Richard | Re: Cambios | «Si está completo como parece **te podemos pagar hasta 100K**… no te podemos hacer una transferencia, cantaría demasiado. **Tendrá que ser con bitcoin.** En cuanto nos pases el enlace con todo el código te hacemos la transferencia.» |
| 22/02 00:42:50 | `phy…@gmail.com` («Phy») → Richard | Re: Me las piro | «[…] **Y si tú consigues que Roberto te sufrague las vacaciones, pues mejor.**» (se omite el resto: son datos de un tercero ajenos al encargo) |
| 22/02 14:28:44 | Phy → Richard | Re: Me las piro | «Cojonudo, Vamos hablando» |

- **Conclusión de la P6:** **Richard planeaba irse de vacaciones a Gran Canaria, en avión, después de dejar la empresa** (dónde: Las Palmas de Gran Canaria; cómo: en avión, vuelo Vigo → Las Palmas buscado en Vueling y eDreams, ida el 11/03/2023 y vuelta el 18/03/2023, y hotel en Las Palmas; *«en avión» añadido el 07/12, INF-12*): buscó vuelo Vigo → Las Palmas (11-18/03/2023) y hotel en Las Palmas el 22/02 entre las 00:32 y las 00:36 UTC, y lo contó por correo a las 00:40 («vacaciones a costa del jefe», a lo que Phy responde «si consigues que Roberto te sufrague las vacaciones») y a las 14:25 («unos días desaparecido, y luego me voy de vacaciones»). **No consta que llegara a reservar**: ni página de pago o confirmación, ni datos de pasajero autocompletados, ni correo de ninguna aerolínea, agencia u hotel en ninguna carpeta. [Hipótesis: «Roberto» es el jefe de Richard; no está comprobado con el enunciado.]
- **Para la P8 (hechos, sin analizar todavía):** el enlace de Drive del correo «material» tiene **el mismo id (`1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0`) que el diálogo para compartir de Opera de las 14:01:28** (nota de las 20:47). Los 4 `pom.xml` adjuntos a las 00:06:44 tienen **los mismos tamaños que los `pom.xml` de `E:\social-query-2.0`** en las Jump Lists (2 576, 18 538, 1 320 y 905 B; nota de las 20:04), abiertos entre las 00:05:50 y las 00:06:37.

### 2026-12-06 21:18 CET · P4 · Quién usó la memoria (MountPoints2 del NTUSER de Richard)

```
$ RECmd.exe -f E:\Casos\traidor\export\registro\NTUSER.DAT --kn Software\Microsoft\Windows\CurrentVersion\Explorer\MountPoints2   > salidas\recmd\ntuser-mountpoints2.txt (SHA-256 c8a509b6c910ebb2730f281f3c91c65d9e1bca6715fef35a54aac136b138768c)
-> Last write time: 2023-02-20 20:09:50.4099539 · 4 subclaves
-> {6ea50e59-b155-11ed-bd23-080027a836fe} (Last write: 2023-02-22 00:27:42.7027777)
-> (las otras: CPC, {1905a532-…} y {3947eff2-…}, del 20/02 a las 18:33-18:37)
```

- **Lectura (hechos):** en el registro **de Richard** está el volumen **`{6ea50e59-b155-11ed-bd23-080027a836fe}`**, que en `MountedDevices` es `E:` y apunta a la Kingston `002618525C8EF0B0E87D2853` (nota de las 19:40). **La memoria se montó en la sesión de Richard.** La clave `MountPoints2` cambió por última vez el 20/02 a las 20:09:50 (1 s después de la primera conexión, 20:09:49) y la subclave del volumen el **22/02 a las 00:27:42.70** (la última conexión, 00:27:42.56). Con esto, la P4 tiene fuente de usuario además de las de equipo (USBSTOR, eventos 1006, Kernel-PnP, LNK y Jump Lists del perfil de Richard).

### 2026-12-06 22:05 CET · P5 · Uso personal en horario de trabajo (historial web, Prefetch, BAM y SRUM)

- **Pregunta:** P5 («Si usaba el equipo para fines personales en horario de trabajo: aficionado al fútbol y al rock, y alguien comentó que veía películas en el portátil»).
- **Corrección (22:05):** a las 21:04 dejé la P5 para después «porque el enunciado no está disponible para saber el horario». Lo leí en GitHub (`ies-rafael-alberti/analisis-forense-26-27`, `contenido/proyectos/ud2-empleado-infiel.md`, último commit 02/12/2026 14:32 UTC): **el enunciado no da el horario de Richard en ningún sitio.** No había nada que esperar.
- **Decisión (horario):** no invento uno. Doy cada hecho con su hora UTC y local (UTC+1 en febrero, nota de la zona horaria) y lo evalúo con **dos jornadas habituales**: intensiva de 08:00 a 15:00 y partida de 09:00 a 18:00 con comida de 14:00 a 15:00, de lunes a viernes. InnovaTech puede contrastarlo con el horario real. [Pendiente: que el grupo esté de acuerdo.]
- **Esperaba:** fútbol y música en el historial de los navegadores, y algún reproductor o archivo de vídeo para las películas; como segunda fuente, programas ejecutados (Prefetch, UserAssist).

```
$ python (agrupa Export\web-history.csv por dominio y día; 496 filas, 342 visitas únicas por URL, hora, navegador y usuario) · web-history.csv SHA-256 3f0114bee5969c684597c1abade85cf854ae860aa9dc32b43b691c114616c3c4
-> fútbol: mundodeportivo, marca, sport.es y YouTube; rock: YouTube; películas: rebeldemule, cine24h, hqq.to; VLC: videolan.org
$ PECmd.exe (1.5.0.0) -f export\Prefetch\VLC-3.0.18-WIN64.EXE-5EF154D8.pf  > salidas\pecmd\VLC-3.0.18-WIN64.EXE-5EF154D8.pf.txt
   (.pf SHA-256 a0e7a8a0866a83bfddef0dd2cde902cd05a09b25592630a87b1a6108bfe7de35 · salida 38569b8d54be6a9b2ddf6b8758eb4d9d08b08013dcfc0bae27f677345fc912e0)
-> Run count: 1 · Last run: 2023-02-22 14:34:35
$ PECmd.exe (1.5.0.0) -f export\Prefetch\VLC.EXE-A11F73EE.pf  > salidas\pecmd\VLC.EXE-A11F73EE.pf.txt
   (.pf SHA-256 155c609628a89d7559108f0521a6f858d077cd5b184d3b2df4b7b344d8fc3894 · salida 24afcd644a4e78187c50a952d69b2609cde9ae5e7d0688475d71487874b87db1)
-> Run count: 1 · Last run: 2023-02-22 16:24:57 · 27 directorios, todos de Program Files\VideoLAN: ningún archivo de vídeo entre los referenciados
$ rg (mp4, mkv, avi, vlc, «trabajo basura», «office space») en salidas\lecmd y salidas\recmd  -> 0 coincidencias
$ RECmd.exe (2.0.0.0) -f export\registro\NTUSER.DAT --bn BatchExamples\BatchExampleUserAssist.reb --csv salidas\recmd\userassist --nl
$ RECmd.exe (2.0.0.0) -f export\registro\NTUSER.DAT --bn BatchExamples\Kroll_Batch.reb --csv salidas\recmd\kroll --nl
-> ERROR: los dos batch listan UserAssist, pero sin decodificar (nombres en ROT13 y datos «Binary data»). Se ven vlc-3.0.18-win64.exe y VideoLAN\VLC\vlc.exe, sin contador ni fecha. Lo sustituyo por SRUM y BAM:
> Autopsy 4.23.1 › Data Artifacts › Run Programs (2804) › Save Table as CSV › Export\run-programs.csv (22:18) · SHA-256 2bdb56d125069cba1a1faadf5d910303030368fc6397cdb078e8247c59187f4b
-> 1976 filas en el CSV: 1927 de SRUDB.dat (SRUM: uso de aplicaciones y de red por intervalos de ~1 h) y 49 de SYSTEM (BAM: última ejecución)
-> Capturas: capturas/p5-01-run-programs-vlc.png, capturas/p5-02-run-programs-instalador-vlc.png
> Autopsy 4.23.1 › Data Artifacts › Web History (496), ordenado por Date Accessed
-> Capturas: capturas/p5-03b-web-history-futbol-martes-completo.png, p5-04 … p5-08 (abajo)
```

- **Errores (22:29-22:38):** la primera captura del martes (22:29) salió sin la barra de título, sin el nombre del caso: no la guardé. La `p5-03` (22:31) empezaba a las 13:26 UTC y dejaba fuera Marca y Sport: la sustituye la `p5-03b` (22:32), que tiene el bloque entero; las dos originales están en custodia. En el pie de la `p5-07` puse primero «rock hasta las ~17:26 locales», pero la lista sigue hasta las 17:00:45 UTC: corregido a las 22:38. Al pasar a la tabla las filas de noche sumé +1 h dos veces (puse 21:11, 00:55-03:37 y 01:19-02:50); comprobado contra web-history.csv en UTC y corregido a las 22:45.

**Uso personal por días (hora local = UTC+1):**

| Día | Hora local | Qué hizo | Fuente 1 (historial web) | Fuente 2 | Captura |
|---|---|---|---|---|---|
| Lun 20/02 | 19:43-21:17 *(decía 20:11; corregido el 07/12 a las 19:20 CET)* | Búsqueda «mundo deportivo» y noticias del Barça (Mundo Deportivo) | Opera | SRUM: Opera en uso | — |
| Lun 20/02 → Mar 21/02 | 23:55-02:37 | Lista de heavy metal en YouTube | Opera | SRUM: Opera recibe 161 y 102 MB | — |
| **Mar 21/02** | **14:11-18:51** | **Fútbol**: Marca, Sport y una lista de entrevistas del Barça en YouTube (un vídeo cada ~20 min) | Opera | **SRUM: Opera recibe 319, 399, 400, 427 y 284 MB** *(decía 319, 400…; corregido el 07/12 a las 21:38 CET)* en los intervalos que acaban a las 14:10, 15:12, 16:12, 17:14 y 18:14 UTC | p5-03b |
| Mié 22/02 | 00:19-01:50 | Fútbol (Sport) y rock clásico | Opera | SRUM | — |
| **Mié 22/02** | **15:11-18:00** | **Rock**: unas 25 canciones de una lista de YouTube | Opera | **SRUM: Opera recibe 85, 241, 195 y 56 MB** *(decía 240; corregido el 07/12 a las 21:38 CET)* (intervalos de 14:55, 15:55, 16:57 y 17:57 UTC) | p5-04, p5-06, p5-07, p5-08 |
| **Mié 22/02** | **15:29:30-15:29:44** | **Película**: busca «trabajo basura español download» y abre rebeldemule, cine24h y cuevana | Firefox | Web Form Autofill: la misma búsqueda (nota de las 21:17) | p5-04 |
| **Mié 22/02** | **15:34:08-15:34:10** | Busca «vlc» en Bing y **descarga VLC 3.0.18** | Edge | **Prefetch**: el instalador arranca a las 14:34:35 UTC | p5-05 |
| **Mié 22/02** | **15:39:28-15:41:12** (la última redirección, a las 15:41:16) | Entra **cuatro** veces en **hqq.to** (reproductor de streaming) desde cine24h (15:39:28, 15:39:31, 15:39:34 y 15:41:12), y cada vez lo redirige a publicidad (phumpauk, eToro, Bershka…) | Firefox | SRUM: Firefox recibe 74 MB en el intervalo de 14:55 UTC | p5-05, p5-06 |
| **Mié 22/02** | **17:24:57-17:25:03** | Se cierra el instalador y **se abre VLC** | — | **Prefetch** (vlc.exe 16:24:57 UTC) · **BAM** (instalador 16:24:56, vlc.exe 16:25:03) · **SRUM** (instalador en los intervalos de 14:55, 15:56 y 16:57; vlc.exe en el de 16:57) | p5-01, p5-02 |
| **Mié 22/02** | **17:26:50-17:31:04** | **Fútbol** (Sport) | Opera | SRUM | p5-07 |

- **Lectura (hechos):**
  - **Fútbol**: el martes 21/02, **de 14:11 a 18:51** sin pausas de más de ~50 min, y el miércoles 22/02 de 17:26 a 17:31. SRUM confirma que Opera recibió unos **400 MB por hora** durante la tarde del martes, que es el volumen de un vídeo reproduciéndose sin parar.
  - **Rock**: el miércoles 22/02, **de 15:11 a 18:00**, una lista de YouTube.
  - **Películas**: el miércoles a las **15:29** busca «Trabajo basura» (*Office Space*, 1999) para descargarla o verla online; a las 15:34 descarga e instala VLC y entre las 15:39 y las 15:41 entra cuatro veces al streaming de hqq.to, que lo redirige a publicidad. **VLC se abrió una vez, a las 17:25.**
  - *Corrección del 07/12 a las 18:14 CET: aquí y en la tabla ponía «tres veces» y «15:41:16». En `Export\web-history.csv` (Autopsy) hay cuatro filas de hqq.to, a las 14:39:28, 14:39:31, 14:39:34 y 14:41:12 UTC. Las 14:41:16 UTC son la última redirección (bershka.com), no una entrada en hqq.to.*
  - Por la tarde-noche y de madrugada (lunes de 19:43 *(decía 20:11; misma corrección que la tabla, marca añadida el 07/12 a las 22:34 CET)* a martes 02:37, y miércoles de 00:19 a 01:50) también hay fútbol y rock; eso queda **fuera de cualquier horario**.
  - *Corrección del 07/12 a las 19:20 CET (puesta en común con las notas de Sergio): el fútbol del lunes empieza antes de lo que ponía («20:11»). En `Export\web-history.csv` (Autopsy), Opera busca «mundo deportivo» en Google a las **18:43:30 UTC** (19:43:30 local) y entra en mundodeportivo.com a las 18:44:00 UTC. Las filas de las 19:11 UTC son las primeras noticias, no el principio. No cambia la conclusión: el lunes sigue quedando fuera de cualquier horario.*
- **Con los dos supuestos de horario:**
  - **Jornada intensiva (08:00-15:00):** dentro, el martes de **14:11 a 15:00** (fútbol, 49 min).
  - **Jornada partida (09:00-18:00, comida de 14:00 a 15:00):** dentro, el martes de **15:00 a 18:00** (fútbol) y el miércoles de **15:11 a 18:00** (rock, la búsqueda de la película, VLC y Sport): unas **6 horas** en total. El martes de 14:11 a 15:00 caería en la hora de comer.
  - **Con cualquiera de los dos hay uso personal en horario de trabajo**; lo que cambia es cuánto.
- **Matiz del miércoles 22/02 (añadido el 07/12 a las 17:45 CET, INF-5):** a las **15:25:57 hora local** (14:25:57 UTC), Richard escribe que acaba de ir a decirle al jefe «que me piraba» (correo «Me las piro», captura `p6-11`, nota de las 17:04). El rock empieza a las 15:11, 15 minutos antes, pero la búsqueda de la película (15:29), VLC (15:34) y casi todo el rock (hasta las 18:00) son **posteriores a ese aviso**. [No consta si después de avisar seguía trabajando ni en qué condiciones, así que no cuento como «horario de trabajo» el miércoles a partir de las 15:26 sin decirlo.] **El uso del martes 21/02 no se ve afectado**: Richard todavía no había dicho nada.
- **Límites (lo que no prueba):**
  - El historial prueba **visitas**, no que viera el contenido. [Hipótesis: las listas de YouTube que avanzan solas y los ~400 MB/h de SRUM indican que el vídeo se estaba reproduciendo.]
  - **No está probado que viera la película.** El Prefetch de VLC no tiene ningún archivo de vídeo entre los referenciados (aunque Prefetch solo registra los ~10 primeros segundos de ejecución); no hay LNK de vídeos; hqq.to lo mandó a publicidad en los cuatro intentos (decía «tres»; corregido el 07/12 a las 18:14 CET), y Firefox solo recibió 74 MB en ese intervalo, poco para una película. [Hipótesis: el instalador de VLC quedó abierto unas 2 h y se cerró con la casilla «Ejecutar VLC», porque vlc.exe arranca 1 s después de cerrarse el instalador.]
  - Las horas de SRUM son el **final** de un intervalo de ~1 h, no el momento exacto.
  - El 20/02 es lunes; Windows se instaló esa tarde (volumen creado a las 18:23:59 UTC), así que no hay datos de antes.
- **Visto de paso (no es de la P5):**
  - Entre las 15:31 y las 15:37 del miércoles hay navegación de compras en Firefox que no es de fútbol, rock ni películas. No se describe: es ajena a la P5 y no consta relación con la P4 ni con la P8 (corregido el 07/12 a las 18:34 CET; antes se apuntaba como hipótesis sin apoyo).
  - P4: la búsqueda «7 zip español» y `7-zip.org/download.html` a las **17:05:13 UTC** (`p5-08`) coinciden con BAM (`7z2201-x64.exe`, 17:05:39 UTC).
  - P8: Google Drive «Mi unidad» desde un enlace de compartir a las **14:01:49 UTC** (`p8-01`); la caché de Edge (WebCacheV01.dat) tiene `file:///E:/social-query.7z` a las 16:06:55, que por el desfase de 1 h de esa fuente (nota de las 20:47) son las **17:06:55 UTC** de los LNK y Jump Lists (corregido a las 22:52; en el pie de `p8-02` puse primero 16:06:55 sin más), y Opera entra en Drive y **cierra la sesión de Google** a las 16:26:36 UTC (`p8-02`); SRUM: Opera **envía 55,5 MB** en el intervalo que acaba el 22/02 a las 00:47 UTC. [Hipótesis: es la subida de `social-query.7z` a Drive; lo analizo en la P8.]

| Captura | SHA-256 del original |
|---|---|
| p5-01-run-programs-vlc | 6852db9266c52d672ce20f62855c4c99df485dff4f9070a3139c3b2f25b4d164 |
| p5-02-run-programs-instalador-vlc | f0e731176292f7082c58b2f150e1a9ea7157690b730a5a14a4fab0bfa76a3e83 |
| p5-03-web-history-futbol-martes (sustituida) | e0c5d7b261050acd90d92a5de71f5312ef24ca134f986164be57897baec5886e |
| p5-03b-web-history-futbol-martes-completo | 6e80c247421a45a5b2f9dd1c7390e1bc822999e8381cd7303bd691370e7fcf81 |
| p5-04-web-history-rock-pelicula-miercoles | 61b1d4c67659c183df5d74559ae7e07b1b73f9f72c11c321b6f9f1976b0ac675 |
| p5-05-web-history-vlc-amazon-streaming (original; la marcada se llama p5-05-web-history-vlc-streaming) | ccdea198f05e0f46f898442fd91ddf6ea0a74b520f95bc862e512ce8896b1e1f |
| p5-06-web-history-streaming-rock | c8fed2fa304dac12d261aca0ca501fc337a7913b0bf0e5946f1f51cca78a271b |
| p5-07-web-history-rock-sport (y su versión marcada p8-02) | 5153e1188d1fbf3c67e1b99f4956f627c9c028892d097a101414c904eea40941 |
| p5-08-web-history-fin-rock-7zip | 0eb161196dbdec226418c95f819c0d470a9a7402dc6c225686a3f6a1ee1f3f9e |
| p8-01-web-history-drive-miercoles | e544548b7488a1c363f901a952ce252310a5883a1bb6ca31f9df60c9904e0dfb |

- **Conclusión de la P5:** **Sí, Richard usó el equipo de la empresa para fines personales**, de las tres maneras que se comentaban en el departamento: **fútbol** (el martes 21/02 de 14:11 a 18:51), **música rock** (el miércoles 22/02 de 15:11 a 18:00) e **intento de ver una película** («Trabajo basura», el miércoles a las 15:29, con la descarga de VLC y el streaming de hqq.to entre las 15:34 y las 15:41). Todo en hora local. El enunciado no da su horario: con una jornada intensiva (08-15) cae dentro, como mínimo, el fútbol del martes de 14:11 a 15:00; con una partida (09-18), unas 6 horas entre el martes y el miércoles. **No está probado que llegara a ver la película.** *(Matiz añadido el 07/12, INF-5: el miércoles, desde las 15:25:57 hora local, Richard ya le había dicho al jefe que se iba (`p6-11`); la parte más sólida de «uso personal en horario de trabajo» es la del **martes**.)*

### 2026-12-06 22:55 CET · P8 · Información de la empresa enviada por correo (Thunderbird y Autopsy)

- **Pregunta:** P8 («Si envió información de la empresa por correo a la competencia o a terceros»). Recojo aquí los hechos de correo que ya salieron en la nota de las 21:12 (P6) y los pruebo con capturas.
- **Alcance:** solo el correo de 2023 relacionado con la sospecha. Lo de 2018-2022 (pruebas S/MIME, avisos de Google, Steam, XING, Discord) queda fuera del encargo.

```
$ python -I -X utf8 (mailbox, biblioteca estándar) sobre export\imap.gmail.com\[Gmail].sbd\{Enviados, Borradores, Papelera, Importantes, Todos} e INBOX: cabeceras y adjuntos por mensaje
   (Enviados SHA-256 fb18f6e21cb45f1f0a22771658ef7505a6e93bd78c4a6591a3c8817b53bb14fe · INBOX 8c914595203c9067eb7777e82fb7c895270ab9c7eeb322be335390260f06a9fc)
-> Enviados (11): 9 de 2023 (6 a Tom, 2 a Phy, y «Sobre lo que hablamos» repetido) y 2 de 2018 · Borradores (1): 2018 · Papelera (9) e Importantes (3): ninguno de 2023 con terceros
$ python -I -X utf8 (guarda los adjuntos de «Re: Cambios» en salidas\p8-adjuntos-re-cambios\ y calcula SHA-256 y MD5; lee groupId, artifactId, name y modules)
> Autopsy 4.23.1 › Data Artifacts › E-Mail Messages › [Gmail] › Enviados (11) y Default › Default (44), pestañas Text y HTML
-> Capturas: capturas/p8-03 … p8-10 (abajo)
```

- **Autopsy no separa los adjuntos de «Re: Cambios»:** marca «Attachments (0)», pero en la pestaña Text está el mensaje MIME entero con cuatro partes `Content-Disposition: attachment; filename="pom.xml"` en base64 (captura `p8-04`, la 4.ª parte). Es una limitación del analizador de correo, no ausencia de adjuntos.
- **Errores (22:46-23:00):** dos capturas no servían (texto copiado del panel en vez de captura, y un recorte sin barra de título); la `p8-06` tenía una notificación de Greenshot encima y la sustituye la `p8-06b`. Tres capturas de citas repetidas (22:58:02, 22:58:18, 22:58:23) no se guardaron.

**Adjuntos de «Re: Cambios» (Richard → Tom, 22/02 00:06:44 UTC):**

| # | Tamaño | Qué es | SHA-256 |
|---|---|---|---|
| 1 | 2 576 B | `pom.xml` de **social-query-model** («SocialQueryModel») | 85bc081a9c69ab235ec4072fbae72c7a348a0a8f7139a08eab03b073f9b12712 |
| 2 | 18 538 B | `pom.xml` raíz de **SocialQuery** (módulos model, controller y view) | 1b1c0b74e2b9ef7375ad7d05e70d245f02b5a1250c004bb54378dbfb00e33541 |
| 3 | 1 320 B | `pom.xml` de **social-query-controller** | 63844b87560be27d7259ef0c484650e0788db22218a14b74800baa1703c4799e |
| 4 | 905 B | `pom.xml` de **social-query-view** («SocialQueryViewToolbar») | 1c38d23eabf463cad9cc88b16bd3cf0a7b053d9503d2b99a6014f181639b10e7 |

Los tamaños son los mismos que los de los `pom.xml` de `E:\social-query-2.0` en las Jump Lists (nota de las 20:04), abiertos entre las 00:05:50 y las 00:06:37, un minuto antes del envío.

**Secuencia (UTC; hora local = +1):**

| UTC | De → Para | Asunto | Qué dice | Captura |
|---|---|---|---|---|
| 20/02 19:53:11 | Richard → Tom | Sobre lo que hablamos el otro día | Pide una subida de sueldo (cifras no transcritas) y que «la operación que acordamos» sea compensada | p8-05 |
| 20/02 20:05:16 | Tom → Richard | Re: | Aceptan la subida; la compensación depende de «lo que puedas ofrecernos» | — |
| 21/02 23:58:55 | Richard → Tom | Cambios | «Quizá te pueda enviar **una muestra**… el dinero en mi cuenta mañana y el contrato listo para firmar. **Tengo que irme de esta empresa cuanto antes**» | p8-06b |
| 22/02 00:01:19 | Tom → Richard | Re: Cambios | «Sí, **tú envía muestra** que tendremos todo preparado» | p8-08 |
| **22/02 00:06:44** | **Richard → Tom** | **Re: Cambios** | «Ahí tienes» + **4 `pom.xml` del proyecto Social Query** | p8-03, p8-04 |
| 22/02 00:22:41 | Tom → Richard | Re: Cambios | «Si está completo como parece **te podemos pagar hasta 100K**… **Tendrá que ser con bitcoin**. En cuanto nos pases **el enlace con todo el código** te hacemos la transferencia» | p8-07 |
| 22/02 14:01:28-14:01:49 | (Opera) | — | Diálogo de compartir de Google Drive del elemento `1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0` | p8-01 |
| **22/02 14:06:09** | **Richard → Tom** | **material** | «Aquí tienes el enlace al material» `https://drive.google.com/file/d/1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0/view?usp=share_link` · «Está protegido por contraseña. En cuanto me hayas ingresado el dinero, te la doy» · `bitcoin:bc1qar0srrr7xfkvy5l643lydnw9re59gtzzwf5mdq` | p8-10 |
| 22/02 14:08:59 | Tom → Richard | Re: material | «Hecho. Si todo está bien, por favor envía la contraseña» | p8-09 (citado) |
| **22/02 14:10:23** | **Richard → Tom** | **Re: material** | Envía la contraseña | p8-09 |
| 22/02 16:26:36 | (Opera) | — | Entra en Drive y **cierra la sesión de Google** | p8-02 |

- **Lectura (hechos):**
  - **Richard envió información de la empresa por correo a un tercero**, `proba2.seguridade@gmail.com` («Tom»), desde su cuenta personal `proba1.seguridade@gmail.com`: primero, como «muestra», **los cuatro `pom.xml` del proyecto Social Query** (00:06:44); después, **un enlace de Google Drive** al «material» (14:06:09) y su **contraseña** (14:10:23), tras el «Hecho» de Tom.
  - Es una **venta**: Richard pide dinero y un contrato, Tom ofrece **hasta 100K en bitcoin** «en cuanto nos pases el enlace con todo el código», y Richard envía la contraseña cuando Tom responde «Hecho» (que el pago se hiciera no consta).
  - El enlace de Drive es **el mismo elemento** (id `1Uw8umw_…`) cuyo diálogo de compartir abrió Richard en Opera 5 minutos antes (14:01). Dos fuentes (historial y correo).
  - A `phy…@gmail.com` («Phy») **no le envió información de la empresa**: le cuenta que se va y que tiene «una oferta de esas que no se pueden rechazar» (P6).
- **Límites (lo que no prueba):**
  - **Qué había en Drive.** El fichero de Drive no está en la imagen. [Hipótesis: es `social-query.7z` (27 386 000 B), que apareció en la memoria a las 00:27:21, dos minutos después de que Richard entrara en Drive (00:24-00:25); Tom pide «el enlace con todo el código» y Richard lo protege con contraseña, que es lo que permite un 7z. SRUM: Opera envía 55,5 MB en el intervalo que acaba a las 00:47 UTC (nota de las 22:05). No está probado.]
  - **Que «Tom» sea la competencia.** Los correos no nombran ninguna empresa; el contexto (subida de sueldo, contrato, «te podemos pagar», «nos pases») indica que habla en nombre de una organización que contrata a Richard. [Hipótesis: es la competencia de la que habla el cliente; el informe dirá «un tercero», con esta salvedad.]
  - **Que el pago se hiciera.** Solo consta el «Hecho» de Tom; no hay rastro del pago en el equipo (Richard buscó carteras de bitcoin a las 00:30, nota de las 20:47).
  - Social Query es uno de los tres proyectos de InnovaTech que nombra el cliente. En los `pom.xml` aparecen el `groupId` `jp.ku.dsi.ir` y una URL de la Universidad de Kioto: no lo interpreto (es el proyecto tal como lo tenía la empresa).

| Captura | SHA-256 del original |
|---|---|
| p8-01-web-history-drive-miercoles | e544548b7488a1c363f901a952ce252310a5883a1bb6ca31f9df60c9904e0dfb |
| p8-02 (marcada a partir de p5-07) | 5153e1188d1fbf3c67e1b99f4956f627c9c028892d097a101414c904eea40941 |
| p8-03-email-re-cambios-texto | 6d2c0fdd6de78adb099d0ae7ebded26b0def79e3b43a983bd2c3c888002393bf |
| p8-04-email-re-cambios-adjunto-pom | 681ee208bd031d47f140c91ed4c283663344cddd84fcc0f5362ed31133bc4c38 |
| p8-05-email-enviados-lista | 20448dc18a3c4f1597245cec2a5c7094b67bdec2c431e49ec9c78ae771ad2968 |
| p8-06-email-cambios (sustituida) | a14e0075f10cd6fa3c5a0d5d2043dc75e0e9c124c7e92f4892821ff42fdab441 |
| p8-06b-email-cambios-limpia | 80bf4d7d70d2b4da00ad387d70666c8e37dbb85a117bf4d9c5c856080024dc3e |
| p8-07-email-tom-100k-bitcoin | 556668fccb9577dbfb04888ecb0355063ea593cbe48f12441e8752344b9403c2 |
| p8-08-email-tom-envia-muestra | 6407a60539413a1626c5da31e5fb31aa30d21f254446065e85d9f5194f0a2135 |
| p8-09-email-re-material-contrasena | feb9bceaa82e72f952a5684a76f8017ddde3c8fb6fa2931e130a2156f9380810 |
| p8-10-email-material-drive-bitcoin | f38be0bc806f09a05873048603fdcb73059c9929b715893eee3033a86ccf0c2c |

- **Conclusión de la P8:** **Sí. Richard envió información de la empresa por correo a un tercero** (`proba2.seguridade@gmail.com`, «Tom») a cambio de dinero: el 22/02 a las 00:06 UTC, como muestra, **los cuatro ficheros de configuración (`pom.xml`) del proyecto Social Query**, y a las 14:06 **un enlace de Google Drive al resto del material**, protegido con contraseña, que le entregó a las 14:10 cuando Tom dijo haber pagado (oferta: hasta 100 000 en bitcoin). **No está probado qué contenía el enlace** ni que el pago se hiciera, y los correos no identifican a la empresa de Tom. (Ver la nota del 07/12 a las 14:10: indicios de que el fichero de Drive es `social-query.7z`).
  **→ Superada por la versión final del 07/12 a las 15:30:** «a cambio de dinero» decía más de lo probado. Lo que consta es una **oferta** de pago; el pago no consta.

### 2026-12-07 14:10 CET · P8 · Qué fichero se subió a Drive (registro: OpenSavePidlMRU y LastVisitedPidlMRU)

- **Pregunta:** P8, el límite que quedó abierto: qué fichero es el elemento de Drive `1Uw8umw_…`.
- **Esperaba:** que la subida a Drive no dejara rastro en el historial (Drive es una aplicación de una sola página y subir no cambia la URL), pero sí en los diálogos de abrir de Windows, que guardan el fichero elegido y el programa que abrió el diálogo.
- **Plazo:** 30-40 min como máximo; si no salía, quedaba como límite declarado.

```
$ C:\Users\ASUS\Downloads\kape\KAPE\Modules\bin\RECmd\RECmd.exe -f E:\Casos\traidor\export\registro\NTUSER.DAT --kn "Software\Microsoft\Windows\CurrentVersion\Explorer\ComDlg32\OpenSavePidlMRU\7z" | Select-String -Pattern "Command line|Processing hive|Key path|Last write|Name:|Data:"
-> Last write time 2023-02-22 00:28:05.9710376 · un solo valor (0), que contiene «social-query.7z» en ASCII y en UTF-16 y la unidad E: · Captura: capturas/p8-11-recmd-opensavepidlmru-7z.png
$ RECmd.exe (igual) --kn "Software\Microsoft\Windows\CurrentVersion\Explorer\ComDlg32\LastVisitedPidlMRU" | Select-String -Pattern "Command line|Processing hive|Key path|Last write|MRUListEx|Name: 2 " -Context 0,1
-> Last write time 2023-02-22 17:05:58.4674135 · MRUListEx 3, 2, 1, 0 · valor 2 = opera.exe + /E:\ · Captura: capturas/p8-12b-recmd-lastvisitedpidlmru-opera.png
```

Notas de método:
- RECmd escribe los errores de sus plugins por la salida normal, no por la de errores, así que `2>$null` no los quita. Se filtra con `Select-String`. Los plugins fallan porque Windows bloquea las DLL descargadas, pero eso no afecta a la lectura de claves con `--kn`.
- **Errores (14:02-14:06):** la primera captura de `LastVisitedPidlMRU` (`p8-12`) salió con la letra de la terminal reducida y los recuadros tapaban el texto. La sustituye la `p8-12b`, filtrada al valor 2 y con la letra normal. Al marcar `p8-11` y `p8-12b` corregí dos veces la posición de algún recuadro, que estaba desplazado un grupo de bytes.

Lo que dicen las dos claves:
- **`OpenSavePidlMRU\7z`** guarda los últimos ficheros `.7z` elegidos en un diálogo de abrir o guardar de Windows. Solo tiene uno, **`E:\social-query.7z`**, y la clave se escribió a las **00:28:05 UTC**. Como hay un único valor, esa hora es la de esa elección.
- **`LastVisitedPidlMRU`** guarda, para cada programa, la última carpeta que usó en uno de esos diálogos. Hay cuatro valores, ordenados del más reciente al más antiguo según MRUListEx:

| Orden | Valor | Programa | Última carpeta | Cuándo (otra fuente) |
|---|---|---|---|---|
| 1.º | 3 | `OpenWith.exe` | `C:\Program Files\7-Zip` | 17:05:58 (última escritura de la clave) |
| **2.º** | **2** | **`opera.exe`** | **`E:\` (raíz de la Kingston)** | — |
| 3.º | 1 | `thunderbird.exe` | `E:\social-query-2.0\social-query-2.0\social-query-view` | 00:06:44 (adjuntos de «Re: Cambios», nota de las 22:55) |
| 4.º | 0 | `eclipse.exe` | `Proyectos\reverb-master` (en el perfil de Richard) | — |

(Nombres sacados de las cadenas ASCII y UTF-16 de cada valor, leyendo con Python la salida de RECmd. La ruta de Thunderbird es coherente con el `pom.xml` de `social-query-view`, el último que se abrió, a las 00:06:37.)

**Secuencia del 22/02 (UTC):**

| UTC | Qué pasa | Fuente |
|---|---|---|
| 00:24:08-00:25:00 | Busca «google drive», inicia sesión y entra en Mi unidad | Historial de Opera (`web-history.csv`, filas 150-165) |
| 00:27:21-00:27:26 | Se crea y se escribe `E:\social-query.7z` (27 386 000 B) | Jump List de Quick Access (nota de las 20:04) |
| 00:27:42 | Último 1006 de la Kingston | Partition/Diagnostic (nota de las 19:58) |
| **00:28:05** | **Un diálogo de abrir elige `E:\social-query.7z`** | **`OpenSavePidlMRU\7z` (p8-11)** |
| 00:28:06 | Último acceso registrado a la raíz `E:\` | `Mantemento (E).lnk` (nota de las 20:04) |
| 00:30:01 | Siguiente visita del historial: «bitcoin wallet» | Historial de Opera |
| intervalo que acaba a las 00:47 | Opera envía 55,5 MB | SRUM (nota de las 22:05) |
| 14:01:28-14:01:49 | Diálogo de compartir de `1Uw8umw_…`, con título «Mi unidad - Google Drive» | Historial de Opera (p8-01) |
| 14:06:09 | Envía a Tom el enlace a `1Uw8umw_…` | Correo (p8-10) |

- **Lectura (hechos):**
  - A las 00:28:05 UTC se eligió **`E:\social-query.7z`** en un diálogo de abrir o guardar de Windows. Fue 39 s después de terminar de escribirse el fichero en la Kingston y 3 min después de entrar en Google Drive con Opera.
  - **El único programa cuya última carpeta en un diálogo es la raíz `E:\`, donde está el `.7z`, es Opera.** Thunderbird se quedó en `social-query-view`, la carpeta del último `pom.xml` adjuntado; Eclipse, en su carpeta de proyectos; y OpenWith, en la carpeta de 7-Zip.
  - Por el orden del MRUListEx, Opera usó ese diálogo **después** de Thunderbird (00:06:44) y **antes** que OpenWith (17:05:58). Las 00:28:05 caen dentro de ese intervalo.
  - Entre las 00:25 y las 00:30 no hay ninguna URL en el historial. Es lo esperable si estaba en Drive, porque subir un fichero no cambia la URL.
  - El 14:01 el diálogo de compartir se abre desde la raíz de Mi unidad: el elemento compartido estaba en la raíz.
- **[Hipótesis, ahora con más apoyo: el elemento de Drive `1Uw8umw_…` es `social-query.7z`, subido con Opera hacia las 00:28 UTC.]** Coinciden cuatro fuentes independientes: el historial (Drive abierto a las 00:25), la Jump List (el 7z se crea a las 00:27), `OpenSavePidlMRU` (el 7z se elige a las 00:28:05) y `LastVisitedPidlMRU` (el diálogo de Opera se quedó en `E:\`). SRUM también encaja: 55,5 MB enviados por Opera, más de los 27,4 MB del 7z.
- **Límites (lo que no prueba):**
  - **Que la subida se completara**, ni que el fichero subido sea exactamente el elemento `1Uw8umw_…`. Sin la cuenta de Google ni la caché de Opera no hay forma de unir el id con el nombre. [No revisé la caché de Opera, `Cache_Data`: queda como fuente pendiente si hay tiempo.]
  - **Que el diálogo de las 00:28:05 fuera el de Opera.** El valor de `OpenSavePidlMRU` no dice qué programa abrió el diálogo, y `LastVisitedPidlMRU` no tiene hora por valor. La relación sale del orden del MRU y de la carpeta, no de una hora común.
  - **Qué contiene `social-query.7z`.** La Kingston no se imageó.
- **Corrección (14:10):** en la conversación dije que a las 17:06 Richard «volvió a abrir el .7z con 7-Zip». No está demostrado. `FileExts\.7z\OpenWithList` (escrita a las 17:05:58) muestra que se eligió `7z.exe` para abrir los `.7z`, y `LastVisitedPidlMRU` deja el diálogo de OpenWith en `C:\Program Files\7-Zip` a esa misma hora; pero a esa hora la Kingston no estaba conectada (nota de las 19:58) y 7-Zip se acababa de descargar (BAM, 17:05:39). Fue un intento sin la memoria, coherente con la nota de las 20:04.

| Captura | SHA-256 del original |
|---|---|
| p8-11-recmd-opensavepidlmru-7z | aa760eebb4a1207828d594a5d63cf3d70257c6f00d6c8bbc5f1c985e6b2b9061 |
| p8-12-recmd-lastvisitedpidlmru-opera (sustituida) | d985e328ba6361fd4b1c64cd08caede4febb97422aa0589f52dd950d9395e1b4 |
| p8-12b-recmd-lastvisitedpidlmru-opera | 620fe584c6b10a842d3b44659db0ade66b576fe7db8a9d8d0b1de0e7076ffa5c |

- **Conclusión para la P8 (complemento):** hay indicios fuertes de que el «material» que Richard compartió por Drive con Tom es **`social-query.7z`** (27 386 000 B), el comprimido que apareció en la memoria Kingston a las 00:27 UTC del 22/02 y que eligió en un diálogo de Opera a las 00:28:05, mientras tenía Google Drive abierto. No está probado que sea ese fichero ni qué contiene. **→ Superado por la nota de las 15:30: el id y el nombre aparecen juntos en el pagefile.**

### 2026-12-07 15:30 CET · P8 · El elemento de Drive es social-query.7z (sesión de Opera, pagefile y caché)

- **Pregunta:** P8. Unir el id de Drive `1Uw8umw_…` con un nombre de fichero, que era el límite de la nota de las 14:10.
- **Esperaba:** encontrar en el perfil de Opera (IndexedDB de Drive, caché o sesiones) o en la memoria paginada alguna respuesta de Drive con el id y el título juntos.

```
> Autopsy › vol3 › Users › Richard › AppData › Roaming › Opera Software › Opera Stable › IndexedDB (26) › clic derecho › Extract File(s) › autopsy\AFI-EduardoMoreno-P03\Export\opera\ (14:30)
-> Captura: capturas/p8-13-autopsy-opera-indexeddb-drive.png · 161 ficheros · hashes en export\opera-IndexedDB-SHA256SUMS.txt (SHA-256 del listado 88234d95…3f5d1f48)
$ python -I -P scripts\leveldb_strings.py …\https_drive.google.com_0.indexeddb.leveldb\000016.ldb 000017.ldb + blobs --buscar 1Uw8umw --buscar social-query --buscar .7z --volcar salidas\opera-indexeddb-drive
-> 544 + 15 bloques descomprimidos (Snappy, 4,5 MB): 0 coincidencias. Contenido: código JavaScript de Drive (boq-drive.*) y metadatos del modo sin conexión. No hay lista de ficheros.
$ sqlite3 (solo lectura) autopsy.db: atributos de todos los artefactos con «1Uw8umw» o «social-query»
-> id: solo Web History (diálogo de compartir) y E-Mail · Web Cache (1672 entradas): 0
> Autopsy › Keyword Search «1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0» (Exact Match) -> 21 resultados, entre ellos pagefile.sys y Cache_Data\data_1
-> Capturas: capturas/p8-14-autopsy-keyword-id-drive.png, p8-15-autopsy-data1-metadata.png, p8-16-autopsy-data1-istat.png
$ python -I -P scripts\buscar_en_imagen.py trabajo\traidor-trabajo-eduardo.img 1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0 salidas\imagen-id-drive.txt 700   (ASCII y UTF-16, imagen entera, solo lectura)
-> 23 apariciones
$ python -I -P scripts\buscar_en_imagen.py … social-query.7z salidas\imagen-social-query-7z.txt 700
$ python -I -P scripts\mft_cluster_dueno.py export\ntfs\$MFT <clústeres>   (qué fichero ocupa cada clúster, por los data runs; vol3 empieza en el sector 104448 y el clúster es de 4096 B)
> Autopsy › Opera Stable › Cache › Cache_Data › Extract File(s) › …\Export\opera\ -> 3912 ficheros, 308 MB · hashes en export\opera-Cache_Data-SHA256SUMS.txt (SHA-256 del listado 30efcdee…88f97f5a4c5)
$ python (lector de la caché de bloques de Chromium): entrada de data_1 con la clave del docId, cabeceras y cuerpo (gzip)
> Autopsy › Keyword Search «social-query.7z» (Exact Match) -> 17 resultados · Capturas: p8-17 (tabla), p8-18 (Session, Text), p8-19 (pagefile.sys, Text, página 3749 de 5819)
```

Comprobé el método de pasar de desplazamiento a fichero con `data_1`: su desplazamiento (20 609 233 612) cae en el clúster 5 018 495, dentro del tramo 5 018 450+64 que da `istat` (p8-16). La tabla `tsk_file_layout` de Autopsy no sirvió para esto (las consultas son lentísimas y no daban resultado).

**Hallazgos:**

| Fuente | Fichero (entrada MFT) | Qué contiene | Captura |
|---|---|---|---|
| **Memoria paginada** | `pagefile.sys` (98145), clúster 2 673 096 | Fragmento de los datos que la web de Drive pasa a la página (`_DRIVE_ds`): **`1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0` … `displayText` … `social-query.7z` … `mimeType` … `application/x-7z-compressed`**, en el mismo objeto | p8-19 |
| **Sesión de Opera** | `Roaming\Opera Software\Opera Stable\Sessions\Session_13321547578074101` (97786, asignado; el nombre es la hora de Chromium 2023-02-22 13:52:58 UTC) | Texto de la pestaña «Mi unidad - Google Drive»: «**almacenamiento 26,1 mb de 15 gb usado** … mi unidad sugerida **social-query.7z lo has subido hoy** nombre archivos **social-query.7z**». En otro bloque: «subido hace menos de una semana por ti». El formulario de inicio de sesión de Google guarda `identifier` = `proba1.seguridade@gmail.com` | p8-18 |
| **Caché de Opera** | `Local\…\Cache\Cache_Data\data_1` (123318) | Entrada creada el **22/02 a las 14:00:45 UTC**: `https://blobcomments-pa.clients6.google.com/v1/metadata?docId=1Uw8umw_…` (la petición del visor de Drive), HTTP 200, JSON con gzip. La respuesta identifica al usuario que lo mira: **«proba1 seguridade», `proba1.seguridade@gmail.com`**, id de Google 1139925180…(enmascarado) | p8-14, p8-15, p8-16 |
| Memoria paginada | `pagefile.sys` | `https://clients6.google.com/drive/v2internal/files/1Uw8umw_…/permissions?…`: la API de permisos (el diálogo de compartir) | — |

- **Lectura (hechos):**
  - **El elemento de Drive `1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0`, cuyo enlace Richard envió a Tom el 22/02 a las 14:06, es el fichero `social-query.7z`.** El id y el nombre van en el mismo objeto de datos de Drive (pagefile). La vista «Mi unidad» guardada por Opera muestra un solo archivo, `social-query.7z`.
  - **26,1 MB usados es compatible con el `.7z`** (27 386 000 B ÷ 1 048 576 = 26,12 MiB, tamaño de la Jump List, nota del 06/12 a las 20:04). No lo doy como exacto: esa cifra es la cuota de toda la cuenta de Google (Drive, Gmail y Fotos la comparten, y la cuenta tiene correo), y no consta si Google cuenta en MB decimales (serían 27,4). (Calibrado a las 16:05 tras la revisión.)
  - **La cuenta de Drive es la personal de Richard, `proba1.seguridade@gmail.com`**: la misma que usa para escribir a Tom. Dos fuentes: el formulario de inicio de sesión guardado en la sesión de Opera y la respuesta del visor en la caché.
  - **«Lo has subido hoy»** en una sesión de Opera del 22/02 encaja con la subida a las 00:28 UTC de ese día (nota de las 14:10).
  - Richard **abrió la vista previa del fichero a las 14:00:45 UTC** (caché), 43 s antes del diálogo de compartir (14:01:28, historial) y 5 min antes de enviar el enlace (14:06:09, correo).
- **Límites (lo que no prueba):**
  - **Qué contiene `social-query.7z`.** No está en el disco C:, la Kingston no se imageó y el fichero de Drive no se puede descargar sin la cuenta (ni se debe, sin autorización judicial). [Hipótesis, con apoyo: es el proyecto Social Query que estaba en `E:\social-query-2.0` (nota de las 20:04) y que Tom pidió «completo», «con todo el código».]
  - El texto del pagefile está troceado (es memoria paginada y no es un JSON limpio): prueba que el id y el nombre estuvieron juntos en la memoria del navegador, no el JSON completo. Por eso la conclusión se apoya también en la sesión (tamaño y único archivo).
  - Que la descarga por parte de Tom o el pago se hicieran.
- **Fuentes descartadas (con resultado negativo):** la IndexedDB de Drive de Opera (solo código), la Web Cache de Autopsy (sin el id) y `Cache_Data` (el id solo está en la clave del visor; ninguna respuesta guardada trae el nombre).
- **Dato aparte, sin interpretar:** en la sesión de Opera aparece `http://drive.gooogle.es/`, con tres «o». Parece un error al teclear, antes de buscar «google drive» (00:24:08).

| Captura | SHA-256 del original |
|---|---|
| p8-13-autopsy-opera-indexeddb-drive | 246604e00f7e566fbd464d70ebedb40a20c44d09e2f6719634d6ab6bdb1fcec3 |
| p8-14-autopsy-keyword-id-drive | 13988b5e34531775f4122714e5d7bed47b4ba4db03510c21457c4724ad32182d |
| p8-15-autopsy-data1-metadata | 02d5137137668ac95dd4ac46ced36c569a1da58e1fbb6c4aa5e590a85c55a7ea |
| p8-16-autopsy-data1-istat | 3eea6bd3af9690bd0c28cb8931be3005e4def98b1308fef344fe202331988106 |
| p8-17-autopsy-keyword-social-query-7z | afe78e2d7a7f10c8e86e772edf0d99a0c87f61cd7126bae9b617fd445491765d |
| p8-18-autopsy-session-opera-drive-texto | b6035c1bbe7334af4e2d6b0cb2cd566f34f556e704d969d6a194b9a3f82f8096 |
| p8-19-autopsy-pagefile-id-nombre-drive | de1a983c7bea53b8901295311f0c0d0c4844e75094406c1d830806af82c1495b |

- **Errores (15:17-15:23):** una vez se pegó el texto del panel en lugar de una captura (no vale como evidencia, igual que en la nota de las 22:55) y dos capturas no mostraban la coincidencia. Se repitieron hasta `p8-18`. Al marcar `p8-17`, `p8-18` y `p8-19` quedaron puntos rojos sueltos por etiquetas vacías; se volvieron a marcar.

- **Corrección (hacia las 15:30-15:36; la primera versión de esta línea decía «16:05», una hora que todavía no había pasado: el fichero se guardó por última vez a las 15:36:14 CET, según su fecha de modificación), tras la revisión de las notas:** la primera redacción de esta conclusión decía que Richard «comprimió» el `.7z` y lo daba como enviado «a cambio de dinero». Las dos cosas iban más allá de lo probado: 7-Zip no estaba instalado a las 00:27 y el `.7z` no pasó por C: (nota del 06/12 a las 20:30), y el pago no consta. Queda así:

- **Conclusión de la P8 (versión final):** **Sí. Richard envió información de la empresa a un tercero** (`proba2.seguridade@gmail.com`, «Tom»), con una **oferta de pago** de por medio:
  1. **Hecho:** el 22/02 a las 00:06 UTC le envió por correo, como «muestra», **los cuatro `pom.xml` del proyecto Social Query**.
  2. **Hecho:** a las 00:27:21 UTC **apareció en la memoria Kingston `E:\social-query.7z`** (27 386 000 B). No consta con qué programa ni desde dónde: no se creó con 7-Zip en este equipo y no pasó por C:. **Actualizado el 07/12 a las 16:37:** la memoria se retiró a las 00:26:33 y se volvió a conectar a las 00:27:42 (1006 con Capacity 0 = retirada, según Senturean). **Inferencia:** el `.7z` se creó **en otro equipo** durante esos 69 s. Cuál, no consta.
  3. **Hecho:** ese fichero está en el **Google Drive personal de Richard** (`proba1.seguridade@gmail.com`), donde Drive dice «lo has subido hoy» el 22/02. **Inferencia:** lo subió con Opera hacia las 00:28 UTC, cuando eligió el `.7z` en un diálogo (00:28:05). Cuatro fuentes son compatibles con esto, pero ninguna da la hora de la subida.
  4. **Hecho:** a las 14:06 UTC **le envió a Tom el enlace a ese fichero** (el id es el mismo), protegido con contraseña, y a las 14:10 la contraseña, después de que Tom dijera «Hecho». La oferta era de hasta 100 000 en bitcoin.

  **Lo que no está probado:**
  - qué contiene el `.7z`, aunque todo apunta al proyecto Social Query que estaba en `E:\social-query-2.0`;
  - que el pago se hiciera;
  - quién es la empresa de Tom;
  - que Social Query sea de InnovaTech solo se apoya en el nombre que da el cliente, porque los `pom.xml` tienen el `groupId` `jp.ku.dsi.ir` y una URL de la Universidad de Kioto.

### 2026-12-07 15:45 CET · P4 · Conclusión de la P4

- **Pregunta:** P4 («Si conectó alguna memoria USB, cuál y cuándo»).
- **Qué hago:** reunir lo de las notas del 06/12 de las 19:30 a las 21:18, sin datos nuevos. Todas las horas en **UTC**; la hora local del equipo es UTC+1 (nota del 06/12 a las 18:38).

**1. Cuál (hechos):** **una sola memoria USB**, una **Kingston DataTraveler 3.0**:

| Dato | Valor | Fuente |
|---|---|---|
| Fabricante y modelo | Kingston DataTraveler 3.0 (VID 0951, PID 1666) | USBSTOR (19:40) y campo Model de los 1006 (19:58) |
| N.º de serie del hardware | `002618525C8EF0B0E87D2853` | USBSTOR, `Enum\USB` y los 1006 |
| Capacidad | 15 472 047 104 B (unos 14,4 GiB, una memoria de «16 GB») | 1006 (19:58) |
| Letra de unidad | `E:` (volumen `{6ea50e59-b155-11ed-bd23-080027a836fe}`) | MountedDevices (19:40) |
| Volumen | n.º de serie **527AA3DB**, etiqueta **«Mantemento»**, raíz creada el 2022-02-06 16:06:45 | LNK y Jump Lists (20:04) |

Los otros dos «USB» de Autopsy no son memorias: el concentrador raíz (ROOT_HUB30) y la tableta que emula VirtualBox (19:30). Autopsy llama a la memoria «DataTraveler 100 G3/G4/SE9 G2/50»; el nombre que guarda el propio equipo (USBSTOR y los 1006) es «DataTraveler 3.0». [Explicación probable, sin comprobar: Autopsy saca su nombre de una tabla propia de VID/PID.]

**2. Cuándo (hechos):** eventos 1006 de la Kingston en `Microsoft-Windows-Partition%4Diagnostic.evtx` (tabla de la nota del 06/12 a las 19:58), con lo que pasa a su alrededor:

| UTC | Hora local | Evento | Qué pasa alrededor |
|---|---|---|---|
| 20/02 20:09:49 | 21:09:49 | 1006 n.º 5 | **Primera conexión**: coincide con 0064 de USBSTOR y con la instalación del controlador en Kernel-PnP (tres fuentes). MountPoints2 de Richard cambia 1 s después |
| 20/02 20:10:13 | 21:10:13 | 1006 n.º 6 | 24 s después del anterior [no sé si es otra conexión o la misma; no lo cuento como conexión aparte] |
| 21/02 23:39:16 | 00:39:16 (22/02) | 1006 n.º 10 | 48-51 s después se crean en `C:\Users\Richard\Proyectos` **cinco zips copiados** (nota de las 15:48). [Inferencia: desde la memoria; notas de las 15:49 a las 16:27] |
| 22/02 00:04:11 | 01:04:11 | 1006 n.º 12 | 45 s después se crea en E: la carpeta `social-query-2.0` (00:04:56-00:05:46) y se abren sus `pom.xml` (00:05:50-00:06:37) |
| 22/02 00:26:33 | 01:26:33 | 1006 n.º 13, **Capacity 0** | **Retirada** de la memoria según Senturean (nota de las 16:37). En los 69 s siguientes aparece en E: `social-query.7z` (00:27:21-26) |
| 22/02 00:27:42 | 01:27:42 | 1006 n.º 14 | **Última conexión**: coincide con 0066 de USBSTOR (00:27:42.53) y con MountPoints2 de Richard (00:27:42.70) |

- **Primera conexión: 20/02/2023 a las 20:09:49 UTC** (tres fuentes). **Última conexión: 22/02/2023 a las 00:27:42 UTC** (tres fuentes). Entre medias hay **al menos dos conexiones más** (21/02 a las 23:39:16 y 22/02 a las 00:04:11).
- **Retirada:** no consta (0067 sin valor). **Inferencia:** se quitó entre las 00:27:42 y el apagado de las 00:58:56 del 22/02, porque en los cuatro arranques siguientes (00:59, 13:52, 13:53 y 21:58) Windows registra el disco de la máquina virtual pero ningún 1006 de la Kingston (nota de las 19:58).

**3. Quién (hecho y límite):** el volumen de la Kingston está en **`MountPoints2` del NTUSER.DAT de Richard** (nota de las 21:18), y los accesos directos y Jump Lists que apuntan a `E:` están en **su perfil** (20:04). Richard es la única persona con cuenta y sesiones en el equipo (conclusión de la P2). **La memoria se montó en la sesión de Richard.** Que la conectara él físicamente es una inferencia: el registro no dice quién la conectó.

**4. Qué se hizo con ella (hechos):**
- 22/02, **00:04:56-00:05:46**: se crea en `E:` la carpeta **`social-query-2.0`**, un proyecto Maven con los módulos model, view y controller. Los `pom.xml` conservan fechas de 2013 a 2015.
- **00:05:50-00:06:37**: se abren los cuatro `pom.xml`; a las 00:06:44 salen por correo hacia Tom con los mismos tamaños (P8).
- **00:27:21-00:27:26**: **aparece en `E:` el fichero `social-query.7z`** (27 386 000 B). No se creó con 7-Zip en este equipo y no pasó por C: (notas de las 20:30 y 20:42). Es el fichero que después está en el Drive de Richard (P8).
- **17:04:55-17:06:55**: accesos directos y Jump Lists con rutas de `E:` (`E:\`, `social-query.7z`, un `pom.xml`) **sin datos del volumen**, y entre medias la descarga e instalación de 7-Zip (17:05:19-17:05:28) y cuatro ejecuciones de `7z.exe`. **Inferencia:** Richard intentó abrir `E:\social-query.7z` desde los recientes **sin la memoria conectada**. El Prefetch de `7z.exe` no referencia ningún fichero de E:.

**Respuesta a P4:** **Sí. Richard conectó una memoria Kingston DataTraveler 3.0** (serie `002618525C8EF0B0E87D2853`, unidad `E:`, volumen «Mantemento» con serie 527AA3DB). **La conectó por primera vez el 20/02/2023 a las 20:09:49 UTC y por última vez el 22/02/2023 a las 00:27:42 UTC**, y entre medias al menos el 21/02 a las 23:39:16 y el 22/02 a las 00:04:11 UTC. La madrugada del 22/02 (de 01:04 a 01:27, hora local) **se creó en ella la carpeta del proyecto Social Query y apareció `social-query.7z`**, el fichero que después compartió por Drive (P8). Además, 51 s después de la conexión del 21/02 a las 23:39:16 aparecieron en `C:\Users\Richard\Proyectos` cinco zips copiados que no son descargas (jgloss, jpedal, mallet, reverb y selenium; ninguno es de InnovaTech). **Inferencia:** se copiaron desde la memoria; ninguna fuente lo nombra directamente (notas de las 15:48, 15:49, 16:07 y 16:27).

**Límites:**
- Un 1006 no es siempre una conexión física. El de las 00:26:33 tiene Capacity 0 y no se explica: a las 00:27:21 todavía se escribía en `E:`, así que no puede ser una retirada (nota de las 20:04). Por eso digo «al menos» y no un número exacto de conexiones. **→ Corregido a las 16:37:** según una fuente (Senturean), Capacity 0 = retirada. Así que a las 00:26:33 se quitó la memoria y a las 00:27:42 se volvió a conectar. Lo de las 20:04 solo valía si el `.7z` se escribía desde este equipo: [inferencia] se escribió desde otro equipo en esos 69 s.
- La hora de retirada es una inferencia; ninguna fuente la registra.
- No se sabe **de dónde** vino `social-query-2.0` («se crea en `E:`» es el hecho; el origen no consta en C:) ni **qué contiene** `social-query.7z`: la memoria no está en la imagen.
- La búsqueda en C: y la MFT no encuentran copias con otro nombre ni entradas ya reutilizadas (nota de las 20:22).
- Las horas del «Microsoft Edge Analyzer» de Autopsy van 1 h por detrás de las demás fuentes (nota de las 20:47); aquí no se usan.
- Hecho en la nota de las 15:48: después del 1006 de las 23:39:16 del 21/02 aparecen en C: cinco zips copiados. Que vinieran de la memoria estaba pendiente, porque una carpeta compartida de VirtualBox también encajaba. **Cerrado a las 16:27:** queda como inferencia (las Shellbags no muestran carpetas de red, pero ninguna fuente nombra los zips en `E:`).

- **Corrección (15:48):** esta conclusión se escribió a las 15:45 sin haber filtrado los LNK, las Jump Lists y la MFT por la franja de la conexión de las 23:39:16. Al hacerlo salió la nota de las 15:48. La respuesta a la P4 queda **provisional** hasta leer las Shellbags.
- **16:27 · Cerrada.** Shellbags con dos herramientas (15:49 y 16:07) y búsqueda en la imagen entera (16:27). El origen de los zips queda como inferencia, y así está escrito en la respuesta. Dato para la ficha: **la Kingston estaba formateada en NTFS** (16:07).

### 2026-12-07 15:48 CET · P4 · Qué pasó tras la conexión de las 23:39:16 del 21/02 (LNK, Jump Lists y MFT)

- **Pregunta:** P4. Qué se hizo con la memoria en la conexión del 21/02 a las 23:39:16 UTC, la única sin actividad conocida.
- **Esperaba:** accesos a `E:` en LNK o Jump Lists hacia las 23:39-23:45; o nada, si la conexión fue breve.

```
$ rg "2023-02-21 23:|2023-02-22 00:0[0-3]" salidas\lecmd\*.csv          (LECmd y JLECmd; 23:00 del 21/02 a 00:04 del 22/02)
-> 23:40:04-23:48:52: accesos a C:\Users\Richard\Proyectos y subcarpetas (Explorador); ninguno a E:
$ python -I -X utf8 E:\Casos\traidor\scripts\mft_origen_zips.py salidas\mftecmd\mft.csv
   (SHA-256 del script 1c0f798173bd78c161cc8870ba2fedab38311fcabaa54cb70b512b4615b35e99; escrito en el scratchpad y copiado al caso con el mismo hash)
-> 1. Ficheros de Downloads y Proyectos con sus flujos alternativos (Zone.Identifier, SmartScreen)
-> 2. Fechas de instalación de las Guest Additions de VirtualBox
```

Resultados de la MFT (fechas `$STANDARD_INFORMATION`, UTC; las `$FILE_NAME` de creación coinciden):

| UTC | Qué |
|---|---|
| 21/02 23:39:16 | 1006 de la Kingston (nota del 06/12 a las 19:58) |
| 23:40:04.03 | Se crea la carpeta `C:\Users\Richard\Proyectos` |
| **23:40:07.11-23:40:07.59** | Se crean en ella **cinco zips**: `jgloss-2.1.1-src.zip` (2 753 444 B), `jpedal_lgpl_src.zip` (3 347 213 B), `mallet-2.0.8RC3.zip` (16 179 018 B), `reverb-master.zip` (11 435 763 B) y `selenium-master.zip` (132 066 168 B) |
| 23:40:22-23:48:46 | Se crean las carpetas descomprimidas (`selenium-master` 23:40:22, `jgloss-2.1.1-src` 23:46:41, `jpedal_lgpl_src` 23:47:05, `mallet-2.0.8RC3` 23:47:39, `reverb-master` 23:48:46). Los ficheros de dentro conservan fechas de 2015 |
| 23:45 | Arranque del equipo (1006 del disco de la VM, nota de las 19:58) |
| 22/02 00:04:11 | Siguiente 1006 de la Kingston |

`selenium-master.zip`, al detalle: Created 23:40:07.5951921 y **LastModified 2015-10-07 13:17:37.0000000** (MFTECmd: `Copied=True`, `uSecZeros=True`); **sin flujos alternativos** (`HasAds=False`). [Rareza sin interpretar: su `LastRecordChange` de `$SI` es 23:38:03.63, anterior a su propia creación.]

**Control:** todos los ficheros descargados con navegador en `Downloads` (Opera, LibreOffice, Firefox, Thunderbird ×3, Eclipse, VLC, 7-Zip, VcXsrv y pulseaudio) tienen flujo alternativo `:SmartScreen` y/o `:Zone.Identifier`. **Los cinco zips de `Proyectos` no tienen ninguno.** Tampoco aparecen en Web Downloads (nota del 06/12 a las 20:44).

- **Lectura (hechos):**
  - Menos de un minuto después de la conexión de las 23:39:16, aparecen en el perfil de Richard **cinco comprimidos copiados** (con su fecha de modificación original, en medio segundo) **que no son descargas de navegador**. Después los descomprime en `Proyectos`.
  - Ninguno se llama como los proyectos de InnovaTech (Ligueitor, Social Query, Palomitas). [Por el nombre parecen proyectos de código abierto (Selenium, MALLET, ReVerb, JGloss y JPedal); no he mirado el contenido.]
  - **Las Guest Additions de VirtualBox estaban instaladas desde el 20/02 a las 18:37:47** (carpeta `Program Files\Oracle\VirtualBox Guest Additions` y `VBoxSF.sys`, el controlador de carpetas compartidas). No hay carpeta `VirtualBox Dropped Files` (arrastrar y soltar desde el anfitrión) en la MFT.
- [Hipótesis 1, la principal: los zips se copiaron **desde la memoria Kingston** (coincidencia de 51 s con el 1006, sin marca de descarga).]
- [Hipótesis 2: se copiaron desde una **carpeta compartida de VirtualBox** (`\\VBoxSvr\…`). La coincidencia con el 1006 no la descarta.]
- **Siguiente:** exportar `UsrClass.dat` de Richard y leer las Shellbags (SBECmd). Si a las 23:39-23:40 se navegó por `E:\` o por `\\VBoxSvr`, eso decide entre las dos hipótesis. Hasta entonces, el origen de los zips **no se afirma**.

### 2026-12-07 15:49 CET · P4 · Shellbags de Richard (RegRipper desde Autopsy)

- **Pregunta:** P4. Si los zips de las 23:40 vinieron de `E:` o de una carpeta compartida de VirtualBox.
- **Esperaba:** una entrada de `E:\` o de `\\VBoxSvr` con hora hacia las 23:39-23:40.

```
> El módulo Recent Activity de Autopsy ya había pasado RegRipper sobre UsrClass.dat (ingesta del 04/12)
-> E:\Casos\traidor\autopsy\AFI-EduardoMoreno-P03\ModuleOutput\RecentActivity\reg_0\UsrClass.dat-regripper-17331-full.txt
   SHA-256 1b49818d0da48ba61182100e205fa4d5401d4c852ca17203ab1ddfe2ab51f3ba · plugin shellbags v.20200831 (líneas 232-349)
```

| MRU Time (UTC) | Carpeta |
|---|---|
| — (sin hora) | `My Computer\E:\` (raíz de la memoria) |
| 22/02 00:05:33-00:05:39 | `E:\social-query-2.0`, `…\social-query-2.0`, `…\social-query-model` (creadas a las 00:04:58), por la rama `My Computer\E:\…` |
| 22/02 00:05:54-00:06:35 | Las mismas carpetas y además `…\social-query-controller` y `…\social-query-view`, por la rama `Explorer\social-query-2.0\…` (líneas 282-286 de la salida; `social-query-model` y `social-query-controller` no tienen MRU Time) |
| 21/02 **23:39:59** | `C:\Users\Richard` |
| — | `C:\Users\Richard\Proyectos` (creada 23:40:06 según la Shellbag; 23:40:04 en la MFT. [La Shellbag guarda la fecha con resolución de 2 s, en formato DOS; por eso no coinciden al segundo]) |
| 23:49:48-23:54:53 | subcarpetas de los cinco proyectos descomprimidos, por `My Computer\C:\…` y por `Users\Proyectos\…` |
| 22/02 **00:25:24** | `Users\Proyectos` |

*Corrección del 07/12 a las 18:14 CET: la tabla solo recogía la rama `My Computer\E:\…` (00:05:33-00:05:39). La rama `Explorer\…`, que llega hasta las 00:06:35, se añadió al comparar con SBECmd, porque la tabla de las 16:07 daba «igual» con un intervalo distinto. Revisado en las dos salidas: las dos herramientas coinciden.*

- **Lectura (hechos):**
  - **No hay ninguna entrada de red** (`\\VBoxSvr`, `Network`, letras de carpeta compartida): solo `C:`, `D:`, `E:` y carpetas especiales.
  - En `E:` solo hay Shellbags de **`social-query-2.0`** y de la raíz (`E:\`, sin hora). No hay ninguna subcarpeta de `E:` con los nombres de los cinco proyectos.
  - Richard estaba en el Explorador, en **su carpeta de usuario, a las 23:39:59**: 43 s después del 1006 de las 23:39:16 y 5 s antes de que se creara `Proyectos` (23:40:04 en la MFT).
  - [Dato para la P8, sin interpretar: a las 00:25:24 del 22/02 se abre `Users\Proyectos`, 24 s después de entrar en Google Drive (nota del 06/12 a las 20:47). La ruta por `Users` y no por `My Computer\C:` es la que suelen dar los diálogos de abrir y guardar; no está comprobado.]
- **Qué decide y qué no:**
  - **La hipótesis 2 (carpeta compartida de VirtualBox) se debilita:** si se hubiera navegado por `\\VBoxSvr` con el Explorador, habría una Shellbag de red, y no la hay.
  - **La hipótesis 1 tampoco queda probada:** las Shellbags guardan **carpetas**, no ficheros. Si los zips estaban en la raíz de `E:`, lo único que dejaría es la entrada `E:\`, y esa no tiene hora.
  - [Inferencia, la principal: Richard conectó la memoria (23:39:16), fue a su carpeta de usuario (23:39:59), creó `Proyectos` (23:40:04) y pegó en ella los cinco zips desde la raíz de la memoria (23:40:07). Encaja con todo lo que hay, pero **ninguna fuente nombra `E:\…zip`**.]
- **Límites:** una sola herramienta (RegRipper dentro de Autopsy). Falta la segunda (SBECmd sobre `UsrClass.dat` exportado) para cumplir las dos fuentes. Copiar con arrastrar y soltar desde el anfitrión o desde la línea de comandos no deja Shellbags.

### 2026-12-07 16:07 CET · P4 · Shellbags con SBECmd (segunda herramienta)

```
> Autopsy › vol3 › Users › Richard › AppData › Local › Microsoft › Windows (35)
-> Captura: capturas-originales/p4-27-autopsy-usrclass-carpeta.png (SHA-256 64ecd74d…1a91468)
-> UsrClass.dat 3 670 016 B (Modified 2023-02-22 21:56:41 UTC) · UsrClass.dat.LOG1 73 728 B · UsrClass.dat.LOG2 917 504 B
> UsrClass.dat + LOG1 + LOG2 › Extract File(s) (16:05)
-> Captura: capturas-originales/p4-28-autopsy-save-usrclass.png (SHA-256 9888e530…1935d7)
-> ⚠️ Se guardaron en la carpeta Export del caso y no en export\registro (otra vez la carpeta por defecto de Autopsy):
   E:\Casos\traidor\autopsy\AFI-EduardoMoreno-P03\Export\registro\17331-UsrClass.dat, 17333-…LOG1, 17335-…LOG2 (Autopsy les pone su id delante). Se dejan ahí.
$ sha256sum (Export\registro\SHA256SUMS-usrclass.txt)
-> UsrClass.dat       be81e217083ddda9d0b0bc156e1f0064d1d888d971829d26165d355d08bd9224
-> UsrClass.dat.LOG1  b93d2744e9c8ae01486ba739385f76fc7b181cb2e7b980b55e0266df64fd73ea
-> UsrClass.dat.LOG2  d5721248c8cf42743d5eec645c27410f5f6515a2954d9e00b5bf7148b7ec3f0f
$ cp -p … E:\Casos\traidor\export\registro\usrclass\UsrClass.dat(.LOG1/.LOG2)   (copia con los nombres originales, para que los LOG casen con la colmena; mismos SHA-256, en usrclass\SHA256SUMS.txt)
$ E:\windows\triaje\Kape\Modules\bin\SBECmd.exe -d E:\Casos\traidor\export\registro\usrclass --csv E:\Casos\traidor\salidas\sbecmd
-> SBECmd 2.0.0.0 · 69 Shellbags (Directory 58, Drive letter 3, Root folder 4, File 1, Users property view 1, Users Files Folder 2)
-> UsrClass.csv SHA-256 a32ddbbe2d60306bd95e957063c2b68a7d2b2859a92bd3ff8c55e32317b85ce7
$ sha256sum -c usrclass\SHA256SUMS.txt   -> los tres OK (SBECmd no modificó los ficheros)
$ python -I -X utf8 E:\Casos\traidor\scripts\sbecmd_filtrar.py salidas\sbecmd\UsrClass.csv   (SHA-256 del script 45b67fb7…5c15fc8)
```

| Carpeta (SBECmd) | LastInteracted / FirstInteracted (UTC) | RegRipper (15:49) |
|---|---|---|
| `C:\Users\Richard` | **2023-02-21 23:39:59** | 23:39:59 ✔ |
| `C:\Users\Richard\Proyectos` y subcarpetas de los cinco proyectos | 23:49:48-23:54:53 | igual ✔ |
| `Users Files\Proyectos` | 22/02 **00:25:24** | 00:25:24 ✔ |
| `E:` (letra de unidad) y `E:\` | sin hora de interacción | sin hora ✔ |
| `E:\social-query-2.0` y subcarpetas | 22/02 00:05:33-00:06:35 | igual ✔ |
| De red (`\\…`, `VBoxSvr`, Network) | **ninguna** | ninguna ✔ |

- **Lectura (hechos):**
  - **Dos herramientas (RegRipper y SBECmd) dan lo mismo:** 69 Shellbags, Richard en su carpeta de usuario a las 23:39:59, ninguna carpeta de red, y en `E:` solo `social-query-2.0`.
  - **Dato nuevo: la memoria estaba formateada en NTFS.** Las carpetas de `E:` llevan número de entrada de la MFT (36, 48 y 52) y SBECmd las marca como «NTFS file system».
  - La única Shellbag de tipo «File» es `C:\Users\Richard\Ubuntu.zip` (FirstInteracted 22/02 18:13:16). No tiene que ver con la P4.
- ⚠️ **16:44 · Autopsy da las Shellbags una hora antes.** En `Data Artifacts › Shell Bags (69)`, `My Computer\C:\Users\Richard` sale con **Last Write 2023-02-21 22:39:59 UTC**, cuando RegRipper y SBECmd dan **23:39:59** y la MFT encaja con las 23:39:59 (`Proyectos` creada a las 23:40:04). Las demás filas también van −1 h (selenium 22:50:59 frente a 23:50:59). Es el mismo desfase que el «Microsoft Edge Analyzer» (nota del 06/12 a las 20:47). [Hipótesis: Autopsy trata como hora local una fecha que ya está en UTC y le resta la zona del equipo (UTC+1).] **En este informe, las horas de las Shellbags son las de SBECmd y RegRipper.** Captura `capturas-originales/p4-32-autopsy-shellbags-hora-menos-1h.png`.
- **Límite:** SBECmd no dice en sus mensajes si aplicó los LOG, y sale el mismo número de entradas que con RegRipper (que solo leyó el `.dat`). No sé si los LOG tenían Shellbags sin aplicar. [Si hiciera falta: cargar la colmena con Registry Explorer, que avisa si está sucia y pide aplicar los LOG.]
- **Para la P4:** las dos hipótesis de las 15:48 quedan como estaban a las 15:49: **la de VirtualBox se debilita** (ninguna Shellbag de red, ninguna carpeta `VirtualBox Dropped Files`) y **la de la memoria es la principal, pero no está probada**: ninguna fuente nombra un `.zip` en `E:`.

### 2026-12-07 16:27 CET · P4 · Nombres de los zips en la imagen entera

- **Pregunta:** P4. Si en algún sitio de la imagen (pagefile, cachés, espacio libre) aparece la ruta `E:\…zip`.

```
$ python -I -P scripts\buscar_en_imagen.py trabajo\traidor-trabajo-eduardo.img "selenium-master.zip" salidas\imagen-selenium-master-zip.txt 400   (16:07-16:18)
-> 4 apariciones · salida SHA-256 d7a4264a989548921bf0e5551c012278221c45df79dc1f231c0b7b4a758ed1c8
$ python -I -P scripts\buscar_en_imagen.py … "mallet-2.0.8RC3.zip" salidas\imagen-mallet-2.0.8RC3-zip.txt 400              (16:18-16:25)
-> 2 apariciones · salida SHA-256 5e4e74c7d2e840bfb1c40f57533aaa3c7e744650a672c503548a372f14ca1a06
$ clúster = (offset − 104448 × 512) / 4096 ;  python -I -P scripts\mft_cluster_dueno.py export\ntfs\$MFT <clústeres>
```

| Offset | Clúster | Fichero dueño | Qué es |
|---|---|---|---|
| 3409095018 (selenium) y 3409064298 (mallet) | 819242 y 819235 | `$MFT` | Las entradas de la MFT de los propios zips en `C:\…\Proyectos` (nombres largo y corto `SELENI~1.ZIP`) |
| 10063390754 (selenium) y 10063389850 (mallet) | 2443826 | ninguno con `$DATA` | Lista `REVERB~1.ZIP`, `selenium-master`, `SELENI~1.ZIP`. [Probablemente el índice `$I30` de la carpeta `Proyectos`: el script solo mapea `$DATA`, no índices] |
| 10211294670 y 10994912855 (selenium) | 2479935 y 2671248 | `pagefile.sys` | Datos comprimidos. El primero tiene cerca `E:`, `social`, `-query-2.0` y `Richard`, pero sin ninguna ruta entera legible |

- **Lectura (hechos):** **ninguna aparición legible dice `E:\selenium-master.zip` ni `E:\mallet-2.0.8RC3.zip`.** Las de la MFT y el índice son los zips de C:. Las del pagefile están comprimidas, y que salgan cerca de `E:` en un trozo comprimido no relaciona las dos cosas.
- **Conclusión sobre el origen de los zips (se cierra así):**
  - **Hechos:** cinco zips copiados aparecen en `C:\Users\Richard\Proyectos` 51 s después de la conexión de la Kingston del 21/02 a las 23:39:16 UTC; Richard estaba en su carpeta de usuario a las 23:39:59 (Shellbags, dos herramientas); los zips no son descargas de navegador (sin flujos alternativos ni registro de descarga); no hay Shellbags de red ni carpeta `VirtualBox Dropped Files`.
  - **Inferencia:** los zips **se copiaron desde la memoria Kingston**. Es la única explicación que encaja con todo, pero **ninguna fuente nombra los zips en `E:`**.
  - **Límite:** sin la memoria no se puede comprobar. Un pagefile comprimido podría tener la ruta, pero haría falta descomprimir la memoria (fuera del alcance de esta práctica). Además, ninguno de los zips es un proyecto de InnovaTech.

### 2026-12-07 16:32 CET · P4 (y P8) · El 1006 «vacío» de las 00:26:33: ¿una desconexión?

- **Pregunta:** qué es el 1006 con Capacity 0 de las 00:26:33 del 22/02, que estaba «sin explicar» desde las notas del 06/12 a las 19:58 y 20:04.

```
$ python -I -X utf8 E:\Casos\traidor\scripts\evtx_1006_kingston.py salidas\evtxecmd\partition-diagnostic.csv   (SHA-256 del script a3d903501d02fea3bbb44b9b7d8cdf3b881bfcc092f38e1d83697b425557940a)
```

| EventRecordId | UTC | Capacity | BytesPerSector | PartitionCount | PartitionTableBytes | VBR0 | UserRemovalPolicy |
|---|---|---|---|---|---|---|---|
| 5 | 20/02 20:09:49 | 15 472 047 104 | 512 | 4 | 624 | 512 B (`EB 52 90 4E 54 46 53` = «NTFS») | True |
| 6 | 20/02 20:10:13 | 15 472 047 104 | 512 | 0 | 0 | — | True |
| 10 | 21/02 23:39:16 | 15 472 047 104 | 512 | 4 | 624 | 512 B (NTFS) | True |
| 12 | 22/02 00:04:11 | 15 472 047 104 | 512 | 4 | 624 | 512 B (NTFS) | True |
| **13** | **22/02 00:26:33** | **0** | **0** | **0** | **0** | **—** | **False** |
| 14 | 22/02 00:27:42 | 15 472 047 104 | 512 | 4 | 624 | 512 B (NTFS) | True |

Los seis llevan el mismo modelo, serie, `DiskId` (`ff0180af-…`) y ubicación (Bus 0, Function 9, Port 0). EvtxECmd clasifica todos como «USB/VHD Insertion/Removal».

- **Lectura (hechos):**
  - **El 13 es el único vacío**: sin capacidad, sin tamaño de sector, sin particiones y sin sector de arranque. Los demás leen la memoria entera.
  - **Segunda fuente de que la memoria estaba en NTFS:** el VBR de los 1006 empieza por `EB 52 90` + «NTFS    » (nota de las 16:07, SBECmd).
- **Fuentes externas:**
  - Leídas (agente de lectura web, 16:30): [rootguard](https://rootguard.gitbook.io/cyberops/defensive-security/digital-forensics-and-incident-response-dfir/windows-forensics/window-artifact-analysis/usb-device-and-external-storage-dfir-workflow-and-cheatsheet) dice «Event ID 1006: Device connect/disconnect events» y [plainbit](https://plainbit.gitbook.io/digital-forensics-wiki/windows/eventlog/undefined-1) dice «장치 연결/해제» (conexión/desconexión). Ninguna de las dos explica qué distingue un evento de otro. [windowsir (Carvey, 2022)](https://windowsir.blogspot.com/2022/05/usb-devices-redux.html?m=0) no habla de la desconexión.
  - **Sin leer todavía (el DNS de la herramienta falló dos veces):** según el resumen del buscador, [Senturean](https://senturean.com/posts/19_08_03_usb_storage_forensics_1/), [cyberengage](https://www.cyberengage.org/post/event-logging-for-removable-device-activity) y un [hilo de la lista CCE](https://lists.certified-computer-examiner.com/pipermail/cce2/2021-December/000620.html) dicen que **un 1006 con Capacity 0 se registra al desconectar** (uno, con prueba propia). **No lo cito hasta leer las páginas.**
- [Hipótesis, más fuerte que la de las 20:04 si las fuentes lo confirman: **a las 00:26:33 se desconectó la memoria y a las 00:27:42 se volvió a conectar.** Entonces `social-query.7z`, que se creó en `E:` entre las 00:27:21 y las 00:27:26, **se escribió mientras la memoria NO estaba en este equipo, en otro equipo** (las horas del fichero son las del reloj de ese otro equipo). Explicaría las tres cosas que no cuadraban: que no hubiera 7-Zip instalado (nota del 06/12 a las 20:30), que el `.7z` no pasara por C: y que no haya descarga.]
- ⚠️ **Esto corrige lo de las 20:04** («no cuadra: si la memoria se hubiera retirado a las 00:26:33, no se habría podido escribir en ella a las 00:27:21»): eso solo vale si se escribía desde este equipo. Si se escribió desde otro, cuadra.
- **Pendiente:** leer las tres fuentes en el navegador y copiar la cita literal. Si lo confirman, actualizar la conclusión de la P4 (una desconexión y reconexión más) y el punto 2 de la conclusión de la P8 («no consta con qué programa ni desde dónde» pasa a «[inferencia] se creó en otro equipo durante los 69 s en que la memoria estuvo fuera»).

### 2026-12-07 16:37 CET · P4 (y P8) · Fuente: el 1006 con Capacity 0 es una retirada

```
> Navegador: https://senturean.com/posts/19_08_03_usb_storage_forensics_1/ -> ERR_CONNECTION_TIMED_OUT (16:35)
-> Captura: capturas-originales/p4-29-senturean-caida.png (SHA-256 b24786a3…98f0d6)
> Copia de la Wayback Machine: https://web.archive.org/web/20241102053024/https://www.senturean.com/posts/19_08_03_usb_storage_forensics_1/
  (copia del 2024-11-02 05:30:24; página «USB storage forensics in Win10 #1 - Events», Senturean, publicada el 03/08/2019 según su URL)
-> Capturas: capturas-originales/p4-30-senturean-wayback-capacity-1.png (SHA-256 e62fbf16…cbd8) y p4-31-senturean-wayback-capacity-2.png (SHA-256 899b5b9e…7125)
```

Cita literal (Senturean, sección del 1006 de Partition/Diagnostic):

> «The event for insertion and removal is the same. It has the same ID and the same fields. *(There is 1 unique event for removal with the same id. Its only content is a LifetimeId.)* But you can differentiate them based on the values in the specific fields. For example, the "Capacity" field in the insertion events is going to have the size of the drive as value. On the other hand, the same field in the removal events is going to have the value of "0". Therefore, this field can be used to find out which event was generated during the insertion and which was during the removal.»

Y en «Information»: «Trigger: every connection / removal».

- **Lectura (hechos):**
  - Según esta fuente, **un 1006 con Capacity 0 es un evento de retirada.** El n.º 13 (00:26:33) tiene Capacity 0 → **la Kingston se retiró a las 00:26:33 UTC del 22/02 y se volvió a conectar a las 00:27:42 (n.º 14), 69 s después.**
  - En el log no hay ningún 1006 «solo con LifetimeId» (los 18 eventos son 6 de la Kingston y 12 del disco de la VM; nota del 06/12 a las 19:58).
- **Consecuencia para la P8 (inferencia, más fuerte que antes):** `social-query.7z` se escribió en `E:` entre las **00:27:21 y las 00:27:26**, **dentro de esos 69 s en que la memoria no estaba conectada a este equipo**. Por tanto **se creó en otro equipo**, y las fechas del fichero son las del reloj de ese equipo. Encaja con todo lo demás: no había 7-Zip instalado, el `.7z` no pasó por C:, no hay descarga, y al volver a conectarla se elige el `.7z` en un diálogo de abrir o guardar (00:28:05) y se abre la raíz de la memoria (`Mantemento (E).lnk`, 00:28:06). [Que ese diálogo fuera el de Opera es una inferencia, por el orden del MRU (nota de las 14:10). El registro no dice qué programa lo abrió.] *Corregido el 07/12 a las 18:14 CET: decía «elige el `.7z` en Opera» como un hecho.* [Qué equipo: no consta. Como el portátil es una máquina virtual de VirtualBox, el candidato obvio es el anfitrión, pero no hay ninguna fuente que lo diga.]
- **Límites:**
  - Es **una sola fuente externa**, un blog de 2019 sobre Windows 10. Rootguard y plainbit dicen de forma genérica «connect/disconnect» (nota de las 16:32). Las otras dos (cyberengage y la lista CCE) no se pudieron leer.
  - Las retiradas de las otras conexiones (después de las 20:10, las 23:39 y las 00:27:42) **no dejaron un 1006 con Capacity 0**. [Probablemente porque se quitaron con el equipo apagado o reiniciándose (arranques de las 23:45 y las 00:59), pero no lo afirmo.] Por eso la regla de la fuente no se puede comprobar aquí con otras retiradas.
  - El 1006 n.º 6 (20:10:13) tiene la capacidad entera pero 0 particiones. No es una retirada según la fuente y queda sin explicar.
  - La hora de creación del `.7z` la puso el reloj del otro equipo. Si ese reloj no estaba en hora, el «dentro de los 69 s» deja de valer. [Si el otro equipo es el anfitrión de la VM, el reloj de la VM suele sincronizarse con el suyo, así que es lo esperable, pero no está comprobado.]

### 2026-12-07 16:55 CET · P4 · Capturas del resultado en Autopsy (INF-7) y Change Time de los zips

```
> p4-33 SYSTEM › MountedDevices (16:48): \DosDevices\E: y \??\Volume{6ea50e59-…} → «_??_USB…» · SHA-256 dd342192…8f5964
> p4-34 NTUSER.DAT de Richard › …\Explorer\MountPoints2 (16:52): 4 subclaves, última escritura 2023-02-20 20:09:50 UTC · SHA-256 88b1b50a…29bcc9fa
> p4-35 MountPoints2 › {6ea50e59-…} (16:53): última escritura 2023-02-22 00:27:42 UTC · SHA-256 d67fa3df…486b7642
> p4-36 Users\Richard\Proyectos (16:54): cinco zips y sus carpetas · SHA-256 d263b436…13b88e28
> p4-32 Data Artifacts › Shell Bags (16:44): horas −1 h respecto a SBECmd/RegRipper (ver nota de las 16:07) · SHA-256 1229fc21…77063b
```

- **Lectura (hechos):** Autopsy confirma lo de RECmd (MountedDevices y MountPoints2) y lo de MFTECmd (zips). Las fechas del sistema de ficheros de Autopsy coinciden con MFTECmd; el desfase de −1 h solo aparece en Shell Bags y en «Microsoft Edge Analyzer».
- **Rareza ampliada:** la `Change Time` (`$SI`) de **los cinco zips** es **23:38:02-23:38:38 UTC**, anterior a su creación (23:40:07) y **anterior al 1006 de la Kingston (23:39:16)**. Las carpetas descomprimidas no lo tienen. [Hipótesis sin comprobar: el método de copia conservó la `Change Time` del origen, y entonces los zips se habrían escrito en el origen (¿la memoria, en otro equipo?) hacia las 23:38, un minuto antes de conectarla aquí. No lo afirmo: no sé con qué fuente si la copia del Explorador conserva ese campo.]

### 2026-12-07 17:04 CET · P6 (y P5, P8) · Capturas del resultado en Autopsy (INF-7)

```
> p6-07 Web History ordenado por Domain › edreams.es (16:57): Opera, 22/02 00:32:03 y 00:33:43 UTC · SHA-256 80467c2d…c93f56
> p6-08 Web History › vueling.com (16:57): Opera, 22/02 00:32:01-00:36:33 UTC; ScheduleSelect, PassengersInformation (00:36:23) y hotel.vueling (Booking, Las Palmas de Gran Canaria) · SHA-256 c4fd2c9f…11ca7
> p6-09 E-Mail Messages › [Gmail] › Todos (17:00): lista de los 30 mensajes · SHA-256 870de37b…bb0d35
> p6-10 Correo «Me las piro» 22/02 00:40:17 UTC (17:01): «me las piro el primero», «me han hecho una oferta de esas que no se pueden rechazar», «unas vacaciones a costa del jefe» · SHA-256 25725117…bcfa4d6a78
> p6-11 Correo «Me las piro» 22/02 14:25:57 UTC (17:03): «Acabo de ir a junto el jefe a decirle que me piraba», «voy a estar unos días desaparecido, y luego me voy de vacaciones» · SHA-256 53b53b39…65572456
```

- **Lectura:** las capturas confirman en Autopsy lo de la nota del 06/12 a las 21:12 (P6). El correo de las 14:25:57 es la fuente de INF-5: **desde esa hora Richard ya le había dicho al jefe que se iba** (afecta a cómo se lee la P5 por la tarde). El de las 00:40:17 menciona la «oferta», que enlaza con la P8.
- En las marcas se citan frases literales; los datos personales de Phy (tercero) no se analizan (INF-6).

### 2026-12-07 17:13 CET · P4 · Capturas de terminal del resultado (INF-7)

```
$ python -I -X utf8 E:\Casos\traidor\scripts\resumen_p4.py 1006|lnk|mft   (SHA-256 del script 1ededfbfec47fa27bae7b62bea2e43a1d33d96f550bd16fcd1013d00f46358c0; solo lee los CSV de EvtxECmd, LECmd/JLECmd y MFTECmd)
-> p4-37 1006 de la Kingston (17:06) · SHA-256 95cff0ff…5dfbbc06
-> p4-38 LNK y Jump Lists hacia E: (17:07) · SHA-256 98831da1…6e0c4463
-> p4-39 MFT: cinco zips, ningún .7z en C:, 7-Zip a las 17:05:28 (17:10) · SHA-256 83c25f2f…3f8600b
$ E:\windows\triaje\Kape\Modules\bin\PECmd.exe -f E:\Casos\traidor\export\Prefetch\7Z.EXE-E3EC114E.pf   (PECmd 1.5.0.0)
-> p4-40 (17:13): Run count 4, 17:05:58-17:06:55 UTC; un solo volumen (C:, 4480AD5C); ningún fichero de E: · SHA-256 c71df1e9…bf5b8ca95
```

- Con esto la P4 tiene captura de cada resultado: Autopsy (p4-01 a p4-06, p4-16 a p4-18, p4-27, p4-32 a p4-36) y herramientas de consola (p4-37 a p4-40). **INF-7 cerrado para P4 y P6.**

### 2026-12-07 17:30 CET · P4 · Opcionales: Change Time de los zips y 1006 n.º 6

**Change Time de los zips (23:38) anterior a su creación (23:40:07):**
- ¿Retrocedió el reloj? **No.** En `eventos-system-security.csv` (EvtxECmd), entre el 21/02 a las 20:00 y el 22/02 a las 01:00 UTC solo hay un cambio de hora: el 22/02 a las 00:13:51, sincronización con `time.windows.com` de +2 ms (4616, Kernel-General 1 y Time-Service 35/37).
- La creación en `$FILE_NAME` es la misma que en `$SI` (23:40:07; MFTECmd deja vacía la columna 0x30 cuando coincide). La pone el sistema al crear el fichero. Por tanto, **el `Change` de las 23:38 lo escribió a propósito el programa que copió los zips** (copiando el valor del origen), no el reloj.
- **Fuente sobre qué programas conservan ese campo al copiar: no encontrada** (búsqueda web del 07/12; un hilo de [Forensic Focus](https://www.forensicfocus.com/forums/general/entry-modified-timestamps/) plantea la misma duda sin respuesta). [Hipótesis: si fuera la copia normal del Explorador, el `Change` debería ser la hora de la copia; que sea anterior apunta a otra herramienta o método de copia. Se podría comprobar con un experimento: copiar un fichero desde una memoria NTFS con el Explorador y leer su `$SI` con MFTECmd.] Queda como **rareza sin interpretar**; no cambia la respuesta a la P4.

**1006 n.º 6 (20/02 20:10:13 UTC, 24 s después de la primera conexión):** frente al n.º 5 y al n.º 10, le faltan `Mbr`, `PartitionTable` y `Vbr0` (0 bytes), y el campo `IoctlSupport` vale `92417` en lugar de `59649`. Capacity, modelo, serie y `DiskId` son los mismos. Búsqueda web sin resultados sobre `PartitionCount 0` con capacidad. **Queda sin explicar**; no es una retirada según Senturean (la capacidad no es 0).

### 2026-12-07 17:55 CET · P5, P6 y P8 · Capturas corregidas antes de subirlas (regla del cliente y pies)

- **Pregunta:** P5, P6 y P8 (revisión de las capturas que usa el anexo de hallazgos).
- **Esperaba:** que alguna captura enseñara datos que no se pueden publicar o un pie que dijera más que las notas.
- **Qué salió de la revisión:**
  - `p8-09` enseñaba en claro la contraseña que Richard envía a Tom, en el cuerpo y en el pie. El hallazgo es que la envió, no cuál era, y el repositorio es público.
  - `p6-07`, `p6-08`, `p5-04` y `p5-05` enseñaban filas del historial ajenas a su pregunta. El pie de `p5-04` y `p5-05` incluso las nombraba. La regla del cliente prohíbe describir lo que no tiene que ver con el encargo.
  - El pie de `p8-17` hablaba de «JSON de Drive», y el de `p8-18` daba «26,1 MB = 27 386 000 B del .7z». Las dos cosas las rebajó la nota de las 15:30: es un fragmento troceado de memoria y la cifra es compatible, no exacta.

```
$ python -I scripts\marcar.py capturas-originales\<captura>.png capturas-marcadas\<captura>.png --pie "…" "x1,y1,x2,y2,#" …
-> Se marcaron otra vez desde el ORIGINAL, con las mismas marcas de antes y estos cambios:
   p8-09: contraseña tapada con gris y etiqueta «contraseña (tapada)»; el pie ya no la escribe
   p6-07, p6-08: filas ajenas a la P6 tapadas con gris y etiqueta «otras filas del historial tapadas»
   p5-04, p5-05: filas ajenas a la P5 tapadas; el pie ya no las nombra
   p8-17, p8-18: pies corregidos («fragmento … troceado» y «compatible con el .7z, no exacto»)
                 y recuadro verde del caso, que les faltaba
-> Coordenadas de las marcas anteriores sacadas de las propias capturas marcadas (píxeles rojos y verdes)
```

- **Por qué importa:** si se incluyen en el informe datos personales ajenos al encargo, el proyecto se califica con un 0. Una contraseña tampoco se publica. Los **originales no se tocan**: siguen en `E:\Casos\traidor\capturas-originales` con el mismo SHA-256 de `LEEME-hashes.txt`, así que lo tapado se puede comprobar si un juez lo pide. Las versiones marcadas anteriores quedan fuera del repositorio.
- **Siguiente:** antes de subir las capturas, repasar las demás buscando lo mismo. Además, el nombre `p5-05-web-history-vlc-amazon-streaming` todavía dice «amazon». **Hecho a las 18:34:** la marcada se renombró a `p5-05-web-history-vlc-streaming.png`; el original conserva su nombre y su hash.

### 2026-12-07 18:11 CET · Anexo · Tamaños y SHA-256 de los ficheros que ya estaban exportados

- **Pregunta:** todas (las fichas del anexo piden tamaño y hash de cada fichero).
- **Esperaba:** que los hashes ya estuvieran en las listas `SHA256SUMS` de cada exportación, aunque sin copiar a las notas.

```
$ cd E:\Casos\traidor\export ; (cd Recent ; sha256sum -c ..\Recent-SHA256SUMS.txt)   -> todo OK
$ (cd evtx ; sha256sum -c SHA256SUMS.txt) ; (cd ntfs ; sha256sum -c SHA256SUMS.txt)  -> todo OK
$ sha256sum <fichero> ; stat -c %s <fichero>     (sobre las COPIAS exportadas, no sobre la imagen)
$ python -I: busca «E:\social-query.7z» en UTF-16LE en las dos Jump Lists exportadas  -> 1 vez en cada una
```

| Fichero (copia exportada con Extract File(s)) | Tamaño | SHA-256 | Ficha |
|---|---|---|---|
| `registro\SYSTEM` | 11 272 192 B | `24c2c01337a9f6b4101ff872c619b5a3534bce4eae97a61f376a072d3c307438` | H04, H06 |
| `registro\SOFTWARE` | 72 351 744 B | `916bdc88020b29b4e3b822e4aba928b54e774832e738e06ac088406b2e9a331d` | H05 |
| `registro\usrclass\UsrClass.dat` | 3 670 016 B | `be81e217083ddda9d0b0bc156e1f0064d1d888d971829d26165d355d08bd9224` | H09 (Shellbags) |
| `evtx\Microsoft-Windows-Kernel-PnP%4Configuration.evtx` | 1 052 672 B | `5904e0e578befc645743fd5b21d2684f7adeed97e7b80673125e8aa8a77ebaf1` | H07 |
| `Recent\social-query-2.0.lnk` | 655 B | `92dbfa86028624d7095b6bdc8bb1aac5e8cda7afd5fd3cbd4cd27f8572200414` | H09 |
| `Recent\social-query-model.lnk` | 732 B | `33f003f99c4ede7a5b1250ed83d8a90893bd240875039918dae83e0790bb6258` | H09 |
| `Recent\social-query-view.lnk` | 465 B | `443c1319e2ad0e5561d16077df544360ac38d86259883ff449da702f8d891111` | H09 |
| `Recent\social-query-controller.lnk` | 793 B | `3e0a2269c621c1af74004f0a72e87399b924229dd9dd6676d73e68c05026ca80` | H09 |
| `Recent\pom.lnk` | 661 B | `4ca753819641674c3af0a8f875b91739b5f2528bcb7faf5e4de1cd6f8f82f656` | H09 |
| `Recent\Mantemento (E).lnk` | 394 B | `67b644ead1043ffcb9354cf3be86821ef864917075e4855fa570faff334f6e72` | H09 |
| `Recent\AutomaticDestinations\556353beba95157c.automaticDestinations-ms` | 3 072 B | `e47b3701870b24984352ad22124fd13e8e200c3e87a01a72195cca407cf09d51` | H09 |
| `Recent\AutomaticDestinations\5f7b5f1e01b83767.automaticDestinations-ms` | 17 920 B | `575a43d7ce9efd6273bfd699c9445efa70119bee903450ed091a634f3fad5124` | H09 |
| `Recent\E.lnk` | 129 B | `d3bd94a174ad2fa452b720b3facfc96f132b754463bf33f6b7f3e66ceb1bbedf` | H10 |
| `Prefetch\7Z.EXE-E3EC114E.pf` | 3 252 B | `c17667047f692aae31c8aeaecfe35bed57a9402bb9f39a4fe2fc16363b5b0d87` | H10 |
| `Prefetch\VLC-3.0.18-WIN64.EXE-5EF154D8.pf` | 25 581 B | `a0e7a8a0866a83bfddef0dd2cde902cd05a09b25592630a87b1a6108bfe7de35` | H14 |
| `Prefetch\VLC.EXE-A11F73EE.pf` | 15 399 B | `155c609628a89d7559108f0521a6f858d077cd5b184d3b2df4b7b344d8fc3894` | H14 |
| `imap.gmail.com\[Gmail].sbd\Todos` | 721 317 B | `042decdb9493260d8c95dd03e0262293097f62dfd255fbfe320dedaa162f6925` | H16 |
| `autopsy\…\Export\opera\Cache_Data\data_1` | 10 231 808 B | `6238e09d00237635b87762454c3bc0c09f4c15adb42c50719f16d3b2d661c517` | H20 |

- **Por qué importa:** la rúbrica pide tamaño y hash de cada fichero de las fichas. *Extract File(s)* copia el contenido lógico del fichero, así que el hash de la copia es el del fichero en la imagen. El tamaño de `Todos` (721 317 B) coincide con el que da la `$MFT`, y eso confirma que la copia está completa.
- **Lo que queda sin hash** porque no se exportó: `7z2201-x64.exe`, `pagefile.sys`, la sesión de Opera, el historial de Opera, `places.sqlite`, `formhistory.sqlite`, el historial de Edge, `SRUDB.dat` y los cinco zips. Se sacan en la pasada de Autopsy › File Metadata, después de las baterías.
- **Límite de reproducibilidad:** el lector de la caché de Chromium del 07/12 (nota de las 15:30) se ejecutó con Python directamente y **no se guardó como script**, así que no tiene SHA-256. Hay que guardarlo como `scripts\leer_cache_chromium.py` o declararlo así en el anexo. *[Superado el 07/12 a las 19:01: el lector se reescribió como script y reproduce el resultado; ver la nota de esa hora.]*
- **Siguiente:** la pasada de Autopsy con la lista de las faltas del anexo.

### 2026-12-07 18:16 CET · P4 y P8 · Revisión de las notas: contradicciones entre entradas y la coincidencia en `$MFT`

- **Pregunta:** P4, P5, P7 y P8. Revisión de coherencia de las notas para el anexo, con la lista que dio la revisión del borrador.
- **Qué se hizo:**
  - **Orden:** las entradas del 07/12 de 15:45 a 17:30 (P4) estaban antes de las del 06/12 a las 22:05 y 22:55 y de las del 07/12 a las 14:10 y 15:30. El bloque se movió entero, sin cambiar su texto, detrás de la de las 15:30. Comprobado con un script: las 61 entradas quedan en orden de fecha y hora.
  - **Avisos de «superado»**, sin borrar lo escrito (los errores se quedan, como pide el enunciado), en las entradas del 06/12 de las 20:04 (1006 con Capacity 0), las 20:30 (hipótesis de la descarga desde Drive) y las 22:55 («a cambio de dinero»). La de las 19:40 ya lo tenía.
  - **Correcciones con fecha** en la P7 (lectura de las 21:00: cinco inicios de sesión, no cuatro), en la P5 (hqq.to: cuatro entradas, no tres), en las Shellbags (tabla de las 15:49 incompleta) y en la nota de las 16:37 («eligió el `.7z` en Opera» pasa a inferencia).
  - **`$MFT` en la búsqueda de `p8-17`:**

```
$ python -I (busca «social-query.7z» en ASCII y UTF-16LE en export\ntfs\$MFT y lee el registro de cada aparición)
-> 1 registro: n.º 127100, en uso · $FILE_NAME «social-query.lnk» (y SO29CF~1.LNK), carpeta padre 101084
   = .\Users\Richard\AppData\Roaming\Microsoft\Windows\Recent (mft.csv) · $DATA residente
```

- **Lectura (hecho):** la coincidencia de «social-query.7z» dentro de la `$MFT` es el **contenido del acceso directo `social-query.lnk`** (247 B). Al ser tan pequeño, NTFS lo guarda dentro del propio registro de la `$MFT`. **No es un `.7z` en C:**. Se mantiene lo de la nota del 06/12 a las 20:30.
- **Límite:** la coincidencia en `$Unalloc` (`Unalloc_924604_96587776_27201404928`) tiene la misma vista previa que la de `NTUSER.DAT` («iWindowPosDX iWindowPosDY social-query.7z…»). [Inferencia: son restos de datos del registro en espacio sin asignar.] Sin la imagen no se puede ver más. Queda declarado y no cambia ninguna respuesta.

### 2026-12-07 18:42 CET · Capturas · Revisión completa antes de publicar (terceros, anuncios y pies)

- **Pregunta:** todas (las capturas van a un repositorio público y prueban los hallazgos del anexo).
- **Qué se hizo:** se revisaron una por una las 109 capturas marcadas (102 más las 7 corregidas a las 17:55), buscando cinco cosas: vida privada ajena al encargo, credenciales, datos de terceros, pies que dicen más de lo probado y capturas de Autopsy sin el caso visible. Todo lo que se corrigió se volvió a marcar desde el **original**, con `marcar.py` y las mismas marcas que tenía. Las versiones anteriores se guardaron fuera del repositorio y cada resultado se comprobó a la vista o comparándolo píxel a píxel con la anterior.
- **Datos de un tercero («Phy») tapados:** `p6-10` y `p6-11` (dirección en la tabla y en la cabecera, saludo y frases personales; se dejan los párrafos del encargo) y `p8-05` (dirección y vista previa de dos filas; pie y etiqueta reescritos). En el texto de estas notas, la dirección se enmascaró (`phy…@gmail.com`) y se quitaron las cifras del sueldo de Richard, que no hacen falta para la P8.
- **Anuncios tapados:** `p5-06`, tres filas de redirecciones a marcas comerciales. Su pie decía «3 veces» y ahora dice 4, con las cuatro horas.
- **Pies o etiquetas rebajados a lo que se ve:**
  - `p4-02`: «única memoria registrada en USBSTOR».
  - `p8-06b`: cita literal en lugar de «a cambio de dinero».
  - `p8-10`: «cuando reciba el dinero (condición)».
  - `p8-19`: «en el mismo fragmento… trozos del tipo».
  - `p4-18` y `p4-22`: el alcance de la búsqueda.
  - `evtxecmd-02` y `autopsy-35`: dicen qué registros se miraron.
  - `p4-39`: «con entrada en la MFT».
  - `p8-11`: «abrir o guardar».
  - `p4-06`: se quitó un «Pendiente» que ya estaba resuelto.
  - En seis de ellas se añadió el recuadro verde del caso, que faltaba.
- **Se deja como está (decisión):** Ubuntu (WSL), PulseAudio y VcXsrv aparecen en 8 capturas. Son herramientas de desarrollo instaladas en el portátil de trabajo de un desarrollador, no vida privada. Las capturas de diálogos de Autopsy (asistentes, *Save*, *Options*) no muestran el nombre del caso en la barra de título; son capturas del método, no de los hallazgos.
- **Siguiente:** PR con estas notas y las capturas marcadas.

### 2026-12-07 19:01 CET · P8 (H20) · El lector de la caché de Opera, guardado como script y reproducido

- **Pregunta:** P8, hallazgo H20 (reproducibilidad).
- **Problema:** el lector de la caché que se usó a las 15:30 se lanzó con Python directamente y no se guardó, así que el resultado de H20 no se podía repetir con una herramienta identificada.
- **Qué hice:** reescribí el lector como `E:\Casos\traidor\scripts\leer_cache_chromium.py`, siguiendo el formato *blockfile* de Chromium (`net/disk_cache/blockfile/disk_format.h`). Lo ejecuté sobre la **copia exportada** de `Cache_Data`, no sobre la imagen, mientras corrían las baterías de Canario.

```
$ cd E:\Casos\traidor
$ python -I -P scripts\leer_cache_chromium.py autopsy\AFI-EduardoMoreno-P03\Export\opera\Cache_Data --buscar 1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0 --volcar salidas\opera-cache-drive --vista 300 > salidas\opera-cache-drive\salida-leer-cache.txt
```

- **Versión 1.0 (19:00:43):** falló con `KeyError: 7`. Al recorrer todos los bloques de `data_1` también lee bloques libres o con restos, cuyas direcciones no son válidas. **Versión 1.1:** una dirección de tipo desconocido o un fichero que falta se informan y se sigue. Es la versión que se conserva.
- **Entrada** (SHA-256 de `data_1` = `6238e09d…c517`, el mismo de `export\opera-Cache_Data-SHA256SUMS.txt`):
  - `data_1`, bloque 32466 (desplazamiento 8 319 488). Es la única entrada con el id en la clave.
  - Clave: `1/0/_dk_https://google.com https://google.com https://blobcomments-pa.clients6.google.com/v1/metadata?docId=1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0&…`
  - Creación: **2023-02-22 14:00:45.237347 UTC** (valor bruto 13321548045237347) · Estado NORMAL.
  - Stream 0 (cabeceras): 10 220 B en `data_3` · Stream 1 (cuerpo): 1 394 B en `data_2`.
  - Cabeceras: `HTTP/1.1 200`, `content-type:application/json`, `content-encoding:gzip`, `date:Wed, 22 Feb 2023 14:00:45 GMT`.
  - Cuerpo descomprimido: 3 734 B. Identifica al usuario «proba1 seguridade», `proba1.seguridade@gmail.com`, id de Google 1139925180…(enmascarado).
- **Comprobación:** coincide en todo con lo anotado a las 15:30 (tabla de hallazgos de la P8, fila «Caché de Opera»).
- **Dato nuevo:** la cabecera `date` la pone el **servidor de Google**, no el reloj del equipo de Richard, y marca el mismo segundo (14:00:45 UTC) que la hora de creación de la entrada. Dos relojes independientes coinciden.
- **Ficheros (SHA-256):**

| Fichero | SHA-256 |
|---|---|
| `scripts\leer_cache_chromium.py` (v1.1) | `b636a0c8c400bc2f5269448ae37f3d1a9b7ab1ec8de7fe3fd58dbc06478ebcbc` |
| `salidas\opera-cache-drive\salida-leer-cache.txt` | `60bc5c0bc33701e58ca4d5935d4fac7de89d6b7a83853f2856d81654b053e01d` |
| `salidas\opera-cache-drive\entrada-32466-cuerpo.bin` (cuerpo descomprimido) | `579f2c338ce9aa383c9db4adf168c6827ce117cf12f0c5b4d03bcb6065e0655a` |

- **Límite (declarado):** el script es una **reescritura** del 07/12 a las 19:00, no el código exacto de las 15:30, que no se conservó. Lo que se puede afirmar es que una herramienta identificada y con hash reproduce el mismo resultado sobre la misma copia con hash.
- **Además:** `cajas.py` (recuadros de las capturas) se copió del directorio temporal a `scripts\` a las 18:59. Tiene el mismo SHA-256 que el original, `177ff445…a03a`.
- **Siguiente:** cerrar el `[FALTA]` de la ficha H20 en el anexo.

### 2026-12-07 21:23 CET · P8 (H21) · Las claves ComDlg32, también en Autopsy

- **Por qué:** Autopsy terminó los módulos pendientes. H21 solo tenía capturas de RECmd en consola, sin el caso visible, y el enunciado no da por buena una prueba sin captura comprobable.
- **Acción:** `Data Sources › … › vol_vol3 › Users › Richard › NTUSER.DAT`, pestaña **Application**, `ROOT › Software › Microsoft › Windows › CurrentVersion › Explorer › ComDlg32`.
- **Resultado:**
  - `OpenSavePidlMRU\7z`, valor `0` (REG_BIN): en la columna ASCII se leen `/E:\` (fila 0x0), `social-query.7z` (filas 0x60-0x70) y, de nuevo, `s.o.c.i.a.l.-.q.u.e.r.y...7.z` en UTF-16 (filas 0xa0-0xb0). Es el único valor de la clave, aparte de `MRUListEx`. Captura: `p8-20`.
  - `LastVisitedPidlMRU`, valor `2`: `o.p.e.r.a...e.x.e` y `/E:\` (filas 0x0-0x20). Captura: `p8-21`.
- **Comprobación:** coincide con RECmd (nota de H21; `p8-11` y `p8-12b`).
- **Límite:** el visor de registro de Autopsy **no muestra la última escritura** de la clave (00:28:05 y 17:05:58 UTC) **ni el orden** de `MRUListEx`. Esos dos datos siguen dependiendo de RECmd, así que las capturas de consola se mantienen.
- **Desviación (corregida):** al marcar `p8-20`, el recuadro de `E:\` quedó primero sobre `U...` y no sobre `/E:\`. En `p8-21`, dos recuadros se pisaban. Las dos se volvieron a marcar desde el original.

| Captura | SHA-256 del original | SHA-256 de la marcada |
|---|---|---|
| p8-20-autopsy-opensavepidlmru-7z | `2200e7c8c959c7891caae99c29237dc7aca0022455bd8217ff57e8195ceb1967` | `22041a6391a2853bac69154f2ddfc7a8e474ccf3737f77877c6d857665a1445a` |
| p8-21-autopsy-lastvisitedpidlmru-opera | `7b841f8df4e8632303831d3cdff9ee917285af622ba9f909c964507ac74ec078` | `ab706775b118158389bd9fd778590620e63c62be5ad4f18bb063707b64fc7356` |

- **Siguiente:** las capturas de la segunda fuente de H21: las filas del historial de Opera de 00:24 a 00:25 UTC y la fila de SRUM de las 00:47.

### 2026-12-07 21:27 CET · P8 (H21) · El resto de LastVisitedPidlMRU y el historial de Drive, en Autopsy

- **Acción:** mismo visor que en la entrada anterior: los valores `MRUListEx`, `0`, `1` y `3` de `LastVisitedPidlMRU`. Además, `Data Artifacts › Web History`, ordenado por Date Accessed, en el 22/02 a las 00:24.
- **Resultado:**
  - `MRUListEx` = `03 00 00 00 02 00 00 00 01 00 00 00 00 00 00 00 FF FF FF FF`, es decir, el orden de uso **3, 2, 1, 0** (`FF FF FF FF` es el final). Es el mismo orden que dio RECmd: OpenWith, opera, thunderbird, eclipse. **Corrijo la entrada anterior:** el orden **sí** se ve en Autopsy. Lo que solo da RECmd es la última escritura.
  - Valor 0: `eclipse.exe` → `PROYEC~1` › `REVERB~1` (`Proyectos\reverb-master`).
  - Valor 1: `thunderbird.exe` → `E:\` › `social-query-2.0` › `social-query-2.0`… (la ruta sigue por debajo de lo que se ve en pantalla; completa en RECmd: `…\social-query-view`).
  - Valor 3: `OpenWith.exe` → `C:\` › `PROGRA~1` › `7-Zip`.
  - Web History (Opera, UTC): «google drive - Buscar con Google» a las 00:24:08 (2 filas), «Google Drive: inicio de sesión» de 00:24:24 a 00:24:46 (4 filas), «Google Drive» de 00:24:59 a 00:25:00 (9 filas). Justo encima, a las 00:30:01 y 00:30:12, aparecen las búsquedas «bitcoin wallet» y «bitcoin wallet btc direct» (P8; se dejan visibles).
- **Observación (sin interpretar todavía):** Thunderbird recordaba como última carpeta una de `E:\social-query-2.0`. Encaja con el envío de los `pom.xml` desde la memoria a las 00:06:44 (H18), pero esta clave no dice qué fichero se eligió ni cuándo.
- **Privacidad:** en `p8-26` se taparon en gris las filas anteriores a las 00:24:08 (YouTube, Thunderbird, Sport y publicidad), por ser ajenas a H21.
- **Desviación (corregida):** en `p8-23` y `p8-24`, los recuadros cortaban `.exe` o se pisaban. Se volvieron a marcar desde el original.

| Captura | SHA-256 del original | SHA-256 de la marcada |
|---|---|---|
| p8-22-autopsy-lastvisitedpidlmru-mrulistex | `2c6f37b1a4b4842fb5e54f1ca843981f78df8091dcab23e5ecd00b81d27fc7d2` | `9d7552aa5e94be85c726db46e615ee6ecd7eb1d9646f6d19f418d0dce1ec9687` |
| p8-23-autopsy-lastvisitedpidlmru-eclipse | `822b2f1b1c48da523cc32cfc0d16774746aecff9ad80178320ba5aec1893b0a2` | `4ffd8832c0216d3527c2826309675b19a5eabfe72e00b76b797bcb91191ece25` |
| p8-24-autopsy-lastvisitedpidlmru-thunderbird | `88ff7ad2f71c8c5c47291d720bf0d3f59f42830a34691d1c94fb1e1ef30708df` | `75889fcfa106c5898e79422b7fcfe23bfcb02677f640b23b8b5590105404f38a` |
| p8-25-autopsy-lastvisitedpidlmru-openwith | `054c91b99f5068fa55b1555bf15257ebeb69fb150550d0d9d934a7ae460d466f` | `c99ebe653a6ff777cf25a8868dc26a30f507d0aa50d30e6b19372a9078819865` |
| p8-26-autopsy-web-history-drive-0024 | `66c0e3f48a9d3e4882cefaf0b9eaf8e567e6134ea49b3824c6f91b08548bee88` | `d257b9e3cb437cc94316808a199599b489dbca7eed228a04342a495c4850ced0` |

- **Siguiente:** la fila de SRUM de Opera de las 00:47 UTC (H21) y las de H12 y H13.

### 2026-12-07 21:38 CET · P5 y P8 (H12, H13, H21) · SRUM de Opera, en Autopsy

- **Acción:** `Data Artifacts › Run Programs`, ordenado por Program Name. Las filas de SRUM llevan la ruta en minúsculas (`\users\richard\appdata\local\programs\opera\opera.exe`), no `OPERA.EXE`, que es el Prefetch. Se estrecharon columnas hasta que se vieran Bytes Sent y Bytes Received.
- **Resultado (Network Usage, UTC, final del intervalo):** coincide fila a fila con `Export\run-programs.csv` (06/12):
  - martes 21/02: 14:10 → 318 936 623 B recibidos · 15:12 → 399 473 090 · 16:12 → 399 836 394 · 17:14 → 427 416 103 · 18:14 → 284 189 375;
  - miércoles 22/02: 00:47 → **55 542 271 B enviados** y 158 882 959 recibidos;
  - miércoles 22/02: 14:55 → 85 445 673 · 15:55 → 240 544 415 · 16:57 → 194 919 672 · 17:57 → 56 293 056.
- **Corrección de redondeo** (las cifras se quedan a la vista en la tabla de la P5): el intervalo de las 15:12 del martes son **399** MB, no 400, y el de las 15:55 del miércoles son **241** MB, no 240 (MB decimales, redondeados a la unidad). No cambia ninguna conclusión. Corregido en el anexo.
- **Ruta de `SRUDB.dat`:** `C:\Windows\System32\sru\SRUDB.dat`, entrada 98756 de la `$MFT`, 5 111 808 B (`salidas\mftecmd\mft.csv`).
- **Privacidad:** se taparon en gris las filas de otros programas (`p5-09`) y las de `opera_autoupdate` (`p5-10`).

| Captura | SHA-256 del original | SHA-256 de la marcada |
|---|---|---|
| p5-09-autopsy-srum-opera-martes-y-0047 | `a2f0764509ab38c354fc7ed3ab7672d0e34afb3d3c61172c43b691e0ebeb6d69` | `be6dce012ada1f0872a5957b0ac84174bcc6722fd6391c3659a91a86cecc0da9` |
| p5-10-autopsy-srum-opera-miercoles | `19132fb367cdca7ca52057372214758f12bf54879c311575d3dbfe8472247cf4` | `f30ad80b0413059b846313e8729299a7dccdf277ee01aa43fb4d824b25a40172` |

- **Siguiente:** las fechas MACB y los tamaños que faltan en el anexo, desde `mft.csv`, sin Autopsy; después, la exportación de los ficheros que no tienen hash.

### 2026-12-07 21:43 CET · Anexo · MACB, tamaños y hashes que faltaban, sin pasar por File Metadata

- **Por qué:** al anexo le faltaban las MACB, el tamaño y el hash de unos 25 ficheros. Sacarlos uno a uno de Autopsy › File Metadata eran unos 25 pasos de clic, y para los hashes había que exportar los ficheros.
- **MACB y tamaños:** se toman de la salida de MFTECmd que ya teníamos (`salidas\mftecmd\mft.csv`), del `$SI` (0x10), filtrando por nombre y ruta. Resultado en `salidas\extraer-mft\macb.txt`.
- **Hashes: script nuevo** `scripts\extraer_mft.py`. Lee, en solo lectura, la copia de trabajo (partición NTFS en el LBA 104448 = `C:`, vol3 de Autopsy). Con el número de entrada de la `$MFT` lee el registro (con fixups), sigue los runs del `$DATA` y calcula el MD5 y el SHA-256.
  ```
  $ python -I -P scripts\extraer_mft.py trabajo\traidor-trabajo-eduardo.img 104448 <entradas…> > salidas\extraer-mft\hashes.txt
  ```
- **Desviación (encontrada y corregida antes de usar ningún resultado):** la v1.0 dio para `data_1` el SHA-256 `97ee5252…` en lugar de `6238e09d…`, que es el de la copia exportada. Comparé las dos copias bloque a bloque: solo diferían los últimos 32 KiB, que Autopsy da en ceros y el script leía del disco. Es el **tamaño inicializado** de NTFS (*valid data length*): lo que queda entre el tamaño inicializado y el real se lee como ceros. La v1.1 lo aplica. Los hashes de la v1.0 de `SRUDB.dat`, del `History` de Opera, del de Edge y de `places.sqlite` eran erróneos por esto, y **no se usan**.
- **Validación de la v1.1 contra 7 hashes conocidos:** coinciden `data_1` (`6238e09d…`, el caso del tamaño inicializado), `$MFT` (`b1bfdc52…`, 425 MB y fragmentada), `social-query-2.0.lnk` (`92dbfa86…`), `VLC-3.0.18-WIN64.EXE-5EF154D8.pf` (`a0e7a8a0…`) y los mbox `INBOX`, `Todos` y `Enviados` (los tres de `export\imap-SHA256SUMS.txt`).
- **Comprobaciones de paso:**
  - **Perfil de Firefox:** hay dos `places.sqlite`, el de Windows (`mt13hmmn.default-release`, entrada 119984) y otro dentro de Ubuntu/WSL (104921). Consulta a `moz_places` sobre las dos copias, abiertas como inmutables: hqq.to solo está en el de Windows (1 de 53 URL; 0 de 17 en el otro).
  - **Clave BAM:** `ControlSet001\Services\bam\State\UserSettings\S-1-5-21-1553725313-1940681398-2383738127-1001`, con última escritura 2023-02-22 21:56:40 UTC (RECmd 2.0.0.0, `--kn` sobre `export\registro\SYSTEM`). Contiene `vlc-3.0.18-win64.exe` y `VideoLAN\VLC\vlc.exe`.
- **Dato nuevo (sin interpretar):** `pom.lnk` y `social-query-view.lnk` (creados a las 00:05:50 y 00:06:37) tienen M, A y C a las **17:06:40 UTC**, en plena actividad de 7-Zip (17:04-17:06), cuando la Kingston ya no estaba conectada. Lo anoto en H09. [Hipótesis por comprobar: Windows actualizó esos accesos directos al intentar resolver sus destinos; no lo he verificado.]
- **Resultado:** el anexo pasa de 40 marcas `[FALTA` a 10 (recuento con `grep -o`). Los que quedan son capturas, decisiones del grupo o la P2.

| Fichero | SHA-256 |
|---|---|
| `scripts\extraer_mft.py` (v1.1) | `7e30317ec3bbf362d43a5b1f9ba93080022ce54fd28c476e490f5fd974e59c9e` |
| `salidas\extraer-mft\hashes.txt` | `7c59e9790b9fee67eb7895ac136552b3b159d0726715f23523f9293a5dc769a9` |
| `salidas\extraer-mft\macb.txt` | `0260e0fb76d997ee61903b8433c928eefc0b6803295e0527cf44e93fde9b13e6` |

### 2026-12-07 21:50 CET · P8 (H20) · Capturas de la caché marcadas, y dos confirmaciones del script

- **Qué:** `p8-14`, `p8-15` y `p8-16` se citaban en el anexo, pero nunca se habían marcado ni copiado a `capturas-marcadas`. Se marcan desde los originales de la custodia. Los SHA-256 de los originales coinciden con los de la tabla de las 15:30 (`13988b5e…`, `02d51371…`, `3eea6bd3…`).
- **Confirmación 1:** en `p8-15`, Autopsy da para `data_1` el MD5 `4a6965bd048e6e97d65d6e77f4567a94`, el mismo que calcula `extraer_mft.py` v1.1. Es una tercera herramienta, independiente.
- **Confirmación 2:** en `p8-16`, `istat` da `size: 10231808 init_size: 10199040`. La diferencia son **32 768 B**, exactamente los 32 KiB finales que hacían fallar la v1.0. El diagnóstico de la nota de las 21:43 queda confirmado por Sleuth Kit.
- **Marcado:** en `p8-15`, la etiqueta de la ruta tapaba el tipo y el MIME. Se volvió a marcar con la etiqueta a la derecha.

| Captura | SHA-256 de la marcada |
|---|---|
| p8-14-autopsy-keyword-id-drive | `0a406c61fe0f373080f0945e194ffc0033ef0f2f6b4703633d11bc8d5a70ae1a` |
| p8-15-autopsy-data1-metadata | `a78aea77db964aedc2b1c2c2cc18ebbe2c24a3998f0dec23e6590b73029df8f9` |
| p8-16-autopsy-data1-istat | `09d59bac280f242269820d08aba2a887b986698b4e487cef376e35be32f1c07f` |

### 2026-12-07 21:49 CET · Custodia (H01) · Data Source Integrity con el caso visible

- **Por qué:** en el anexo (H01), la única captura de Autopsy de la verificación de integridad (`autopsy-28`) era la ventana de detalle, sin el nombre del caso. `autopsy-24` sí muestra el caso, pero el hash sale cortado.
- **Acción:** `Analysis Results › Verification Failure (1)` › fila `traidor-trabajo-eduardo.img` › pestaña **Analysis Results** del panel de detalle. Captura a las 21:49:17 CET (`Screenshots\2026-12-07 21_49_17.png`), copiada como `capturas-originales\autopsy-40-integrity-caso-visible.png` (desde otra sesión de trabajo) y anotada en `LEEME-hashes.txt`.
- **Resultado:** se ven los tres pares calculado/guardado: MD5 `dfdfba22…74288`, SHA-1 `f476a810…7f7d3c`, SHA-256 `66d6ee7a…20d9b`. Cada calculado, en minúsculas, es igual a su guardado, en mayúsculas. Coincide con la nota del 05/12: la causa del «failed» es la comparación con `equals` del módulo.
- **Custodia (corregido a las 21:55):** comprobando `LEEME-hashes.txt` vi que **los nueve originales de hoy** (`p8-20` a `p8-26`, `p5-09` y `p5-10`) no estaban en ese registro, aunque sus hashes sí están en estas notas. Los añadí, calculados de nuevo sobre los ficheros. Los nueve coinciden con los de las tablas de las 21:23, 21:27 y 21:38.

| Captura | SHA-256 del original | SHA-256 de la marcada |
|---|---|---|
| autopsy-40-integrity-caso-visible | `daa5509c86c369d2b6f952d93ca039b89cb32d1a6617d06eebd9e69dbea3b0aa` | `0f175bb81ac5fc5fd0e18f3374580280eb69cdf9f2adf1084a8a4a6c5661a3df` |

### 2026-12-07 22:06 CET · P7 (H17) · El valor Run completo, en Autopsy

> *Corrección del 07/12 a las 22:17 CET: el título decía «H16»; la ficha de la clave Run es la H17. H16 es la de los correos de la P6.*

- **Por qué:** en `p7-02` el valor `Run\Opera Stable` sale cortado («…\Programs\Opera…»), y el dato completo solo estaba en RECmd.
- **Intento 1 (sin resultado):** visor de registro, `NTUSER.DAT › Application › …\CurrentVersion\Run`, estrechando Name y ensanchando Value. Sigue cortando en `Opera...` aunque la columna tiene sitio: **el visor recorta los valores largos**, no es cuestión de ancho. Esas dos capturas (22:04:08 y 22:04:47) no se guardan como prueba: no aportan nada sobre `p7-02`.
- **Intento 2:** Keyword Search «launcher.exe» (Exact Match): 137 resultados. En `NTUSER.DAT` de Richard › Text (página 6 de 11) se lee `C:\Users\Richard\AppData\Local\Programs\Opera\launcher.exe` sin comillas ni parámetros, seguido de `Opera Stable`. Es el mismo dato que da RECmd (`Data: C:\Users\Richard\AppData\Local\Programs\Opera\launcher.exe`, `salidas\recmd\ntuser-run.txt`).
- **Límite:** la vista Text son cadenas sueltas del fichero de registro. Que esa cadena sea el dato de `Run\Opera Stable` lo dice RECmd; la captura prueba que la cadena entera está en el `NTUSER.DAT` de Richard.
- **Diferencia sin resolver:** RECmd da `launcher.exe`; el texto resaltado de Autopsy, `Launcher.exe`. No sé si es el texto original o el resaltado. No cambia nada, porque las rutas de Windows no distinguen mayúsculas.
- **Desviaciones (corregidas):**
  - La guardé primero como `p7-03-…`, pero ya existía una `p7-03-ntuser-exportado.png`. No se pisó nada, porque el nombre completo era distinto. La renombré a `p7-06` en las tres copias y en `LEEME-hashes.txt`.
  - El primer pie decía «launcher.exe» como si se leyera así en la captura. Se rehízo.
- **Otras capturas recibidas:** `22_06_19` y `22_06_31` (la misma vista, otras coincidencias) no se guardan. `21_36_34` es el original de `p5-10`, que ya está en la custodia.

| Captura | SHA-256 del original | SHA-256 de la marcada |
|---|---|---|
| p7-06-autopsy-ntuser-text-launcher | `12d9a371497780b09b9cd25c8285b91b2a4cb0c7c76ccea5f9076df9fd088d0a` | `b66ef8a164b7e1e9515b76ebd184bc0cbb690f95c3c7e98720ed881506ca729b` |

### 2026-12-07 22:10 CET · P3 (H04) · La clave ComputerName, en Autopsy

- **Acción:** `vol_vol3 › Windows › System32 › config › SYSTEM`, pestaña Application, `…\Control\ComputerName\ComputerName`.
- **Resultado:** valores `(Default)` = `mnmsrvc` y **`ComputerName` = `LADRONERA`**. La clave se modificó por última vez el **2023-02-22 a las 13:53:33 UTC**, que encaja con el cambio de nombre de las 13:53 (H04). El control set (`ControlSet001`) queda fuera de la vista en la captura; lo da RECmd (`salidas\recmd\computername.txt`, `Key path: ControlSet001\Control\ComputerName\ComputerName`).
- **Marcado:** el primer pie daba `ControlSet001` como si se viera; se rehízo diciendo de dónde sale.

| Captura | SHA-256 del original | SHA-256 de la marcada |
|---|---|---|
| p3-04-autopsy-system-computername | `98cbab37d128d857144238f07980c33b4e2bda3e1bdf388d6ec7cbf4483123c3` | `852fc3a9efb97dba10c8c216b901fe1329ad1885caf02184def2e86533ceca7f` |

### 2026-12-07 22:15 CET · P6 (H15) · La URL completa de eDreams, en Autopsy

- **Por qué:** en `p6-07` la URL de eDreams sale cortada, así que los aeropuertos y las fechas no se veían en ninguna captura.
- **Acción:** `Data Artifacts › Web History`, ordenado por Date Accessed. La fila está en la posición 235 de 496, según `Export\web-history.csv`. Se selecciona y se abre la pestaña Data Artifacts del panel de detalle, que había quedado aplastado y hubo que arrastrar hacia arriba.
- **Resultado:** visita del **22/02/2023 a las 00:33:43 UTC**, título «Ofertas de viajes, y vacaciones: reserva con la agencia online eDreams», URL `https://www.edreams.es/travel/#results/type=R;from=VGO;to=LPA;dep=2023-03-11;ret=2023-03-18;adults=1;children=0;infants=0;buyPath=HOTTEST_DEALS;internalSearch=true`. Es una búsqueda de ida y vuelta de Vigo a Las Palmas, del 11 al 18/03, para 1 adulto. En Source › File, Autopsy da `…/Users/Richard/AppData/Roaming/Opera Software/Opera Stable/History`, la misma ruta que se tomó de la `$MFT` a las 21:43 para H12.
- **Límite:** es una página de resultados de búsqueda; no prueba la compra (H15 ya lo dice).
- **Privacidad:** las filas que asoman en la tabla son de Vueling y de eDreams, todas de la P6. No hay nada que tapar.

| Captura | SHA-256 del original | SHA-256 de la marcada |
|---|---|---|
| p6-12-autopsy-web-history-edreams-url | `ea9e2b393eead593dd90a920df9fdcf6387d5663ddad74c31af632522b72a042` | `d2ec0c4908533006ade8879a4169e251b2cabea07fcc6e4db0656a0ecb1bf2e6` |

### 2026-12-07 22:17 CET · P4 (H07 y H09) · Eventos Kernel-PnP de la Kingston en consola, y límite de los LNK

- **H07, Kernel-PnP:** Autopsy no muestra el contenido de `Microsoft-Windows-Kernel-PnP%4Configuration.evtx`. Igual que con los 1006 (`p4-37`), se saca una captura de consola de la salida de EvtxECmd que ya existía (`salidas\evtxecmd\kernel-pnp-configuration.csv`, SHA-256 `1037b5ea…dbd1`):
  ```
  PS> Import-Csv E:\Casos\traidor\salidas\evtxecmd\kernel-pnp-configuration.csv | Where-Object { $_.Payload -match '002618525C8EF0B0E87D2853' } | Select-Object EventRecordId, TimeCreated, EventId, PayloadData1, @{n='Dispositivo';e={[regex]::Match($_.Payload,'USB[^"]*002618525C8EF0B0E87D2853[^"]*').Value}} | Format-Table -AutoSize -Wrap
  -> 6 filas, registros 120 a 125, 2023-02-20 20:09:49.93 a .98 UTC:
     400 USB\VID_0951&PID_1666\002618525C8EF0B0E87D2853 · 410 USBSTOR · 400 y 410 del disco (USBSTOR\Disk&Ven_Kingston&Prod_DataTraveler_3.0…) · 400 y 410 del volumen
  ```
  Coincide con la primera conexión de H06 y H07. Antes lo comprobé con Python sobre el mismo CSV. Ejecutar PowerShell desde la sesión de Claude se denegó (clasificador de permisos), así que el usuario lanzó el comando en su consola y salió a la primera.
- **Marcado (desviación corregida):** primero puse recuadros con texto vacío y prefijo, que dejan marcas sueltas (nota del 06/12), y las etiquetas tapaban datos. Se rehízo con recuadros sin etiqueta; el pie explica lo marcado.
- **H09, LNK y Jump Lists (decisión):** las fechas del destino (creación del `.7z`, 00:27:21) y su tamaño son FILETIME y enteros binarios dentro del `.lnk` y de la Jump List. No se ha encontrado ninguna vista de Autopsy que los decodifique: Recent Documents (`p4-06`) da la ruta y la etiqueta. Se declara en la ficha como límite. Hay dos herramientas (LECmd y JLECmd) sobre copias con hash, más la captura de consola `p4-38`.
- **Anexo:** quedan 3 `[FALTA]`: la P2 (L70), Mohammed (L11) y el horario de la P5 (L214), estos dos del grupo.

| Captura | SHA-256 del original | SHA-256 de la marcada |
|---|---|---|
| p4-41-terminal-kernel-pnp-kingston | `8eb41c05a2b6e06af4ecdf4a3a3bf33b0d301148475920b9b2ce4bfc956081d0` | `27e8d33d214986ce58ae94eb6c5d3d662d174764e38e3511195e41f43b982170` |

### 2026-12-07 22:21 CET · P2 (opcional) · De qué ficheros es dueño el SID …-1032

- **Pregunta:** queda la hipótesis pendiente de la nota de P2 (L798): «Autopsy crea una cuenta por cada SID propietario de ficheros; averiguar qué ficheros son; si fueran documentos de InnovaTech, importaría para P8».
- **Método:** cada fichero NTFS guarda en su `$SI` un `SecurityId` (columna `SecurityId` de `mft.csv`). `$Secure:$SDS` (entrada 9) relaciona cada `SecurityId` con su descriptor de seguridad, que incluye el SID propietario.
  - `extraer_mft.py` **v1.2** añade `--flujo NOMBRE` (leer un `$DATA` con nombre) y el seguimiento de `$ATTRIBUTE_LIST`. Hacía falta porque `$Secure` tiene la lista: la v1.1 lo rechazaba («no admitido») en vez de dar un resultado malo.
  - **Revalidación de la v1.2:** `data_1`, `$MFT` y `VLC-3.0.18-…pf` siguen dando sus hashes conocidos. En `$SDS`, el SecurityId **1843** da `S-1-5-21-1553725313-1940681398-2383738127-1001`, el mismo que muestra `istat` para `data_1` (`p8-16`).
  - Script nuevo `sds_propietarios.py`: recorre `$SDS` (2 200 SecurityId distintos) y filtra `mft.csv` por los que tienen ese propietario.
  ```
  $ python -I -P scripts\extraer_mft.py trabajo\traidor-trabajo-eduardo.img 104448 9 --flujo $SDS --volcar salidas\p2-sid-1032
  -> 9 $Secure 1 943 644 B (flujo $SDS)
  $ python -I -P scripts\sds_propietarios.py salidas\p2-sid-1032\9-$Secure salidas\mftecmd\mft.csv -1032 > salidas\p2-sid-1032\propietario-1032.txt
  -> SecurityId 659 -> S-1-5-21-3933942852-973373972-2766786355-1032 · 2 ficheros
  ```
- **Resultado:** el SID …-1032 es propietario de **solo 2 ficheros**, los dos en `C:\Windows\System32\config\`: `BBI{53b39e98-18c4-11ea-a811-000d3aa4692b}.TMContainer00000000000000000001.regtrans-ms` (entrada 95721) y `…02.regtrans-ms` (46423). Son registros de transacciones del registro (hive BBI), de 524 288 B cada uno. `$SI` Created 2019-12-07 09:03:44 UTC.
- **Comprobación en Autopsy (`p2-08` y `p2-09`):** `istat` de la entrada 95721 da `Security ID: 659 (S-1-5-21-3933942852-973373972-2766786355-1032)`, igual que mi lectura de `$SDS`. `$SI` Created es 2019-12-07 y **`$FILE_NAME` Created es 2023-02-20 18:26:41 UTC** (`istat` lo muestra en hora local, 19:26:41).
- **Lectura:**
  - **Hecho:** los únicos ficheros de ese SID son dos ficheros de sistema del registro de Windows. Su `$SI` lleva la fecha 2019-12-07 09:03:44, el mismo segundo que la creación de `SYSTEM` y `SOFTWARE` (H05 y H06). Su `$FILE_NAME` es del 20/02 a las 18:26:41, durante la instalación de Windows (18:23-18:30).
  - **Inferencia:** son ficheros que vienen de la imagen de instalación de Windows: conservan la fecha y el propietario con que Microsoft los generó, y el `$FILE_NAME` marca cuándo llegaron a este disco. El …-1032 sería entonces una cuenta del equipo en que se generó esa imagen. **No son documentos de InnovaTech ni de otro usuario: no afecta a la P8.**
  - **Límite:** a quién pertenece exactamente ese SID no consta en la imagen.
- **Desviación (corregida):** guardé las capturas como `p2-07` y `p2-08`, pero `p2-07-os-account-rid-1000.png` ya existía. No se pisó nada, porque el nombre completo era distinto. Las renumeré a `p2-08` y `p2-09` en las tres copias y en `LEEME-hashes.txt`, y rehíce el pie de `p2-08`, que citaba la otra.

| Fichero | SHA-256 |
|---|---|
| `scripts\extraer_mft.py` (v1.2) | `276703af45ecb1f4f3700e90357c048a552517a232f7bb29edebdcf16badf0ae` |
| `scripts\sds_propietarios.py` (v1.0) | `b41d35681e0dc94624b54190d699b91c2e0703501f84b42bc58ca4c3d43d5b0f` |
| `salidas\p2-sid-1032\9-$Secure` (flujo `$SDS`) | `7d090581947d18cacecc5feac58abdc28007971ac50631ae67f30781694b4f18` |
| `salidas\p2-sid-1032\propietario-1032.txt` | `ec40bc2aa8e3f71ff8ddaa407ac6bdb298728dfa3ec1e9c5499b2393e130adcd` |

| Captura | SHA-256 del original | SHA-256 de la marcada |
|---|---|---|
| p2-08-autopsy-sid-1032-regtrans-metadata | `69cd8b4a984c72a7f6703d3fd021c598cc8c2aa1f3f0d719356037b981f1d1a0` | `2dece3090dad29b50ef3728033a707535092b3c214bf1bbae196eed41baa91fe` |
| p2-09-autopsy-sid-1032-regtrans-istat | `7726c1e3ac17892415a81722fa116a4631b4c05e76e9684d572a85a8fd1e7a75` | `e9c6ee3c78f371958e780eae0a3d09cfa651587168afe0e1610a2e433eeb7250` |

- **Siguiente:** redactar las fichas H02 (Richard, única persona) y H03 (cuentas que no son personas, incluido el …-1032) en el anexo. Con esto, Autopsy ya no hace falta.
- **Corrección (07/12, 22:29 CET):** en la lectura decía «(H05 y H06)». `SYSTEM` es H04 y `SOFTWARE` es H05; H06 es la memoria USB.

### 2026-12-07 22:29 CET · P2 · Fichas H02 y H03, hash de los .regtrans-ms y el 4625 contra Invitado

- **Pregunta:** P2 (cerrar las fichas del anexo).
- **Hash de los dos ficheros del SID …-1032**, para la fila «Hash» de H03 (sin Autopsy, solo lectura sobre la copia de trabajo):
  ```
  $ python -I -P scripts\extraer_mft.py trabajo\traidor-trabajo-eduardo.img 104448 95721 46423   (22:28:05)
  -> 95721 …01.regtrans-ms 524288 B  MD5 edcc79dd2e26ae651571e646b30d2854  SHA-256 c5cd9b88cec1df07c764734858e2b4fa74324624a724e51a1ac9bb8259be0b12
  -> 46423 …02.regtrans-ms 524288 B  MD5 59071590099d21dd439896592338bf95  SHA-256 07854d2fef297a06ba81685e660c332de36d5d18d546927d30daad6d7fda1541
  -> Salida: salidas\p2-sid-1032\hashes-regtrans.txt (SHA-256 04008efe8be95690f14ec5c109b784a66b17167a8ebfdcaa07f15003351d2c80)
  ```
- **MACB del `SAM` y de `Security.evtx`**, de `salidas\mftecmd\mft.csv` (`$SI`):
  - `SAM` (entrada 97819): M 2023-02-22 21:58:05 · A 22:00:00 · C 2023-02-20 18:26:45 · B 2019-12-07 09:03:44 UTC.
  - `Security.evtx` (entrada 34077): M, A y C 2023-02-22 21:59:59 · B 2023-02-20 18:27:39 UTC.
  - `…01.regtrans-ms` (95721): `$SI` M 2019-12-07 09:03:44 · A 09:03:44 · C 2023-02-20 18:26:41 · B 2019-12-07 09:03:44 UTC.
- **El 4625 contra `Invitado` (pendiente de la nota del 06/12 a las 19:10)**, leído en `salidas\evtxecmd\eventos-system-security.csv`:
  ```
  2023-02-22 13:53:00.177 UTC · 4625 · tipo 3 · sujeto DESKTOP-DSPL6QV\Richard · destino DESKTOP-DSPL6QV\Invitado
  -> proceso C:\Windows\explorer.exe · sin dirección remota («-») · motivo: «user logon to account disabled by administrator»
  ```
  - **Hecho:** el intento sale de la propia sesión de Richard, del Explorador de Windows, y falla porque `Invitado` está deshabilitada.
  - **Inferencia:** no es un acceso desde otro equipo. Lo habitual es que Windows pruebe la cuenta de invitado al abrir un recurso de red, pero el motivo exacto no consta. No tiene relación con la P8.
  - Los otros tres 4625 son todos contra Richard, con contraseña incorrecta y tipo 2. El de las 18:41:02 lo lanza `msedge.exe`; los de las 18:38:35 y 22:54:47 los lanza `svchost.exe`.
- **Anexo:** escritas las fichas H02 y H03 en lugar del [FALTA] de la P2, actualizados el índice y el estado. `anexo-hallazgos-v2.md` SHA-256 `791e33aca7b151e22192c5c36501ad668b22a8267f45921f7c0c0be94a9e2d39`. Sin capturas nuevas.
- **Siguiente:** subir todo al PR #3 en una tanda.

### 2026-12-18 · P5 · Decisión del grupo: no se supone ningún horario

- **Pregunta:** P5 (uso personal en horario de trabajo).
- **Qué cambia:** el 06/12 a las 22:05 evalué la actividad con dos jornadas supuestas (intensiva de 08:00 a 15:00 y partida de 09:00 a 18:00) y las llevé al anexo (H12 a H14). Esa entrada queda como estaba, porque es lo que hice ese día; **ya no vale como criterio**.
- **Decisión (18/12):** el informe y el anexo dan solo hechos: día de la semana y hora en UTC y en hora local. El encargo no da el horario de Richard, así que **no se puede determinar si el uso personal fue en horario de trabajo**. Un perito cuenta lo que muestran las pruebas; una jornada supuesta no sale de ninguna.
- **Por qué ahora:** la v4 del informe ya no suponía horario, pero el anexo sí, y Jesús y Mohammed habían tomado las dos jornadas del anexo. Jesús quitó la suya de sus notas (PR #11) y avisó de la contradicción.
- **Anexo:** quitados los supuestos de H12, H13 y H14 y el [FALTA] que pedía aceptarlos.
- **Siguiente:** que el informe final diga lo mismo; el horario real, si lo da InnovaTech, permitiría responder esa parte de la P5.

### 2026-12-18 11:35 CET · P8 · Ligueitor y Palomitas: segunda fuente en la `$MFT` (H24)

- **Pregunta:** P8 (comprobaciones negativas: ¿hay algún fichero llamado Ligueitor o Palomitas?).
- **Por qué:** la búsqueda por nombre de Mohammed (*File Search by Attributes* de Autopsy, H24) no tiene segunda fuente. La `$MFT` lista todos los ficheros y carpetas de C:, también los borrados cuya entrada sigue en la tabla, así que es una fuente independiente de Autopsy.
- **Esperaba:** ninguna coincidencia, como en Autopsy.
- **Fuente:** la salida de MFTECmd 1.2.2.1 del 06/12 (`salidas\mftecmd\mft.csv`, SHA-256 `f3b94fd190cbed0e9af611520b36a94fd8e8d266a492b8150c40b8845f885fb9`; entrada «2026-12-06 20:30 CET · P4»). **No se abre la imagen:** solo se lee el CSV ya exportado.
- **Comando** (Git Bash, ripgrep 14.1.1; salida guardada en `salidas\h24-busqueda-mft\busqueda-ligueitor-palomitas.txt`, SHA-256 `58ccad8af2d52ee1cb38d5b128ea49a455a90f231b1eccf0a9fc50ebf7f9dd75`):
  ```
  $ rg -i -c 'ligueitor' mft.csv      -> 0
  $ rg -i -c 'palomitas' mft.csv      -> 0
  $ rg -i -c 'social-query' mft.csv   -> 5   (control)
  -> 11:35:27 → 11:36:15 CET · 445 082 líneas de texto = 444 699 registros de la $MFT (443 978 en uso y 721 no en uso, es decir, borradas)
     + 383 líneas de continuación: campos entre comillas que ocupan varias líneas (contenido del flujo Zone.Identifier: ZoneId, ReferrerUrl y HostUrl)
  ```

| Parte del comando | Qué hace |
|---|---|
| `rg -i` | Busca sin distinguir mayúsculas de minúsculas |
| `-c` | Cuenta las filas que coinciden en vez de mostrarlas |
| Búsqueda en la fila entera | Cubre el nombre del fichero y también la ruta de su carpeta |

- **Control positivo:** «social-query» da 5 filas, los cinco accesos directos de `Users\Richard\AppData\Roaming\Microsoft\Windows\Recent` (`social-query.lnk`, `social-query-2.0.lnk`, `social-query-view.lnk`, `social-query-model.lnk` y `social-query-controller.lnk`). La búsqueda funciona sobre este CSV.
- **Lectura:**
  - **Hecho:** en la `$MFT` de C: no hay ningún fichero ni carpeta con «ligueitor» o «palomitas» en el nombre o en la ruta, ni entre los ficheros en uso ni entre las 721 entradas borradas. `rg` busca línea a línea, así que también cubre las 383 líneas de continuación. *(Recuento corregido el 18/12 a raíz de la revisión de Jesús en el PR #15: antes decía «445 082 filas», que son líneas, no registros.)*
  - **Límite:** no cubre ficheros con otro nombre, entradas de la `$MFT` ya reutilizadas, el contenido de los ficheros, ni otras unidades (la memoria USB no se entregó).
- **Repetición con captura** (18/12, 12:07:53 → 12:08:48 CET, Windows PowerShell 5.1, `Select-String -SimpleMatch`, sin distinguir mayúsculas): `ligueitor` 0 · `palomitas` 0 · `social-query` 5. El mismo resultado con una segunda herramienta.
- **Captura:** `capturas/p8-mft-busqueda-ligueitor-palomitas.png` (pantalla completa: comando, los tres recuentos y el reloj de Windows).
- **Siguiente:** completar la segunda fuente de H24 cuando la ficha pase al anexo.

---

## 3 · Cierre de la custodia

~~[Pendiente: hashes finales de la maestra y de mi copia, comparados con los del principio.]~~ *Hecho el 18/12: ver la entrada «2026-12-18 11:09 CET» más abajo. Marcado el 18/12 a las 14:16 CET.*

### 2026-12-07 18:23 CET · Custodia · Copia de Sergio: hashes correctos y origen distinto de la maestra

- **Pregunta:** Custodia (registro: una línea por copia de trabajo).
- **Datos que pasó Sergio** (chat del grupo y `notas/sergio-estudillo.md`, secciones 1 y 5, PR #2):
  - Copia de Sergio Estudillo Marabot, asignada a él: `D:\P03\autopsy\traidor.img\traidor.img`, 53 687 091 200 B.
  - Hecha el 04/12/2026 de 12:17 a 12:36 CET, **descomprimiendo su propia descarga de `traidor.img.zip`** del enlace del cliente.
  - Verificada al recibir (04/12, 13:30:45 CET) y al cerrar (07/12, 17:50:11 CET) con `Get-FileHash`.
  - MD5 `DFDFBA2231E3FA409676B1B737474288` · SHA-1 `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` · SHA-256 `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B`.
- **Comprobación:** comparados carácter a carácter con los de la maestra (notas del 04/12 de las 12:16 y 12:52), **los tres coinciden**. Con los de Alan difieren en lo mismo que la maestra (MD5 `…474208` y SHA-256 `…d96`, sus erratas).
- **Desviación de método:** el enunciado pide que cada copia se haga **a partir de la maestra**, y la de Sergio viene de su propia descarga del mismo enlace. Como los tres hashes coinciden, el contenido es idéntico bit a bit y **no hay riesgo para los datos**. El riesgo es de trazabilidad: el registro no puede mostrar una transferencia de la maestra a esa copia. Se habría evitado pasando la copia desde la maestra (en mano, por USB) en lugar de descargarla otra vez.
- **Decisión (07/12, Eduardo como custodio):** se registra **tal como pasó**: «copia obtenida del enlace del cliente (el mismo origen que la maestra) y verificada contra los hashes de la maestra». Se declara como desviación en el informe. No se rehace la copia, porque no cambiaría ningún dato ni ningún resultado.
- **Siguiente:** preguntar a Jesús y a Mohammed cómo hicieron sus copias, para registrarlas igual. Cerrar la custodia de la maestra y de mi copia (INF-14) y firmar el registro con las cuatro copias.

### 2026-12-07 18:59 CET · Custodia · Pido a Jesús los datos de su copia

*(Hora aproximada: el mensaje se mandó entre las 18:50 y las 19:00 y no se anotó en el momento. La hora exacta está en el chat del grupo.)*
*Corrección del 07/12 a las 22:54 CET: el título decía «~18:55». La hora real, según el chat del grupo (mensaje de EduuMR), es **18:59**. Está dentro de la franja anotada.*

- **Qué hice:** por el chat del grupo le pedí a Jesús lo necesario para su línea del registro:
  - Origen de su copia, fecha y hora, y ruta.
  - Si la abrió con alguna herramienta antes de sacar los hashes.
  - MD5, SHA-1 y SHA-256 con `Get-FileHash` y captura a pantalla completa.
  - Al cierre, los hashes otra vez.
- **En el mismo mensaje** pedí a Sergio que tape la dirección de Phy en el PR #2, y a los dos que revisen el PR #3.
- **Mohammed:** la invitación al repositorio sigue pendiente (creada el 04/12 a las 11:45:07 UTC; `gh api …/invitations` a las 18:5x CET: `expired: false`). Decisión: escribir al profesor por Moodle el miércoles 09/12, antes de que caduque el 11/12. Antes de eso hay que capturar la invitación pendiente y los avisos.
- **Siguiente:** registrar lo que mande Jesús, sin rellenar nada por él.

### 2026-12-08 15:33 CET · Custodia · Copia de Jesús: hashes correctos, línea cerrada

*Corrección del 08/12, hacia las 15:50 CET: el título decía «captura insuficiente (pendiente)». Lo que faltaba ya estaba en su PR #4 (ver «Comprobado en el PR #4»).*

- **Pregunta:** Custodia (registro: una línea por copia de trabajo).
- **Datos que pasó Jesús** (chat del grupo, hoy, y sus notas en el PR #4, sección «Preparación»):
  - Origen: **su propia descarga** de `traidor.img.zip` del enlace del cliente, con la cuenta educaand, el 03/12/2026 sobre las 18:37 CET. Zip de 18 742 971 982 B; lo descomprimió de 18:40 a 18:48 (`traidor.img`, 53 687 091 200 B).
  - **Antes de sacar ningún hash** abrió esa imagen con Autopsy 4.23.1 en una máquina virtual, por carpeta compartida, del 04/12 a las 16:27 al 05/12 a las 07:13. Él mismo lo anota como error de procedimiento.
  - Su maestra: `E:\tago\ciber\AFI-P03\maestra\traidor.img`, en solo lectura. Hashes con `Get-FileHash` (PowerShell 5.1) el 05/12 de 07:40 a 07:47 CET.
  - Copia de trabajo, asignada a él: `E:\tago\ciber\AFI-P03\copia\traidor-jesus.img`, hecha con `Copy-Item` el 05/12 de 07:47 a 07:55 y puesta en solo lectura. Hashes de 07:55 a 08:03.
  - Segunda comprobación: Data Source Integrity de Autopsy sobre la copia, el 06/12 de 05:22:48 a 05:32:37 CET.
  - Cierre: `Get-FileHash` el 06/12 de 07:58:53 a 09:10:33 CET.
  - Captura de hoy: `Get-Date` + los tres `Get-FileHash` + `Get-Date` sobre su copia, de 15:08:22 a 15:24:05 CET.
  - Valores que da en todas las comprobaciones: MD5 `DFDFBA2231E3FA409676B1B737474288` · SHA-1 `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` · SHA-256 `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B`.
- **Comprobación:**
  - Los tres hashes de su texto **coinciden** carácter a carácter con los de la maestra y con los de Sergio (nota del 07/12 de las 18:23). El tamaño del zip coincide con el mío.
  - La captura que mandó (`C:\Users\ASUS\Downloads\5819201385369636848.jpg`) es de pantalla completa y **sí muestra el reloj de Windows**: 15:24 del 08/12/2026, que encaja con el `Get-Date` final (15:24:05). *Corrección:* en una primera versión de esta nota puse que no se veía el reloj. Lo había comprobado sobre `C:\Users\ASUS\Pictures\Screenshots\2026-12-08 15_31_14.png`, una captura mía recortada a la ventana de PowerShell, no sobre su imagen.
  - Su imagen es un JPG de poca resolución, comprimido por la aplicación de mensajería. Los fragmentos legibles encajan con los valores correctos, pero **no se pueden leer los tres hashes carácter a carácter**.
  - Duraciones de los tres hashes del mismo fichero de 50 GiB en E:: unos 7 min el 05/12, 71 min 40 s el 06/12 y 15 min 43 s hoy. Explicadas más abajo («Comprobado en el PR #4»).
- **Desviaciones** (se registran tal como pasaron, igual que la de Sergio):
  1. La copia no sale de mi maestra: viene de su propia descarga del mismo enlace.
  2. Su maestra se abrió en Autopsy antes del primer hash. La integridad queda probada porque sus hashes coinciden con los de mi maestra, calculados antes y por separado, **no** porque Autopsy abra en solo lectura.
  3. Las capturas de los hashes del 05/12 y del 06/12 no muestran el reloj. La de hoy sí, así que hoy hay prueba con fecha y hora visibles de que la copia sigue intacta.
- **Pedido a Jesús** (por el chat del grupo):
  1. La captura de hoy como archivo original (el PNG, enviado como documento y no como foto), para poder leer los hashes carácter a carácter.
  2. Por qué el cierre del 06/12 tardó 71 min.
  3. Opcional: el SHA-256 de su `traidor.img.zip`, para compararlo con el mío (`b0f2f1d4…`).
- **Respuesta de Jesús** (Discord, 08/12, 15:35–15:36): la imagen que mandó **es la original**. A pantalla completa y con el reloj, los hashes no se leen bien. Ya lo avisaba en su mensaje. Los hashes legibles están en las capturas del PR #4, y la de hoy añade el reloj.
- **Comprobado en el PR #4** (rama `notas-jesus`, `notas/jesus-pedreno.md` y `capturas/`): los tres pedidos **ya estaban resueltos ahí**. No hacía falta pedírselos.
  1. `p0-hash-copia.png` (05/12, 08:03) y `p0-hash-cierre-copia.png` (06/12, 07:58:53–09:10:33) se leen bien. Los tres hashes coinciden **carácter a carácter** con los de mi maestra en las dos capturas.
  2. Los 71 min del cierre tienen explicación en sus notas (entrada «06/12/2026 · Ingesta "atascada" al 100 %»). Los trabajos `Start-Job` de un intento anterior, el de las 07:19, seguían vivos aunque había cerrado la ventana, y había cuatro lecturas de 50 GB a la vez sobre el mismo disco. Los mató con `taskkill /F` a las 08:22:14. Por eso el MD5 tardó ≈40 min, y SHA-1 y SHA-256, ya solos, 15–17 min cada uno. Los 7 min del 05/12 son por calcular los tres en paralelo (`Start-Job`).
  3. Zip: SHA-256 `B0F2F1D42FAF049C1587E493012E0CABE2546ABF58463977BF822BD9965593E9` (05/12, 07:20, captura `p0-hash-zip-sobremesa.png`), **igual al mío**.
- **Línea del registro (cerrada):** copia de Jesús Pedreño, asignada a él, `E:\tago\ciber\AFI-P03\copia\traidor-jesus.img`. Obtenida de su propia descarga del enlace del cliente, con el zip igual al mío, y verificada contra los hashes de la maestra: al hacerla (05/12, 08:03), con Data Source Integrity (06/12, 05:32:37), al cerrarla (06/12, 09:10:33) y hoy (08/12, 15:24:05, con el reloj de Windows a la vista). Desviaciones 1–3 de arriba.

### 2026-12-10 08:35 CET · Custodia · Pido a Mohammed los datos de su copia

- **Antes:** el 10/12 por la mañana, `gh api …/collaborators` ya lista a `mohamedzy37` y `…/invitations` está vacío. Mohammed **aceptó la invitación** antes de que caducara (11/12). Ya no hace falta escribir al profesor por Moodle por este motivo.
- **Qué hice:** por Discord, mencionándolo, le pedí lo necesario para su línea del registro, lo mismo que a Jesús el 07/12:
  - Origen de su copia (su propia descarga u otro sitio), fecha y hora, y ruta.
  - Con qué la hizo y si la puso en solo lectura.
  - Si la abrió con alguna herramienta antes de sacar los hashes.
  - MD5, SHA-1 y SHA-256 con `Get-FileHash` y captura a pantalla completa **con el reloj de Windows** y los hashes legibles.
  - Al cierre, los hashes otra vez.
  - Que suba sus notas y capturas en una rama propia con su PR, como Jesús en el #4.
- **A propósito no le di los hashes de la maestra**, para que los calcule él y la comparación sea independiente.
- **UTC:** el mensaje le dice que trabajamos en UTC, pero no le pide que lo confirme. El `[FALTA]` de la L11 del anexo sigue abierto hasta que responda.
- **Prueba:** captura del mensaje enviado, `2026-12-10 08_49_51.png` (en `Pictures\Screenshots` de mi equipo, sin subir al repositorio).
- **Siguiente:** registrar lo que mande Mohammed, sin rellenar nada por él. Si su copia viene de su propia descarga, se declara como desviación, igual que la de Sergio.

### 2026-12-10 09:16 CET · Custodia · Copia de Mohammed: hashes correctos, línea pendiente de la captura

- **Respuesta de Mohammed** (Discord, 10/12, 09:04 CET; él da todas las horas en UTC):
  - **Origen:** su propia descarga del enlace del cliente, terminada el 27/11/2026 a las 11:38 UTC. `traidor.img.zip`, 18 742 971 982 B, SHA-256 `B0F2F1D42FAF049C1587E493012E0CABE2546ABF58463977BF822BD9965593E9`.
  - **Copia del zip** del anfitrión a su máquina virtual forense con `Copy-Item`, por una carpeta compartida de VirtualBox en solo lectura. Comprobó que el SHA-256 del zip era el mismo en el anfitrión y en la máquina virtual.
  - **Imagen:** descomprimida con 7-Zip 26.06 en `E:\caso\traidor\traidor.img` (53 687 091 200 B) el 27/11, «hacia las 13:10 UTC». **No la marcó como solo lectura.**
  - **Hashes de la imagen:** SHA-256 el 04/12 «hacia las 17:55 UTC»; MD5 y SHA-1 el 09/12 «hacia las 12:55 UTC». Valores: MD5 `DFDFBA2231E3FA409676B1B737474288` · SHA-1 `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` · SHA-256 `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B`.
  - **Autopsy:** el 04/12, antes de tener el enunciado, cargó la imagen en un caso de prueba que ya borró. El caso del proyecto, `AFI-MohammedGhayat-P03`, lo creó el 09/12 a las 18:28 UTC, después de calcular los tres hashes.
  - Promete los tres hashes de cierre al terminar el análisis.
- **Comprobación:** comparados carácter a carácter con los de la maestra (notas del 04/12), **los tres coinciden**. El zip (hash y tamaño) también es igual al mío y al de Jesús. El tamaño de la imagen coincide.
- **Desviaciones** (se registran tal como las declara):
  1. La copia no se hizo a partir de la maestra, sino de su propia descarga del mismo enlace (igual que Sergio y Jesús).
  2. La imagen no se puso en solo lectura.
  3. No hay hash de la imagen en el momento de descomprimirla (27/11). El primero es del 04/12 (SHA-256) y los otros dos son del 09/12. En la descompresión solo verificó el zip.
  4. Abrió la imagen en un caso de prueba de Autopsy el 04/12, antes de tener los tres hashes. No se sabe si fue antes o después del SHA-256 de ese día.
  - Como los tres hashes coinciden con la maestra, el contenido es idéntico bit a bit: **no hay riesgo para los datos**. Lo que se pierde es trazabilidad.
- **Mi respuesta** (Discord, 10/12, 09:16 CET): le confirmé que los hashes coinciden y le pedí cuatro cosas:
  1. La captura como archivo, no como foto (o por correo), con el reloj de Windows, la ruta y los tres hashes.
  2. Si el SHA-256 del 04/12 fue antes o después del caso de prueba.
  3. La zona horaria de su caso de Autopsy (Tools › Options › View).
  4. Sus notas y capturas en una rama propia con su PR.
- **Pruebas:** capturas de los dos mensajes, `2026-12-10 09_16_29.png` y `2026-12-10 09_16_52.png` (en `Pictures\Screenshots` de mi equipo, sin subir al repositorio).
- **Nota:** cuando mandó sus hashes, los de la maestra ya estaban en el repositorio público (PR #3), así que el texto solo no prueba que los calculara él. La prueba que vale es la captura con el reloj.
- **Siguiente:** con la captura, cerrar la línea. Con la zona del caso, cerrar el `[FALTA]` de la L11 del anexo. Al final, sus hashes de cierre.

### 2026-12-11 19:38 CET · Custodia · Copia de Mohammed: capturas con el reloj, línea cerrada

- **Pregunta:** Custodia (registro: una línea por copia de trabajo).
- **De dónde salen los datos:** Mohammed no mandó las capturas por Discord. Las subió a su rama `notas-moha` (commit `3b73fbdc90ac82e3c4c49e253959974384e01678`, autor Mohammed Ghayat Zayoun, 10/12/2026 14:01:41 CET), junto con `notas/mohammed-ghayat.md`. **Todavía no ha abierto el PR.** Lo comprobé hoy con `git fetch origin notas-moha` y `gh api …/compare/main...notas-moha`.
- **Capturas, tal como están en su rama** (SHA-256 calculado hoy con `git show origin/notas-moha:capturas/<fichero> | sha256sum`):

  | Captura | Blob de git | SHA-256 |
  |---|---|---|
  | `capturas/p1-copia-md5-sha1-moha.png` | `e018217869ef5fc3b4be0ac49ac3efd20d57070c` | `75b685bd5da8e1dc7c4ac9d6f0c363b8af02a9c053483f730778c1dfd9a309d7` |
  | `capturas/p1-copia-sha256-moha.png` | `c19434ecda0dbfb51a5372c961a18f8722827ff3` | `595e0ce1160c080f16a4258f61b08b03b16ec86c9af3279a56596e476c3d12f3` |

- **Comprobación de las capturas** (las abrí y las leí enteras):
  - `p1-copia-md5-sha1-moha.png`: ventana de su máquina virtual con PowerShell 5.1. `Get-FileHash E:\caso\traidor\traidor.img -Algorithm MD5` y `-Algorithm SHA1`. Reloj de la barra de tareas: **1:55 PM, 12/9/2026** (formato mes/día: 09/12 a las 13:55 hora local, 12:55 UTC). MD5 `DFDFBA2231E3FA409676B1B737474288` y SHA-1 `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C`: **coinciden carácter a carácter** con la maestra.
  - `p1-copia-sha256-moha.png`: `Get-FileHash E:\caso\traidor\traidor.img -Algorithm SHA256`. Reloj: **6:57 PM, 12/4/2026** (04/12 a las 18:57 hora local, 17:57 UTC; él había dicho «hacia las 17:55 UTC»). SHA-256 `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B`: **coincide** con la maestra.
  - Las dos horas encajan con las que declaró el 10/12 y con su commit, que está en hora de España (+01:00).
- **Responde mi pedido 2 (SHA-256 antes o después del caso de prueba):** en la misma captura del SHA-256, justo antes del hash, aparece un `Remove-Item E:\caso\traidor\Traidor -Recurse -Force` que falla porque `autopsy.db` «está siendo utilizado en otro proceso», y detrás se ve la ventana de Autopsy abierta (*OS Accounts*, *Tags*, *Score*). Es decir, el SHA-256 del 04/12 se calculó **después** de abrir la imagen en el caso de prueba y **con Autopsy todavía abierto**. Se precisa así la desviación 4 de la entrada anterior: el primer hash que hay de su imagen es posterior a abrirla en Autopsy. La integridad no queda en duda, porque los tres hashes coinciden con los de mi maestra, calculados antes y por separado.
- **Responde mi pedido 3 (zona horaria de su caso):** sus notas (sección 2) dicen que el caso `AFI-MohammedGhayat-P03` tiene la fuente de datos en Europe/Paris y las horas a la vista en UTC (*Tools › Options › View › Etc/GMT*), y que «todas las horas están en UTC» por decisión del grupo. Con esto queda confirmada la zona de trabajo por los cuatro y se cierra el `[FALTA]` de la L11 del anexo.
- **Responde mi pedido 4 a medias:** la rama existe, pero falta el PR.
- **Limitación:** el reloj de las dos capturas es el de su máquina virtual, no el de su equipo anfitrión, y no tengo forma de comprobar que estuviera en hora. Lo da por bueno el hecho de que las horas encajan con su declaración y con la hora de su commit.
- **Línea del registro (cerrada):** copia de Mohammed Ghayat, asignada a él, `E:\caso\traidor\traidor.img` (53 687 091 200 B), en su máquina virtual forense. Obtenida de su propia descarga del enlace del cliente (27/11, zip igual al mío) y verificada contra los hashes de la maestra: SHA-256 el 04/12 a las 17:57 UTC, y MD5 y SHA-1 el 09/12 a las 12:55 UTC, las dos veces con captura y el reloj a la vista. Desviaciones 1–4 de la entrada anterior, con la 4 precisada aquí.
- **Siguiente:** cuando termine el análisis, sus tres hashes de cierre, con captura y reloj. Cuando abra el PR de `notas-moha`, revisarlo.

### 2026-12-16 10:40 CET · Custodia · Copia de Mohammed: cierre definitivo, línea completa

- **Pregunta:** Custodia (registro: hashes de cierre de cada copia de trabajo).
- **De dónde salen los datos:** sus notas y capturas, ya en `main` (PR #5, fusionado el 16/12 a las 10:33 CET, merge `298ac0e`). Su rama se rehízo en un solo commit, `9f273eeeff9cebe314bc53cb2de96db93f5e118c` (autor Mohammed Ghayat Zayoun, 16/12/2026 10:20:47 CET). Lo revisé antes de aprobarlo.
- **El cierre del 11/12 no cubre todo su trabajo.** Su cierre anterior es del 11/12 a las 16:27 UTC, pero en sus propias notas anota trabajo en Autopsy sobre la imagen el 14/12, entre las 18:12 y las 18:53 UTC: `Select`, `ComputerName`, *Web History*, `LastVisitedPidlMRU` y la carpeta Enviados. Un cierre solo certifica lo hecho antes de él. Se lo pedí por el chat del grupo el 16/12 por la mañana y repitió el cálculo.
- **Capturas, tal como están en `main`** (SHA-256 calculado hoy con `git show origin/main:capturas/<fichero> | sha256sum`):

  | Captura | Blob de git | SHA-256 |
  |---|---|---|
  | `capturas/p1-cierre-hashes-copia-definitivo-moha.png` | `8945f1da221a37e61b92c6f339bc7d5ac1acbf0b` | `be900f916bc4c9c8abcae0ae803cf74718aab7c2075b5d29713a1434d829be90` |
  | `capturas/p1-cierre-hashes-copia-moha.png` (cierre anterior) | `de014475807c9bcaf01e6bcec9807fcbfe95eb8c` | `462749c4c2f0fce13bffa91657ec0230190fa28e43e01304a7051d49619af092` |

- **Comprobación de las capturas** (las abrí y las leí enteras):
  - **Cierre definitivo:** ventana de PowerShell 5.1 en su máquina virtual. Un solo comando: `"MD5","SHA1","SHA256" | ForEach-Object { Get-FileHash E:\caso\traidor\traidor.img -Algorithm $_ } | Format-List Algorithm, Hash`. Reloj de la barra de tareas: **10:07 AM, 12/16/2026** (16/12 a las 10:07 hora local, **09:07 UTC**). MD5 `DFDFBA2231E3FA409676B1B737474288` · SHA-1 `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` · SHA-256 `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B`: **coinciden carácter a carácter** con la maestra y con sus hashes del principio.
  - **Cierre anterior:** el mismo comando, con el reloj en **5:27 PM, 12/11/2026** (11/12 a las 16:27 UTC). Los mismos tres valores.
  - La hora encaja con su commit (10:20:47 CET, trece minutos después). Según sus notas, hizo el cálculo con Autopsy cerrado y después de terminar todo el trabajo con el caso, y el 16/12 no volvió a abrirlo: solo tapó datos en capturas que ya existían.
- **Limitación:** como en las capturas del 11/12, el reloj es el de su máquina virtual y no puedo comprobar que estuviera en hora.
- **Línea del registro (completa):** copia de Mohammed Ghayat, `E:\caso\traidor\traidor.img`. Verificada contra la maestra al principio (SHA-256 el 04/12 a las 17:57 UTC; MD5 y SHA-1 el 09/12 a las 12:55 UTC) y al cierre (**definitivo: 16/12 a las 09:07 UTC**; anterior: 11/12 a las 16:27 UTC, que no cubre el 14/12), siempre con captura y reloj. Desviaciones 1–4 de las notas del 10/12 y del 11/12. A eso se suma una quinta: trabajó con la imagen después de su primer cierre, y se corrigió con el cierre definitivo.
- **Siguiente:** pasarlo al `.docx` del registro (fila 5, copias de los compañeros).

### 2026-12-16 10:50 CET · Custodia · Copia de Sergio: su cierre no cubre el trabajo de después

- **Qué vi:** al aplicar a las otras dos copias el mismo criterio que a la de Mohammed (trabajo anotado después del cierre), revisé las notas de Sergio y de Jesús en `main`.
- **Sergio** (`notas/sergio-estudillo.md`): sus hashes de cierre terminan el 07/12 a las **17:50:11** (entrada «07/12 · 17:25 – 17:56»; antes cierra el caso con *Close Case*). Pero en las mismas notas anota trabajo con el caso abierto **después** de esa hora:
  - L261: «En Autopsy (07/12, 18:00), *Analysis Results → Encryption Suspected (5)*… *File Metadata* confirma la ruta, el tamaño y el SHA-256 de `mpenginedb.db`».
  - L144: «07/12 · 18:05 · … al reabrir el caso, la bandeja ya no tiene ningún aviso».
  - Su cierre, por tanto, **no cubre** ese trabajo. Es el mismo caso que el de Mohammed. Lo más probable es que la copia siga intacta, porque Autopsy no escribe en la imagen, pero hay que **demostrarlo** con un cierre posterior.
- **Jesús** (`notas/jesus-pedreno.md`): sin problema. Su último trabajo con Autopsy es del 06/12 a las 05:35–05:38 (*Keyword Search* y *Ingest Inbox*). Cierra el caso a las 05:39, y los hashes de cierre son de 07:58:53 a 09:10:33. Los volvió a comprobar el 08/12 de 15:08:22 a 15:24:05, con el reloj a la vista. En sus entradas del 08/12 y del 16/12 dice que no volvió a abrir la evidencia.
- **Siguiente:** pedir a Sergio un cierre nuevo de su copia (`D:\P03\autopsy\traidor.img\traidor.img`), igual que a Mohammed: con Autopsy cerrado, los tres hashes en una sola ejecución y una captura con la ruta y el reloj a la vista. Que lo añada en sus notas como cierre definitivo, sin borrar el del 07/12, y que explique por qué el anterior no cubre las 18:00–18:05.

### 2026-12-16 12:12 CET · Custodia · Copia de Sergio: cierre definitivo, línea completa

- **Pregunta:** Custodia (registro: hashes de cierre de cada copia de trabajo).
- **De dónde salen los datos:**
  - PR #6 de Sergio (rama `cierre-sergio`, commit `0475a2609b732e996f7f9c96dc3904ab514ff939`, autor Estu JR, 16/12/2026 12:07:29 CET): entrada «16/12 · 11:40 – 12:05 · Cierre definitivo de la copia de trabajo» en `notas/sergio-estudillo.md` y captura `capturas/p1-hash-copia-sergio-cierre-definitivo.png` (blob `ef6a8f89929e9e0f4d0b16f6885069f40ed60672`, SHA-256 `d7f179185ee39b95d16921ea2d11c18e39be98653eecea74f375419cb4047e4a`).
  - Además, me mandó por Discord una captura de la misma ejecución, guardada como `Downloads\image.png` (PNG de 1917×906, 135 923 B, SHA-256 `820f01f8ef18b6beb3c86d0e32a17bd9f89d5306c7b7b82fad4a040bb31b74da`), sin subir al repositorio.
- **Comprobación** (abrí y leí las dos capturas enteras):
  - **Captura del repositorio:** muestra el comando completo, en una sola ejecución de Windows PowerShell 5.1: `$p='D:\P03\autopsy\traidor.img\traidor.img'; "Inicio: …"; 'MD5','SHA1','SHA256' | ForEach-Object { Get-FileHash -Algorithm $_ -LiteralPath $p } | Format-List Algorithm,Hash,Path; "Fin: …"`. Salida: `Inicio: 16/12/2026 11:40:38 CET` y `Fin: 16/12/2026 12:03:50 CET` (10:40:38–11:03:50 UTC). MD5 `DFDFBA2231E3FA409676B1B737474288` · SHA-1 `F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C` · SHA-256 `66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B`: **coinciden carácter a carácter** con la maestra y con los de su copia al empezar. Ruta `D:\P03\autopsy\traidor.img\traidor.img`, la de su copia. No se ve el reloj de la barra de tareas, y él lo declara como límite.
  - **Captura de Discord:** la misma salida (`Inicio`, los tres hashes con la ruta y `Fin`) y el reloj de Windows en la barra: **12:06, 16/12/2026**. No se ve el comando.
  - Las dos se completan: la del repositorio prueba el comando y la de Discord el reloj. Las horas `Inicio`/`Fin` las escribe `Get-Date` con el mismo reloj del sistema.
- **Cubre todo su trabajo:** según sus notas, Autopsy estaba cerrado al calcular. El log del caso registra el último cierre el 07/12 a las 18:32:54 y no tiene entradas posteriores. Su último trabajo con el caso abierto es del 07/12 (18:00–18:32). El cierre del 16/12 es posterior a todo eso.
- **Línea del registro (completa):** copia de Sergio Estudillo, `D:\P03\autopsy\traidor.img\traidor.img`. Verificada contra la maestra al recibirla (04/12 a las 13:30:45 CET) y al cierre (**definitivo: 16/12 a las 12:03:50 CET, 11:03:50 UTC**). El anterior, del 07/12 a las 17:50:11 CET, no cubre su trabajo de las 18:00–18:32. Desviaciones: la copia no sale de la maestra (nota del 07/12 a las 18:23), y trabajó con la imagen después de su primer cierre, corregido con el cierre definitivo.
- **Revisión:** aprobé su PR #6 a las 12:10 CET; falta una segunda aprobación.
- **Siguiente:** pasarlo al `.docx` del registro. Solo queda abierto el cierre de la maestra y de mi copia de trabajo.

### 2026-12-18 11:09 CET · Custodia · Cierre de la maestra y de mi copia de trabajo

- **Pregunta:** Custodia (registro: hashes de cierre de la maestra y de cada copia).
- **Por qué ahora:** es lo último que se le hace a la imagen. Antes revisé uno a uno los pendientes del informe y del anexo, y ninguno necesita abrir mi copia: todos se resuelven con notas, capturas o salidas ya exportadas (la búsqueda de H24 se hizo sobre `mft.csv`). Si después hiciera falta volver a la imagen, este cierre ya no la cubriría y habría que repetirlo.
- **Antes de calcular:** Autopsy cerrado; nadie más usa `E:`.
- **Esperaba:** los mismos tres hashes del 04/12 en las dos imágenes.
- **Comando** (Windows PowerShell 5.1.26100.9818, una sola ejecución; la hora de cada línea es la de **inicio** de ese hash):

```
$f = 'E:\Casos\traidor\img\traidor.img','E:\Casos\traidor\trabajo\traidor-trabajo-eduardo.img'
foreach ($x in $f) { foreach ($a in 'MD5','SHA1','SHA256') {
  "{0}  {1,-6} {2}  {3}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $a, (Get-FileHash $x -Algorithm $a).Hash, $x } }
-> 2026-12-18 11:09:45  MD5    DFDFBA2231E3FA409676B1B737474288  maestra
-> 2026-12-18 11:17:41  SHA1   F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C  maestra
-> 2026-12-18 11:25:33  SHA256 66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B  maestra
-> 2026-12-18 11:33:26  MD5    DFDFBA2231E3FA409676B1B737474288  copia
-> 2026-12-18 11:42:28  SHA1   F476A81089A10F9D5393AA8C2F8BBCCDB87F7D3C  copia
-> 2026-12-18 11:50:37  SHA256 66D6EE7A61EA7A986E8F6BB54B9986F79D95B5A0278BEF86678ED42ACE320D9B  copia
-> Inicio 11:09:44 · Fin 11:58:44 CET (Get-History: StartExecutionTime y EndExecutionTime del mismo comando,
   captura capturas/custodia-cierre-fin-get-history-eduardo.png, con el reloj a la vista)
-> Captura: capturas/custodia-cierre-maestra-copia-eduardo.png (pantalla completa: las dos rutas, los seis hashes y el reloj de Windows, 12:01 del 18/12/2026)
```

| Parte del comando | Qué hace |
|---|---|
| `$f = '…','…'` | Lista de las dos imágenes: la maestra y mi copia de trabajo |
| `foreach ($a in 'MD5','SHA1','SHA256')` | Calcula los tres algoritmos sobre cada imagen |
| `Get-Date -Format …` | Anota la hora (del reloj del sistema, CET) en que empieza cada cálculo |
| `(Get-FileHash $x -Algorithm $a).Hash` | Devuelve solo el valor, entero (el 04/12 la tabla de PowerShell lo cortó) |

- **Comparación** (carácter a carácter con los del 04/12, nota de las 12:16 y 12:52 CET y nota de la copia de las 13:20 CET):
  - Maestra: MD5 ✓ · SHA-1 ✓ · SHA-256 ✓
  - Copia de trabajo: MD5 ✓ · SHA-1 ✓ · SHA-256 ✓
- **Lectura:**
  - **Hecho:** los seis hashes coinciden carácter a carácter con los del 04/12. La maestra y mi copia de trabajo no cambiaron en un solo bit entre el 04/12 y el cierre.
  - **Por qué importa:** cierra la cadena de custodia. Todo lo que el grupo analizó sale de una evidencia que se mantuvo íntegra de principio a fin.
- **Línea del registro:** fila de cierre, 18/12/2026 de 11:09:44 a 11:58:44 CET (10:09:44 a 10:58:44 UTC), custodio Eduardo Francisco Moreno Rodríguez. Con esto quedan cerradas las cinco imágenes: la maestra, mi copia y las copias de Jesús (06/12, repetido el 08/12), Mohammed (16/12) y Sergio (16/12).
- **Siguiente:** pasarlo al registro (`.docx` → PDF firmado, `registro-custodia.pdf`) y decidir el destino final de la evidencia.

### 2026-12-18 12:10 CET · P8 · No abrí el enlace de Google Drive de Richard

- **Pregunta:** P8 (el informe dice que no se descargó el fichero de Drive y que no se probó la contraseña, H19).
- **Por qué:** el enlace está en un correo de la imagen, pero el fichero está en una cuenta personal de Richard, fuera de la evidencia entregada, y el encargo no autoriza a acceder a ella. Abrirlo sería salir del alcance y, además, dejaría rastro en una cuenta ajena.
- **Comprobación:** no me fío solo de la memoria. Copié el historial de todos los navegadores de mi equipo (Chrome: perfiles Default, Profile 1, Profile 2 e invitado; Opera GX; Edge) y busqué el identificador del fichero (`1Uw8umw_mZJdLbXfjBQzeRkeEQqzz-3s0`) y «social-query»: **0 coincidencias** en 7 830 URL. Las copias se borraron después de la consulta.
- **Límite:** un historial se puede borrar, y no cubre otro equipo ni el móvil. Lo que consta es mi declaración y que en mi equipo no hay rastro.
- **Declaración:** no abrí el enlace ni descargué el fichero.
- **Confirmación de los otros tres (18/12, chat del grupo en Discord):** Jesús Alfonso Pedreño Domínguez, Sergio Estudillo Marabot y Mohammed Ghayat Zayoun declaran que no abrieron el enlace de Google Drive del correo de Richard ni descargaron el fichero. Con esto, lo que dice el informe (3.9 y apartado 5) consta para los cuatro peritos. **Límite:** es una declaración de cada uno; ~~solo la mía está comprobada en el historial de los navegadores.~~ *Corrección del 18/12, 14:16 CET: Sergio también lo comprobó en el historial de sus navegadores (0 coincidencias en 5 640 URL; sus notas, sección 6, PR #19). Jesús y Mohammed solo lo declaran.*

### 2026-12-18 12:35 CET · Custodia · Datos del disco para el registro (modelo, serie y capacidad)

- **Pregunta:** Custodia (la plantilla pide «marca, modelo, n.º de serie, capacidad» de la evidencia, y el registro tenía ese hueco).
- **Fuente:** la salida de EvtxECmd 1.0.0.1 del 06/12 (`salidas\evtxecmd\partition-diagnostic.csv`, SHA-256 `063febcf271d07a6db1cb6c83c0c9e0c240d35b12c193120a555752351ac240d`), que sale de `Microsoft-Windows-Partition%4Diagnostic.evtx` exportado de la imagen. Ya la usé para la P4 (entrada de los eventos 1006). **No se abre la imagen.**
- **Dato** (evento 1006, EventRecordId 1, 2023-02-20 18:27:26 UTC, el primer arranque; los otros arranques dan lo mismo):
  ```
  Model: VBOX HARDDISK · Manufacturer: NULL · SCSI SerialNumber: VB6a427ceb-3c24bfd6 · Capacity: 53687091200
  ```
- **Lectura:**
  - **Hecho:** el disco del equipo es un disco virtual de VirtualBox, con n.º de serie `VB6a427ceb-3c24bfd6`. Su capacidad, 53 687 091 200 bytes, es **exactamente** el tamaño de `traidor.img`: la imagen es el disco entero, sin que falte ni sobre un byte.
  - **Coherente con:** las Guest Additions de VirtualBox instaladas desde el 20/02 a las 18:37:47 y `VBoxTray` en el arranque automático (entradas anteriores).
  - **No prueba:** nada del equipo físico que lo ejecutaba. La entrega no da esos datos.
- **Registro:** completado el campo «Descripción» de la evidencia con estos valores.

### 2026-12-18 13:00 CET · Custodia · Registro firmado por los cuatro (`registro-custodia.pdf`)

- **Qué:** el registro de custodia en PDF, generado desde la plantilla de los apuntes con `E:\Casos\traidor\scripts\rellenar_custodia.py` y exportado a PDF con Word para Microsoft 365. Cada perito firma a mano (firma dibujada en el PDF) en el hueco «Firma:» que lleva su nombre. Nadie tiene certificado digital en el grupo, así que la integridad del documento se controla con una cadena de hashes.
- **Método:** cada versión se firma sobre la anterior. Al volver cada una, compruebo su SHA-256 y que el texto de las 4 páginas sea **idéntico** al de la versión anterior (extracción de texto con `pypdf`), y miro que la firma esté en su hueco. Solo entonces pasa al siguiente.

| Versión | Firma | SHA-256 | Texto igual al anterior |
|---|---|---|---|
| v0 | — (generada por el custodio) | `1c19b4b026386f34a2f5a8fb0fce54db0fd2337e57f573df26379b4872b9d1b3` | — |
| v1 | Jesús Alfonso Pedreño Domínguez | `e6fefa0d951a6e2c4b3f2cf92327daaae42fa950dbf4a586f05bb58f7d31d4bb` | Sí |
| v2 | Sergio Estudillo Marabot | `2f0f8fb182c37089e79282de7697d73847feca7c116cbc32a2834276befd4278` | Sí |
| v3 | Mohammed Ghayat Zayoun | `8e5c410e4842c424bd969426dea48ba66f27634b663d305ffa437417f9b24cca` | Sí |
| v4 = `registro-custodia.pdf` | Eduardo Francisco Moreno Rodríguez (6 firmas) | `22318e55f100372c940ef7db729c14e1108717d913ed425180eeccd3d3af20fe` | Sí |

- **Versiones anuladas** (se conservan, no se borran): una v0 sin huecos de firma con nombre y una v1 en la que la firma de Jesús no decía de quién era. Se rehízo la plantilla para que cada hueco lleve el nombre de quien firma.
- **Límite:** una firma dibujada no protege el PDF como una firma con certificado. Lo que lo protege es la cadena: cualquiera puede recalcular el SHA-256 del fichero del repositorio y compararlo con el de esta tabla.

### 2026-12-18 14:18 CET · P2 y P3 (H02, H03 y H07) · Captura de los 4625 y del reinicio de las 00:58 del 22/02

- **Pregunta:** el informe usaba sin captura tres datos: los tres 4625 contra `Richard` del 20/02 (A.7), el 4625 contra `Invitado` del 22/02 a las 13:53:00 (línea temporal) y el «apagado» de las 00:58:56 del 22/02. El enunciado dice que un hallazgo sin captura no sirve como prueba.
- **Por qué así:** sobre la salida de EvtxECmd ya exportada (`E:\Casos\traidor\salidas\evtxecmd\eventos-system-security.csv`), sin abrir la imagen. El cierre de la custodia de las 11:09 sigue valiendo.
- **Comando** (Windows PowerShell 5.1.26100.9818): `Import-Csv` del CSV, filtrado por canal y `EventRecordId` (System 984 y 997; Security 757, 929, 1551 y 3061), con `Format-Table`. `Get-Date` al empezar: 14:18:06.
- **Resultado:** los tres 4625 contra `Richard` (LogonType 2, «bad username or authentication information») a las 18:38:35, 18:41:02 y 22:54:47 UTC del 20/02; el 4625 contra `Invitado` (LogonType 3, «account restriction») desde `DESKTOP-DSPL6QV\Richard` a las 13:53:00 UTC del 22/02; el **1074** a las 00:58:50 UTC del 22/02, «A user initiated a system restart», usuario `DESKTOP-DSPL6QV\Richard`, «Reason: Sistema operativo: actualización (planeada) · Type: Reinicio»; y el 13, «OS was shutdown», a las 00:58:56.
- **Corrección:** lo de las 00:58:56 **no fue un apagado, sino un reinicio** iniciado desde la cuenta `Richard` (1074). El informe decía «Apagado»; corregido en la línea temporal.
- **Captura:** `capturas/evtxecmd-reinicio-y-4625-eduardo.png` (pantalla completa, reloj de Windows 14:18 del 18/12/2026), fig. 85 del informe. SHA-256 `10695b8024d43e7b85deb7d76343213345ce09d2524be79566020d820e4c25b0`.

