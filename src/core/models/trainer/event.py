from pydantic import BaseModel, Field

from src.utils.enums.stage import Stage


class Event(BaseModel):
    stage: Stage = Field(default=Stage.train.value, description="Stage of finetuning")
    loss: float = Field(description="Percentage of loss")
    epochs: int = Field(description="Current epoch")
    step: int = Field(default=0, description="Step number in current process")
    max_steps: int = Field(description="Total steps")
