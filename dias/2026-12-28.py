# 28-dic-2026 · modelo v2 (25-dic): una idea central, dibujo que se entiende sin leer, 1 cifra, 2 acciones.
# 12:30 Han JH, et al. Acad Emerg Med 2009;16(3):193-200. doi:10.1111/j.1553-2712.2008.00339.x
#       (303 mayores en una emergencia de EE. UU.; 25 con confusión repentina; 19 de 25 no reconocidos, 76 %, IC 54,9-90,6; 92 % del tipo «apagado»)
#       NHS, Confusion: confusión repentina = emergencias; llevar las medicinas que toma.
# 19:00 Johnson SB, et al. J Natl Cancer Inst 2022;114(7):1036-1039. doi:10.1093/jnci/djab141
#       (200 artículos de cáncer más populares en redes, 2018-2019: 32,5 % con información falsa o engañosa; 30,5 % con información dañina)
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'kit'))
from plantilla import *

S = """<style>
.mir{font:700 34px/1.3 Manrope;color:var(--g2);margin-top:28px}
h1.k{font:800 78px/1.04 Manrope;letter-spacing:-.035em;margin-top:10px}
.sub{font:700 33px/1.3 Manrope;margin-top:22px}.sub b{color:var(--red);font-weight:800}
.viz{margin-top:26px;background:var(--g1);border-radius:20px;padding:24px 30px}
.big{font:800 60px/1.1 Manrope;letter-spacing:-.03em;color:var(--red);margin-top:22px}.big span{font:800 34px/1.25 Manrope;letter-spacing:0;color:var(--navy)}
.foot{margin-top:16px}
.ref{flex:none;white-space:nowrap}
.sh{font:800 31px Manrope;margin-top:24px}
.st{display:grid;gap:14px;margin-top:16px}.st div{display:flex;gap:18px;align-items:center;font:700 31px/1.2 Manrope}
.st i{flex:none;width:48px;height:48px;border-radius:12px;background:var(--navy);color:#fff;font:800 26px Manrope;display:flex;align-items:center;justify-content:center}
.help p{font:700 31px/1.3 Manrope}
</style>"""

def tx(x, y, t, c='#102D50', s=27, a='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Manrope" font-weight="800" font-size="{s}" fill="{c}">{t}</text>'

def abuelo(x, triste):
    ojos = ('<path d="M-30 -8h20M12 -8h20" stroke="#102D50" stroke-width="6" stroke-linecap="round"/><path d="M-36 -30l26 -8M36 -30l-26 -8" stroke="#8E99A8" stroke-width="7" stroke-linecap="round"/><path d="M-16 36q16 -12 32 0" stroke="#102D50" stroke-width="6" fill="none" stroke-linecap="round"/>'
            if triste else
            '<circle cx="-20" cy="-8" r="6" fill="#102D50"/><circle cx="20" cy="-8" r="6" fill="#102D50"/><path d="M-34 -32q14 -10 26 -2M34 -32q-14 -10 -26 -2" stroke="#8E99A8" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M-22 24q22 24 44 0" stroke="#102D50" stroke-width="6" fill="none" stroke-linecap="round"/>')
    ropa = '#7F8DA0' if triste else '#2F6FB5'
    return f"""<g transform="translate({x} 160) rotate({7 if triste else 0})">
<path d="M-96 160q0 -92 66 -98h60q66 6 66 98z" fill="{ropa}"/><rect x="-18" y="46" width="36" height="30" fill="#C99470"/>
<circle cx="-62" cy="2" r="13" fill="#D9A47C"/><circle cx="62" cy="2" r="13" fill="#D9A47C"/>
<circle cx="0" cy="0" r="62" fill="#D9A47C"/><path d="M-62 -4q-10 -52 28 -64q34 -16 68 0q38 12 28 64q-8 -34 -28 -38q-34 -10 -68 0q-20 4 -28 38z" fill="#DDE2E8"/>{ojos}</g>"""

AYER = f"""<svg viewBox="0 0 900 366" style="width:86%;margin:0 auto;display:block">
<rect x="0" y="0" width="436" height="310" rx="20" fill="#FFF6D6"/><rect x="464" y="0" width="436" height="310" rx="20" fill="#C9D2DE"/>
<clipPath id="c"><rect x="464" y="0" width="436" height="310" rx="20"/></clipPath><clipPath id="a"><rect width="436" height="310" rx="20"/></clipPath><g clip-path="url(#a)">{abuelo(112,False)}</g><g clip-path="url(#c)">{abuelo(580,True)}</g>
<path d="M218 62h190a16 16 0 0 1 16 16v84a16 16 0 0 1 -16 16h-176l-34 22l12 -34v-88a16 16 0 0 1 8 -16z" fill="#fff"/>
{tx(318,112,'«¡Hola, mijo!',s=28)}{tx(318,150,'¿Ya comiste?»',s=28)}
<path d="M688 62h184a16 16 0 0 1 16 16v84a16 16 0 0 1 -16 16h-170l-34 22l12 -34v-88a16 16 0 0 1 8 -16z" fill="#fff"/>
{tx(784,112,'«¿Y usted','#E92724',30)}{tx(784,150,'quién es?»','#E92724',30)}
{tx(218,354,'AYER',s=34)}{tx(682,354,'HOY','#E92724',34)}
</svg>"""

def confusion(av):
    return f"""{S}<div class="wrap">{head(av,'¿NORMAL O LO REVISO?')}
<div class="mir">«Amaneció perdido… ya es la edad.»</div>
<h1 class="k" style="font-size:72px">Si fue de un día a otro,<br><em>no es la edad.</em></h1>
<div class="viz" style="padding:22px 24px 14px">{AYER}</div>
<div class="sub" style="font-size:35px;margin-top:20px"><b>Es una urgencia.</b> Puede ser una infección, el azúcar o una pastilla. Muchas veces se puede tratar.</div>
<div class="sh">Hoy mismo:</div>
<div class="st"><div><i>1</i>Llévalo a emergencias con todas sus pastillas</div><div><i>2</i>Di: «Él no es así. Empezó ayer»</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Tú lo conoces. Tu voz ayuda a que lo noten.</b><br><b class="y">Mándaselo a tus hermanos.</b></p></div>
<div class="foot"><div class="warn">En una emergencia de EE. UU. no se notó en 19 de 25 casos. <b>Cara torcida, brazo débil, habla rara o no despierta: 911.</b></div>
<div class="ref">NHS, Confusion · Han JH, et al. 2009<br>doi:10.1111/j.1553-2712.2008.00339.x<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

CHAT = """<div style="position:relative;margin-top:22px;background:#E9E2D6;border-radius:20px;padding:14px 30px 18px">
<div style="font:800 27px Manrope;color:#667085;text-align:center">Familia unida ❤️</div>
<div style="background:#fff;border-radius:6px 22px 22px 22px;padding:20px 26px;margin-top:10px;width:700px">
<div style="font:800 26px Manrope;color:#1B7F4B">Tía Rosita</div>
<div style="font:600 24px Manrope;color:#667085;margin-top:4px">↪↪ Reenviado muchas veces</div>
<div style="font:700 35px/1.28 Manrope;margin-top:10px">🍋 ¡El limón caliente CURA el cáncer! Pásalo a 10 personas 🙏</div></div>
<div style="background:#D8F5D0;border-radius:22px 6px 22px 22px;padding:16px 26px;margin:12px 0 0 auto;width:fit-content;font:700 32px Manrope">Por si acaso, lo reenvío…</div>
<div style="position:absolute;right:26px;top:92px;transform:rotate(10deg);border:8px solid var(--red);border-radius:16px;padding:4px 20px;font:800 56px Manrope;color:var(--red);background:#fff">FALSO</div></div>"""

def cadena(av):
    return f"""{S}<div class="wrap">{head(av,'MITO')}
<h1 class="k" style="font-size:74px;margin-top:22px">Te lo mandó con amor.<br><em>Puede ser mentira.</em></h1>
{CHAT}
<div class="big">1 de cada 3 <span>artículos sobre cáncer más populares en redes tenía información falsa o engañosa.</span></div>
<div class="sh">Antes de reenviar, pregúntate:</div>
<div class="st"><div><i>1</i>¿Quién lo dice? Sin nombre ni fuente, no lo pases</div><div><i>2</i>¿Promete curar? Pregúntale a tu médico</div></div>
<div class="help"><div class="ic">✓</div><p><b class="g">Contesta: «Gracias por cuidarme. ¿Lo revisamos?»</b><br><b class="y">Mándalo al grupo de la familia.</b></p></div>
<div class="foot"><div class="warn">200 artículos, 2018-2019. El chat es un ejemplo. <b>No dejes tu tratamiento por una cadena.</b></div>
<div class="ref">Johnson SB, et al. J Natl Cancer Inst 2022<br>doi:10.1093/jnci/djab141<br><b>DR. VIERA · SALUD PARA TODOS</b></div></div></div>"""

JOBS = {
    'dr-viera-1230-confusion-de-un-dia-a-otro': confusion,
    'dr-viera-1900-cadena-con-amor': cadena,
}
if __name__ == '__main__':
    render(JOBS, pathlib.Path(__file__).resolve().parents[1] / '2026-12-28')
