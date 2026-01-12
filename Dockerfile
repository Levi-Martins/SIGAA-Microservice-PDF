# Etapa 1: imagem base com Python
FROM python:3.11-slim-bullseye

# Ensure all system packages are up-to-date to reduce vulnerabilities
RUN apt-get update && apt-get upgrade -y

# Etapa 2: define diretório de trabalho
WORKDIR /app

# Etapa 3: instala dependências do sistema
RUN apt-get update && apt-get upgrade -y && \
    apt-get install -y \
        build-essential \
        libpoppler-cpp-dev \
        poppler-utils \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Etapa 4: copia os arquivos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Etapa 5: porta da API
EXPOSE 8000

# Etapa 6: comando de inicialização
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
