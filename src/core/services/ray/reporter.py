import ray
from pydantic import AnyHttpUrl
from temporalio.client import Client

from src.core.models.trainer.event import Event


@ray.remote(num_cpus=0)
class TemporalReporterActor:
    def __init__(self, workflow_id: str, endpoint: AnyHttpUrl) -> None:
        self.client: Client = None
        self.workflow_id = workflow_id
        self.endpoint = endpoint

    async def signal(self, event: Event):
        if self.client is None:
            self.client = Client.connect(target_host=self.endpoint)
            self.handle = self.client.get_workflow_handle(self.workflow_id)
        await self.handle.signal(event)
