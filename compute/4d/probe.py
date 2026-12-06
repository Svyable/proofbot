import warnings; warnings.filterwarnings('ignore')
import snappy
for name in ['18nh_00000601','K18nh_00000601','18nh_0000601']:
    for ctor in (snappy.Link, snappy.Manifold):
        try:
            x=ctor(name); print('OK',ctor.__name__,name,x); 
        except Exception as e: print('fail',ctor.__name__,name,type(e).__name__,str(e)[:100])
L=snappy.Link('DT:ycjkdnhQyUtMsaVweFIRCXOBgLJDkP'); print('RBG',L, len(L.crossings))
M=L.exterior(); print(M.num_cusps(), M.volume())
