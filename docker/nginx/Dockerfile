FROM nginx:1.30.8

# Expose port for the application
EXPOSE 80

# Copy Nginx configuration and static files
COPY docker/nginx/default.conf /etc/nginx/conf.d/default.conf
COPY docker/nginx/static /app/static

# Compress static files
RUN set -eux; \
    find /app/static -type f \
        \( \
            -name '*.css' \
            -o -name '*.js' \
            -o -name '*.svg' \
            -o -name '*.json' \
            -o -name '*.html' \
            -o -name '*.xml' \
            -o -name '*.txt' \
        \) \
        -exec gzip -9 -n -k {} \;
