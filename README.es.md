<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/line-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/line-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/line-dark.avif">
  <source type="image/avif" srcset="assets/taller/line-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/line-dark.webp">
  <img src="assets/taller/line-light.webp" width="100%" alt="Carlos López Parga, en letras 3D, delante de una pequeña línea de producción: piezas naranjas sueltas entran en una máquina, salen cubos cian iguales y un brazo robótico los apila.">
</picture>

### Convierto operaciones manuales en sistemas automatizados.

Estudio Ingeniería Industrial en la ETSII-UPM (Madrid) y trabajo en PropHero como Tech Operations Intern. Busco el trabajo manual que hay en un proceso y lo sustituyo por código, low-code e IA.

**[LinkedIn](https://www.linkedin.com/in/carloslopezparga)** &nbsp;·&nbsp; **[En&nbsp;PropHero](#en-prophero)** &nbsp;·&nbsp; **[Proyectos](#proyectos)** &nbsp;·&nbsp; **[In&nbsp;English](README.md)** &nbsp;·&nbsp; Busco prácticas para 2027: IA, automatización y datos

## Ahora

- **Trabajo.** Tech Operations Intern en PropHero desde noviembre de 2026: el enlace entre Operaciones y Tecnología. [Nueve proyectos hasta ahora](#en-prophero), tres de ellos en producción.
- **Construyendo.** [CoolEvolve](https://github.com/carloslopezparga/coolevolve/blob/main/README.es.md), mi Trabajo de Fin de Grado: un agente que evoluciona código de control para refrigerar centros de datos. En simulación, [el ganador de su primera tanda](https://github.com/carloslopezparga/coolevolve/blob/main/engine/README.es.md#la-primera-tanda) ahorra un 32,8 % de la electricidad de frío en 18 líneas.
- **Carrera.** Grado en Ingeniería en Tecnologías Industriales, especialidad de Sistemas y Estructuras Inteligentes; termino en junio de 2028. Matrícula de Honor en Estadística y en Diseño de Experimentos y Regresión.
- **Aprendiendo.** Los cursos CS50 de Harvard, de Python, SQL e IA.

## En PropHero

<a href="https://motionforge-gamma.vercel.app/taller/prophero">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/sheets-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/sheets-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/sheets-dark.avif">
  <source type="image/avif" srcset="assets/taller/sheets-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/sheets-dark.webp">
  <img align="right" src="assets/taller/sheets-light.webp" width="440" alt="Tres hojas de cálculo de pie a la izquierda; sus celdas naranjas vuelan de una en una a una pantalla, a la derecha, y se vuelven cian, cada una en su fila. Una fila se queda en naranja hasta que un puntero la pulsa.">
</picture>
</a>

PropHero es una empresa de tecnología inmobiliaria. Me siento con quien lleva un proceso, apunto lo que necesita y construyo la herramienta, con Claude Code sobre Next.js, Supabase, Airtable y Google Sheets.

El código es privado, así que aquí está lo que ha cambiado con cada proyecto y en qué punto está, sin datos de la empresa. [Ábrelo en 3D](https://motionforge-gamma.vercel.app/taller/prophero): cada fila de la pantalla es un proyecto.

<br clear="all">

| Proyecto | Qué ha cambiado |
| --- | --- |
| **Informe semanal de proyectos**<br>En producción | *Antes:* se escribía a mano cada semana.<br>*Ahora:* lee las notas del equipo, las resume con IA y sale solo cada lunes. Hasta entonces, una persona puede corregirlo o pararlo. |
| **Cola de reformas**<br>En producción | *Antes:* entrar en otra plataforma para ver qué estaba parado.<br>*Ahora:* una pantalla dice qué proyectos esperan para entrar en obra, desde cuándo y qué le falta a cada uno. |
| **Preparación de lanzamientos**<br>En producción | *Antes:* una hoja por equipo.<br>*Ahora:* un solo sitio, al día cada mañana: qué le falta a cada inmueble para salir a la venta y si va a llegar a su fecha. |
| **Cuadro de ingresos**<br>En validación | *Antes:* dos hojas, una al lado de la otra.<br>*Ahora:* las facturas se cruzan una a una con Finanzas. Cada diferencia es un aviso para quien puede resolverla. |
| **Ingresos según contrato**<br>En validación | *Antes:* abrir el contrato y rehacer la cuenta.<br>*Ahora:* las condiciones, escritas una vez como reglas, se aplican a cada venta, cada hora. |
| **Embudo de captación**<br>En validación | *Antes:* una hoja que había que saber leer.<br>*Ahora:* el embudo, el mapa y las dos últimas semanas de un vistazo, y qué contactos no tienen próximo paso. |
| **Plazos para el cliente**<br>En validación | *Antes:* las fechas del documento para el cliente se ponían a mano.<br>*Ahora:* salen calculadas a partir de las de la obra, listas para copiar. |
| **Resumen para dirección**<br>Listo, aún no se envía | *Antes:* un correo escrito a mano a partir de una hoja larga.<br>*Ahora:* unas reglas eligen lo importante, la IA lo redacta y cada cifra se comprueba contra la hoja. |
| **De la hoja a la factura**<br>Prototipo | *Antes:* las cifras se copiaban a mano de una hoja a otra.<br>*Ahora:* la fila que se factura se rellena sola, y dos controles dicen si suma. |

<details>
<summary>Cómo funciona cada uno, con su máquina</summary>

Al pulsar una máquina, su proyecto se abre en 3D. Lo naranja entra; lo cian sale.

<a href="https://motionforge-gamma.vercel.app/taller/prophero#2">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/weekly-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/weekly-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/weekly-dark.avif">
  <source type="image/avif" srcset="assets/taller/weekly-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/weekly-dark.webp">
  <img align="right" src="assets/taller/weekly-light.webp" width="400" alt="Tres notas naranjas saltan de una en una a una máquina. Sale una carta cian, se cierra sola y entra en el buzón cuando se enciende el primer día del calendario.">
</picture>
</a>

**Informe semanal de proyectos.** Una persona confirma qué proyectos entran. La herramienta avisa por Slack a quien no ha puesto al día el suyo y convierte cada nota en una o dos frases. El borrador se puede corregir hasta que sale, el lunes, desde la cuenta de quien lo firma. [Gira su máquina](assets/solids/weekly.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/taller/prophero#3">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/waiting-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/waiting-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/waiting-dark.avif">
  <source type="image/avif" srcset="assets/taller/waiting-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/waiting-dark.webp">
  <img align="right" src="assets/taller/waiting-light.webp" width="400" alt="Tres bandejas en fila ante una barrera, bajo un reloj. Les caen papeles naranjas que se vuelven cian. A la primera ya no le falta ninguno: la barrera sube, la bandeja entra en la obra y las demás avanzan un puesto.">
</picture>
</a>

**Cola de reformas.** Lee en directo la plataforma donde están los expedientes, sin poder cambiar nada en ella. De cada proyecto dice en qué fase está, cuánto lleva esperando, qué documentos le faltan y a quién le toca moverlo. Pasado un límite de días, la espera sale en rojo. Va también en el informe semanal. [Gira su máquina](assets/solids/waiting.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/taller/prophero#4">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/launch-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/launch-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/launch-dark.avif">
  <source type="image/avif" srcset="assets/taller/launch-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/launch-dark.webp">
  <img align="right" src="assets/taller/launch-light.webp" width="400" alt="Una casita en una plataforma de lanzamiento, sujeta por los cuatro brazos de una torre. Se sueltan de uno en uno y cada luz pasa de naranja a cian. Entonces la casa da un salto y se levanta un cartel con una marca de visto.">
</picture>
</a>

**Preparación de lanzamientos.** Cada mañana lee la base de datos y la hoja de cada equipo, cuenta lo que falta, señala lo que va tarde y compara la fecha prometida con la real. Al pasar por encima de una cifra, dice cómo se ha calculado. Lo siguiente: la lista de comprobación que está en el modelo financiero de cada proyecto. [Gira su máquina](assets/solids/launch.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/taller/prophero#5">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/match-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/match-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/match-dark.avif">
  <source type="image/avif" srcset="assets/taller/match-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/match-dark.webp">
  <img align="right" src="assets/taller/match-light.webp" width="400" alt="Dos paneles con cinco barras cada uno. Una línea de luz los recorre y une las barras que coinciden. Una pareja no cuadra: se pone naranja y levanta una bandera hasta que las dos miden lo mismo.">
</picture>
</a>

**Cuadro de ingresos.** Lee la hoja maestra cada hora y los cobros de Finanzas cada día, y los cruza factura a factura, no por totales. El aviso se cierra por sí solo en cuanto las dos coinciden. Con facturas inventadas, [puedes cuadrarlas tú](https://motionforge-gamma.vercel.app/taller/prophero#cuadra). [Gira su máquina](assets/solids/match.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/taller/prophero#6">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/terms-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/terms-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/terms-dark.avif">
  <source type="image/avif" srcset="assets/taller/terms-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/terms-dark.webp">
  <img align="right" src="assets/taller/terms-light.webp" width="400" alt="Unas casitas avanzan por una cinta bajo tres brazos. Cada brazo enciende una línea del contrato que hay detrás y deja caer una moneda en la bandeja de la casa.">
</picture>
</a>

**Ingresos según contrato.** Cada condición es una regla que se aplica venta a venta. El resultado sale junto a las cifras de la base de datos y del equipo, y se ve de qué condición viene una diferencia. [Gira su máquina](assets/solids/terms.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/taller/prophero#7">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/funnel-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/funnel-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/funnel-dark.avif">
  <source type="image/avif" srcset="assets/taller/funnel-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/funnel-dark.webp">
  <img align="right" src="assets/taller/funnel-light.webp" width="400" alt="Unas bolas naranjas bajan dando vueltas por un embudo de cuatro anillos y salen de color cian. Al lado, un mapa con cuatro chinchetas; una es naranja y no deja de avisar.">
</picture>
</a>

**Embudo de captación.** Una definición por etapa, cuántos contactos hay en cada una, en total y por zonas, y un resumen de la quincena listo para pegar en un correo. No contacta con nadie. [Gira su máquina](assets/solids/funnel.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/taller/prophero#8">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/dates-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/dates-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/dates-dark.avif">
  <source type="image/avif" srcset="assets/taller/dates-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/dates-dark.webp">
  <img align="right" src="assets/taller/dates-light.webp" width="400" alt="Una casita sobre una regla de días y, detrás, tres señales: un papel, un rayo y una llave. Un puntero mueve la casa; las señales se ponen naranjas, van detrás y vuelven a cian cuando recuperan su distancia.">
</picture>
</a>

**Plazos para el cliente.** Cada fecha se cuenta en días desde el final de la obra: el real, si ya ha acabado, y si no el previsto, y dice cuál es. Avisa si falta una fecha o si algo saldría antes de acabar la obra. Un botón copia el bloque entero. [Gira su máquina](assets/solids/dates.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/taller/prophero#9">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/brief-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/brief-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/brief-dark.avif">
  <source type="image/avif" srcset="assets/taller/brief-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/brief-dark.webp">
  <img align="right" src="assets/taller/brief-light.webp" width="400" alt="Tres líneas salen de una hoja larga en naranja y se posan en una página corta en cian. Una lupa las repasa de una en una y deja una marca de visto.">
</picture>
</a>

**Resumen para dirección.** Compara la actualización nueva con la anterior y pone delante lo que tiene fecha cercana y dinero en juego. Una persona lo revisa en pantalla antes de que salga a ningún sitio. [Gira su máquina](assets/solids/brief.stl).

<br clear="all">

<a href="https://motionforge-gamma.vercel.app/taller/prophero#10">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/invoice-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/invoice-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/invoice-dark.avif">
  <source type="image/avif" srcset="assets/taller/invoice-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/invoice-dark.webp">
  <img align="right" src="assets/taller/invoice-light.webp" width="400" alt="Los importes de una hoja se apilan en naranja junto a una torre cian, el total. Una regla apoyada en las dos sale torcida: falta uno, que estaba más abajo en la hoja. Al llegar encaja, la regla queda recta y la pila se vuelve cian.">
</picture>
</a>

**De la hoja a la factura.** Primero, un estudio de qué hay en cada pestaña y de dónde sale cada columna. Después, un piloto con un proyecto: una fila que lee su hoja con fórmulas. La primera suma no daba: faltaban unos gastos pequeños, apuntados más abajo. Sin el control, nadie los habría echado en falta. [Gira su máquina](assets/solids/invoice.stl).

<br clear="all">

</details>

<details>
<summary>Las decisiones que hay detrás</summary>

- **El informe no depende de la IA.** Si el modelo falla, o alguien cambia una nota después de resumirla, sale la nota original.
- **Las herramientas leen; las personas deciden.** Nunca escriben en la hoja de un equipo, y lo que una persona pone a mano manda.
- **Si dos fuentes no coinciden, la herramienta lo dice.** No elige una: enseña la diferencia y prepara la pregunta para quien puede contestarla.
- **Un hueco es un hueco.** Lo que nadie ha estimado todavía sale como que falta. Contarlo como cero daría un total redondo, y falso.
- **Con pruebas, como un producto.** Solo Preparación de lanzamientos pasa más de 600 pruebas automáticas, y más de 100 en un navegador de verdad, antes de cada cambio.

</details>

## Proyectos

Lo que construyo fuera del trabajo, en abierto. Cada uno es una máquina que hace lo que hace el proyecto. Lo naranja entra; lo cian sale. Cinco de ellos [se abren en 3D](https://motionforge-gamma.vercel.app/taller): gíralos, páralos y pulsa sus piezas.

Esos cinco tienen además algo que probar en el navegador: [evolucionar un controlador](https://motionforge-gamma.vercel.app/taller/coolevolve#evoluciona), [puntuar una oferta](https://motionforge-gamma.vercel.app/taller/job-hunt-copilot#puntua), [poner precio a un contrato](https://motionforge-gamma.vercel.app/taller/quant-vol-stack#precio), [hacer un vídeo con tu título](https://motionforge-gamma.vercel.app/galeria/revelado#lo-tuyo) o [mover los números de una planta](https://oleacarb.vercel.app/#simulador).

Y cada uno tiene una historia de pocos minutos: [el controlador que subía la factura](https://github.com/carloslopezparga/coolevolve/blob/main/docs/CASE_STUDY.es.md), [una ventaja del +10 % que no existía](https://github.com/carloslopezparga/quant-vol-stack/blob/main/docs/CASE_STUDY.es.md), [lo que dice una oferta y lo que quiere decir](https://github.com/carloslopezparga/job-hunt-copilot/blob/main/docs/CASE_STUDY.es.md), [el mismo segundo en todas partes](https://github.com/carloslopezparga/motionforge/blob/main/docs/CASE_STUDY.es.md) y [una web que dice lo mismo que su memoria](https://github.com/carloslopezparga/oleacarb-project/blob/main/docs/CASE_STUDY.es.md).

<a href="https://github.com/carloslopezparga/coolevolve/blob/main/README.es.md">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/racks-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/racks-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/racks-dark.avif">
  <source type="image/avif" srcset="assets/taller/racks-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/racks-dark.webp">
  <img align="right" src="assets/taller/racks-light.webp" width="440" alt="Una pequeña sala de servidores: bolas cian de aire frío entran por el suelo en los armarios y salen naranjas hacia los ventiladores de la refrigeración; delante, una página de código.">
</picture>
</a>

### [CoolEvolve](https://github.com/carloslopezparga/coolevolve/blob/main/README.es.md) &nbsp;·&nbsp; [en 3D](https://motionforge-gamma.vercel.app/taller/coolevolve)

Un agente de IA que escribe, prueba y evoluciona controladores en código que se puede leer. Primera misión: refrigerar centros de datos. Es mi Trabajo de Fin de Grado. El motor funciona, y en simulación [el ganador de su primera tanda](https://github.com/carloslopezparga/coolevolve/blob/main/engine/README.es.md#la-primera-tanda) ahorra un 32,8 % de la electricidad de frío en 18 líneas de Python. En el navegador puedes [mirar cómo decide](https://motionforge-gamma.vercel.app/taller/coolevolve#ganador), línea a línea, o [evolucionar uno de juguete](https://motionforge-gamma.vercel.app/taller/coolevolve#evoluciona).

<sub>Python · LLMs · Sinergym + EnergyPlus</sub>

<br clear="all">

<details>
<summary>Cómo funciona, y qué puede salir mal</summary>

- **El bucle.** Un LLM propone controladores en Python, un simulador hace funcionar el centro de datos con cada uno, y de los mejores sale la siguiente generación.
- **Lo que sale** es un programa corto que un ingeniero puede leer y auditar, no una red que nadie entiende.
- **Frente a dos redes** con la misma planta y las mismas semanas para aprender, ahorra más y respeta el límite de temperatura. [Ellas se lo saltan en el examen](https://github.com/carloslopezparga/coolevolve/blob/main/engine/README.es.md#frente-a-las-redes).
- **Lo que puede salir mal** es la nota, porque el agente se aprovechará de todo lo que se mida. En el modelo del propio banco de pruebas, un controlador que solo calienta las salas gasta un 16 % menos en frío y [hace que todo el edificio pague un 13 % más](https://github.com/carloslopezparga/coolevolve/blob/main/engine/README.es.md#qué-cuenta-como-mejor).
- **En qué punto está.** Una tanda, en un solo edificio simulado: [lo que eso no demuestra](https://github.com/carloslopezparga/coolevolve/blob/main/engine/README.es.md#lo-que-no-demuestra). El diseño está [escrito](https://github.com/carloslopezparga/coolevolve/blob/main/docs/PROJECT.md), con sus riesgos y sus fuentes.

</details>

<a href="https://github.com/carloslopezparga/job-hunt-copilot/blob/main/README.es.md">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/sorter-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/sorter-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/sorter-dark.avif">
  <source type="image/avif" srcset="assets/taller/sorter-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/sorter-dark.webp">
  <img align="left" src="assets/taller/sorter-light.webp" width="440" alt="Las ofertas salen de un mueble con tres cajones, recorren un raíl a través de un anillo que las lee, y solo la que encaja llega a la bandeja de borradores; las demás caen en una caja naranja.">
</picture>
</a>

### [Job Hunt Copilot](https://github.com/carloslopezparga/job-hunt-copilot/blob/main/README.es.md) &nbsp;·&nbsp; [en 3D](https://motionforge-gamma.vercel.app/taller/job-hunt-copilot)

Lee tablones públicos de empleo (Greenhouse, Lever, Ashby), puntúa cada oferta contra tu perfil y redacta la candidatura. Nunca la envía por su cuenta. Este es [un informe que escribe](https://motionforge-gamma.vercel.app/demo/job-hunt/report.html).

<sub>Python · SQLite · bot de Telegram · pytest</sub>

<br clear="all">

<details>
<summary>Cómo se puntúa una oferta</summary>

- **Siete criterios suman 100:** puesto, contrato, sitio, habilidades, sector, fechas, y si es en remoto o presencial. Después, el sitio pesa sobre el total.
- **Hay cosas que la descartan.** Un idioma que no hablas, o unas prácticas presenciales a mitad de curso, y no pasa de 40.
- **Cada nota dice por qué,** en una línea. Las reglas se han probado con 12.539 ofertas reales, y puedes [probarlas](https://motionforge-gamma.vercel.app/taller/job-hunt-copilot#puntua) con una tuya.
- **Lo difícil es leer.** *Remote* puede no ser remoto desde aquí, y *French* puede ser solo un plus: [lo que una oferta dice y lo que quiere decir](https://github.com/carloslopezparga/job-hunt-copilot/blob/main/docs/CASE_STUDY.es.md).
- **Los borradores solo usan datos que has escrito tú.** Un LLM puede darles otra forma, y un filtro tira cualquier texto que añada un número, un nombre o un enlace.

</details>

<a href="https://github.com/carloslopezparga/quant-vol-stack/blob/main/README.es.md">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/slices-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/slices-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/slices-dark.avif">
  <source type="image/avif" srcset="assets/taller/slices-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/slices-dark.webp">
  <img align="right" src="assets/taller/slices-light.webp" width="440" alt="Doce láminas translúcidas en fila, cada una la densidad de una t de Student: altas y estrechas a 3 minutos, bajas y anchas a 14, partidas por el precio a batir en una mitad cian (Up) y otra naranja (Down).">
</picture>
</a>

### [Quant Vol Stack](https://github.com/carloslopezparga/quant-vol-stack/blob/main/README.es.md) &nbsp;·&nbsp; [en 3D](https://motionforge-gamma.vercel.app/taller/quant-vol-stack)

Calcula el precio de los mercados Up/Down de 5 y 15 minutos de Polymarket con volatilidad HAR y una t de Student. Solo simula, sin dinero real. La escultura es el modelo ajustado: una lámina por horizonte, de 3 a 14 minutos. Puedes [ponerle precio tú](https://motionforge-gamma.vercel.app/taller/quant-vol-stack#precio) con la misma fórmula, o [abrir el panel](https://motionforge-gamma.vercel.app/demo/quant/panel.html?lang=es) con datos inventados.

<sub>Python · HAR · t de Student · WebSockets</sub>

<br clear="all">

<details>
<summary>En qué acierta, y en qué no</summary>

- **Las probabilidades son buenas.** En 1,51 millones de decisiones que no había visto, su pérdida logarítmica es un 6–7 % mejor que la del modelo ingenuo, y mejor en [cada uno de los 20 meses](https://motionforge-gamma.vercel.app/taller/quant-vol-stack#backtest), que puedes recorrer uno a uno.
- **No ganan al mercado.** La mejor regla de un estudio daba un +10 % por dólar; sin cambiar nada, en siete días nuevos dio cero. [Cómo lo descubrí](https://github.com/carloslopezparga/quant-vol-stack/blob/main/docs/CASE_STUDY.es.md).
- **El simulador** opera con dinero inventado contra el libro de órdenes en directo, con comisiones.

</details>

<a href="https://github.com/carloslopezparga/motionforge/blob/main/README.es.md">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/forge-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/forge-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/forge-dark.avif">
  <source type="image/avif" srcset="assets/taller/forge-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/forge-dark.webp">
  <img align="left" src="assets/taller/forge-light.webp" width="440" alt="Un núcleo naranja facetado gira dentro de dos anillos; una ventana de navegador y un teléfono enseñan el mismo objeto en el mismo instante, movidos por un único cabezal sobre una línea de tiempo.">
</picture>
</a>

### [MotionForge](https://github.com/carloslopezparga/motionforge/blob/main/README.es.md) &nbsp;·&nbsp; [galería en directo](https://motionforge-gamma.vercel.app/galeria) &nbsp;·&nbsp; [en 3D](https://motionforge-gamma.vercel.app/taller/motionforge)

Plantilla de código abierto para motion graphics en 3D: animas una escena una vez, con una sola línea de tiempo, y salen la página web y el vídeo.

<sub>TypeScript · React Three Fiber · GSAP · Remotion</sub>

<br clear="all">

<details>
<summary>Una línea de tiempo, dos salidas: cómo</summary>

- **Una escena se dibuja en su pose final** y no se mueve. Una función pone todo el movimiento en una timeline de GSAP.
- **La web reproduce esa timeline.** El vídeo se la pide fotograma a fotograma, así que el mismo segundo es la misma imagen en todas partes. [Lo que hace falta para eso](https://github.com/carloslopezparga/motionforge/blob/main/docs/CASE_STUDY.es.md).
- **Siete formatos y veinte plantillas** para empezar. En un vídeo con voz, cada golpe cae en su palabra.
- **Pruébalo:** [escribe tu título](https://motionforge-gamma.vercel.app/galeria/revelado#lo-tuyo) y tu navegador hace el vídeo, o [abre la timeline](https://motionforge-gamma.vercel.app/galeria/datos#timeline) de uno de ellos y arrástrala.

</details>

<a href="https://github.com/carloslopezparga/oleacarb-project/blob/main/README.es.md">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/kiln-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/kiln-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/kiln-dark.avif">
  <source type="image/avif" srcset="assets/taller/kiln-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/kiln-dark.webp">
  <img align="right" src="assets/taller/kiln-light.webp" width="440" alt="Huesos de aceituna suben por una cinta a un horno rotatorio con bandas al rojo, el carbón negro cae en una bandeja y al lado se carga una batería en cian.">
</picture>
</a>

### [Oleacarb](https://github.com/carloslopezparga/oleacarb-project/blob/main/README.es.md) &nbsp;·&nbsp; [web en directo](https://oleacarb.vercel.app) &nbsp;·&nbsp; [en 3D](https://motionforge-gamma.vercel.app/taller/oleacarb)

Proyecto de universidad en equipo: una planta que convierte hueso de aceituna en hard carbon para baterías de ion-sodio. La web tiene un diagrama del proceso en marcha, la planta en 3D y un Monte Carlo de sus cuentas.

<sub>Astro · Svelte · d3 · three.js</sub>

<br clear="all">

<details>
<summary>La planta en números</summary>

- **Lo que entra y lo que sale.** 24.157 toneladas de hueso de aceituna al año se convierten en 4.071 de hard carbon.
- **El dinero.** 71 millones de euros para construirla (±30 %). No gana ni pierde si el hard carbon se vende a 6,30 € el kilo.
- **El riesgo.** En el Monte Carlo, el 79 % de los futuros termina con un valor actual neto positivo.
- **Mueve los números tú** en [el simulador](https://oleacarb.vercel.app/#simulador). Sus resultados se comprueban contra el modelo de la memoria del equipo: [cómo, y con cuánta precisión](https://github.com/carloslopezparga/oleacarb-project/blob/main/docs/CASE_STUDY.es.md).

</details>

<a href="https://github.com/carloslopezparga/portfolio">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/network-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/network-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/network-dark.avif">
  <source type="image/avif" srcset="assets/taller/network-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/network-dark.webp">
  <img align="left" src="assets/taller/network-light.webp" width="440" alt="Una red neuronal montada como un instrumento de mesa: pulsos de luz cruzan cuatro capas de bolas, de cian a naranja.">
</picture>
</a>

### [Portfolio](https://github.com/carloslopezparga/portfolio)

Mi web, en dos idiomas y todavía en marcha: una red neuronal en 3D y un agente de IA que contesta preguntas sobre mi trabajo.

<sub>Next.js · three.js · API de Claude</sub>

<br clear="all">

<a href="https://github.com/carloslopezparga/handover-demo/blob/main/README.es.md">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/record-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/record-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/record-dark.avif">
  <source type="image/avif" srcset="assets/taller/record-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/record-dark.webp">
  <img align="right" src="assets/taller/record-light.webp" width="440" alt="Una casa, un panel en el que se rellenan cinco campos de uno en uno y una barrera que solo se abre para la carpeta cuando están los cinco.">
</picture>
</a>

### [Handover demo](https://github.com/carloslopezparga/handover-demo/blob/main/README.es.md) &nbsp;·&nbsp; [demo en directo](https://handover-demo.vercel.app)

Prototipo de una ficha de vivienda que no deja firmar hasta que están todos los campos obligatorios, y que luego escribe el traspaso sola. Datos ficticios.

<sub>Next.js · TypeScript · Tailwind CSS</sub>

<br clear="all">

<details>
<summary>Seis más, sin repositorio público</summary>

Al pulsar una máquina se abre en el visor 3D de GitHub, y ahí se puede girar.

<a href="assets/solids/payouts.stl">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/payouts-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/payouts-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/payouts-dark.avif">
  <source type="image/avif" srcset="assets/taller/payouts-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/payouts-dark.webp">
  <img align="right" src="assets/taller/payouts-light.webp" width="400" alt="Unas entradas naranjas saltan a una hoja de cálculo, junto a una bola de espejos. Sus filas se llenan y caen monedas cian en tres platillos: cinco para el micrófono, tres para la puerta y dos para la persona.">
</picture>
</a>

**Pagos de eventos** (Classy Night Society). Un sistema en Excel y VBA que calcula lo que se le debe a cada artista, sala y persona del staff, según su acuerdo. El ciclo de pagos pasó a durar un 80 % menos.

<br clear="all">

<a href="assets/solids/office.stl">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/office-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/office-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/office-dark.avif">
  <source type="image/avif" srcset="assets/taller/office-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/office-dark.webp">
  <img align="right" src="assets/taller/office-light.webp" width="400" alt="Tres robots pequeños teclean en sus mesas. El del medio se da la vuelta y levanta la mano bajo un bocadillo naranja; un puntero lo pulsa, el bocadillo se vuelve cian con una marca de visto y el robot sigue trabajando.">
</picture>
</a>

**Oficina 3D** (a medias). Una oficina en miniatura en la que cada mesa es un proyecto y cada personaje un agente de programación, en directo. Se ve cuál está esperando una respuesta.

<br clear="all">

<a href="assets/solids/inbox.stl">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/inbox-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/inbox-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/inbox-dark.avif">
  <source type="image/avif" srcset="assets/taller/inbox-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/inbox-dark.webp">
  <img align="right" src="assets/taller/inbox-light.webp" width="400" alt="Tres bloques unidos por cables. Unos sobres naranjas caen en el primero, la estrella del segundo gira mientras le llegan chispas de luz y del tercero sale una página cian.">
</picture>
</a>

**Resumen del correo** (primera versión). Mi primer flujo de n8n: recoge el correo del día, se lo pasa a Claude y deja un resumen en la bandeja. Nunca contesta por mí.

<br clear="all">

<a href="assets/solids/odds.stl">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/odds-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/odds-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/odds-dark.avif">
  <source type="image/avif" srcset="assets/taller/odds-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/odds-dark.webp">
  <img align="right" src="assets/taller/odds-light.webp" width="400" alt="Una balanza delante de tres paneles con precios que cambian. Dos monedas naranjas saltan al lado que pesa menos hasta que los dos pesan igual; entonces todo se vuelve cian y sale volando un avión de papel.">
</picture>
</a>

**Detector de arbitraje** (prototipo). Lee cuotas en directo en varias plataformas y avisa por Telegram cuando un buen reparto ganaría salga lo que salga.

<br clear="all">

<a href="assets/solids/signs.stl">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/signs-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/signs-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/signs-dark.avif">
  <source type="image/avif" srcset="assets/taller/signs-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/signs-dark.webp">
  <img align="right" src="assets/taller/signs-light.webp" width="400" alt="Unas señales de tráfico pasan por una carretera pequeña, delante de una cámara. Una red de bolas se ilumina de izquierda a derecha y en un panel aparece en cian la forma de la señal: un triángulo, un círculo o un octógono.">
</picture>
</a>

**CS50 AI** (curso terminado). Los proyectos de Harvard: una red que reconoce señales de tráfico, un jugador de Nim que aprende contra sí mismo, redes bayesianas, búsqueda y un vistazo a en qué se fija BERT.

<br clear="all">

<a href="assets/solids/lathe.stl">
<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/lathe-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/lathe-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/lathe-dark.avif">
  <source type="image/avif" srcset="assets/taller/lathe-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/lathe-dark.webp">
  <img align="right" src="assets/taller/lathe-light.webp" width="400" alt="Un torno hace girar una barra naranja. La herramienta quita lo que sobra en cuatro fases, con una luz para cada una, y deja una pieza cian con cuatro anchuras que acaba en una bandeja.">
</picture>
</a>

**Una pieza en acero 316L** (ETSII-UPM). El proceso completo para mecanizarla, en cuatro fases, con planos y un libro de Excel que calcula tiempos y coste.

<br clear="all">

</details>

## Herramientas

- **Lenguajes.** Python, TypeScript, SQL
- **IA y automatización.** API de Claude, Claude Code, agentes con LLM, n8n, Airtable, bots de Telegram, GitHub Actions
- **Web.** Next.js, Astro, Svelte, Tailwind CSS, d3, Supabase, Vercel
- **3D y movimiento.** three.js, React Three Fiber, GSAP, Remotion, Blender
- **Datos y pruebas.** SQLite, modelos HAR y t de Student, pytest, Playwright

<details>
<summary>Cómo se hacen las máquinas</summary>

<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: reduce)" srcset="assets/taller/stages-dark.webp">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/taller/stages-light.webp">
  <source type="image/avif" media="(prefers-color-scheme: dark)" srcset="assets/taller/stages-dark.avif">
  <source type="image/avif" srcset="assets/taller/stages-light.avif">
  <source media="(prefers-color-scheme: dark)" srcset="assets/taller/stages-dark.webp">
  <img src="assets/taller/stages-light.webp" width="100%" alt="La máquina del principio de la página, trabajando, dividida por dos líneas inclinadas que van y vienen. A la izquierda es solo una malla de líneas; en el centro, escayola gris con luz y sombra; a la derecha tiene sus colores.">
</picture>

A la izquierda, la malla que escribe el código. En el centro, la misma en escayola, bajo los focos. A la derecha, terminada. Son escenas escritas en Python y renderizadas con Blender, con trazado de rayos, en GitHub Actions: [el código](scripts/blender/README.md) (en inglés), o [paso a paso](https://motionforge-gamma.vercel.app/taller/como-se-hace) con una delante.

</details>

---

<sub>Las imágenes siguen tu tema, y se quedan quietas si prefieres menos movimiento.</sub>
