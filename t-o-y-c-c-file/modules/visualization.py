import plotly.express as px
from plotly import graph_objects as go
def market_charts(df):
    line=px.line(df,x='year',y='total_tonnes',markers=True,title='Sản lượng hàng hóa hàng không Việt Nam',labels={'year':'Năm','total_tonnes':'Tấn/năm'})
    mix=px.bar(df,x='year',y=['international_tonnes','domestic_tonnes'],barmode='group',title='Hàng hóa quốc tế và nội địa',labels={'value':'Tấn/năm','year':'Năm','variable':'Phân khúc'})
    growth=px.bar(df,x='year',y='growth_pct_reported',title='Tăng trưởng sản lượng theo năm',labels={'year':'Năm','growth_pct_reported':'Tăng trưởng (%)'})
    capacity=go.Figure();capacity.add_bar(x=df.year,y=df.total_tonnes,name='Toàn thị trường Việt Nam');capacity.add_hline(y=1_200_000,line_dash='dash',line_color='#eb8b36',annotation_text='Công suất thiết kế LTIA: 1,2 triệu tấn/năm');capacity.update_layout(title='Thị trường Việt Nam và công suất thiết kế Long Thành',yaxis_title='Tấn/năm',xaxis_title='Năm')
    for f in [line,mix,growth,capacity]:f.update_layout(template='plotly_white',font_family='DM Sans',margin=dict(l=10,r=10,t=55,b=10))
    return line,mix,growth,capacity
