FROM node:18-alpine

WORKDIR /app

ENV NODE_ENV=production

COPY package.json .
RUN npm install --production

COPY index.js .

EXPOSE 3000

CMD ["node", "index.js"]
