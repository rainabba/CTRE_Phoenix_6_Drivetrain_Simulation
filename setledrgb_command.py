import wpilib
from commands2 import Command
from ledsubsystem import LEDSubsystem

class SetLEDRGB(Command):
  def __init__(self, led: LEDSubsystem, red = 0, green = 0, blue = 0) -> None:     
    super().__init__()

    self.led = led
    self.red = red
    self.green = green
    self.blue = blue
    self.addRequirements(led)

  def initialize(self) -> None:
    pass       #  This function is not being used.

  def setRGB(self, red, green, blue) -> None:
    # Loop thru the array and load it with color.  In this case a changing Green
    # print (datetime.now().isoformat(), ": Setting led to green")
    self.red = red
    self.green = green
    self.blue = blue
    self.execute()

  def execute(self) -> None:
    for i in range(self.led.kLEDBuffer):
        self.led.ledData[i].setRGB(self.red, self.green, self.blue)
    self.led.LED.setData(self.led.ledData)

  def end(self, interrupted: bool) -> None:
      pass       #  This function is not being used.

  def isFinished(self) -> bool:
      return False
