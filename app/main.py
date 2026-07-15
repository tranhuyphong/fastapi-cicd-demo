from fastapi import FastAPI
app = FastAPI(title="CI/CD Demo App")

@app.get("/")
def read_root():
    return {"message": "Hello DevOps! App đang chạy."}

@app.get("/health")
def health_check():
    return {"status": "ok"}