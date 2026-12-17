"""Ricostruzione locale dei modelli, senza scrivere sui file pubblicati."""
from pathlib import Path
import shutil,runpy,sys
root=Path(__file__).resolve().parent
dest=root.parent/'build'
dest.mkdir(exist_ok=True)
shutil.copyfile(root/'Mezza-bobina-pulita.stl',dest/'Mezza-bobina-pulita.stl')
steps=['anelli','libera','variante','stampa_orizzontale','sonda','dima','calcolo_pohl','banco','combinazioni']
if '--pdf' in sys.argv:steps+=['scheda_pohl','pacchetto_pohl']
for step in steps:
    print(step,flush=True)
    runpy.run_path(str(root/(step+'.py')),run_name='__main__')
