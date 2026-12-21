# 21-dic-2026 · Regla vigente: 2 imágenes (12:30 y 19:00). Modelo acv-v3, enfoque soluciones.
# 12:30 [COMPRADOR] «Ceno tarde y me acuesto: por eso me arde el pecho.» Fujiwara Y, et al. Association between dinner-to-bed time and gastro-esophageal reflux disease. Am J Gastroenterol 2005;100(12):2633-2636. doi:10.1111/j.1572-0241.2005.00354.x (casos y controles emparejados, 147 pacientes con reflujo y 294 controles, Japón; cena-cama <3 h vs >=4 h OR ajustado 7,45 (3,38-16,4)). Katz PO, et al. ACG Clinical Guideline for the Diagnosis and Management of GERD. Am J Gastroenterol 2022;117(1):27-56. doi:10.14309/ajg.0000000000001538 (evitar comer 2-3 h antes de acostarse; elevar la cabecera si hay síntomas de noche; sugerencias condicionales).
# 19:00 [ALCANCE] «Solo reviso el celular 5 minutitos en la cama.» Hjetland GJ, Skogen JC, Hysing M, Gradisar M, Sivertsen B. Screen use after bedtime and sleep... Front Psychiatry 2025;16:1548273. doi:10.3389/fpsyt.2025.1548273 (transversal, 45.202 universitarios 18-28, Noruega 2022; cada hora más de pantalla tras acostarse: 59 % más probabilidad de síntomas de insomnio y 24 min menos de sueño; redes sociales vs otras pantallas sin diferencia).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def reflujo(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«En Nochebuena cenamos a las 12 y a la 1 ya estoy en cama... y toda la noche me arde el pecho.»</div>
<h1 class="k">Acostarte con la panza llena<br>se asoció con <em>7 veces más</em><br>reflujo (agruras).</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Am J Gastroenterol</i> 2005</span><span class="chip">441 adultos</span><span class="chip r">Guía de gastroenterólogos 2022</span></div>
<div class="est"><h4>Probabilidad de reflujo según el tiempo entre la cena y la cama:</h4>
{row('4 horas','o más','×1',13,'--g2','')}{row('Menos de','3 horas','×7,5',100,'--red','')}
<div class="cur"><b>Acostado, el ácido sube más fácil del estómago al pecho.</b> El arreglo no es una pastilla: es el reloj.</div></div>
<div class="sh">Para esta Navidad (y todas las noches):</div>
<div class="yn"><div><i>1</i>Cena 3 horas antes de dormir: la cena a las 9, los abrazos a las 12</div><div><i>2</i>Plato normal, no doble; después, una caminata corta en casa</div><div><i>3</i>¿Te arde de noche? Sube la cabecera de la cama con tacos o ladrillos</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Si te cuesta tragar, bajas de peso sin razón o ves sangre o heces negras: al médico.</b> <b class="y">Mándaselo a quien organiza la cena navideña de tu familia.</b></p></div>
<div class="foot"><div class="warn"><b>Estudio de casos y controles (Japón)</b>: asociación, no causa. Dolor de pecho con sudor, falta de aire o dolor al brazo puede ser infarto: 911.</div>
<div class="ref">Fujiwara Y, et al. Am J<br>Gastroenterol 2005;100:2633<br>doi:10.1111/j.1572-0241.2005.00354.x<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def celular(av):
    return f"""{S}<div class="wrap">{head(av,'ESTUDIO NUEVO','r')}
<div class="mir">«Solo reviso el celular 5 minutitos en la cama...» y ya es la 1 de la mañana.</div>
<h1 class="k">Cada hora de celular en la cama<br>se asoció con <em>59 % más</em><br>insomnio.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Front Psychiatry</i> 2025</span><span class="chip">45.202 jóvenes de 18 a 28</span><span class="chip r">Redes o series: igual</span></div>
<div class="est"><h4>Sueño que pierdes con 1 hora de pantalla ya acostado:</h4>
{row('Cada','noche','24 min',14,'--g2','')}{row('En una','semana','casi 3 h',100,'--red','')}
<div class="cur"><b>Casi una noche corta entera cada semana, solo por el «ratito» en la cama.</b> No importó si era TikTok, series o juegos: el problema es el tiempo que le roba al sueño.</div></div>
<div class="sh">Esta noche prueba:</div>
<div class="yn"><div><i>1</i>Carga el celular lejos de la cama, no en la almohada</div><div><i>2</i>Pon una alarma de «a dormir» 30 minutos antes de tu hora</div><div><i>3</i>Usa un despertador de verdad, así no necesitas el celular al lado</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Celular fuera de la cama = más horas de sueño, gratis.</b> <b class="y">Etiqueta a quien te manda memes a la 1 de la mañana.</b></p></div>
<div class="foot"><div class="warn"><b>Encuesta en estudiantes de Noruega</b>: asociación, no causa (quien duerme mal también puede usar más el celular).</div>
<div class="ref">Hjetland GJ, et al. Front<br>Psychiatry 2025;16:1548273<br>doi:10.3389/fpsyt.2025.1548273<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-cena-tarde-reflujo': reflujo,
    'dr-viera-1900-celular-en-la-cama-insomnio': celular,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-21')
