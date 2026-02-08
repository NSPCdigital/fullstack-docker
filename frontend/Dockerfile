FROM node:18-alpine
WORKDIR /app
COPY package.json .
RUN npm install
COPY . .
EXPOSE 3000
# Ta flaga jest potrzebna dla Windowsa
ENV WDS_SOCKET_PORT=0
CMD ["npm", "start"]