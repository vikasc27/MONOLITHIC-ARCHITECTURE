import random
from locust import HttpUser, task, between

class MyEventsUser(HttpUser):
    wait_time = between(0.5, 1.5)

    def on_start(self):
        # simulate different users instead of one fixed user
        self.user_id = f"user_{random.randint(1,1000)}"

    @task
    def view_my_events(self):
        with self.client.get(
            "/my-events",
            params={"user": self.user_id},
            name="/my-events",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure("My events request failed")
