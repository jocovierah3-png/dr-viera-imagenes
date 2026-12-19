# 19-dic-2026 · Regla vigente: 2 imágenes (12:30 y 19:00). Modelo acv-v3, enfoque soluciones.
# 12:30 [COMPRADOR] «La pastilla de la presión me la tomo cuando me duele la cabeza.» Abegaz TM, et al. Nonadherence to antihypertensive drugs: a systematic review and meta-analysis. Medicine (Baltimore) 2017;96(4):e5641. doi:10.1097/MD.0000000000005641 (25 estudios, 12.603 personas: 45,2 % no toma la medicina como se indicó; 83,7 % entre quienes tenían la presión sin controlar). Mazzaglia G, et al. Adherence to antihypertensive medications and cardiovascular morbidity among newly diagnosed hypertensive patients. Circulation 2009;120(16):1598-1605. doi:10.1161/CIRCULATIONAHA.108.830299 (cohorte, 18.806 adultos 35+ de Italia; tomarla ≥80 % de los días vs ≤40 %: eventos cardiovasculares agudos HR 0,62 (0,40-0,96); observacional).
# 19:00 [ALCANCE · DATO ÚTIL] «Solo crucé el agua de la calle, ya me sequé.» Naing C, Reid SA, Aye SN, Htet NH, Ambu S. Risk factors for human leptospirosis following flooding: a meta-analysis of observational studies. PLoS One 2019;14(5):e0217643. doi:10.1371/journal.pone.0217643 (18 estudios observacionales; contacto con agua de inundación OR 2,19 (1,48-3,24), 14 estudios; herida abierta OR 4,35 (3,07-5,64)). CDC: síntomas 2 días a 4 semanas después; fiebre de golpe, dolor de cabeza y músculos (pantorrillas), ojos rojos, piel amarilla. Contexto: Ecuador en alerta roja por El Niño (OPS, 8-dic-2026).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def presion(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«La pastilla de la presión me la tomo cuando me duele la cabeza.»</div>
<h1 class="k">Casi la <em>mitad</em> de quienes<br>tienen presión alta no toma<br>bien su pastilla.</h1>
<div class="src" style="margin-top:22px"><span class="chip">25 estudios</span><span class="chip">12.603 personas</span><span class="chip r">La presión alta casi nunca duele</span></div>
<div class="est"><h4>Infartos y derrames cerebrales (<i>Circulation</i> 2009, 18.806 personas):</h4>
{row('La tomaban','a ratos','100',100,'--red','casos')}{row('La tomaban','casi a diario','62',62,'--grn','casos')}
<div class="cur"><b>En una reunión con 10 tíos que tienen presión alta, 4 o 5 no se la toman bien.</b> Y casi siempre se sienten perfectos.</div></div>
<div class="sh">Para que no se olvide, desde hoy:</div>
<div class="yn"><div><i>1</i>Todos los días, aunque se sienta bien: el dolor de cabeza no avisa que está alta</div><div><i>2</i>Pégala a algo que nunca falla: el café de la mañana o el cepillo de dientes</div><div><i>3</i>¿Le cae mal o se le acabó? Que lo diga en el control, no que la deje</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Un pastillero de 7 días y una alarma en el celular.</b> <b class="y">Pregúntale hoy a tu papá: «¿Te tomaste la de la presión?»</b></p></div>
<div class="foot"><div class="warn"><b>Revisión de estudios y una cohorte observacional:</b> asociación, no prueba de causa. No cambies ni suspendas medicinas sin su médico. Dolor de pecho o de cabeza muy fuerte de golpe: 911.</div>
<div class="ref">Abegaz TM, et al. Medicine<br>2017;96:e5641 · Mazzaglia G,<br>et al. Circulation 2009;120:1598<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def lepto(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL','r')}
<div class="mir">«Solo crucé el agua de la calle inundada. Ya me sequé, no pasa nada.»</div>
<h1 class="k">El agua de inundación<br><em>duplicó</em> el riesgo de<br>leptospirosis.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>PLoS One</i> 2019</span><span class="chip">18 estudios</span><span class="chip r">Ecuador en alerta por lluvias</span></div>
<div class="est"><h4>Cuánto subió el riesgo de leptospirosis tras una inundación:</h4>
{row('Sin ese','riesgo','×1',23,'--g2','')}{row('Caminó','en el agua','×2,2',51,'--red','')}{row('Tener una','herida abierta','×4,4',100,'--red','')}
<div class="cur"><b>La bacteria viene en la orina de ratas y animales</b> y entra por heridas, ojos o boca.</div></div>
<div class="sh">Si llueve y se inunda tu calle:</div>
<div class="yn"><div><i>1</i>Evita caminar o jugar en el agua; si debes cruzar, usa botas de caucho</div><div><i>2</i>Tapa cualquier herida y lávate con agua y jabón al salir</div><div><i>3</i>¿Fiebre, dolor de pantorrillas u ojos rojos en las 4 semanas siguientes? Al médico: «estuve en agua de inundación»</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">A tiempo se trata; no te automediques.</b> <b class="y">Mándaselo al amigo que cruza en moto o a pie cada vez que se inunda.</b></p></div>
<div class="foot"><div class="warn"><b>Revisión de estudios observacionales</b> en países donde existe: asociación, no causa. Piel amarilla, poca orina o falta de aire: 911.</div>
<div class="ref">Naing C, et al. PLoS One<br>2019;14(5):e0217643<br>doi:10.1371/journal.pone.0217643<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-pastilla-presion-todos-los-dias': presion,
    'dr-viera-1900-inundacion-leptospirosis': lepto,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-19')
