import sys, os
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "manuales")

CSS = r"""
/* VOICE everyday institucional, claro y amable
   IDEA la tarjeta-instructivo plastificada que se pega junto al computador: pasos numerados con la pantalla real dibujada
   PICTURE una grilla de mini-pantallas de la app, una por paso, cada una mostrando el botón o el estado exacto
   COLOUR blanco, navy UGM #1A1D47 en bandas, acento por rol (cyan estudiante / lavanda docente), rojo alerta
   TYPE Space Grotesk + Inter
   LAYOUT laptop: banda título + grilla 4x2 de pasos + banda de reglas; 720px: 2 columnas; teléfono: 1 columna */
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0f1230);--ink:light-dark(#1e2242,#eef1fb);--soft:light-dark(#5b6374,#a9b3cc);--navy:#1a1d47;--card:light-dark(#f3f6fc,#181c45);--line:light-dark(#dfe4f0,#2a3068);--scr:light-dark(#ffffff,#0c0f2b);--crit:#ef4444;--warn:#f59e0b;--info:#3b82f6;--ok:#22c55e}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Inter,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:"Space Grotesk",Inter,sans-serif;letter-spacing:-.02em;line-height:1.05;margin:0}
h1{font-size:clamp(34px,5vw,52px);text-wrap:balance}
h2{font-size:clamp(24px,2.6vw,30px);margin-bottom:16px}
h3{font-size:19px;line-height:1.2;margin:0 0 4px}
p{margin:0}
.wrap{max-width:1240px;margin:0 auto}
.band{padding:clamp(28px,4vw,52px) max(5vw,16px)}
.top{background:var(--navy);color:#fff}
.top .wrap{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:20px 40px;align-items:end}
.brand{font:700 19px "Space Grotesk",sans-serif}.brand b{color:#00bbff}
.role{display:inline-block;margin:16px 0 10px;padding:4px 12px;border-radius:99px;background:var(--acc);color:#0b0e2a;font-weight:700;font-size:14px}
.top p{color:#c9d3ef;max-width:54ch;margin-top:12px;font-size:17px}
.sum{display:flex;gap:28px}
.sum div{text-align:right}
.sum b{display:block;font:700 clamp(34px,4vw,46px) "Space Grotesk",sans-serif;color:var(--acc);line-height:1}
.sum span{font-size:14px;color:#c9d3ef}
.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px}
.step{position:relative;display:flex;flex-direction:column;gap:12px}
.num{display:flex;align-items:center;gap:10px}
.num b{flex:none;width:40px;height:40px;border-radius:50%;background:var(--acc);color:#0b0e2a;display:grid;place-items:center;font:700 18px "Space Grotesk",sans-serif}
.num i{flex:1;height:3px;border-radius:2px;background:color-mix(in srgb,var(--acc) 40%,transparent)}
.step:last-child .num i{background:none}
.step p{font-size:14.5px;color:var(--soft)}
.step p strong{color:var(--ink)}
/* mini pantalla */
.scr{aspect-ratio:16/11;border-radius:12px;background:var(--scr);border:1px solid var(--line);box-shadow:0 1px 0 var(--line),0 10px 24px -16px #1a1d4766;overflow:hidden;display:flex;flex-direction:column}
.bar{height:22px;flex:none;background:var(--card);border-bottom:1px solid var(--line);display:flex;align-items:center;gap:5px;padding:0 9px}
.bar i{width:7px;height:7px;border-radius:50%;background:var(--line)}
.bar em{margin-left:8px;font-style:normal;font-size:11px;color:var(--soft);white-space:nowrap;overflow:hidden}
.in{flex:1;padding:12px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:8px;font-size:13px;position:relative}
.btn{padding:7px 12px;border-radius:7px;background:var(--navy);color:#fff;font-weight:600;font-size:13px;white-space:nowrap;display:inline-flex;align-items:center;gap:7px}
:root[data-theme=dark] .btn{background:#2f3a85}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .btn{background:#2f3a85}}
.btn.c{background:#00bbff;color:#06222e}.btn.r{background:var(--crit)}.btn.o{background:none;border:1px solid var(--line);color:var(--ink)}
.ms{display:grid;grid-template-columns:6px 6px;gap:2px}.ms i{width:6px;height:6px}
.fld{width:86%;border:1px solid var(--line);border-radius:6px;padding:4px 8px;font-size:11.5px;color:var(--soft);background:var(--bg)}
.fld b{color:var(--ink);font-weight:600}
.code{display:flex;gap:4px}
.code span{width:26px;height:32px;border:2px solid var(--line);border-radius:6px;display:grid;place-items:center;font:700 16px "Space Grotesk",sans-serif}
.code span.f{border-color:#00bbff}
.ticket{padding:8px 16px;border:2px dashed var(--acc);border-radius:10px;font:700 26px "Space Grotesk",sans-serif;letter-spacing:.14em;white-space:nowrap}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:5px;width:100%}
.tiles div{aspect-ratio:4/3;border-radius:5px;background:linear-gradient(160deg,#2b3470,#1a1d47);position:relative}
.tiles div::after{content:"";position:absolute;left:38%;top:28%;width:24%;aspect-ratio:1;border-radius:50%;background:#9fb0ff}
.tiles div.a{outline:2px solid var(--crit)}
.tiles div.a::before{content:"2";position:absolute;right:3px;top:3px;z-index:1;width:15px;height:15px;border-radius:50%;background:var(--crit);color:#fff;font-size:10px;font-weight:700;display:grid;place-items:center}
.stats{display:flex;gap:6px;width:100%}
.stats span{flex:1;border-radius:5px;background:var(--card);padding:3px 6px;font-size:10.5px;color:var(--soft);white-space:nowrap}
.stats b{display:block;font-size:14px;color:var(--ink)}
.al{width:100%;display:flex;flex-direction:column;gap:5px}
.al div{display:grid;grid-template-columns:auto minmax(0,1fr) 28px;gap:7px;align-items:center;font-size:11.5px;border:1px solid var(--line);border-radius:6px;padding:4px 6px}
.chip{font-size:10px;font-weight:700;padding:2px 6px;border-radius:99px;color:#fff;white-space:nowrap}
.ph{height:20px;border-radius:4px;background:linear-gradient(160deg,#2b3470,#1a1d47)}
.big{width:100%;flex:1;border-radius:6px;background:linear-gradient(160deg,#2b3470,#1a1d47);position:relative;min-height:52px}
.big::after{content:"";position:absolute;left:44%;top:22%;width:12%;aspect-ratio:1;border-radius:50%;background:#9fb0ff}
.row{display:flex;gap:6px;width:100%;align-items:center}
.row .fld{flex:1;width:auto}
.modal{width:88%;border:1px solid var(--line);border-radius:8px;padding:9px;background:var(--bg);display:flex;flex-direction:column;gap:7px;align-items:center;text-align:center;box-shadow:0 8px 20px -12px #0006}
.modal b{font-size:13px}
.dim{position:absolute;inset:0;background:#1a1d4722}
.list{width:100%;display:flex;flex-direction:column;gap:4px}
.list div{display:flex;justify-content:space-between;gap:6px;font-size:11.5px;border-bottom:1px solid var(--line);padding:3px 0}
.list span{color:var(--soft);white-space:nowrap}
.cam{width:78%;aspect-ratio:4/3;border-radius:8px;background:linear-gradient(160deg,#2b3470,#1a1d47);position:relative;overflow:hidden}
.cam .face{position:absolute;left:22%;top:20%;width:24%;aspect-ratio:1;border-radius:50%;background:#e8c4a6}
.cam .body{position:absolute;left:12%;top:58%;width:44%;height:60%;border-radius:40% 40% 0 0;background:#3c4a9a}
.cam .id{position:absolute;right:12%;top:30%;width:34%;aspect-ratio:1.58;border-radius:4px;background:#f4f6fb;border:2px solid #00bbff}
.cam .id::before{content:"";position:absolute;left:8%;top:18%;width:28%;height:58%;border-radius:2px;background:#c9d3ef}
.cam .id::after{content:"";position:absolute;left:44%;top:24%;width:46%;height:5px;border-radius:2px;background:#9aa6c7;box-shadow:0 10px 0 #c9d3ef,0 20px 0 #c9d3ef}
.cam .rec{position:absolute;left:6px;top:6px;font-size:10px;font-weight:700;color:#fff;background:var(--crit);border-radius:4px;padding:1px 5px}
.pick{width:92%;display:grid;grid-template-columns:repeat(3,1fr);gap:5px}
.pick div{border:2px solid var(--line);border-radius:6px;padding:4px;font-size:10px;text-align:center;color:var(--soft)}
.pick div::before{content:"";display:block;aspect-ratio:16/10;border-radius:3px;background:var(--card);margin-bottom:3px}
.pick div.s{border-color:#00bbff;color:var(--ink);font-weight:700}
.tabs{width:100%;display:flex;gap:4px}
.tabs span{flex:1;font-size:10.5px;padding:3px 6px;border-radius:5px 5px 0 0;background:var(--card);white-space:nowrap;overflow:hidden;color:var(--soft)}
.tabs span.on{background:#00bbff;color:#06222e;font-weight:700}
.bb{width:100%;flex:1;border:1px solid var(--line);border-radius:0 0 6px 6px;padding:8px;display:flex;flex-direction:column;gap:5px;position:relative}
.bb i{height:6px;border-radius:3px;background:var(--line)}
.mirror{position:absolute;right:6px;top:6px;width:44px;aspect-ratio:4/3;border-radius:5px;background:linear-gradient(160deg,#2b3470,#1a1d47);border:2px solid var(--crit)}
.pill{font-size:11px;font-weight:700;color:var(--ok);display:inline-flex;align-items:center;gap:6px}
.pill::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--ok)}
.doc{width:80%;display:flex;flex-direction:column;gap:5px;text-align:left}
.doc i{height:5px;border-radius:3px;background:var(--line)}
.tick{display:flex;align-items:center;gap:6px;font-size:11.5px;font-weight:600}
.tick::before{content:"✓";width:15px;height:15px;border-radius:4px;background:#00bbff;color:#06222e;font-size:11px;display:grid;place-items:center}
.kit{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;width:100%}
.kit div{display:flex;flex-direction:column;align-items:center;gap:5px;font-size:11px;text-align:center;color:var(--soft)}
.kit svg{width:38px;height:30px}
.done{width:46px;height:46px;border-radius:50%;background:var(--ok);display:grid;place-items:center;color:#fff;font-size:24px;font-weight:700}
/* reglas */
.alt{background:var(--card)}
.rules{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:14px}
.rule{background:var(--bg);border-radius:12px;padding:16px;border-left:6px solid var(--k)}
.rule b{display:block;font-family:"Space Grotesk",sans-serif;font-size:18px;margin-bottom:4px}
.rule span{font-size:14.5px;color:var(--soft)}
.two{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:28px 40px}
.tip{background:var(--navy);color:#fff;border-radius:12px;padding:18px 20px}
.tip h3{color:var(--acc);margin-bottom:8px}
.tip ul{margin:0;padding-left:18px;font-size:15px;color:#dfe5f7}
.tip li{margin:4px 0}
footer{font-size:14px;color:var(--soft)}
@media(max-width:1100px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.step:nth-child(2n) .num i{background:none}}
@media(max-width:820px){.two{grid-template-columns:minmax(0,1fr)}}
@media(max-width:600px){.grid{grid-template-columns:minmax(0,1fr)}.num i{display:none}.top .wrap{grid-template-columns:minmax(0,1fr)}.sum div{text-align:left}}
"""

def page(title, role, acc, lead, sums, steps, bottom):
    sum_html = "".join(f'<div><b>{n}</b><span>{l}</span></div>' for n, l in sums)
    steps_html = "".join(
        f'<article class="step"><div class="num"><b>{i}</b><i></i></div>'
        f'<div class="scr"><div class="bar"><i></i><i></i><i></i><em>{url}</em></div><div class="in">{scr}</div></div>'
        f'<div><h3>{h}</h3><p>{p}</p></div></article>'
        for i, (h, p, url, scr) in enumerate(steps, 1))
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>:root{{--acc:{acc}}}{CSS}</style></head><body>
<header class="band top"><div class="wrap"><div>
<div class="brand">Procto<b>Team</b> · UGM</div><span class="role">{role}</span>
<h1>{title.replace('ProctoTeam ', '')}</h1><p>{lead}</p></div>
<div class="sum">{sum_html}</div></div></header>
<section class="band"><div class="wrap grid">{steps_html}</div></section>
{bottom}
<footer class="band"><div class="wrap">ProctoTeam · Universidad Gabriela Mistral · Infografía de uso, diciembre 2026. Las pantallas son representaciones simplificadas de la plataforma.</div></footer>
</body></html>"""

MS = '<span class="ms"><i style="background:#f25022"></i><i style="background:#7fba00"></i><i style="background:#00a4ef"></i><i style="background:#ffb900"></i></span>'
URL = "proctoteam.ugm.cl"

# ---------------- DOCENTE ----------------
doc_steps = [
 ("Inicia sesión", "Entra con <strong>“Iniciar sesión con UGM”</strong> y tu cuenta Microsoft institucional. Si no ves el Portal del Docente, pide el rol a un administrador.",
  URL, f'<b style="font-size:15px">Portal ProctoTeam</b><span class="btn">{MS} Iniciar sesión con UGM</span>'),
 ("Crea la sala", "Completa título, asignatura, sección y duración. Pulsa <strong>“Crear sala y monitorear”</strong>. Solo puedes tener un examen activo a la vez.",
  URL + "/instructor", '<div class="fld">Título <b>Solemne 1</b></div><div class="fld">Asignatura <b>Cálculo I · 004D</b></div><div class="fld">Duración <b>90 min</b></div><span class="btn c">Crear sala y monitorear</span>'),
 ("Comparte el código", "Dicta o copia el código de <strong>6 caracteres</strong>. Está siempre visible en el encabezado del monitor para quienes lleguen tarde.",
  URL + "/live-monitor", '<span style="color:var(--soft);font-size:12px">Código de acceso</span><span class="ticket">AB12CD</span><span class="btn o">Copiar</span>'),
 ("Monitorea en vivo", "Cada estudiante aparece en la grilla con cámara y pantalla. Un <strong>número rojo</strong> indica que acumula alertas.",
  URL + "/live-monitor", '<div class="stats"><span><b>24</b>Activos</span><span><b>41:12</b>Restante</span><span><b style="color:var(--crit)">2</b>Con alertas</span></div><div class="tiles"><div></div><div class="a"></div><div></div><div></div><div></div><div></div></div>'),
 ("Revisa las alertas", "Llegan solas, con hora y <strong>foto de evidencia</strong>. Filtra por Críticas o Advertencias y abre la imagen.",
  URL + "/live-monitor", '<div class="al"><div><span class="chip" style="background:var(--crit)">Crítica</span>Salió de pantalla completa<span class="ph"></span></div><div><span class="chip" style="background:var(--warn)">Advertencia</span>Se perdió la cámara<span class="ph"></span></div><div><span class="chip" style="background:var(--info)">Info</span>Solicitud de ayuda<span class="ph"></span></div></div>'),
 ("Escribe o retira", "Clic en un estudiante para ampliarlo. Envíale un <strong>mensaje</strong> que verá en segundos o, ante una falta grave, <strong>retíralo</strong> (no puede reingresar).",
  URL + "/live-monitor", '<div class="big"></div><div class="row"><span class="fld">Enviar un mensaje a Camila…</span><span class="btn">Enviar</span></div><span class="btn r" style="align-self:flex-end">Retirar de la evaluación</span>'),
 ("Finaliza el examen", "Botón rojo <strong>“Finalizar examen”</strong> y confirma. Cierra la sesión de todos los estudiantes: hazlo cuando hayan enviado en Blackboard.",
  URL + "/live-monitor", '<div class="dim"></div><div class="modal"><b>¿Finalizar el examen?</b><span style="font-size:11.5px;color:var(--soft)">Se cerrarán las 24 sesiones activas.</span><span class="row" style="justify-content:center"><span class="btn o">Cancelar</span><span class="btn r">Sí, finalizar</span></span></div>'),
 ("Revisa el Histórico", "En <strong>“Ver histórico”</strong> encuentras cada examen con sus alertas y fotos. Descarga el <strong>CSV</strong> para tus registros.",
  URL + "/instructor/historic", '<div class="list"><div>Solemne 1 · Cálculo I<span>03-12 · 7 alertas</span></div><div>Control 2 · Álgebra<span>26-11 · 2 alertas</span></div><div>Solemne 1 · Física<span>19-11 · 0 alertas</span></div></div><span class="btn o" style="align-self:flex-end">Exportar CSV</span>'),
]
doc_bottom = """<section class="band alt"><div class="wrap two">
<div><h2>Cómo leer las alertas</h2><div class="rules">
<div class="rule" style="--k:var(--crit)"><b>Crítica</b><span>Salir de pantalla completa, cambiar de pestaña, rostro ausente o más de una persona. Llegan al instante con foto.</span></div>
<div class="rule" style="--k:var(--warn)"><b>Advertencia</b><span>Pérdida temporal de cámara, pantalla o conexión. Suele resolverse sola.</span></div>
<div class="rule" style="--k:var(--info)"><b>Información</b><span>Eventos del sistema y solicitudes de ayuda del estudiante.</span></div>
</div></div>
<div class="tip"><h3>Buenas prácticas</h3><ul>
<li>Crea la sala 10 minutos antes y proyecta el código.</li>
<li>Una alerta no es una falta: revisa la foto antes de actuar.</li>
<li>Avisa por mensaje antes de retirar a alguien.</li>
<li>Finaliza solo cuando todos hayan enviado en Blackboard.</li>
</ul></div></div></section>"""

# ---------------- ESTUDIANTE ----------------
KIT = ('<div class="kit">'
 '<div><svg viewBox="0 0 38 30"><rect x="5" y="3" width="28" height="18" rx="2" fill="#1a1d47"/><circle cx="19" cy="6" r="1.3" fill="#00bbff"/><rect x="1" y="22" width="36" height="4" rx="2" fill="#9aa6c7"/></svg>Computador con cámara</div>'
 '<div><svg viewBox="0 0 38 30"><circle cx="19" cy="15" r="12" fill="#00bbff"/><circle cx="19" cy="15" r="5" fill="#fff"/><circle cx="19" cy="15" r="3" fill="#1a1d47"/></svg>Chrome o Edge</div>'
 '<div><svg viewBox="0 0 38 30"><rect x="3" y="5" width="32" height="20" rx="3" fill="#f4f6fb" stroke="#00bbff" stroke-width="2"/><rect x="7" y="9" width="9" height="12" rx="1" fill="#c9d3ef"/><rect x="19" y="10" width="12" height="2.5" fill="#9aa6c7"/><rect x="19" y="15" width="10" height="2" fill="#c9d3ef"/></svg>Carnet o cédula</div>'
 '</div><span style="font-size:11.5px;color:var(--soft)">Lugar privado, buena luz, Zoom y Teams cerrados</span>')

stu_steps = [
 ("Prepárate", "Ten listo un <strong>computador con cámara</strong>, Chrome o Edge, tu carnet y un lugar donde estés solo. El celular no sirve para rendir.",
  "Antes de empezar", KIT),
 ("Inicia sesión", "Pulsa <strong>“Iniciar sesión con UGM”</strong> y entra con tu correo y clave institucional.",
  URL, f'<b style="font-size:15px">Portal ProctoTeam</b><span class="btn">{MS} Iniciar sesión con UGM</span>'),
 ("Ingresa el código", "En <strong>“Unirse a un examen”</strong> escribe el código de 6 caracteres que te da tu docente.",
  URL + "/student", '<span style="font-size:12px;color:var(--soft)">Código de acceso</span><div class="code"><span class="f">A</span><span class="f">B</span><span class="f">1</span><span class="f">2</span><span class="f">C</span><span class="f">D</span></div><span class="btn c">Unirse al examen</span>'),
 ("Acepta la declaración", "Te comprometes a rendir <strong>solo, sin ayuda ni teléfono</strong>, con cámara y pantalla activas.",
  URL + "/student/exam", '<div class="doc"><b style="font-size:13px">Declaración jurada</b><i></i><i style="width:85%"></i><i style="width:92%"></i><i style="width:60%"></i></div><span class="btn c">Acepto y me comprometo</span>'),
 ("Muestra tu carnet", "Sostenlo <strong>junto a tu rostro</strong>, sin reflejos. Toma la foto y confirma el nombre que leyó el sistema.",
  URL + "/student/exam", '<div class="cam"><span class="face"></span><span class="body"></span><span class="id"></span></div><span class="btn c">Tomar foto del documento</span>'),
 ("Comparte toda la pantalla", "Permite la cámara y en el selector elige <strong>“Toda la pantalla”</strong>, no una ventana. Se activa la pantalla completa.",
  "Elige qué compartir", '<div class="pick"><div>Pestaña</div><div>Ventana</div><div class="s">Toda la pantalla</div></div><span class="row" style="justify-content:flex-end"><span class="btn o">Cancelar</span><span class="btn c">Compartir</span></span>'),
 ("Rinde en Blackboard", "Abre tu prueba con el botón de Blackboard. <strong>No cierres la pestaña de ProctoTeam</strong>: sigue grabando mientras respondes.",
  "Blackboard · Solemne 1", '<div class="tabs"><span>ProctoTeam · Monitoreo</span><span class="on">Blackboard</span></div><div class="bb"><span class="mirror"></span><b style="font-size:12px">Pregunta 4 de 20</b><i style="width:70%"></i><i style="width:55%"></i><i style="width:62%"></i><span class="pill">Monitoreo activo</span></div>'),
 ("Finaliza", "Primero <strong>envía en Blackboard</strong>. Luego vuelve a ProctoTeam y pulsa “Terminé mi examen”. Verás “Monitoreo finalizado”.",
  URL + "/student/exam", '<span class="done">✓</span><b style="font-size:14px">Monitoreo finalizado</b><span class="btn o">Volver al portal</span>'),
]
stu_bottom = """<section class="band alt"><div class="wrap two">
<div><h2>Esto genera una alerta para tu docente</h2><div class="rules">
<div class="rule" style="--k:var(--crit)"><b>Salir de pantalla completa</b><span>Si pasa, vuelve de inmediato con F11.</span></div>
<div class="rule" style="--k:var(--crit)"><b>Cambiar de pestaña</b><span>Solo puedes usar la pestaña de Blackboard del examen.</span></div>
<div class="rule" style="--k:var(--crit)"><b>No mostrar tu rostro</b><span>Quédate frente a la cámara todo el examen.</span></div>
<div class="rule" style="--k:var(--crit)"><b>Otra persona en la sala</b><span>El sistema lo detecta cada pocos segundos.</span></div>
</div></div>
<div class="tip"><h3>¿Algo no funciona?</h3><ul>
<li>Usa el botón <b>“Ayuda”</b> abajo a la izquierda: tu docente lo recibe al instante.</li>
<li>Cámara ocupada: cierra Zoom o Teams y pulsa “Reintentar”.</li>
<li>Si se corta internet, el sistema reconecta solo. No cierres la ventana.</li>
<li>Prueba cámara y conexión unos minutos antes.</li>
</ul></div></div></section>"""

files = {
 "infografia-docente.html": page("ProctoTeam para docentes", "Docente", "#a5b4ff",
   "Ocho pasos para crear la sala, supervisar a tu curso en tiempo real y revisar la evidencia después.",
   [("8", "pasos"), ("1", "examen activo a la vez")], doc_steps, doc_bottom),
 "infografia-estudiante.html": page("ProctoTeam para estudiantes", "Estudiante", "#00bbff",
   "Ocho pasos para rendir tu examen supervisado: tu prueba sigue en Blackboard, ProctoTeam solo vigila.",
   [("8", "pasos"), ("1", "código para unirte")], stu_steps, stu_bottom),
}
for name, html in files.items():
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(html)
    print(name, len(html))
