import pandas as pd
COLUMNS=['shipment_id','origin','destination','cargo_type','weight_kg','volume_m3','ship_date','deadline','priority','status']
CARGO_TYPES=['General Cargo','Perishable Cargo','Pharmaceutical Cargo','Dangerous Goods','E-commerce Cargo']
STATUSES=['Received','Documentation','Screening','Stored','Allocated','Completed','Exception']
def validate_shipments(df):
    missing=set(COLUMNS)-set(df.columns)
    if missing: raise ValueError('Thiếu cột: '+', '.join(sorted(missing)))
    out=df[COLUMNS].copy()
    if out.shipment_id.astype(str).duplicated().any(): raise ValueError('Mã vận đơn phải duy nhất.')
    for col in ['weight_kg','volume_m3']:
        out[col]=pd.to_numeric(out[col],errors='raise')
        if (out[col]<=0).any(): raise ValueError(f'{col} phải lớn hơn 0.')
    out['priority']=pd.to_numeric(out.priority,errors='raise').astype(int)
    if not out.priority.between(1,5).all(): raise ValueError('priority phải từ 1 đến 5.')
    for col in ['ship_date','deadline']: out[col]=pd.to_datetime(out[col],errors='raise').dt.strftime('%Y-%m-%d')
    return out
def filter_shipments(df,query='',destination='Tất cả',status='Tất cả'):
    out=df.copy()
    if query: out=out[out.shipment_id.astype(str).str.contains(query,case=False,na=False)]
    if destination!='Tất cả': out=out[out.destination==destination]
    if status!='Tất cả': out=out[out.status==status]
    return out
