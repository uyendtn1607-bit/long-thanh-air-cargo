"""Seven-stage discrete-event air cargo terminal model."""
import random
STAGES=['Tiếp nhận','Kiểm tra chứng từ','Soi chiếu an ninh','Phân loại hàng','Lưu kho','Gom hàng & đóng ULD','Chờ bàn giao']
DEFAULT_MINUTES=[8,12,10,7,15,11,6]
def simulate_terminal(lot_count=30,staff=None,mean_minutes=None,surge_pct=0,disruption_stage=None,disruption_minutes=0,seed=42):
    staff=staff or [2]*7;means=mean_minutes or DEFAULT_MINUTES
    if len(staff)!=7 or len(means)!=7:raise ValueError('Cần cấu hình đủ 7 công đoạn.')
    random.seed(seed);arrivals=max(1,round(lot_count*(1+surge_pct/100)))
    try:import simpy
    except ImportError:return _fallback(arrivals,staff,means,disruption_stage,disruption_minutes)
    env=simpy.Environment();resources=[simpy.Resource(env,capacity=max(1,int(n))) for n in staff];done=[];waits=[[] for _ in STAGES];busy=[0.]*7
    def process(lot):
        for idx,(res,mu) in enumerate(zip(resources,means)):
            queued=env.now
            with res.request() as req:
                yield req;waits[idx].append(env.now-queued);extra=disruption_minutes if disruption_stage==STAGES[idx] else 0
                duration=max(.1,random.expovariate(1/max(.1,float(mu)))+extra);busy[idx]+=duration;yield env.timeout(duration)
        done.append(env.now)
    def arrivals_proc():
        for n in range(arrivals):env.process(process(n));yield env.timeout(2)
    env.process(arrivals_proc());env.run()
    rows=[{'stage':STAGES[i],'avg_wait_min':sum(waits[i])/max(1,len(waits[i])),'utilization_pct':min(100,busy[i]/max(1,env.now*max(1,int(staff[i])))*100),'mean_process_min':means[i]+(disruption_minutes if disruption_stage==STAGES[i] else 0)} for i in range(7)]
    return {'arrivals':arrivals,'completed':len(done),'backlog':arrivals-len(done),'avg_wait_min':sum(map(sum,waits))/max(1,sum(map(len,waits))),'avg_cycle_min':sum(done)/max(1,len(done)),'bottleneck':max(rows,key=lambda x:x['avg_wait_min'])['stage'],'stages':rows,'engine':'SimPy DES'}
def _fallback(arrivals,staff,means,stage,extra):
    rows=[{'stage':s,'avg_wait_min':round(max(0,arrivals*m/max(1,int(n))-arrivals*2)/2,1),'utilization_pct':min(100,100*arrivals*m/max(1,int(n))/(arrivals*2+sum(means))),'mean_process_min':m+(extra if s==stage else 0)} for s,n,m in zip(STAGES,staff,means)]
    return {'arrivals':arrivals,'completed':arrivals,'backlog':0,'avg_wait_min':sum(x['avg_wait_min'] for x in rows)/7,'avg_cycle_min':sum(means)+extra,'bottleneck':max(rows,key=lambda x:x['avg_wait_min'])['stage'],'stages':rows,'engine':'Approximate fallback; install SimPy for DES'}
