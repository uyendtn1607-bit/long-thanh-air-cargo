"""First Fit Decreasing 2D bin packing with destination and cargo compatibility."""
INCOMPATIBLE={'Dangerous Goods':{'Pharmaceutical Cargo','Perishable Cargo'},'Pharmaceutical Cargo':{'Dangerous Goods'},'Perishable Cargo':{'Dangerous Goods'}}
def _compatible(a,b): return b not in INCOMPATIBLE.get(a,set()) and a not in INCOMPATIBLE.get(b,set())
def first_fit_decreasing(shipments,max_weight_kg,max_volume_m3,group_by_destination=True):
    if max_weight_kg<=0 or max_volume_m3<=0: raise ValueError('Sức chứa phải lớn hơn 0.')
    rows=shipments.to_dict('records');rows.sort(key=lambda x:(-float(x['weight_kg']),-float(x['volume_m3'])))
    groups=[];unassigned=[]
    for item in rows:
        if item['weight_kg']>max_weight_kg or item['volume_m3']>max_volume_m3: unassigned.append(item);continue
        placed=False
        for group in groups:
            if group['weight_kg']+item['weight_kg']>max_weight_kg or group['volume_m3']+item['volume_m3']>max_volume_m3: continue
            if group_by_destination and any(x['destination']!=item['destination'] for x in group['items']): continue
            if any(not _compatible(x['cargo_type'],item['cargo_type']) for x in group['items']): continue
            group['items'].append(item);group['weight_kg']+=item['weight_kg'];group['volume_m3']+=item['volume_m3'];placed=True;break
        if not placed: groups.append({'items':[item],'weight_kg':float(item['weight_kg']),'volume_m3':float(item['volume_m3'])})
    for i,g in enumerate(groups,1):
        g['group_id']=f'ULD-{i:03d}';g['shipments']=[x['shipment_id'] for x in g['items']];g['weight_util_pct']=100*g['weight_kg']/max_weight_kg;g['volume_util_pct']=100*g['volume_m3']/max_volume_m3;g['destination']=g['items'][0]['destination']
    return groups,unassigned
