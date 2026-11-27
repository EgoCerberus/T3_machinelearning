FROM python:3.10-slim

WORKDIR /backend

COPY ml_models/linear_regression/backend/model/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ml_models/linear_regression/backend/model/ .

# ENTRENA Y GENERA EL ARTEFACTO EN BUILD
RUN python train.py

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]