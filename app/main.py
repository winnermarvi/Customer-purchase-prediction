from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def home():
    return {'message' : "Customer Purchase Prediction"}

@app.get('/health')
def health():
    return {'message': "Check Service health"}


@app.post('/predict')
def predict():
    return {'message': "Get prediction"}