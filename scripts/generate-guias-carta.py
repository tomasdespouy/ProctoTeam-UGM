"""
Genera las guias rapidas tamano carta (docente y estudiante) de ProctoTeam UGM.
Salida en manuales/: guia-carta-<rol>.html / .jpg (2550x3300, 300 dpi, <1 MB) / .pdf
Requiere: Pillow, playwright (usa Microsoft Edge instalado: channel="msedge").
"""
import base64, io, os
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(ROOT, "manuales")


def data_uri(path, max_w=None, fmt="PNG", invert=False):
    im = Image.open(path)
    if invert:
        from PIL import ImageOps
        im = ImageOps.invert(im.convert("RGB"))
    if max_w and im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    if fmt == "JPEG":
        im.convert("RGB").save(buf, "JPEG", quality=82)
    else:
        im.save(buf, "PNG", optimize=True)
    return f"data:image/{fmt.lower()};base64," + base64.b64encode(buf.getvalue()).decode()


A = {
    "logo": data_uri(os.path.join(ROOT, "manuales", "assets", "ugm-logo-white.png")),
    "letters": data_uri(os.path.join(PUB, "ugm-letters.png"), 700, "JPEG", invert=True),
    "mistral": data_uri(os.path.join(PUB, "gabriela-mistral-sketch.png"), 800, "JPEG", invert=True),
    "est": data_uri(os.path.join(PUB, "Estudiante.png"), 900),
    "doc": data_uri(os.path.join(PUB, "Profesores.png"), 700),
}

# ── Iconos (viewBox 48, trazo navy, relleno cyan) ───────────────────────────
S = 'fill="none" stroke="#1A2242" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'
C = "#00BBFF"
ICON = {
 "login": f'<rect x="9" y="6" width="22" height="36" rx="3" {S}/><path d="M24 24h17M35 18l6 6-6 6" {S}/><rect x="13" y="12" width="6" height="6" fill="#f25022"/><rect x="20" y="12" width="6" height="6" fill="#7fba00"/><rect x="13" y="19" width="6" height="6" fill="#00a4ef"/><rect x="20" y="19" width="6" height="6" fill="#ffb900"/>',
 "form": f'<rect x="8" y="5" width="32" height="38" rx="4" {S}/><rect x="13" y="12" width="22" height="6" rx="2" fill="{C}" opacity=".35"/><rect x="13" y="22" width="22" height="6" rx="2" fill="{C}" opacity=".35"/><rect x="13" y="33" width="14" height="5" rx="2.5" fill="{C}"/><path d="M15 15h10M15 25h14" {S} stroke-width="2"/>',
 "code": f'<path d="M8 9h32a3 3 0 0 1 3 3v6a5 5 0 0 0 0 12v6a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3v-6a5 5 0 0 0 0-12v-6a3 3 0 0 1 3-3z" fill="{C}" opacity=".25"/><path d="M8 9h32a3 3 0 0 1 3 3v6a5 5 0 0 0 0 12v6a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3v-6a5 5 0 0 0 0-12v-6a3 3 0 0 1 3-3z" {S}/><text x="24" y="29" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="9" fill="#1A2242">AB12</text>',
 "grid": f'<rect x="4" y="7" width="40" height="28" rx="3" {S}/><path d="M18 41h12M24 35v6" {S}/><rect x="8" y="11" width="9" height="9" rx="1.5" fill="{C}" opacity=".45"/><rect x="19.5" y="11" width="9" height="9" rx="1.5" fill="{C}" opacity=".45"/><rect x="31" y="11" width="9" height="9" rx="1.5" fill="#EF4444"/><rect x="8" y="22" width="9" height="9" rx="1.5" fill="{C}" opacity=".45"/><rect x="19.5" y="22" width="9" height="9" rx="1.5" fill="{C}" opacity=".45"/><rect x="31" y="22" width="9" height="9" rx="1.5" fill="{C}" opacity=".45"/>',
 "bell": f'<path d="M12 33V22a12 12 0 0 1 24 0v11l4 4H8z" fill="{C}" opacity=".3"/><path d="M12 33V22a12 12 0 0 1 24 0v11l4 4H8z" {S}/><path d="M20 41a4 4 0 0 0 8 0" {S}/><circle cx="37" cy="11" r="6" fill="#EF4444"/>',
 "chat": f'<path d="M6 10a4 4 0 0 1 4-4h22a4 4 0 0 1 4 4v14a4 4 0 0 1-4 4H16l-8 7v-7a4 4 0 0 1-2-4z" fill="{C}" opacity=".3"/><path d="M6 10a4 4 0 0 1 4-4h22a4 4 0 0 1 4 4v14a4 4 0 0 1-4 4H16l-8 7v-7a4 4 0 0 1-2-4z" {S}/><path d="M13 15h16M13 20h10" {S} stroke-width="2"/><circle cx="37" cy="36" r="8" fill="#EF4444"/><path d="M33 36h8" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>',
 "stop": f'<circle cx="24" cy="24" r="18" fill="#EF4444" opacity=".18"/><circle cx="24" cy="24" r="18" {S}/><rect x="17" y="17" width="14" height="14" rx="2.5" fill="#EF4444"/>',
 "folder": f'<path d="M5 13a3 3 0 0 1 3-3h10l4 5h18a3 3 0 0 1 3 3v19a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3z" fill="{C}" opacity=".3"/><path d="M5 13a3 3 0 0 1 3-3h10l4 5h18a3 3 0 0 1 3 3v19a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3z" {S}/><path d="M24 22v11M19 28l5 5 5-5" {S}/>',
 "kit": f'<rect x="6" y="9" width="28" height="19" rx="2.5" {S}/><path d="M2 32h36" {S}/><circle cx="20" cy="12.5" r="1.5" fill="{C}"/><rect x="26" y="22" width="19" height="13" rx="2" fill="#fff" stroke="{C}" stroke-width="2.4"/><rect x="29" y="25" width="5" height="7" rx="1" fill="{C}" opacity=".5"/><path d="M36 26h6M36 30h4" stroke="#1A2242" stroke-width="1.6" stroke-linecap="round"/>',
 "doc": f'<path d="M11 5h18l9 9v29H11z" fill="{C}" opacity=".2"/><path d="M11 5h18l9 9v29H11z" {S}/><path d="M29 5v9h9M16 20h16M16 26h12" {S} stroke-width="2"/><circle cx="33" cy="36" r="8" fill="{C}"/><path d="M29.5 36l2.5 2.5 5-5" stroke="#1A2242" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 "id": f'<circle cx="16" cy="17" r="8" fill="#E8C4A6" stroke="#1A2242" stroke-width="2.4"/><path d="M4 42c0-8 5-13 12-13s12 5 12 13" fill="#3C4A9A" stroke="#1A2242" stroke-width="2.4"/><rect x="24" y="20" width="21" height="14" rx="2" fill="#fff" stroke="{C}" stroke-width="2.6"/><rect x="27" y="23" width="5" height="8" rx="1" fill="{C}" opacity=".5"/><path d="M35 25h7M35 29h5" stroke="#1A2242" stroke-width="1.6" stroke-linecap="round"/>',
 "share": f'<rect x="4" y="7" width="40" height="27" rx="3" fill="{C}" opacity=".2"/><rect x="4" y="7" width="40" height="27" rx="3" {S}/><path d="M18 41h12M24 34v7" {S}/><path d="M17 24l7-7 7 7M24 17v11" {S}/>',
 "tabs": f'<path d="M4 14h40v24a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3z" {S}/><path d="M4 14v-4a3 3 0 0 1 3-3h12l3 7" {S}/><path d="M22 14l3-7h12a3 3 0 0 1 3 3v4" fill="{C}" stroke="#1A2242" stroke-width="2.6" stroke-linejoin="round"/><path d="M10 22h18M10 28h22M10 34h12" {S} stroke-width="2"/><circle cx="37" cy="30" r="3.5" fill="#EF4444"/>',
 "done": f'<circle cx="24" cy="24" r="19" fill="#22C55E"/><path d="M15 24.5l6 6 12-13" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 # iconos de alerta (pie)
 "fs": '<path d="M6 16V6h10M32 6h10v10M42 32v10H32M16 42H6V32" stroke="#fff" stroke-width="3.4" fill="none" stroke-linecap="round"/><path d="M14 14l20 20M34 14L14 34" stroke="#FF6B6B" stroke-width="3.4" stroke-linecap="round"/>',
 "tab": '<path d="M5 15h38v24a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3z" stroke="#fff" stroke-width="3" fill="none"/><path d="M5 15v-5a3 3 0 0 1 3-3h12l3 8" stroke="#fff" stroke-width="3" fill="none"/><path d="M17 28h14M26 23l5 5-5 5" stroke="#FF6B6B" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
 "noface": '<circle cx="24" cy="19" r="9" stroke="#fff" stroke-width="3" fill="none" stroke-dasharray="5 4"/><path d="M9 42c1-8 7-12 15-12s14 4 15 12" stroke="#fff" stroke-width="3" fill="none" stroke-dasharray="5 4"/><path d="M8 8l32 32" stroke="#FF6B6B" stroke-width="3.4" stroke-linecap="round"/>',
 "two": '<circle cx="17" cy="17" r="7" stroke="#fff" stroke-width="3" fill="none"/><path d="M5 40c0-7 5-11 12-11s12 4 12 11" stroke="#fff" stroke-width="3" fill="none"/><circle cx="33" cy="15" r="6" stroke="#FF6B6B" stroke-width="3" fill="none"/><path d="M27 27c2-1 4-2 6-2 6 0 10 4 10 10" stroke="#FF6B6B" stroke-width="3" fill="none"/>',
}

def icon(k, size=48):
    return f'<svg viewBox="0 0 48 48" width="{size}" height="{size}" aria-hidden="true">{ICON[k]}</svg>'


CSS = """
@page{size:8.5in 11in;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:816px;height:1056px}
body{font-family:Inter,sans-serif;color:#1A2242;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{position:relative;width:816px;height:1056px;overflow:hidden;background:#fff}
/* cabecera */
.hero{position:relative;height:372px;background:linear-gradient(135deg,#1A2242 0%,#22307A 70%,#263580 100%);color:#fff;overflow:hidden}
.hero .letters{position:absolute;left:-40px;top:-10px;height:400px;opacity:.16;mix-blend-mode:screen}
.hero .mistral{position:absolute;right:-60px;top:-30px;height:470px;opacity:.22;mix-blend-mode:screen}
.hero .halo{position:absolute;left:150px;top:40px;width:420px;height:420px;border-radius:50%;background:radial-gradient(circle,rgba(0,212,255,.18),transparent 68%)}
.hero .txt{position:absolute;left:52px;top:44px;width:430px}
.hero .logo{height:42px;opacity:.95}
.word{font-family:"Space Grotesk",sans-serif;font-weight:700;font-size:62px;line-height:1;letter-spacing:-.03em;margin-top:30px}
.word b{color:#00D4FF;text-shadow:0 0 26px rgba(0,212,255,.4)}
.tag{display:inline-block;margin-top:16px;padding:6px 16px;border-radius:99px;background:#00BBFF;color:#0b1230;font-weight:700;font-size:14px}
.hero h1{font-family:"Space Grotesk",sans-serif;font-weight:700;font-size:27px;line-height:1.12;letter-spacing:-.02em;margin-top:14px}
.hero p{font-size:13.5px;color:#C9D3EF;margin-top:10px;line-height:1.45}
.char{position:absolute;z-index:3}
.wave{position:absolute;left:0;top:330px;width:816px;height:60px;z-index:2}
/* pasos */
.steps{position:absolute;left:40px;right:40px;top:392px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr);grid-auto-flow:column;column-gap:22px;row-gap:12px;height:478px}
.st{position:relative;display:grid;grid-template-columns:34px 56px 1fr;gap:0 12px;align-items:center;background:#F3F6FC;border-radius:16px;padding:10px 14px 10px 12px}
.st .n{width:34px;height:34px;border-radius:50%;background:#1A2242;color:#00D4FF;display:grid;place-items:center;font:700 17px "Space Grotesk",sans-serif;position:relative;z-index:1}
.st .ic{width:56px;height:56px;border-radius:14px;background:#fff;display:grid;place-items:center;box-shadow:0 2px 0 #E2E6F0}
.st h3{font-family:"Space Grotesk",sans-serif;font-size:16.5px;line-height:1.15;letter-spacing:-.01em}
.st p{font-size:11.8px;line-height:1.38;color:#4A536A;margin-top:3px}
.st p b{color:#1A2242}
.st:not(:nth-child(4)):not(:nth-child(8))::after{content:"";position:absolute;left:28px;bottom:-13px;width:0;height:14px;border-left:2.5px dotted #00BBFF}
.st.last{background:#E6F8FF}
/* pie */
.foot{position:absolute;left:0;right:0;bottom:0;height:172px;background:#1A2242;color:#fff;padding:18px 40px 0}
.foot h4{font-family:"Space Grotesk",sans-serif;font-size:15px;color:#00D4FF;margin-bottom:10px}
.fgrid{display:grid;grid-template-columns:1fr 210px;gap:26px}
.alerts{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.al{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;font-size:11.5px;line-height:1.3;color:#DFE5F7}
.al .bx{width:50px;height:50px;border-radius:14px;background:rgba(255,255,255,.08);display:grid;place-items:center}
.lv{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.lv div{border-radius:12px;background:rgba(255,255,255,.07);padding:10px 12px;font-size:11.3px;line-height:1.35;color:#DFE5F7;border-top:4px solid var(--k)}
.lv b{display:block;font-family:"Space Grotesk",sans-serif;font-size:14px;color:#fff;margin-bottom:3px}
.help{background:#00BBFF;color:#0b1230;border-radius:14px;padding:12px 14px;font-size:11.8px;line-height:1.38}
.help b{font-family:"Space Grotesk",sans-serif;font-size:15px;display:block;margin-bottom:3px}
.url{position:absolute;left:40px;right:40px;bottom:12px;display:flex;justify-content:space-between;font-size:11px;color:#8FA0CC;border-top:1px solid rgba(255,255,255,.12);padding-top:8px}
.url b{color:#fff}
"""

def build(role, title, lead, char_html, steps, foot):
    steps_html = "".join(
        f'<div class="st{" last" if i == len(steps) else ""}"><span class="n">{i}</span><span class="ic">{icon(k)}</span><div><h3>{h}</h3><p>{p}</p></div></div>'
        for i, (k, h, p) in enumerate(steps, 1))
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<title>Guía ProctoTeam {role}</title>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="page">
<div class="hero">
 <img class="letters" src="{A['letters']}" alt="">
 <img class="mistral" src="{A['mistral']}" alt="">
 <div class="halo"></div>
 <div class="txt">
  <img class="logo" src="{A['logo']}" alt="Universidad Gabriela Mistral">
  <div class="word"><b>Procto</b>Team</div>
  <span class="tag">Guía rápida · {role}</span>
  <h1>{title}</h1>
  <p>{lead}</p>
 </div>
</div>
{char_html}
<svg class="wave" viewBox="0 0 816 60" preserveAspectRatio="none"><path d="M0 42 C 180 4, 380 70, 560 30 S 760 10, 816 22 V60 H0z" fill="#00BBFF"/><path d="M0 52 C 200 20, 400 76, 600 40 S 780 26, 816 34 V60 H0z" fill="#fff"/></svg>
<div class="steps">{steps_html}</div>
<div class="foot">{foot}
 <div class="url"><span>Ingresa en <b>www.proctoteam.ugm.cl</b> con tu cuenta UGM</span><span>Universidad Gabriela Mistral</span></div>
</div>
</div></body></html>"""


EST = build(
 "Estudiante", "Cómo rendir tu examen supervisado",
 "Tu prueba sigue en Blackboard. ProctoTeam acompaña con tu cámara y tu pantalla para cuidar que la evaluación sea justa.",
 f'<img class="char" src="{A["est"]}" alt="" style="right:6px;top:92px;width:372px">',
 [
  ("kit", "Prepárate", "Computador con cámara, <b>Chrome o Edge</b>, tu carnet y un lugar donde estés solo."),
  ("login", "Inicia sesión", "Pulsa <b>“Iniciar sesión con UGM”</b> con tu correo y clave institucional."),
  ("code", "Ingresa el código", "En “Unirse a un examen”, escribe los <b>6 caracteres</b> que te da tu docente."),
  ("doc", "Acepta la declaración", "Te comprometes a rendir <b>solo</b>, sin ayuda ni teléfono."),
  ("id", "Muestra tu carnet", "Junto a tu rostro y sin reflejos. Confirma el nombre que se leyó."),
  ("share", "Comparte toda la pantalla", "Permite la cámara y elige <b>“Toda la pantalla”</b>, no una ventana."),
  ("tabs", "Rinde en Blackboard", "Se abre en otra pestaña. <b>No cierres ProctoTeam</b> mientras respondes."),
  ("done", "Finaliza", "Primero envía en Blackboard y luego pulsa <b>“Terminé mi examen”</b>."),
 ],
 f"""<div class="fgrid"><div><h4>Esto genera una alerta para tu docente</h4><div class="alerts">
 <div class="al"><span class="bx">{icon('fs',34)}</span>Salir de pantalla completa</div>
 <div class="al"><span class="bx">{icon('tab',34)}</span>Cambiar de pestaña o minimizar</div>
 <div class="al"><span class="bx">{icon('noface',34)}</span>Que no se vea tu rostro</div>
 <div class="al"><span class="bx">{icon('two',34)}</span>Otra persona en la sala</div>
 </div></div>
 <div class="help"><b>¿Algo falla?</b>Usa el botón <b style="display:inline;font-size:inherit">“Ayuda”</b>, abajo a la izquierda. Tu docente lo recibe al instante.</div></div>""")

DOC = build(
 "Docente", "Cómo crear y supervisar un examen",
 "Crea la sala, comparte un código y observa a tu curso en tiempo real, con alertas y fotos de evidencia.",
 f'<img class="char" src="{A["doc"]}" alt="" style="right:40px;top:26px;width:262px">',
 [
  ("login", "Inicia sesión", "<b>“Iniciar sesión con UGM”</b>. El rol docente lo asigna un administrador."),
  ("form", "Crea la sala", "Título, asignatura, sección y duración. Luego <b>“Crear sala y monitorear”</b>."),
  ("code", "Comparte el código", "Son <b>6 caracteres</b>, siempre visibles en el monitor. Proyéctalo o díctalo."),
  ("grid", "Monitorea en vivo", "Cámara y pantalla de cada estudiante. Un <b>número rojo</b> indica alertas."),
  ("bell", "Revisa las alertas", "Llegan solas, con hora y <b>foto de evidencia</b>. Mira la foto antes de actuar."),
  ("chat", "Escribe o retira", "Clic en el estudiante: envíale un <b>mensaje</b> o retíralo ante una falta grave."),
  ("stop", "Finaliza el examen", "Botón rojo <b>“Finalizar examen”</b>, cuando todos hayan enviado en Blackboard."),
  ("folder", "Revisa el histórico", "Alertas y fotos de cada examen. Descarga el <b>CSV</b> para tus registros."),
 ],
 """<h4>Cómo leer las alertas</h4><div class="lv">
 <div style="--k:#EF4444"><b>Crítica</b>Salió de pantalla completa, cambió de pestaña, sin rostro o más de una persona.</div>
 <div style="--k:#F59E0B"><b>Advertencia</b>Pérdida momentánea de cámara, pantalla o conexión.</div>
 <div style="--k:#3B82F6"><b>Información</b>Eventos del sistema y solicitudes de ayuda del estudiante.</div>
 </div>""")


def main():
    from playwright.sync_api import sync_playwright
    pages = {"estudiante": EST, "docente": DOC}
    with sync_playwright() as p:
        br = p.chromium.launch(channel="msedge")
        for name, html in pages.items():
            hp = os.path.join(OUT, f"guia-carta-{name}.html")
            with open(hp, "w", encoding="utf-8") as f:
                f.write(html)
            pg = br.new_page(viewport={"width": 816, "height": 1056}, device_scale_factor=3.125)
            pg.goto("file:///" + hp.replace("\\", "/"))
            pg.wait_for_load_state("networkidle")
            pg.evaluate("document.fonts.ready")
            # JPEG calidad 88 sin submuestreo de color: ~850 KB a 2550x3300 (300 dpi), texto nitido.
            shot = Image.open(io.BytesIO(pg.screenshot(full_page=False))).convert("RGB")
            shot.save(os.path.join(OUT, f"guia-carta-{name}.jpg"), "JPEG", quality=88,
                      optimize=True, progressive=True, subsampling=0, dpi=(300, 300))
            pg.pdf(path=os.path.join(OUT, f"guia-carta-{name}.pdf"), width="8.5in", height="11in", print_background=True)
            pg.close()
            print("ok", name)
        br.close()


if __name__ == "__main__":
    main()
