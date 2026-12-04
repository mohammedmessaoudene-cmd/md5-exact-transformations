"""Conservative dense bucket-width probe. No SAT or preimage search is run."""
import hashlib,heapq,json,random,struct,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'R25/src'))
from model import build_graph,BitNetwork,canonical_factors,values_for

def primal(scopes):
    graph={v:set() for s in scopes for v in s}
    for scope in scopes:
        for v in scope:graph[v].update(set(scope)-{v})
    return graph

def eliminate_scopes(scopes,order,frontier_cap=18,state_cap=1<<22,seconds=15):
    begin=time.perf_counter();g=primal(scopes);initial=len(g)
    heap=[(len(ns),v) for v,ns in g.items()];heapq.heapify(heap)
    ids=iter(sorted(g,reverse=order=='reverse'));records=[];total=0;peak=0;status='COMPLETE'
    while g:
        if time.perf_counter()-begin>seconds:status='STOP_TIME';break
        if order=='min_degree':
            while heap:
                degree,v=heapq.heappop(heap)
                if v in g and degree==len(g[v]):break
            else:raise RuntimeError('Heap exhausted')
        else:v=next(ids)
        neighbors=set(g[v]);width=len(neighbors);joint=width+1;states=1<<joint
        if width>frontier_cap or total+states>state_cap:
            status='STOP_FRONTIER' if width>frontier_cap else 'STOP_DENSE_STATE_BUDGET'
            stopped={'pivot':v,'frontier_bits':width,'joint_bits':joint,'joint_states':states}
            break
        peak=max(peak,width);total+=states
        records.append({'pivot':v,'frontier_bits':width,'joint_states':states})
        for u in neighbors:
            g[u].discard(v);g[u].update(neighbors-{u})
        del g[v]
        if order=='min_degree':
            for u in neighbors:heapq.heappush(heap,(len(g[u]),u))
    else:stopped=None
    return {'order':order,'status':status,'initial_variables':initial,'eliminated_before_stop':len(records),
      'remaining_variables':len(g),'max_completed_frontier_bits':peak,
      'sum_dense_joint_assignments':total,'stopped_bucket':locals().get('stopped'),
      'elapsed_seconds':time.perf_counter()-begin,'records':records}

def explicit_factor_widths(scopes,order):
    fs=[set(s) for s in scopes];widths=[]
    for v in order:
        touched=[s for s in fs if v in s]
        if not touched:continue
        boundary=set.union(*touched)-{v};widths.append(len(boundary))
        fs=[s for s in fs if v not in s]
        if boundary:fs.append(boundary)
    return widths

def main():
    start=time.perf_counter()
    protocol={'hash':'standard MD5, all 64 steps, 128-bit digest','input':'four-byte little-endian x, all32bits unknown',
      'orders':['creation','reverse','min_degree'],'frontier_cap':18,'cumulative_dense_joint_assignment_cap':1<<22,
      'per_order_seconds':15,'scope_only':True,'support_contractions':False,'new_preimage_searches':0}
    (ROOT/'PROTOCOL.json').write_text(json.dumps(protocol,indent=2)+'\n')
    checks=[]
    chain=[{i,i+1} for i in range(20)]
    for order in protocol['orders']:
        r=eliminate_scopes(chain,order)
        assert r['status']=='COMPLETE' and r['max_completed_frontier_bits']==1
        checks.append({'graph':'chain21','order':order,'status':r['status'],'width':1})
    for size,expected in [(19,'COMPLETE'),(20,'STOP_FRONTIER')]:
        r=eliminate_scopes([set(range(size))],'min_degree')
        assert r['status']==expected
        checks.append({'graph':f'clique{size}','order':'min_degree','status':expected,'frontier':size-1})
    rng=random.Random(320332);random_checks=0
    for _ in range(32):
        scopes=[set(rng.sample(range(8),rng.randint(1,4))) for _ in range(8)]
        for order in protocol['orders']:
            r=eliminate_scopes(scopes,order,frontier_cap=30)
            assert r['status']=='COMPLETE'
            schedule=[t['pivot'] for t in r['records']]
            got=[t['frontier_bits'] for t in r['records']]
            assert got==explicit_factor_widths(scopes,schedule);random_checks+=1
    graph,outs,inputs=build_graph(4,'bytes',64);net=BitNetwork(graph)
    factors=canonical_factors(net);trace_checks=0;factor_checks=0
    for x in [0,1,0x12345678]:
        message=x.to_bytes(4,'little');values=values_for(message,inputs)
        v=graph.evaluate(values);actual=b''.join(v[o.i].to_bytes(4,'little') for o in outs)
        assert actual==hashlib.md5(message).digest()
        bits=net.evaluate(values)
        for scope,rows in factors:
            assert tuple(bits[t] for t in scope) in rows;factor_checks+=1
        trace_checks+=1
    # A historical public digest; the original message is never used here.
    target='70f63b2fcbb454c2c87bcf42e6f15f4f'
    domains=net.target_domains([(out,int.from_bytes(bytes.fromhex(target)[4*i:4*i+4],'little')) for i,out in enumerate(outs)])
    fixed={v for v,d in enumerate(domains) if d in (1,2)}
    scopes=[set(v for v in s if v not in fixed) for s,_ in factors]
    scopes=[s for s in scopes if s]
    runs=[eliminate_scopes(scopes,order) for order in protocol['orders']]
    for r in runs:
        (ROOT/(r['order']+'_order.json')).write_text(json.dumps(r,indent=2)+'\n')
    summary={'status':'PROBE_COMPLETED','target':target,'target_reused_from_R30':True,
      'original_factors':len(factors),'fixed_variables':len(fixed),'unknown_input_bits':len(net.input_bits),
      'scalar_hashlib_checks':trace_checks,'factor_membership_checks':factor_checks,
      'explicit_scope_audit_cases':random_checks,'controls':checks,
      'runs':[{k:v for k,v in r.items() if k!='records'} for r in runs],
      'total_seconds':time.perf_counter()-start,'preimages_searched':0,
      'limitations':['Scopes only: no joined supports were built.',
       'Dense-state counts are assignment sizes, not measured CPU cost; factor-count multipliers are extra.',
       'Stopping excludes a budgeted dense execution of this order, not other orders, sparse contraction, or MD5 inversion.',
       'An observed width of a heuristic order is not a lower bound on the optimum treewidth.',
       'Substitution of target variables only; additional value-based propagation may reduce scopes.']}
    (ROOT/'SUMMARY.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
