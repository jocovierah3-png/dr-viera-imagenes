# 16-dic-2026 · Regla vigente: 2 imágenes (12:30 y 19:00). Modelo acv-v3, enfoque soluciones.
# 12:30 [COMPRADOR] «Espérate, seguro son gases; si mañana sigue, vamos al médico.» Boersma E, Maas AC, Deckers JW, Simoons ML. Early thrombolytic treatment in acute myocardial infarction: reappraisal of the golden hour. Lancet 1996;348(9030):771-775. doi:10.1016/S0140-6736(96)02514-7 (22 ensayos al azar, 50.246 pacientes; vidas salvadas por 1.000 tratados: 65 en 0-1 h, 37 en 1-2 h, 26 en 2-3 h, 29 en 3-6 h; reducción de mortalidad 44 % si antes de 2 h vs 20 % después).
# 19:00 [MITO · ALCANCE] «Me tomo un café, me baño con agua fría y ya puedo manejar.» Lacey JH, Kelley-Baker T, Berning A, et al. Drug and alcohol crash risk: a case-control study. NHTSA DOT HS 812 355, 2016 (Virginia Beach, >3.000 conductores en choques y 6.000 controles; riesgo ajustado 2,07 a 0,05 g/210 L y 3,93 a 0,08). Ferreira SE, et al. Effects of energy drink ingestion on alcohol intoxication. Alcohol Clin Exp Res 2006;30(4):598-605 (la bebida con cafeína no cambió el alcohol en el aliento ni la coordinación medida). NIAAA. The truth about holiday spirits (la cafeína no te pone sobrio).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def pecho(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Espérate, seguro son gases. Si mañana sigue, vamos al médico.»</div>
<h1 class="k">Dolor en el pecho:<br><em>la primera hora</em> salva el doble.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Lancet</i> 1996</span><span class="chip">22 ensayos</span><span class="chip r">50.246 pacientes</span></div>
<div class="est"><h4>Vidas salvadas por cada 1.000 con infarto, según cuándo los trataron:</h4>
{row('En la','1.ª hora','65',100,'--red','vidas')}{row('Entre','1 y 2 horas','37',57,'--g2','vidas')}{row('Entre','2 y 3 horas','26',40,'--g2','vidas')}
<div class="cur"><b>Esperar «a ver si se pasa» se come justo el tiempo que más vale.</b></div></div>
<div class="sh">Si a papá o mamá le pasa:</div>
<div class="yn"><div><i>1</i>Presión o peso en el pecho más de 5 min, que se va al brazo, cuello o espalda</div><div><i>2</i>Con sudor frío, falta de aire o náusea: llama al 911 ya</div><div><i>3</i>No lo dejes manejar, y no esperen «a mañana»</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Mejor una falsa alarma que una hora perdida.</b> <b class="y">Mándaselo al grupo de la familia.</b></p></div>
<div class="foot"><div class="warn"><b>Ensayos al azar</b> con medicina que disuelve el coágulo (años 80-90). Hoy hay más tratamientos; el tiempo sigue contando. Emergencia: 911.</div>
<div class="ref">Boersma E, et al.<br>Lancet 1996;348:771-775<br>doi:10.1016/S0140-6736(96)02514-7<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def cafe(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«Un cafecito, un baño de agua fría... y ya estoy bien para manejar.»</div>
<h1 class="k">El café te despierta,<br><em>pero no te quita el alcohol.</em></h1>
<div class="src" style="margin-top:22px"><span class="chip">NHTSA 2016</span><span class="chip">+3.000 choques</span><span class="chip r">6.000 controles</span></div>
<div class="est"><h4>Riesgo de chocar según el alcohol en el aliento:</h4>
{row('Sin','alcohol','1',25,'--g2','vez')}{row('Con 0,05','(2-3 tragos*)','2',51,'--red','veces')}{row('Con 0,08','(3-4 tragos*)','4',100,'--red','veces')}
<div class="cur"><b>En un ensayo, la bebida con cafeína no bajó el alcohol en el aliento.</b> Solo el tiempo lo saca.</div></div>
<div class="sh">Para salir de la fiesta enteros:</div>
<div class="yn"><div><i>1</i>Antes de brindar, decidan quién maneja y no toma nada</div><div><i>2</i>Si tomaste, deja el carro: taxi o quédate a dormir</div><div><i>3</i>Ni café, ni ducha, ni «una siestita» lo arreglan rápido</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Si tomaste, no manejas. Así de simple.</b> <b class="y">Mándaselo al amigo que siempre dice «yo manejo, estoy bien».</b></p></div>
<div class="foot"><div class="warn"><b>Estudio de casos y controles</b> (EE. UU.): asociación. *Depende del peso, la comida y el tiempo. Emergencia: 911.</div>
<div class="ref">Lacey JH, et al. NHTSA<br>DOT HS 812 355, 2016 · Ferreira SE,<br>Alcohol Clin Exp Res 2006;30:598<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-dolor-de-pecho-primera-hora': pecho,
    'dr-viera-1900-cafe-no-quita-el-alcohol': cafe,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-16')
