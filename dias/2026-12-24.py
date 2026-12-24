# 24-dic-2026 · Regla vigente: 2 imágenes (12:30 y 19:00). Modelo acv-v3, enfoque soluciones.
# 12:30 [COMPRADOR] Alcohol y medicinas en Nochebuena. Breslow RA, Dong C, White A. Prevalence of alcohol-interactive prescription medication use among current drinkers: United States, 1999 to 2010. Alcohol Clin Exp Res 2015;39(2):371-379. doi:10.1111/acer.12633 (NHANES, 26.657 adultos ≥20; entre quienes beben: 41,5 % (40,3-42,7) en total y 77,8 % (75,7-79,7) en ≥65; uso POTENCIAL: no se midió si coincidían en el mismo momento). NIAAA, Harmful Interactions: sueño, mareo, caídas; el choque puede ocurrir aunque no se tomen a la misma hora. Azúcar baja horas después: Cleveland Clinic / MedlinePlus.
# 19:00 [ALCANCE] Celular en la mesa. Dwyer RJ, Kushlev K, Dunn EW. Smartphone use undermines enjoyment of face-to-face social interactions. J Exp Soc Psychol 2018;78:233-239. doi:10.1016/j.jesp.2017.10.007 (experimento de campo al azar, 304 personas en un restaurante con amigos o familia, sin saber que era sobre celulares; con el celular en la mesa: más distracción y menos disfrute, efecto modesto; uso promedio ~6 min según CBC/UBC).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def brindis(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Papá toma sus pastillas, pero una copita en Nochebuena no le hace nada.»</div>
<h1 class="k">De cada 10 mayores que beben,<br>casi 8 usan una medicina que<br><em>puede chocar con el trago.</em></h1>
<div class="src" style="margin-top:22px"><span class="chip">Institutos de Salud de EE. UU., 2015</span><span class="chip">26.657 adultos</span></div>
<div class="est"><h4>De cada 100 que beben, usan una medicina que puede chocar:</h4>
{row('Todos los','adultos','42',42,'--g2','de 100')}{row('De 65 años','o más','78',78,'--red','de 100')}
<div class="cur"><b>¿Qué puede pasar?</b> Con la pastilla para dormir: mucho sueño y caídas. Con algunas de la presión: mareo. Con algunas de la diabetes: azúcar muy baja, incluso horas después.</div></div>
<div class="sh">Antes del brindis de esta noche:</div>
<div class="yn"><div><i>1</i>Pregunta en la farmacia o a su médico: «¿esto va con alcohol?»</div><div><i>2</i>¿No pudiste preguntar? Que brinde con jugo o agua mineral</div><div><i>3</i>Que nunca se salte la pastilla para poder tomar</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">El brindis es por estar juntos, no por lo que hay en la copa.</b> <b class="y">Mándaselo a quien sirve los tragos en tu casa.</b></p></div>
<div class="foot"><div class="warn"><b>Encuesta de EE. UU.</b> Es un riesgo posible: no midió si los tomaron a la vez. ¿Se desmaya, está confundido o no lo puedes despertar? <b>911.</b></div>
<div class="ref">Breslow RA, et al. Alcohol Clin<br>Exp Res 2015;39(2):371-379<br>doi:10.1111/acer.12633<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def mesa(av):
    return f"""{S}<style>.duo{{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:16px}}.duo>div{{border-radius:14px;padding:18px 22px;background:#fff;border:3px solid var(--red)}}.duo>div+div{{border-color:var(--grn)}}.duo h5{{font:800 25px/1.15 Manrope;margin-bottom:8px}}.duo p{{font:700 23px/1.4 Manrope}}</style><div class="wrap">{head(av,'EXPERIMENTO','r')}
<div class="mir">«Solo contesto este mensajito y ya»... y se enfrió la cena.</div>
<h1 class="k">El celular en la mesa<br>te quita algo:<br><em>disfrutas menos a tu gente.</em></h1>
<div class="src" style="margin-top:22px"><span class="chip">304 personas en un restaurante</span><span class="chip">Con amigos o familia</span><span class="chip r">Grupos al azar</span></div>
<div class="est"><h4>Comieron con su gente. ¿Qué cambió con el celular?</h4>
<div class="duo"><div><h5>Celular en la mesa, con sonido</h5><p>Más distraídos<br>Disfrutaron menos</p></div><div><h5>Celular guardado y en silencio</h5><p>Más presentes<br>Disfrutaron más</p></div></div>
<div class="cur"><b>Y lo usaron apenas unos 6 minutos en promedio.</b> Nadie les dijo que el estudio era sobre celulares.</div></div>
<div class="sh">El reto de Nochebuena:</div>
<div class="yn"><div><i>1</i>Primero la foto de todos. Tómenla ya, antes de servir</div><div><i>2</i>Celulares en silencio y a una canasta, lejos de la mesa</div><div><i>3</i>El primero que lo agarre… lava los platos</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Los mensajes siguen ahí mañana. Esta mesa completa, no siempre.</b> <b class="y">Etiqueta al que va a terminar lavando los platos.</b></p></div>
<div class="foot"><div class="warn"><b>Experimento de campo en Canadá</b>; la diferencia fue modesta. ¿Esperas una llamada importante? Deja el sonido solo para esa persona.</div>
<div class="ref">Dwyer RJ, et al. J Exp Soc<br>Psychol 2018;78:233-239<br>doi:10.1016/j.jesp.2017.10.007<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-alcohol-y-pastillas': brindis,
    'dr-viera-1900-celular-en-la-mesa': mesa,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-24')
