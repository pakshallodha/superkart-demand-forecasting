FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Copy all files from current directory to the container's working directory
COPY . .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Expose port 7860
EXPOSE 7860

# Start application with Gunicorn
CMD ["gunicorn", "-w", "1", "-b", "0.0.0.0:7860", "app:superkart_api"]
