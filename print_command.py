import wpilib
from commands2 import Command
from ledsubsystem import LEDSubsystem

class PrintCommand(Command):
  def __init__(self, led: LEDSubsystem) -> None:     
      super().__init__()

      self.led = led
      self.addRequirements(led)
      self.execute()

  def initialize(self) -> None:
      pass       #  This function is not being used.

  def execute(self) -> None:
      print("Print command fired")

  def end(self, interrupted: bool) -> None:
      pass       #  This function is not being used.

  def isFinished(self) -> bool:
      return False
