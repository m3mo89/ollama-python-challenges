import subprocess,platform,sys
from core.common import MODELS,save
if __name__=='__main__':
    out={'platform':platform.platform(),'python':sys.version}
    for cmd in [['ollama','--version'],['ollama','list'],['git','rev-parse','HEAD'],['system_profiler','SPHardwareDataType'],[sys.executable,'-m','pip','freeze']]+[['ollama','show',m] for m in MODELS]:
        try: out[' '.join(cmd)]=subprocess.check_output(cmd,text=True,stderr=subprocess.STDOUT)
        except Exception as e: out[' '.join(cmd)]=str(e)
    save('entorno',[out])
