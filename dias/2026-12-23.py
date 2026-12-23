# 23-dic-2026 · Regla vigente: 2 imágenes (12:30 y 19:00). Modelo acv-v3, enfoque soluciones.
# 12:30 [COMPRADOR] Pilas de botón en juguetes. Chandler MD, et al. Pediatric Battery-Related Emergency Department Visits in the United States: 2010-2019. Pediatrics 2022;150(3):e2022056709. doi:10.1542/peds.2022-056709 (NEISS; 70.322 visitas <18 años; 1 cada 75 min vs 1 cada 160 min en 1990-2009; pila de botón 84,7 % cuando se describió el tipo; tragada 90 %; más en ≤5 años). Por día = cálculo propio: 1.440/160 = 9; 1.440/75 = 19. AAP HealthyChildren: quemaduras graves en 2 horas; emergencias sin esperar síntomas; no provocar el vómito.
# 19:00 [ALCANCE] Escribirle a un viejo amigo. Aknin LB, Sandstrom GM. People are surprisingly hesitant to reach out to old friends. Commun Psychol 2024;2:34. doi:10.1038/s44271-024-00075-8 (90 % había perdido contacto con alguien que aún le importa; con ganas, contacto y tiempo, 28 % y 37 % envió el mensaje; tras escribir primero a amigos actuales 53 % vs 31 %). Liu PJ, et al. J Pers Soc Psychol 2023;124(4):754-771. doi:10.1037/pspi0000402 (13 experimentos, >5.900 personas: quien escribe subestima cuánto lo aprecia quien recibe).
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *
import importlib.util
_s = importlib.util.spec_from_file_location('d05', str(pathlib.Path(__file__).with_name('2026-12-05.py')))
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
S, row = _m.S, _m.row

def pila(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Le compré un juguetito con luces. ¿Qué le puede pasar?»</div>
<h1 class="k">Si se traga la pila redonda,<br>puede quemarlo por dentro<br><em>en solo 2 horas.</em></h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Pediatrics</i> 2022</span><span class="chip">70.322 visitas a emergencias</span><span class="chip r">9 de cada 10: se la tragaron</span></div>
<div class="est"><h4>Niños en emergencias por pilas, cada día, en EE. UU.:</h4>
{row('Antes','1990-2009','9',47,'--g2','')}{row('Después','2010-2019','19',100,'--red','')}
<div class="cur"><b>Casi siempre fue la pila de botón, la que parece moneda.</b> Al inicio el niño puede verse bien o solo babear, toser o no querer comer.</div></div>
<div class="sh">Antes de entregar el regalo:</div>
<div class="yn"><div><i>1</i>Busca la tapa de la pila: debe cerrar con tornillo</div><div><i>2</i>¿Se abre con los dedos? No se lo des a un niño pequeño</div><div><i>3</i>Revisa también controles, llaveros, velitas y tarjetas con música</div></div>
<div class="help w"><div class="ic">!</div><p><b class="y">¿Crees que se tragó una? Emergencias o 911 ya, aunque se vea bien.</b> No le provoques el vómito ni esperes a que «la bote».</p></div>
<div class="foot"><div class="warn"><b>Datos de EE. UU.</b>, todo tipo de pilas; promedio por día calculado del estudio. Aviso de las 2 horas: Academia Americana de Pediatría.</div>
<div class="ref">Chandler MD, et al.<br>Pediatrics 2022;150(3)<br>doi:10.1542/peds.2022-056709<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

def amigo(av):
    return f"""{S}<div class="wrap">{head(av,'DATO ÚTIL')}
<div class="mir">«Quisiera escribirle, pero ya pasó tanto tiempo... qué vergüenza.»</div>
<h1 class="k">Tenían el número, el tiempo<br>y las ganas. Solo 1 de cada 3<br><em>mandó el mensaje.</em></h1>
<div class="src" style="margin-top:22px"><span class="chip"><i>Communications Psychology</i> 2024</span><span class="chip r">9 de 10 perdieron contacto con alguien querido</span></div>
<div class="est"><h4>De cada 100, ¿cuántos le escribieron a ese viejo amigo?</h4>
{row('Sin','calentar','31',31,'--g2','')}{row('Primero a','amigos de hoy','53',53,'--grn','')}
<div class="cur"><b>El truco: calentar.</b> Escribir antes a los amigos de siempre ayudó a animarse. Y otro estudio vio que quien recibe el mensaje lo agradece más de lo que crees.</div></div>
<div class="sh">Hazlo hoy, en 3 minutos:</div>
<div class="yn"><div><i>1</i>Saluda primero a 2 o 3 amigos con los que hablas siempre</div><div><i>2</i>Ahora abre ese chat que lleva años callado</div><div><i>3</i>Copia y pega: «Me acordé de ti. ¿Cómo estás? Feliz Navidad»</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">No tienes que explicar por qué desapareciste.</b> <b class="y">¿Te da vergüenza escribirle? Mándale esta imagen.</b></p></div>
<div class="foot"><div class="warn"><b>Experimentos con adultos</b>; no todos responden, y está bien. Si esa persona te hizo daño, no le debes un mensaje.</div>
<div class="ref">Aknin LB, Sandstrom GM. 2024;2:34<br>doi:10.1038/s44271-024-00075-8<br>Liu PJ, et al. doi:10.1037/pspi0000402<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-pila-boton-juguetes': pila,
    'dr-viera-1900-mensaje-viejo-amigo': amigo,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-23')
