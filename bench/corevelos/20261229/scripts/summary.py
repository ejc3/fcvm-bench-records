import json,statistics as st,sys
O=sys.argv[1]; m=st.median
N={'y':'fcvm agent','e':'cube agent','s':'fcvm server','c':'cube server'}
for a in 'yesc':
    L=lambda f:[json.loads(l) for l in open(f'{O}/{a}/{f}.jsonl')]
    one=[x for x in L('one') if not x['warmup']]; b=L('burst'); d=L('density'); S=sorted({x['snap'] for x in d})
    def per(rows,f): return [round(m([f(x) for x in rows if x['snap']==i]),1) for i in S]
    print('==',N[a],'snaps',len(S),'singles',len(one),'failed',sum(x['n']-x['ok'] for x in b))
    for k in ('ttfc_ms','create_ms','first_python_ms','kill_ms'): v=per(one,lambda x:x[k]); print(f'  {k:16}',round(m(v),1),v)
    print('   echo',round(m([y for x in one for y in x['echo_ms']]),1),'python',round(m([y for x in one for y in x['python_ms']]),1))
    for n in (1,10,40,100): v=per([x for x in b if x['n']==n and not x['warmup']],lambda x:x['wall_ms']); print(f'  burst {n:4}',round(m(v),1),v)
    v=[x['per_vm_mib'] for x in d]; print('  MiB/VM',round(m(v),1),v)
