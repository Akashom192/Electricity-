# STEP 1: Specify the base image
# Use an official Python image
FROM python:3.10-slim

# STEP 2: Set the working directory inside the container
WORKDIR /app

# STEP 3: Copy your application files into the container
# Assuming your project has a requirements.txt, you'd copy it and install dependencies
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code
COPY . /app

# STEP 4: Define the command to run your application (e.g., running your test script)
CMD ["python", "test_predict.py"]