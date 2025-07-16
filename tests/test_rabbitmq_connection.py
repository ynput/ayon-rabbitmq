import pika

def test_rabbitmq_connection():
    try:
        # Establish a connection to RabbitMQ server
        connection = pika.BlockingConnection(pika.ConnectionParameters(
            host="localhost", port="5672"))
        channel = connection.channel()

        # Declare a queue (this will create the queue if it doesn't exist)
        channel.queue_declare(queue='test_queue')

        # Publish a test message
        channel.basic_publish(
            exchange='', routing_key='test_queue', body='Hello RabbitMQ!')

        # Close the connection
        connection.close()

        assert True  # If we reach here, the connection was successful

    except Exception as e:
        assert False, f"Failed to connect to RabbitMQ: {e}"