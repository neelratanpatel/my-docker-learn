# Use a Python base image
FROM python:3.9-slim

# Set the working directory
WORKDIR /myapp

# Copy the requirements file first (for better caching)
COPY requirements.txt .

# Install the dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code
COPY . .

# Command to run your script
CMD ["python", "api_demo.py"]