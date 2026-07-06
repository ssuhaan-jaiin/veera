FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Set the port environment variable
ENV PORT=8000
EXPOSE 8000

# Run the ADK web server
CMD ["adk", "web", "--host", "0.0.0.0", "--port", "8000", "--allow_origins", "*", "agents/orchestrator/"]
