from prefect import flow, task

@task
def extract():
    print("Extract migration data")

@task
def load():
    print("Load migrated data into target ERP")

@flow(name="migration-flow")
def migration_flow():
    data = extract()
    load()

if __name__ == "__main__":
    migration_flow()
