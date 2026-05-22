# Домашняя работа #15 по ETL.
## Как запускать решение?

```bash
chmod -R 777 app
docker compose up
docker exec -it kafka \
  /opt/kafka/bin/kafka-console-producer.sh \
  --bootstrap-server kafka:9092 \
  --topic etl_topic \
  --property parse.key=true \
  --property key.separator=:
```

После запуска в producer можно добавить сообщения в формате:
```
key1:hello kafka
key2:hello spark
```

## Почему не использовал Yandex Cloud и реализовал собственный Docker-стенд?
Вместо Yandex Managed Service for Apache Kafka и Yandex Data Processing был реализован собственный Docker-стенд. Причины такого решения:
- независимость от конкретного облачного провайдера (в данном случае Yandex Cloud);
- полная воспроизводимость окружения;
- возможность запуска на любой машине с Docker;
- более глубокое понимание устройства Apache Kafka и Apache Spark;
- возможность изучить технологии так, чтобы уметь их применять в отрыве от какого-либо облачного вендора.

Для реализации использовались Apache Spark и Apache Kafka - по сути те же технологии, на основе которых и построены продукты Yandex Managed Service for Apache Kafka и Yandex Data Processing. 

## Результат
![Результат](Result.png)
