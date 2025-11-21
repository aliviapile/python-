"""
television.py

Defines the Television class used in Lab 12.
"""

from __future__ import annotations


class Television:
    """
    A simple Television simulation.

    Class constants define the valid ranges for channel and volume.
    Instance attributes (all private):
        __status  : bool  -> True if the TV is on, False if off
        __muted   : bool  -> True if the TV is muted
        __volume  : int   -> current volume level
        __channel : int   -> current channel number
    """

    # Class-level constants
    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3

    def __init__(self) -> None:
        """
        Initialize a new Television object with default values:
        - TV is off (status is False)
        - TV is not muted
        - Channel is set to MIN_CHANNEL
        - Volume is set to MIN_VOLUME
        """
        self.__status: bool = False
        self.__muted: bool = False
        self.__channel: int = Television.MIN_CHANNEL
        self.__volume: int = Television.MIN_VOLUME

    def power(self) -> None:
        """Toggle the TV's power."""
        self.__status = not self.__status

    def mute(self) -> None:
        """
        Toggle mute ONLY when TV is on.
        When muted, visible volume = 0 but internal volume is unchanged.
        """
        if not self.__status:
            return
        self.__muted = not self.__muted

    def channel_up(self) -> None:
        """
        Increase channel when TV is on.
        Wrap from MAX_CHANNEL → MIN_CHANNEL.
        """
        if not self.__status:
            return

        if self.__channel == Television.MAX_CHANNEL:
            self.__channel = Television.MIN_CHANNEL
        else:
            self.__channel += 1

    def channel_down(self) -> None:
        """
        Decrease channel when TV is on.
        Wrap from MIN_CHANNEL → MAX_CHANNEL.
        """
        if not self.__status:
            return

        if self.__channel == Television.MIN_CHANNEL:
            self.__channel = Television.MAX_CHANNEL
        else:
            self.__channel -= 1

    def volume_up(self) -> None:
        """
        Increase volume when TV is on.
        If TV is muted, unmute first.
        Cannot exceed MAX_VOLUME.
        """
        if not self.__status:
            return

        if self.__muted:
            self.__muted = False

        if self.__volume < Television.MAX_VOLUME:
            self.__volume += 1

    def volume_down(self) -> None:
        """
        Decrease volume when TV is on.
        If TV is muted, unmute first.
        Cannot go below MIN_VOLUME.
        """
        if not self.__status:
            return

        if self.__muted:
            self.__muted = False

        if self.__volume > Television.MIN_VOLUME:
            self.__volume -= 1

    def __str__(self) -> str:
        """
        Return the TV status in the format:
        "Power = [status], Channel = [channel], Volume = [volume]"

        When muted (and TV is on), visible volume = 0.
        Otherwise visible volume = actual volume.
        """
        if self.__status and self.__muted:
            visible_volume = 0
        else:
            visible_volume = self.__volume

        return (
            f"Power = {self.__status}, "
            f"Channel = {self.__channel}, "
            f"Volume = {visible_volume}"
        )

 
 
 