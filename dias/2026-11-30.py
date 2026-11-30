# 30-nov-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [MITO] «Me quemé con la olla: rápido, pasta dental.» Griffin BR, et al. Ann Emerg Med 2020;75(1):75-85. PMID 31474480 (cohorte, 2.495 niños quemados, Australia; 20 min de agua corriente fresca en las primeras 3 h: injerto de piel OR 0,6 (0,4-0,8); quemadura profunda OR 0,4; ingreso OR 0,7). Guías ILCOR/Cruz Roja: enfriar con agua corriente; no hielo, pasta dental, mantequilla.
# 12:30 [COMPRADOR] «Si a mi papá le da algo, llamo a la ambulancia y espero.» Hasselqvist-Ax I, et al. N Engl J Med 2015;372:2307-2315. doi:10.1056/NEJMoa1405796 (registro sueco 1990-2011, 30.381 paros fuera del hospital; supervivencia a 30 días 10,5 % con RCP antes de la ambulancia vs 4,0 % sin ella; OR ajustado 2,15 (1,88-2,45)). AHA: más de 7 de cada 10 paros ocurren en casa.
# 19:00 [ALCANCE] «Dormí 5 horas y hoy no paro de comer.» Al Khatib HK, et al. Eur J Clin Nutr 2017;71(5):614-624. doi:10.1038/ejcn.2016.201 (revisión sistemática y metaanálisis; 11 estudios, 172 adultos; dormir poco: +385 kcal/día, sin cambio en gasto de energía; más grasa y menos proteína).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d29', str(pathlib.Path(__file__).with_name('2026-11-29.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def quemadura(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«Me quemé con la olla: rápido, ponte pasta dental.»</div>
<h1 class="k">Ni pasta dental ni mantequilla:<br><em>20 minutos de agua del grifo</em><br>protegen tu piel.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Ann Emerg Med</i> 2020</span><span class="chip">2.495 quemaduras</span><span class="chip r">guías de primeros auxilios</span></div>
<div class="est"><h4>Probabilidad de necesitar injerto de piel</h4>
{row('Sin 20 min','de agua','1',100,'--g2','referencia')}{row('20 min de','agua corriente','0,6',60,'--grn','40 % menos')}
<div class="cur"><b>La pasta, la mantequilla o el hielo no enfrían bien y pueden empeorar la herida.</b> Lo que sirve es agua fresca corriendo.</div></div>
<div class="sh">Si te quemas cocinando, haz esto:</div>
<div class="yn"><div><i>1</i>Agua del grifo fresca, no helada, por 20 minutos</div><div><i>2</i>Quita anillos y ropa que no esté pegada; cubre con tela limpia</div><div><i>3</i>Más grande que tu palma, en cara, manos o con ampollas: a urgencias</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">El remedio está en el grifo, no en la despensa.</b> <b class="y">Mándaselo a quien cocina en tu casa esta Navidad.</b></p></div>
<div class="foot"><div class="warn"><b>Estudio observacional</b> en Australia (niños, un hospital). Las guías para adultos dicen lo mismo (ILCOR, Cruz Roja). Quemadura grande: 911.</div>
<div class="ref">Griffin BR, et al. Ann Emerg Med<br>2020;75(1):75-85<br>PMID 31474480 · ILCOR 2020<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def rcp(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Si a mi papá le da algo, llamo a la ambulancia y espero.»</div>
<h1 class="k">En un paro, apretar el pecho<br>antes de la ambulancia: vivieron<br><em>10 de cada 100</em>, contra 4.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>N Engl J Med</i> 2015</span><span class="chip">30.381 paros · Suecia</span><span class="chip r">7 de cada 10 pasan en casa</span></div>
<div class="est"><h4>De cada 100 personas en paro, vivas al mes</h4>
{row('Con RCP','antes de la ambulancia','10,5',100,'--grn','de 100')}{row('Sin RCP','solo esperar','4',38,'--red','de 100')}
<div class="cur"><b>Si pasa en casa, quien está al lado eres tú.</b> Solo con las manos ya ayuda: no hace falta dar respiración.</div></div>
<div class="sh">Si alguien cae y no responde:</div>
<div class="yn"><div><i>1</i>No responde y no respira normal: llama al 911 en altavoz</div><div><i>2</i>Manos al centro del pecho: empuja fuerte, 2 veces por segundo</div><div><i>3</i>No pares hasta que llegue ayuda; si te cansas, túrnense</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">No necesitas ser médico: necesitas tus manos.</b> <b class="y">¿Quién en tu familia sabría hacerlo? Mándaselo hoy.</b></p></div>
<div class="foot"><div class="warn"><b>Registro observacional</b> (Suecia, 1990-2011). Ajustando otros factores, la RCP temprana duplicó la probabilidad de vivir. 7 de 10 en casa: AHA.</div>
<div class="ref">Hasselqvist-Ax I, et al.<br>N Engl J Med 2015;372:2307-2315<br>doi:10.1056/NEJMoa1405796<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def sueno(av):
    return f"""{S}<div class="wrap">{head(av,'ESTUDIO','r')}
<div class="mir">«Dormí 5 horas y hoy no paro de comer.»</div>
<h1 class="k">Dormir poco hizo comer<br><em>385 calorías más</em> al día:<br>como un sánduche extra.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Eur J Clin Nutr</i> 2017</span><span class="chip">11 estudios · 172 adultos</span><span class="chip r">y no quemaron más</span></div>
<div class="est"><h4>Al día siguiente de dormir poco</h4>
{row('Comieron','de más','+385',100,'--red','calorías')}{row('Quemaron','de más','0',2,'--g2','igual')}
<div class="cur"><b>No es falta de fuerza de voluntad: el cansancio pide comida.</b> Y comieron más grasa y menos proteína.</div></div>
<div class="sh">Lo que ayuda a dormir y a no picar:</div>
<div class="yn"><div><i>1</i>Acuéstate a la misma hora, también en fiestas</div><div><i>2</i>Celular fuera de la cama 30 minutos antes de dormir</div><div><i>3</i>Tras una noche corta, ten a mano fruta, huevo y agua</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Antes de culpar a tu fuerza de voluntad, revisa tu sueño.</b> <b class="y">Mándaselo a quien duerme 5 horas y vive con hambre.</b></p></div>
<div class="foot"><div class="warn"><b>Estudios cortos</b>, casi todos en laboratorio. Aún no se sabe cuánto peso suma esto a largo plazo.</div>
<div class="ref">Al Khatib HK, et al. Eur J Clin Nutr<br>2017;71(5):614-624<br>doi:10.1038/ejcn.2016.201<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-quemadura-pasta-dental-mito': quemadura,
    'dr-viera-1230-rcp-paro-en-casa': rcp,
    'dr-viera-1900-dormir-poco-hambre': sueno,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-11-30')
