# Receiving the data from the server

```bash
kafkacat -b localhost:9092 -C -t weather_data_demo -o end
```

This command will help you receive and debug the data from the server.
