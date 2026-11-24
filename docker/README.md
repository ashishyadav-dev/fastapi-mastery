# Flask Docker Practice Project

Ek simple Flask app jo Docker sikhne ke liye banaya gaya hai.

## Project Structure
```
docker/
├── app.py              # Flask app code
├── requirements.txt    # Python dependencies
├── Dockerfile          # Docker image build instructions
├── .dockerignore       # Unnecessary files exclude karne ke liye
└── README.md           # Instructions
```

## Docker Commands Cheat Sheet

### 1. `docker` folder ke andar jao:
```bash
cd docker
```

### 2. Docker Image Build karo:
```bash
docker build -t my-flask-app .
```

### 3. Docker Container Run karo:
```bash
docker run -d -p 5000:5000 --name flask-container my-flask-app
```
> `-d`: background (detached mode) me chalane ke liye  
> `-p 5000:5000`: host port 5000 ko container ke port 5000 se map karne ke liye  
> `--name`: container ko ek aasan naam dene ke liye  

### 4. Check karo:
Browser ya terminal me check karo:
- Home: [http://localhost:5000](http://localhost:5000)
- Greet: [http://localhost:5000/greet/Ashis](http://localhost:5000/greet/Ashis)
- Health: [http://localhost:5000/health](http://localhost:5000/health)

### 5. Running Containers dekhna:
```bash
docker ps
```

### 6. Container ke Logs dekhna:
```bash
docker logs -f flask-container
```

### 7. Container Stop aur Remove karna:
```bash
docker stop flask-container
docker rm flask-container
```
