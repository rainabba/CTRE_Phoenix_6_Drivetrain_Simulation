#!/usr/bin/env python3
import wpilib
import ledsubsystem
from setledoff_command import SetLEDOff
from setledrgb_command import SetLEDRGB
from setledgreen_command import SetLEDGreen
from print_command import PrintCommand
import joystickcontrol
from commands2 import TimedCommandRobot, button, RunCommand
from commands2.button import CommandXboxController
from drivetrain_subsystem import DriveTrain
from wpimath.filter import Debouncer

class MyRobot(TimedCommandRobot):
    def robotInit(self):
        """
        This function is called upon program startup and
        should be used for any initialization code.
        """
        self.drivetrain = DriveTrain()
        # self.joystick = wpilib.XboxController(0)
        self.xbox_controller = CommandXboxController(0)
        self.joystick = wpilib.XboxController(0) if wpilib.XboxController(0).isConnected() else wpilib.Joystick(0)
        self.led = ledsubsystem.LEDSubsystem()

        print ("Robot Initialization (robotInit) Completed ")

    def autonomousInit(self):
        """This function is run once each time the robot enters autonomous mode."""
        print ("Autonomous Initialization (autonomousInit) Completed ")

    def autonomousPeriodic(self):
        """This function is called periodically during autonomous."""

    def teleopInit(self):
        """This function is called once each time the robot enters teleoperated mode."""
        # self.led.setDefaultCommand(SetLEDOff(self.led))
        # button.JoystickButton(self.joystick, 1).whileTrue(SetLEDGreen(self.led))
        self.led.setDefaultCommand(SetLEDOff(self.led))
        button.JoystickButton(self.joystick, 1).whileTrue(SetLEDGreen(self.led))
        button.JoystickButton(self.joystick, 2).whileTrue(SetLEDRGB(self.led, 255, 0, 0))
        
        print ("TeleOpInit Initialization (teleopInit) Completed ")

    def teleopPeriodic(self):
        """This function is called periodically during teleoperated mode."""
        # Xaxis = self.joystick.getRawAxis(0)
        # Yaxis = self.joystick.getRawAxis(1)
        # # print("Joystick: Forward Motion Axis: ", Yaxis, " Turning Motion Axis: ", Xaxis )
        super().teleopPeriodic()

    def testInit(self):
        """This function is called once each time the robot enters test mode."""
        print ("TestInit Initialization (testInit) Completed ")

    def testPeriodic(self):
        """This function is called periodically during test mode."""