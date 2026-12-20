# 20-dic-2026 · Regla vigente: 2 imágenes (12:30 y 19:00). Modelo acv-v3, enfoque soluciones.
# 12:30 [COMPRADOR · ¿Normal o lo reviso?] «Vivo cansada y con frío, pero es la edad.» Garmendia Madariaga A, Santos Palacios S, Guillén-Grima F, Galofré JC. The incidence and prevalence of thyroid dysfunction in Europe: a meta-analysis. J Clin Endocrinol Metab 2014;99(3):923-931. doi:10.1210/jc.2013-2409 (17 estudios; hipotiroidismo sin diagnosticar 4,94 % (4,75-5,13), 7 estudios). Chaker L, et al. Hypothyroidism. Lancet 2017;390(10101):1550-1562. doi:10.1016/S0140-6736(17)30703-1 (más frecuente en mujeres y mayores de 65).
# 19:00 [ALCANCE · MITO] «Me limpio los oídos con hisopo todas las mañanas.» Schwartz SR, et al. Clinical Practice Guideline (Update): Earwax (Cerumen Impaction). Otolaryngol Head Neck Surg 2017;156(1_suppl):S1-S29. doi:10.1177/0194599816671491 (cera excesiva o tapón: 1 de 10 niños, 1 de 20 adultos, más de 1 de 3 adultos mayores; no usar hisopos ni objetos; no velas de oído).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def tiroides(av):
    return f"""{S}<div class="wrap">{head(av,'¿NORMAL O LO REVISO?')}
<div class="mir">«Vivo cansada, me da frío y subo de peso... debe ser la edad.»</div>
<h1 class="k">Puede ser la <em>tiroides lenta</em>,<br>y 1 de cada 20 adultos<br>la tiene sin saberlo.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>J Clin Endocrinol Metab</i> 2014</span><span class="chip">17 estudios</span><span class="chip r">Más en mujeres y 60+</span></div>
<div class="est"><h4>Tiroides lenta sin diagnosticar, de cada 100 adultos:</h4>
{row('Todos los','adultos','100',100,'--g2','')}{row('La tienen','sin saberlo','5',5,'--red','de 100')}
<div class="cur"><b>En una reunión familiar de 20 adultos, 1 la tiene y no lo sabe.</b> Se detecta con un examen de sangre sencillo.</div></div>
<div class="sh">¿Te pasa esto? (Sí / No)</div>
<div class="yn"><div><i>?</i>Cansancio que no se quita aunque duermas bien</div><div><i>?</i>Tienes frío cuando los demás no; piel seca o estreñimiento</div><div><i>?</i>Subes de peso sin comer más, o tu mamá o hermana tiene tiroides</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">¿Varios sí? Pide a tu médico el examen de tiroides (TSH). Si está lenta, se controla con tratamiento.</b> <b class="y">Mándaselo a tu mamá, la que «siempre está cansada».</b></p></div>
<div class="foot"><div class="warn"><b>Revisión de estudios en Europa</b>: estos síntomas también tienen otras causas; el examen lo aclara. No te automediques.</div>
<div class="ref">Garmendia Madariaga A, et al.<br>J Clin Endocrinol Metab 2014;99:923<br>doi:10.1210/jc.2013-2409<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def hisopo(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«Yo me limpio los oídos con hisopo todas las mañanas, después de bañarme.»</div>
<h1 class="k">El oído se limpia <em>solo</em>.<br>El hisopo empuja la cera<br>hacia adentro.</h1>
<div class="src" style="margin-top:22px"><span class="chip">Guía de otorrinos de EE. UU.</span><span class="chip">2017</span><span class="chip r">Cera = protección</span></div>
<div class="est"><h4>Oído tapado por cera, según la edad:</h4>
{row('Adultos','en general','5',15,'--g2','de 100')}{row('Adultos','mayores','33+',100,'--red','de 100')}
<div class="cur"><b>En un bus con 40 adultos, 2 tienen el oído tapado.</b> El hisopo además puede raspar o romper el tímpano.</div></div>
<div class="sh">Desde mañana, en vez del hisopo:</div>
<div class="yn"><div><i>1</i>Seca solo la oreja por fuera con la toalla; nada adentro</div><div><i>2</i>Nada de velas, llaves, ganchos ni palillos en el oído</div><div><i>3</i>¿Oído tapado, pitido o dolor? Que lo vea un médico y lo limpie</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">La cera atrapa polvo y sale sola al masticar y hablar.</b> <b class="y">Mándaselo a quien tiene hisopos en el baño.</b></p></div>
<div class="foot"><div class="warn"><b>Guía clínica</b> (AAO-HNS). Dolor fuerte, pus, sangre o pérdida de audición de golpe: consulta hoy.</div>
<div class="ref">Schwartz SR, et al. Otolaryngol<br>Head Neck Surg 2017;156:S1-S29<br>doi:10.1177/0194599816671491<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-tiroides-lenta-cansancio': tiroides,
    'dr-viera-1900-hisopo-oidos-mito': hisopo,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-20')
