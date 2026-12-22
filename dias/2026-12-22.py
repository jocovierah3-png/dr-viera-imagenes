# 22-dic-2026 · Regla vigente: 2 imágenes (12:30 y 19:00). Modelo acv-v3, enfoque soluciones.
# 12:30 [COMPRADOR] La pregunta de Nochebuena: antecedentes familiares del corazón. Lloyd-Jones DM, et al. Parental cardiovascular disease as a risk factor for cardiovascular disease in middle-aged adults. JAMA 2004;291(18):2204-2211. doi:10.1001/jama.291.18.2204 (cohorte Framingham Offspring, 30+ años, 8 años; padre <55 o madre <65 vs padres sin enfermedad cardiovascular: OR ajustado por edad hombres 2,6 (1,7-4,1), mujeres 2,3 (1,3-4,3); con más ajustes sigue ~doble en hombres y en mujeres no es estadísticamente significativo). Guía ACC/AHA 2026 de prevención primaria, doi:10.1016/j.jacc.2026.08.038 (preguntar antecedentes familiares de rutina; mismos cortes de edad).
# 19:00 [ALCANCE] Abrazos. Cohen S, et al. Does hugging provide stress-buffering social support? Psychol Sci 2015;26(2):135-147. doi:10.1177/0956797614559284 (404 adultos sanos expuestos a virus de resfriado; 14 noches de entrevistas; los abrazos explicaron 32 % del efecto amortiguador del apoyo; entre infectados, más abrazos = signos menos graves; observacional).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def familia(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Mi abuelo murió del corazón... creo. La verdad, nunca pregunté a qué edad.»</div>
<h1 class="k">¿A papá le dio un infarto joven?<br>Tu riesgo puede ser<br><em>más del doble.</em></h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>JAMA</i> 2004</span><span class="chip">Padres e hijos, 8 años</span><span class="chip r">Guía del corazón EE. UU., dic. 2026</span></div>
<div class="est"><h4>Infarto, derrame y otros males del corazón en hijos varones:</h4>
{row('Padres','sin el problema','×1',38,'--g2','')}{row('Papá o mamá','lo tuvo joven','×2,6',100,'--red','')}
<div class="cur"><b>«Joven» es: papá antes de los 55 o mamá antes de los 65.</b> En hijas fue ×2,3. Heredas el riesgo, no el infarto: saberlo te da ventaja.</div></div>
<div class="sh">En la cena de Nochebuena, pregunta:</div>
<div class="yn"><div><i>1</i>«¿A quién de la familia le dio un infarto o un derrame?»</div><div><i>2</i>«¿Qué edad tenía?» Anótalo en el celular</div><div><i>3</i>En enero, lleva esa nota al médico y mídete presión, azúcar y colesterol</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">2 preguntas en la mesa pueden cuidar a tus hermanos, a tus hijos y a ti.</b> <b class="y">Mándalo al grupo de la familia.</b></p></div>
<div class="foot"><div class="warn"><b>Estudio observacional</b>: asociación, no causa. Cifras ajustadas por edad; al ajustar por más factores, en mujeres la relación fue menos clara.</div>
<div class="ref">Lloyd-Jones DM, et al.<br>JAMA 2004;291:2204-2211<br>doi:10.1001/jama.291.18.2204<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def abrazos(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Yo no soy de abrazos. Con un “feliz Navidad” por WhatsApp ya cumplo.»</div>
<h1 class="k">Les pusieron el virus del<br>resfriado. Con más abrazos,<br><em>les dio más leve.</em></h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Psychological Science</i> 2015</span><span class="chip">404 adultos sanos</span><span class="chip r">14 noches contando abrazos</span></div>
<div class="est"><h4>¿De dónde vino la protección de sentirse apoyado?</h4>
{row('Todo el','apoyo','100 %',100,'--g2','')}{row('Parte de','los abrazos','32 %',32,'--red','')}
<div class="cur"><b>Casi un tercio se explicó por los abrazos.</b> Con más peleas hubo más contagios, pero menos en quien se sentía apoyado.</div></div>
<div class="sh">Tu reto de Navidad:</div>
<div class="yn"><div><i>1</i>Da un abrazo sin apuro a cada persona que quieres, si también lo quiere</div><div><i>2</i>¿Peleados? Un «ven, dame un abrazo» puede abrir la puerta</div><div><i>3</i>¿Tienes gripe? Hoy saluda de lejos y guarda el abrazo para después</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Es gratis y no necesita envoltura.</b> <b class="y">Mándaselo a esa persona a la que le debes un abrazo.</b></p></div>
<div class="foot"><div class="warn"><b>Estudio observacional</b>: asociación, no causa. Un abrazo no cura ni reemplaza la vacuna de la gripe.</div>
<div class="ref">Cohen S, et al. Psychol Sci<br>2015;26(2):135-147<br>doi:10.1177/0956797614559284<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-pregunta-nochebuena-corazon': familia,
    'dr-viera-1900-abrazos-resfriado': abrazos,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-22')
