FROM nginx:1.30.8

EXPOSE 80

COPY docker/nginx/default.conf /etc/nginx/conf.d/default.conf
COPY docker/nginx/static /app/static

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
