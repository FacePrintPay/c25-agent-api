from fastapi import FastAPI
app=FastAPI(title='c25-agent-api')
@app.get('/api/health')
def h(): return {'status':'ok','node':'c25-agent-api'}
