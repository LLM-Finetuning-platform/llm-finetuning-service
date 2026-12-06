from ray.actor import ActorClass
from transformers import (
    TrainerCallback,
    TrainerControl,
    TrainerState,
    TrainingArguments,
)

from src.core.models.trainer.event import Event
from utils.enums.stage import Stage


class TemporalSignalCallback(TrainerCallback):
    def __init__(self, reporter: ActorClass, epochs: int):
        self.reporter = reporter
        self.epochs = epochs
        self.stage: Stage = Stage.train

    def on_log(
        self,
        args: TrainingArguments,
        state: TrainerState,
        control: TrainerControl,
        logs: dict[str, float] | None = None,
        **kwargs,
    ):

        if state.is_world_process_zero and logs and "loss" in logs:
            self.reporter.signal.remote(
                Event(
                    stage=self.stage,
                    loss=0,
                    epochs=state.epoch,
                    step=state.global_step,
                    max_steps=state.max_steps,
                )
            )
