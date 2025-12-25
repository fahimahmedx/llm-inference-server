from src.models import Request

class Scheduler:
    def __init__(self):
        self.queue = []
        self.state_tracking = dict()

        # lesson learned: don't call self.run() here. bad practice as otherwise Scheduler() constructor never completes / object isn't constructed

    def add_request(self, request: Request, request_id: int):
        self.queue.append((request_id, request))
        self.state_tracking[request_id] = "Queued"

    def get_request(self):
        return self.queue.pop(0) # FIFO

    async def process_request(self):
        request_id, request = self.get_request()
        self.state_tracking[request_id] = "Running"
        # TODO: run inference for the request

        self.state_tracking[request_id] = "Complete"
        return request

    
    async def run(self):
        while True:
            if self.queue:
                await self.process_request()
            else:
                # sleep briefly to avoid busywaiting when queue is empty
                await asyncio.sleep(0.01)  # 10ms polling interval
