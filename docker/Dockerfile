# Base python image
FROM python:3.10-slim

# Container ke andar working directory set kar rahe hain
WORKDIR /app

# Sabse pehle requirements copy karke install karenge (caching ke liye best practice)
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Baki saara code copy kar rahe hain
COPY . .

# Flask default port 5000 expose kar rahe hain
EXPOSE 5000

# Container start hote hi Flask app run hoga
CMD ["python", "app.py"]
