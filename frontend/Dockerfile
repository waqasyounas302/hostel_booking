FROM nginx:alpine

# Remove default nginx config
RUN rm /etc/nginx/conf.d/default.conf

# Copy custom nginx reverse proxy config
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy all HTML pages and static assets
COPY templates/ /usr/share/nginx/html/
COPY static/ /usr/share/nginx/html/static/

EXPOSE 80
