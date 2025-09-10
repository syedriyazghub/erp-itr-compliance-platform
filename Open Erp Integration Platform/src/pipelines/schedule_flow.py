from prefect import flow
from datetime import timedelta
from prefect.deployments import Deployment
from src.pipelines.migration_flow import migration_flow

def register_scheduled_flow():
    deployment = Deployment.build_from_flow(
        flow=migration_flow,
        name="migration-scheduled",
        schedule=timedelta(days=1),
    )
    deployment.apply()

if __name__ == "__main__":
    register_scheduled_flow()
