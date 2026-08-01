# Mini laboratorio de microservicios con Flask

## Objetivo

Implementar el patron de microservicios database‑per‑service y Circuit Breaker

## Diagrama de arquitectura

![alt text](docs/arq-microservicios-demo.png)

## Filosofia de los ejemplos

Estos ejercicios privilegian **claridad pedagógica** sobre código de
producción.

## Ejecutar el laboratorio

### Construir y levantar servicios
```bash
docker compose up --build .
```

### Probar endpoints

```bash
curl http://localhost:5001/productos

curl -X POST http://localhost:5001/productos -H "Content-Type: application/json" -d '{"nombre":"Pan"}'

curl -X POST http://localhost:5002/pedidos -H "Content-Type: application/json" -d '{"producto_id":7}'

curl -X POST http://localhost:5002/pedidos -H "Content-Type: application/json" -d '{"producto_id":1000}'
```

### Probar circuit breaker

Detener servicio productos, después del 3 intento de la solicitud pedidos, mandara este mensaje "Servicio de productos no disponible temporalmente". Al volver a iniciar el servicio productos el circuito se reestablece.

```bash
docker compose stop productos

curl -X POST http://localhost:5002/pedidos -H "Content-Type: application/json" -d '{"producto_id":1}'
curl -X POST http://localhost:5002/pedidos -H "Content-Type: application/json" -d '{"producto_id":1}'
curl -X POST http://localhost:5002/pedidos -H "Content-Type: application/json" -d '{"producto_id":1}'

docker compose start productos
```



### Entrar a contenedores Postgres y conectarse a base de datos

```bash
docker exec -it microservices-demo-productos_db-1 psql -U postgres -d productos_db
\dt
SELECT * from productos;
exit

docker exec -it microservices-demo-pedidos_db-1 psql -U postgres -d pedidos_db
\dt
SELECT * from pedidos;
exit
```

### Limpiar el sistema

```bash
docker compose down -v
docker image rm microservices-demo-pedidos:latest
docker image rm microservices-demo-productos:latest
```


