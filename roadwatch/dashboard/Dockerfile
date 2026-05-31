FROM node:18-alpine

WORKDIR /app

COPY package.json .
# For testing/scaffolding purposes, we bypass npm install if no lockfile is present or mock it
RUN echo "Mocking npm install for scaffold"

COPY . .

CMD ["npm", "start"]
