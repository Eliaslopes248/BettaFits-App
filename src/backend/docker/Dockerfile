# CONTAINER IMAGE
FROM ubuntu:24.04

# DOWNLOAD PYTHON3
RUN apt-get update && apt-get install -y python3 python3-pip python3-venv \
    && rm -rf /var/lib/apt/lists/*

# COPY PROJECT FILES TO CONTAINER
WORKDIR /app
COPY . .

# CREATE VENV AND INSTALL REQUIRED MODULES
RUN python3 -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
RUN pip install --no-cache-dir -r dependencies/requirements.txt

# RUN SERVER
CMD ["sh", "-c", "python bettafits_server_main.py"]
