# Конвертер температур

Документация: https://denisdruzhinin186.github.io/temp-converter/


## Запуск

```
docker build -t temp-converter .
docker run --rm -p 8000:8000 temp-converter
```

Пример: http://localhost:8000/convert?value=100&from=C&to=F
