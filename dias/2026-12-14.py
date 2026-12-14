# 14-dic-2026 · Modelo acv-v3, enfoque soluciones.
# 07:30 [MITO/DATO ÚTIL] «¡Amárrale fuerte y chúpale el veneno!» Mordedura de culebra. González-Andrade F, Chippaux JP. Snake bite envenomation in Ecuador. Trans R Soc Trop Med Hyg 2010;104(9):588-591. doi:10.1016/j.trstmh.2010.05.006 (1998-2007: 11 envenenamientos y 0,5 muertes por 100.000 al año; ≈2.000/año con ~18 M de habitantes = estimación). OMS, tratamiento de la mordedura de serpiente (inmovilizar, sin torniquete, sin remedios tradicionales, traslado sin demora; el suero antiofídico es el tratamiento). MedlinePlus: no cortar, no chupar, no hielo.
# 12:30 [COMPRADOR · ¿Normal o lo reviso?] «Es la edad, a todos se nos olvidan las cosas.» Petersen RC, et al. Practice guideline update summary: Mild cognitive impairment. Neurology 2018;90(3):126-135. doi:10.1212/WNL.0000000000004826 (deterioro cognitivo leve 6,7 % a 60-64; 10,1 % a 70-74; 25,2 % a 80-84; 14,9 % pasa a demencia en 2 años en mayores de 65; recomienda evaluar y buscar causas y medicamentos que empeoran la memoria).
# 19:00 [ALCANCE] «Solo cerré los ojos un ratito con los lentes puestos.» Stapleton F, et al. The incidence of contact lens-related microbial keratitis in Australia. Ophthalmology 2008;115(10):1655-1662. doi:10.1016/j.ophtha.2008.04.002 (blandos de día 1,9 vs dormir con ellos 19,5 por 10.000 usuarios al año). Cope JR, et al. MMWR 2018;67(32):877-881. doi:10.15585/mmwr.mm6732a2 (dormir con lentes multiplica 6 a 8 veces el riesgo de infección).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def culebra(av):
    return f"""{S}<div class="wrap">{head(av,'MITO vs REALIDAD')}
<div class="mir">«¡Amárrale fuerte la pierna y chúpale el veneno!»</div>
<h1 class="k">Ni amarrar, ni cortar, ni chupar.<br><em>Eso hace más daño.</em><br>Lo que salva: el suero, y rápido.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Trans R Soc Trop Med Hyg</i> 2010</span><span class="chip">OMS</span><span class="chip r">Ecuador, 10 años de datos</span></div>
<div class="est"><h4>Mordeduras de culebra con veneno en Ecuador:</h4>
{row('Cada año','(estimado)','≈2.000',100,'--red','personas')}
<div class="cur"><b>Son unas 5 personas cada día: en la finca, el monte o el paseo.</b> Más en la Costa y la Amazonía, y en época de lluvias.</div></div>
<div class="sh">Si a alguien le muerde una culebra:</div>
<div class="yn"><div><i>1</i>Aléjalo de la culebra, que no camine y quítale anillos y reloj</div><div><i>2</i>Inmoviliza el brazo o la pierna como si estuviera fracturado</div><div><i>3</i>Al centro de salud YA: allí ponen el suero antiofídico</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Nada de torniquete, cortes, chupar, hielo ni remedios caseros: hacen perder tiempo.</b> <b class="y">Mándaselo a quien tiene finca o viaja al Oriente.</b></p></div>
<div class="foot"><div class="warn"><b>Guía de primeros auxilios</b> (OMS) + datos de Ecuador 1998-2007. No intentes atrapar ni matar a la culebra. Emergencia: 911.</div>
<div class="ref">González-Andrade F, Chippaux JP.<br>Trans R Soc Trop Med Hyg 2010<br>doi:10.1016/j.trstmh.2010.05.006<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def olvidos(av):
    return f"""{S}<div class="wrap">{head(av,'¿NORMAL O LO REVISO?')}
<div class="mir">«Es la edad, a todos se nos olvidan las cosas.»</div>
<h1 class="k">Olvidar las llaves es normal.<br><em>Olvidar para qué sirven</em>, no.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Neurology</i> 2018</span><span class="chip">Guía de neurología (AAN)</span><span class="chip r">Mayores de 60</span></div>
<div class="est"><h4>Con problemas de memoria más allá de lo normal, de cada 100:</h4>
{row('A los','60 a 64 años','7',27,'--g2','de 100')}{row('A los','70 a 74 años','10',40,'--g2','de 100')}{row('A los','80 a 84 años','25',100,'--red','de 100')}
<div class="cur"><b>Si tu papá tiene 80, en su grupo de 4 amigos, 1 ya lo tiene.</b> Revisarlo a tiempo permite encontrar causas que sí se tratan.</div></div>
<div class="sh">¿A tu mamá o papá le pasa esto? (Sí / No)</div>
<div class="yn"><div><i>?</i>Repite la misma pregunta en la misma conversación</div><div><i>?</i>Se pierde en calles o lugares que conoce bien</div><div><i>?</i>Ya no puede con sus pagos, cuentas o sus pastillas</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">¿Un sí? Anota ejemplos y acompáñalo al médico: se revisan tiroides, vitamina B12, ánimo, oído y sus pastillas.</b> <b class="y">Mándaselo a tus hermanos.</b></p></div>
<div class="foot"><div class="warn"><b>Guía clínica</b> basada en revisión de estudios. El deterioro leve no siempre avanza: por eso se revisa a tiempo.</div>
<div class="ref">Petersen RC, et al. Neurology<br>2018;90(3):126-135<br>doi:10.1212/WNL.0000000000004826<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def lentes(av):
    return f"""{S}<div class="wrap">{head(av,'DATO QUE SORPRENDE','r')}
<div class="mir">«Solo cerré los ojos un ratito con los lentes puestos.»</div>
<h1 class="k">Dormir con lentes de contacto<br>multiplica por <em>10</em> el riesgo<br>de infección en el ojo.</h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Ophthalmology</i> 2008</span><span class="chip">CDC 2018</span><span class="chip r">Lentes blandos</span></div>
<div class="est"><h4>Infecciones del ojo al año, por cada 10.000 usuarios:</h4>
{row('Los usa','solo de día','1,9',10,'--g2','de 10.000')}{row('Duerme','con ellos','19,5',100,'--red','de 10.000')}
<div class="cur"><b>En un estadio con 35.000 personas que duermen con lentes: unas 68 infecciones al año. Si se los quitaran: unas 7.</b></div></div>
<div class="sh">Si usas lentes de contacto:</div>
<div class="yn"><div><i>1</i>Quítatelos antes de dormir, también para la siesta</div><div><i>2</i>Nunca agua de la llave ni saliva: solo solución nueva</div><div><i>3</i>¿Ojo rojo, dolor o te molesta la luz? Quítatelos y consulta hoy</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Deja el estuche junto a la cama: quitártelos toma 1 minuto.</b> <b class="y">Mándaselo a tu amigo que siempre se duerme con ellos.</b></p></div>
<div class="foot"><div class="warn"><b>Estudio de casos y controles</b> (Australia) + informe CDC. La infección puede dejar cicatriz y bajar la vista.</div>
<div class="ref">Stapleton F, et al. Ophthalmology<br>2008;115(10):1655-1662<br>doi:10.1016/j.ophtha.2008.04.002<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-0730-mordedura-culebra': culebra,
    'dr-viera-1230-olvidos-de-papa': olvidos,
    'dr-viera-1900-dormir-con-lentes': lentes,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-14')
