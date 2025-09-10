from prefect import flow, task

@task
def consume_event():
    print("Consume event from Kafka")

@task
def transform_event():
    print("Transform event")

@task
def push_to_target():
    print("Push event to ERPNext/Odoo")

@flow(name="real-time-flow")
def realtime_flow():
    event = consume_event()
    transform_event()
    push_to_target()

if __name__ == "__main__":
    realtime_flow()
