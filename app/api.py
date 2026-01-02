from fastapi import FastAPI #importing FastAPI class
from routers import metrics,aws,log

app = FastAPI(
    title='Internal Devops utilities API',
    description='This is an Internal API utilities App for monitoring metrics,AWS usage, log analysis, etc',
    version='1.0.0',
    doc_url='/docs',
    redoc_url='/redoc' #this is readme doc
)

@app.get('/')
def hello():
    """
    This is a sampleAPI, just for testing
    """
    return {"message":"Hello friends, i am trying new things"}

app.include_router(metrics.router)
app.include_router(aws.router, prefix='/aws')
app.include_router(log.router, prefix='/logs')