from prefect import flow

class PrefectService:
    @flow
    def migration_flow(self):
        print("Running migration flow...")

    @flow
    def realtime_flow(self):
        print("Running realtime flow...")
