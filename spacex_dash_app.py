# Author: Kaustubh Anil Redij
import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px
URL="https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv"
df=pd.read_csv(URL); lo,hi=df['Payload Mass (kg)'].min(),df['Payload Mass (kg)'].max()
app=Dash(__name__)
opts=[{'label':'All Sites','value':'ALL'}]+[{'label':s,'value':s} for s in df['Launch Site'].unique()]
app.layout=html.Div([html.H1('SpaceX Launch Records Dashboard',style={'textAlign':'center'}),
 dcc.Dropdown(id='site',options=opts,value='ALL',searchable=True),
 dcc.Graph(id='pie'),html.P('Payload range (kg):'),
 dcc.RangeSlider(id='pay',min=0,max=10000,step=1000,value=[lo,hi]),dcc.Graph(id='scatter')])
@app.callback(Output('pie','figure'),Input('site','value'))
def pie(site):
    if site=='ALL':
        return px.pie(df[df['class']==1],names='Launch Site',title='Successful launches by site')
    d=df[df['Launch Site']==site]['class'].value_counts().reset_index(); d.columns=['class','count']
    return px.pie(d,names='class',values='count',title=f'Success vs failure: {site}')
@app.callback(Output('scatter','figure'),[Input('site','value'),Input('pay','value')])
def sc(site,pay):
    d=df[df['Payload Mass (kg)'].between(pay[0],pay[1])]
    if site!='ALL': d=d[d['Launch Site']==site]
    return px.scatter(d,x='Payload Mass (kg)',y='class',color='Booster Version Category',title='Payload vs outcome')
if __name__ == '__main__':
    app.run(jupyter_mode="inline", debug=False)
