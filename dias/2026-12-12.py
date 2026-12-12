# 12-dic-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [MITO] «Me agaché y me dio lumbago: me quedo en cama.» Wallwork SB, Braithwaite FA, O'Keeffe M, et al. The clinical course of acute, subacute and persistent low back pain: a systematic review and meta-analysis. CMAJ 2024;196(2):E29-E46. doi:10.1503/cmaj.230542 (dolor agudo, escala 0-100: 56 (49-62) al inicio, 26 (21-31) a 6 semanas, 22 a 26 semanas, 21 (17-25) al año; certeza moderada). Dahm KT, et al. Cochrane 2010;CD007612 (mantenerse activo vs reposo en cama: pequeña ventaja de mantenerse activo).
# 12:30 [COMPRADOR] «A mi mamá le dio culebrilla y todavía le duele.» Lal H, et al. Efficacy of an adjuvanted herpes zoster subunit vaccine in older adults. N Engl J Med 2015;372(22):2087-2096. doi:10.1056/NEJMoa1501184 (ensayo al azar, 15.411 adultos ≥50, 18 países, 3,2 años; 6 vs 210 casos; 0,3 vs 9,1 por 1.000 personas-año; eficacia 97,2 % (93,7-99,0)). CDC: 1 de cada 3 personas tendrá culebrilla en su vida; vacuna recombinante desde los 50 (o 19 con defensas bajas), 2 dosis.
# 19:00 [ALCANCE] «Yo solo apuesto al partido, lo tengo controlado.» Tran LT, et al. The prevalence of gambling and problematic gambling: a systematic review and meta-analysis. Lancet Public Health 2024;9(8):e594-e613. doi:10.1016/S2468-2667(24)00126-9 (380 muestras, 68 países; 46,2 % de adultos apostó en el último año; 8,7 % apuesta con riesgo; 1,41 % apuesta problemática; casino/tragamonedas en línea 15,8 % (10,7-21,6) problemática).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d06', str(pathlib.Path(__file__).with_name('2026-12-06.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def lumbago(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«Me agaché y me dio lumbago: mejor me quedo en cama.»</div>
<h1 class="k">El dolor de espalda baja<br><em>a la mitad en 6 semanas.</em><br>Moverte ayuda más que la cama.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>CMAJ</i> 2024</span><span class="chip">Revisión de estudios de seguimiento</span><span class="chip r">Dolor de espalda que recién empezó</span></div>
<div class="est"><h4>Cuánto duele, en una escala de 0 a 100:</h4>
{row('Al empezar','el lumbago','56',100,'--red','de 100')}{row('A las','6 semanas','26',46,'--grn','de 100')}
<div class="cur"><b>Al año, 21 de 100.</b> La cama no acelera la mejoría: mantenerse activo funcionó un poco mejor.</div></div>
<div class="sh">Si te dio lumbago hoy:</div>
<div class="yn"><div><i>1</i>Sigue tu día a tu ritmo y camina un poco varias veces</div><div><i>2</i>Calor local y nada de cargar peso por unos días</div><div><i>3</i>¿No mejora en 6 semanas o baja por la pierna? Consulta</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Moverte con cuidado no daña tu espalda: la ayuda a sanar.</b> <b class="y">Mándaselo a quien está acostado desde el lunes.</b></p></div>
<div class="foot"><div class="warn"><b>Estudios de seguimiento</b> + Cochrane. Fiebre, piernas débiles o no controlar la orina: 911.</div>
<div class="ref">Wallwork SB, et al. CMAJ<br>2024;196(2):E29-E46<br>doi:10.1503/cmaj.230542<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def culebrilla(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«A mi mamá le dio culebrilla y todavía le duele.»</div>
<h1 class="k">1 de cada 3 personas tendrá<br>culebrilla. <em>Hay una vacuna</em><br>que la evita en 97 de 100.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>N Engl J Med</i> 2015</span><span class="chip">15.411 adultos de 50 o más</span><span class="chip r">Ensayo al azar, 18 países</span></div>
<div class="est"><h4>Casos de culebrilla en el estudio, en 3 años:</h4>
{row('Sin vacuna','placebo','210',100,'--red','casos')}{row('Con vacuna','2 dosis','6',3,'--grn','casos')}
<div class="cur"><b>Piensa en tu mamá y 2 de sus hermanas: a una de las 3 le puede dar.</b> El dolor puede quedarse meses después de que se van las ronchas.</div></div>
<div class="sh">Para cuidar a tus papás (y a ti):</div>
<div class="yn"><div><i>1</i>¿Tienen 50 años o más? Pregunten al médico por la vacuna recombinante</div><div><i>2</i>¿Ardor y ronchitas en una franja de un solo lado? Al médico en 3 días</div><div><i>3</i>¿Ronchas cerca del ojo? Ese mismo día</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">No es un «mal aire»: es el virus de la varicela que despierta.</b> <b class="y">¿Tus papás ya pasaron los 50? Mándaselo hoy.</b></p></div>
<div class="foot"><div class="warn"><b>Ensayo al azar</b> (alta calidad) + CDC. Con defensas bajas, la vacuna se indica desde los 19 años. La culebrilla no mata «si da la vuelta»: es un mito.</div>
<div class="ref">Lal H, et al. N Engl J Med<br>2015;372(22):2087-2096<br>doi:10.1056/NEJMoa1501184<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def apuestas(av):
    return f"""{S}<div class="wrap">{head(av,'DATO QUE SORPRENDE','r')}
<div class="mir">«Yo solo apuesto al partido: lo tengo controlado.»</div>
<h1 class="k">En el casino del celular,<br><em>1 de cada 6 jugadores</em><br>ya tiene un problema.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Lancet Public Health</i> 2024</span><span class="chip">380 encuestas, 68 países</span><span class="chip r">Apostar en línea</span></div>
<div class="est"><h4>Apuesta con problema, de cada 100:</h4>
{row('Todos','los adultos','1,4',9,'--g2','de 100')}{row('Quienes juegan','casino en línea','16',100,'--red','de 100')}
<div class="cur"><b>En tu grupo de 6 amigos que juegan en el celular, a 1 ya se le salió de las manos.</b> 46 de cada 100 adultos apostó en el último año.</div></div>
<div class="sh">Responde Sí o No, con honestidad:</div>
<div class="yn"><div><i>?</i>¿Apuestas más para recuperar lo que perdiste?</div><div><i>?</i>¿Has mentido sobre cuánto apuestas o cuánto pierdes?</div><div><i>✓</i>Un Sí: borra la app, pon un límite de dinero y habla con alguien</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Pedir ayuda a tiempo funciona: no es falta de voluntad.</b> <b class="y">Etiqueta al amigo que siempre «recupera la semana que viene».</b></p></div>
<div class="foot"><div class="warn"><b>Revisión de encuestas</b> (estima cuántos, no causas). Si sientes que no puedes parar: línea 171 opción 6.</div>
<div class="ref">Tran LT, et al. Lancet Public<br>Health 2024;9(8):e594-e613<br>doi:10.1016/S2468-2667(24)00126-9<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-lumbago-cama': lumbago,
    'dr-viera-1230-culebrilla-vacuna': culebrilla,
    'dr-viera-1900-apuestas-en-linea': apuestas,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-12')
