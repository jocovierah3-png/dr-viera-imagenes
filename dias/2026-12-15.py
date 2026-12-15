# 15-dic-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [MITO] «Yo no uso azúcar, endulzo con panela o miel.» OMS. Guideline: Sugars intake for adults and children. Ginebra 2015 (azúcares libres = añadidos + miel, jarabes y jugos; menos del 10 % de la energía, recomendación fuerte; ideal menos del 5 % ≈ 25 g ≈ 6 cucharaditas). USDA FoodData Central 169640: 1 cucharada de miel (21 g) = 17,2 g de azúcares.
# 12:30 [COMPRADOR · ¿Normal o lo reviso?] «Después de la fritada me duele aquí arriba: es la gastritis.» Lammert F, et al. Gallstones. Nat Rev Dis Primers 2016;2:16024. doi:10.1038/nrdp.2016.24 (hasta 20 % de adultos; más del 20 % de ellos con síntomas o complicaciones). NIDDK: dolor arriba a la derecha que dura horas, tras comidas pesadas, de noche; fiebre, piel/ojos amarillos u orina oscura = atención urgente.
# 19:00 [ALCANCE] «Me pelé en la playa pero ya estoy bronceado.» Wu S, Han J, Laden F, Qureshi AA. Long-term ultraviolet flux, other potential risk factors, and skin cancer risk: a cohort study. Cancer Epidemiol Biomarkers Prev 2014;23(6):1080-1089. doi:10.1158/1055-9965.EPI-13-0821 (NHS II, 108.916 mujeres, 1989-2009; ≥5 quemaduras con ampollas a los 15-20 años: melanoma RR 1,80 [1,42-2,28], carcinoma basocelular y espinocelular RR 1,68; UV acumulada de adulto, quintil más alto: basocelular RR 2,35, espinocelular 2,53). INAMHI: índice UV 11 = extremadamente alto.
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def panela(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«Yo ya no uso azúcar: endulzo con panela o miel, que es natural.»</div>
<h1 class="k">Para tu cuerpo, panela y miel<br><em>también son azúcar.</em></h1>
<div class="src" style="margin-top:22px"><span class="chip">Guía OMS 2015</span><span class="chip">USDA</span><span class="chip r">Adultos</span></div>
<div class="est"><h4>Azúcar en 1 cucharada de miel vs lo ideal para todo el día:</h4>
{row('1 cucharada','de miel','17 g',68,'--red','≈4 cdtas')}{row('Ideal en','todo el día','25 g',100,'--g2','≈6 cdtas')}
<div class="cur"><b>Con 1 cucharada de miel en el café ya usaste 4 de tus 6 cucharaditas del día.</b> La OMS cuenta igual la miel, la panela, los jarabes y los jugos.</div></div>
<div class="sh">Para bajarle sin sufrir:</div>
<div class="yn"><div><i>1</i>Azúcar, panela, miel y jugos suman al mismo total</div><div><i>2</i>Baja media cucharadita cada semana: el paladar se acostumbra</div><div><i>3</i>Endulza la avena o el yogur con fruta entera picada</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">La fruta entera y la leche no cuentan en ese límite.</b> <b class="y">Mándaselo a quien dice «yo solo uso panela».</b></p></div>
<div class="foot"><div class="warn"><b>Guía de la OMS</b>: menos del 10 % de las calorías en azúcar libre; ideal, menos del 5 %. El problema es la cantidad.</div>
<div class="ref">OMS. Guideline: Sugars intake<br>for adults and children. 2015<br>USDA FoodData Central<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def vesicula(av):
    return f"""{S}<div class="wrap">{head(av,'¿NORMAL O LO REVISO?')}
<div class="mir">«Después de la fritada me duele aquí arriba... es la gastritis.»</div>
<h1 class="k">¿Dolor por horas tras comer pesado?<br><em>Puede ser la vesícula.</em></h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Nat Rev Dis Primers</i> 2016</span><span class="chip">NIH (EE. UU.)</span><span class="chip r">Adultos</span></div>
<div class="est"><h4>Piedras en la vesícula, de cada 100 adultos:</h4>
{row('Llegan a','tener piedras','20',100,'--g2','de 100')}{row('Tendrán dolor','o complicación','4+',22,'--red','de 100')}
<div class="cur"><b>En una reunión de 10 adultos, 2 podrían tener piedras sin saberlo.</b> La mayoría nunca da molestias.</div></div>
<div class="sh">¿Te pasa esto? (Sí / No)</div>
<div class="yn"><div><i>?</i>Dolor arriba a la derecha o en la boca del estómago, por horas</div><div><i>?</i>Llega tras comidas pesadas, sobre todo en la noche</div><div><i>?</i>Se va a la espalda o al hombro derecho, con náusea o vómito</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">¿Un sí? Pide una ecografía del abdomen. Fiebre, ojos amarillos u orina oscura: emergencia hoy.</b> <b class="y">Mándaselo a tu mamá, la que «siempre tiene gastritis».</b></p></div>
<div class="foot"><div class="warn"><b>Revisión de expertos</b> + guía del NIH. Emergencia: 911.</div>
<div class="ref">Lammert F, et al.<br>Nat Rev Dis Primers 2016;2:16024<br>doi:10.1038/nrdp.2016.24<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def sol(av):
    return f"""{S}<div class="wrap">{head(av,'DATO QUE SORPRENDE','r')}
<div class="mir">«Me pelé en la playa, pero al día siguiente ya estaba bronceado.»</div>
<h1 class="k">Quemarte 5 veces de joven:<br><em>casi el doble</em> de melanoma.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Cancer Epidemiol Biomarkers Prev</i> 2014</span><span class="chip">108.916 mujeres</span><span class="chip r">20 años</span></div>
<div class="est"><h4>Riesgo de melanoma según quemaduras con ampollas a los 15-20 años:</h4>
{row('Sin','quemaduras','1',56,'--g2','vez')}{row('5 o más','con ampollas','1,8',100,'--red','veces')}
<div class="cur"><b>El sol que sumas de adulto se asoció con más del doble de otros cánceres de piel.</b> En Ecuador el índice UV llega a 11: «extremadamente alto».</div></div>
<div class="sh">Para la playa de fin de año:</div>
<div class="yn"><div><i>1</i>Protector FPS 30 o más; repítelo cada 2 horas y al salir del agua</div><div><i>2</i>Busca sombra de 10:00 a 15:00, cuando el sol pega más</div><div><i>3</i>Gorra, gafas y camiseta: también en Quito y con nubes</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Ponerte rojo no es broncearte: es piel quemada.</b> <b class="y">Mándaselo a quien se va a la playa contigo.</b></p></div>
<div class="foot"><div class="warn"><b>Estudio observacional</b> (EE. UU.): asociación, no causa. ¿Lunar que cambia? Consulta.</div>
<div class="ref">Wu S, et al. Cancer Epidemiol<br>Biomarkers Prev 2014;23(6):1080-9<br>doi:10.1158/1055-9965.EPI-13-0821<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-panela-y-miel': panela,
    'dr-viera-1230-vesicula': vesicula,
    'dr-viera-1900-quemaduras-de-sol': sol,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-15')
