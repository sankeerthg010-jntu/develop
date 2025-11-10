FROM nginx:alpine
COPY something.html /usr/share/nginx/html/index.html
EXPOSE 80