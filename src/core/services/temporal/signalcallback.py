from ray.actor import ActorClass
from transformers import (
    TrainerCallback,
    TrainerControl,
    TrainerState,
    TrainingArguments,
)


class TemporalSignalCallback(TrainerCallback):
    def __init__(self, reporter: ActorClass, epochs: int):
        self.reporter = reporter
        self.epochs = epochs

    def on_log(
        self,
        args: TrainingArguments,
        state: TrainerState,
        control: TrainerControl,
        **kwargs,
    ):
        self.reporter.signal.remote()
