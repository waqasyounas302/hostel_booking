FROM mongo:latest

# Copy init script - runs automatically on first startup
COPY init.js /docker-entrypoint-initdb.d/init.js

EXPOSE 27017
