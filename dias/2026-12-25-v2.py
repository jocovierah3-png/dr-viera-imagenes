# 25-dic-2026 · v2 pedida por Joel: idea central clara en 3 segundos, dibujo que se entiende sin leer, más emoción, menos cifras.
# 12:30 Zhu F, et al. Ann Intern Med 2026. doi:10.7326/ANNALS-26-00297 (16,4 de 100 a 10 años vs 8,3 calculado; observacional; NO compara con mujeres sin cáncer).
# 19:00 Cacciatore J, et al. PLoS One 2021;16(5):e0252324 (ayudó: acercarse, dejar expresar el dolor sin juzgar, recordar a quien murió). Sin porcentajes: no se confirmaron en el artículo.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *

S = """<style>
.mir{font:700 34px/1.3 Manrope;color:var(--g2);margin-top:28px}
h1.k{font:800 78px/1.04 Manrope;letter-spacing:-.035em;margin-top:10px}
.sub{font:700 33px/1.3 Manrope;margin-top:20px}.sub b{color:var(--red);font-weight:800}
.viz{margin-top:26px;background:var(--g1);border-radius:20px;padding:26px 30px}
.big{font:800 60px/1.1 Manrope;letter-spacing:-.03em;color:var(--red);margin-top:16px}.big span{font:800 34px/1.25 Manrope;letter-spacing:0;color:var(--navy)}
.ref{flex:none;white-space:nowrap}
.sh{font:800 31px Manrope;margin-top:26px}
.st{display:grid;gap:14px;margin-top:16px}.st div{display:flex;gap:18px;align-items:center;font:700 31px/1.2 Manrope}
.st i{flex:none;width:48px;height:48px;border-radius:12px;background:var(--navy);color:#fff;font:800 26px Manrope;display:flex;align-items:center;justify-content:center}
.duo{display:grid;grid-template-columns:1fr 1.25fr;gap:20px;margin-top:26px}
.duo>div{border-radius:18px;padding:22px 26px;background:var(--g1)}.duo>div+div{background:#E9FBF0}
.duo h5{font:800 27px Manrope;color:var(--g2);margin-bottom:12px}.duo>div+div h5{color:#15803D}
.duo p{font:700 30px/1.25 Manrope;margin-top:12px}.duo>div:first-child p{color:var(--g2)}
.help p{font:700 31px/1.3 Manrope}
</style>"""

H = "M12 21s-8.500-5.300-8.500-11.400C3.500 6.300 6 4.300 8.300 4.300c1.700 0 3 .9 3.700 2.200.7-1.300 2-2.200 3.700-2.200 2.300 0 4.800 2 4.800 5.300C20.500 15.700 12 21 12 21z"
def seis():
    # 16,4 de 100 = 1 de cada 6,1
    return '<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:22px">' + ''.join(f'<svg viewBox="2 3 20 19"><path d="{H}" fill="{"#E92724" if i == 0 else "#C9D1DC"}"/></svg>' for i in range(6)) + '</div>'

def person(x, c):
    return f'<circle cx="{x}" cy="62" r="27" fill="{c}"/><path d="M{x-46} 160c0-42 20-62 46-62s46 20 46 62z" fill="{c}"/>'
def mesa():
    n = '#102D50'
    ppl = ''.join(person(x, n) for x in (110, 280, 620, 790))
    chair = '<g fill="none" stroke="#E92724" stroke-width="9" stroke-linecap="round"><path d="M412 164V52q0-16 16-16h44q16 0 16 16v112M412 84h76M412 122h76"/></g>'
    cup = ''.join(f'<ellipse cx="{x}" cy="166" rx="38" ry="7" fill="#fff" stroke="#C9D1DC" stroke-width="3"/>' for x in (110, 280, 620, 790))
    candle = '<rect x="443" y="142" width="14" height="26" rx="3" fill="#fff" stroke="#C9D1DC" stroke-width="3"/><path d="M450 112q13 17 0 27q-13-10 0-27z" fill="#FFD200"/>'
    return f'<svg viewBox="0 0 900 240" style="width:100%;display:block">{ppl}{chair}<rect x="30" y="160" width="840" height="24" rx="12" fill="#8A5A3B"/>{cup}{candle}<path d="M90 184v52M810 184v52" stroke="#8A5A3B" stroke-width="16" stroke-linecap="round"/></svg>'

def mama(av):
    return f"""{S}<div class="wrap">{head(av,'ESTUDIO NUEVO','r')}
<div class="mir">«Mi mamá ya le ganó al cáncer de mama.»</div>
<h1 class="k" style="font-size:74px">Le ganó al cáncer.<br><em>Ahora cuídale<br>el corazón.</em></h1>
<div class="viz">{seis()}<div class="big">1 de cada 6 <span>se enfermó del corazón o tuvo un derrame en 10 años.</span></div></div>
<div class="sub"><b>El doble de lo que los médicos calculaban.</b></div>
<div class="sh">Este enero, acompáñala a:</div>
<div class="st"><div><i>1</i>Medirse la presión, el azúcar y el colesterol</div><div><i>2</i>Preguntar: «¿cómo está mi corazón?»</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Ya la cuidaste una vez. Sigue a su lado.</b><br><b class="y">Mándaselo a tus hermanos.</b></p></div>
<div class="foot"><div class="warn">12.408 mujeres que tuvieron cáncer de mama, EE. UU. Observacional: no prueba la causa ni compara con mujeres sin cáncer. <b>El tratamiento salva vidas: no lo dejes.</b></div>
<div class="ref">Zhu F, et al. Ann Intern Med 2026<br>doi:10.7326/ANNALS-26-00297<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def silla(av):
    return f"""{S}<div class="wrap">{head(av,'PARA HOY')}
<h1 class="k" style="margin-top:34px">Hoy faltó alguien<br>en la mesa.<br><em>Y nadie dijo su nombre.</em></h1>
<div class="viz">{mesa()}</div>
<div class="sub">Callamos para no poner triste a nadie. Pero a quien perdió a alguien <b>le ayuda recordarlo contigo.</b></div>
<div class="duo"><div><h5>En vez de decir…</h5><p>«Ya supéralo»</p><p>«No llores»</p></div>
<div><h5>Dile esta noche:</h5><p>«Hoy me acordé de tu papá»</p><p>«Cuéntame algo de él»</p></div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">No tienes que quitarle la tristeza. Solo quédate.</b><br><b class="y">Mándaselo a quien hoy extrañó a alguien.</b></p></div>
<div class="foot"><div class="warn">Encuesta a personas con pérdidas traumáticas; cada duelo es distinto. ¿El dolor no te deja vivir? Pide ayuda: <b>171, opción 6.</b></div>
<div class="ref">Cacciatore J, et al. PLoS One 2021<br>doi:10.1371/journal.pone.0252324<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-corazon-despues-cancer-mama-v2': mama,
    'dr-viera-1900-silla-vacia-duelo-v2': silla,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-25')
