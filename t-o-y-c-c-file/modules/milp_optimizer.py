"""OR-Tools MILP flight assignment; deterministic fallback if solver is unavailable."""
def allocate_shipments(shipments,flights,time_limit_seconds=5):
    items=shipments.to_dict('records');planes=flights.to_dict('records')
    if not items:return {'assignments':[],'unassigned':[],'status':'Không có lô hàng','solver':'none'}
    try:
        from ortools.linear_solver import pywraplp
        solver=pywraplp.Solver.CreateSolver('SCIP') or pywraplp.Solver.CreateSolver('CBC')
    except ImportError: solver=None
    if solver is None:return _greedy(items,planes,'Greedy fallback (OR-Tools unavailable)')
    solver.SetTimeLimit(int(time_limit_seconds*1000));x={}
    for i,item in enumerate(items):
        for j,p in enumerate(planes):
            dep=str(p.get('departure',''))[:10]
            ok=item['destination']==p['destination'] and item['weight_kg']<=p['max_weight_kg'] and item['volume_m3']<=p['max_volume_m3'] and item['cargo_type'] not in str(p.get('excluded_types','')).split('|') and (not dep or dep<=str(item['deadline'])[:10])
            if ok:x[i,j]=solver.BoolVar(f'x_{i}_{j}')
    for i in range(len(items)):solver.Add(sum(v for (ii,j),v in x.items() if ii==i)<=1)
    for j,p in enumerate(planes):
        solver.Add(sum(items[i]['weight_kg']*v for (i,jj),v in x.items() if jj==j)<=p['max_weight_kg'])
        solver.Add(sum(items[i]['volume_m3']*v for (i,jj),v in x.items() if jj==j)<=p['max_volume_m3'])
    penalty=1_000_000
    solver.Minimize(sum((p.get('cost',100)+.05*penalty)*v for (i,j),v in x.items())+penalty*(len(items)-sum(x.values())))
    status=solver.Solve()
    if status not in (pywraplp.Solver.OPTIMAL,pywraplp.Solver.FEASIBLE):return {'assignments':[],'unassigned':[i['shipment_id'] for i in items],'status':'Không tìm thấy phương án khả thi','solver':'OR-Tools MILP'}
    a=[{'shipment_id':items[i]['shipment_id'],'flight_id':planes[j]['flight_id'],'weight_kg':items[i]['weight_kg'],'volume_m3':items[i]['volume_m3'],'cost':planes[j].get('cost',100)} for (i,j),v in x.items() if v.solution_value()>.5]
    ids={r['shipment_id'] for r in a}
    return {'assignments':a,'unassigned':[i['shipment_id'] for i in items if i['shipment_id'] not in ids],'status':'Tối ưu' if status==pywraplp.Solver.OPTIMAL else 'Khả thi','solver':'OR-Tools MILP'}
def _greedy(items,planes,label):
    left=list(items);a=[]
    for p in planes:
        w=v=0
        for i in list(left):
            dep=str(p.get('departure',''))[:10]
            if i['destination']!=p['destination'] or i['cargo_type'] in str(p.get('excluded_types','')).split('|') or (dep and dep>str(i['deadline'])[:10]):continue
            if w+i['weight_kg']<=p['max_weight_kg'] and v+i['volume_m3']<=p['max_volume_m3']:
                a.append({'shipment_id':i['shipment_id'],'flight_id':p['flight_id'],'weight_kg':i['weight_kg'],'volume_m3':i['volume_m3'],'cost':p.get('cost',100)});w+=i['weight_kg'];v+=i['volume_m3'];left.remove(i)
    return {'assignments':a,'unassigned':[i['shipment_id'] for i in left],'status':'Hoàn tất (heuristic)','solver':label}
