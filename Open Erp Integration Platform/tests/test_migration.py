from src.pipelines.migration_flow import migration_flow

def test_migration_flow_runs():
    # Just ensure no exceptions
    migration_flow()
