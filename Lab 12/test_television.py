"""
test_television.py

Pytest unit tests for the Television class,
following the exact bullet list from Lab 12.
"""

from television import Television


# -------------------- init --------------------


def test_init_status_channel_volume() -> None:
    """
    init:
    • The status, channel, and volume values.
    (Use __str__ since there are no getters.)
    """
    tv = Television()
    expected = "Power = False, Channel = 0, Volume = 0"
    assert str(tv) == expected


# -------------------- power --------------------


def test_power_tv_on() -> None:
    """power: The tv details when the tv is on."""
    tv = Television()
    tv.power()  # turn on
    expected = "Power = True, Channel = 0, Volume = 0"
    assert str(tv) == expected


def test_power_tv_off() -> None:
    """power: The tv details when the tv is off."""
    tv = Television()
    # start off, then toggle on and back off to be explicit
    tv.power()
    tv.power()
    expected = "Power = False, Channel = 0, Volume = 0"
    assert str(tv) == expected


# -------------------- mute --------------------


def test_mute_on_volume_increased_once_then_muted() -> None:
    """
    mute:
    • The tv details when the tv is on, volume increased once, and then tv muted.
    """
    tv = Television()
    tv.power()        # on
    tv.volume_up()    # volume 1
    tv.mute()         # muted -> visible volume should be 0
    expected = "Power = True, Channel = 0, Volume = 0"
    assert str(tv) == expected


def test_mute_on_and_unmuted() -> None:
    """
    mute:
    • The tv details when the tv is on and unmuted.
    """
    tv = Television()
    tv.power()
    tv.volume_up()    # 1
    tv.mute()         # mute
    tv.mute()         # unmute
    expected = "Power = True, Channel = 0, Volume = 1"
    assert str(tv) == expected


def test_mute_off_and_muted() -> None:
    """
    mute:
    • The tv details when the tv is off and muted.
    (Mute is toggled while on, then TV is turned off.)
    """
    tv = Television()
    tv.power()
    tv.volume_up()    # 1
    tv.mute()         # now muted while on
    tv.power()        # turn off (status False, muted True internally)
    # When off and muted, visible volume should be the stored value (1)
    expected = "Power = False, Channel = 0, Volume = 1"
    assert str(tv) == expected


def test_mute_off_and_unmuted() -> None:
    """
    mute:
    • The tv details when the tv is off and unmuted.
    """
    tv = Television()
    # starting state: off, unmuted, volume 0
    expected = "Power = False, Channel = 0, Volume = 0"
    assert str(tv) == expected


# -------------------- channel_up --------------------


def test_channel_up_off_and_increased() -> None:
    """
    channel_up:
    • The tv details when the tv is off and the channel has been increased.
      (Channel should not change when off.)
    """
    tv = Television()
    tv.channel_up()  # should do nothing because TV is off
    expected = "Power = False, Channel = 0, Volume = 0"
    assert str(tv) == expected


def test_channel_up_on_and_increased() -> None:
    """
    channel_up:
    • The tv details when the tv is on and the channel has been increased.
    """
    tv = Television()
    tv.power()       # on, channel 0
    tv.channel_up()  # channel 1
    expected = "Power = True, Channel = 1, Volume = 0"
    assert str(tv) == expected


def test_channel_up_on_and_past_maximum() -> None:
    """
    channel_up:
    • The tv details when the tv is on and one has increased the channel
      past the maximum value (should wrap to the minimum channel).
    """
    tv = Television()
    tv.power()  # on, channel 0
    # Move to MAX_CHANNEL (3) then one more to wrap to 0
    tv.channel_up()  # 1
    tv.channel_up()  # 2
    tv.channel_up()  # 3
    tv.channel_up()  # wrap -> 0
    expected = "Power = True, Channel = 0, Volume = 0"
    assert str(tv) == expected


# -------------------- channel_down --------------------


def test_channel_down_off_and_decreased() -> None:
    """
    channel_down:
    • The tv details when the tv is off and the channel has been decreased.
      (Channel should not change when off.)
    """
    tv = Television()
    tv.channel_down()  # should do nothing because TV is off
    expected = "Power = False, Channel = 0, Volume = 0"
    assert str(tv) == expected


def test_channel_down_on_and_past_minimum() -> None:
    """
    channel_down:
    • The tv details when the tv is on and has decreased the channel
      past the minimum value (should wrap to the maximum channel).
    """
    tv = Television()
    tv.power()  # on, channel 0 (minimum)
    tv.channel_down()  # wrap to MAX (3)
    expected = "Power = True, Channel = 3, Volume = 0"
    assert str(tv) == expected


# -------------------- volume_up --------------------


def test_volume_up_off_and_increased() -> None:
    """
    volume_up:
    • The tv details when the tv is off and the volume has been increased.
      (Volume should not change when off.)
    """
    tv = Television()
    tv.volume_up()  # should do nothing
    expected = "Power = False, Channel = 0, Volume = 0"
    assert str(tv) == expected


def test_volume_up_on_and_increased() -> None:
    """
    volume_up:
    • The tv details when the tv is on and the volume has been increased.
    """
    tv = Television()
    tv.power()
    tv.volume_up()  # 1
    expected = "Power = True, Channel = 0, Volume = 1"
    assert str(tv) == expected


def test_volume_up_on_muted_and_increased() -> None:
    """
    volume_up:
    • The tv details when the tv is on, muted, and the volume has been increased.
      (Should automatically unmute and adjust the volume.)
    """
    tv = Television()
    tv.power()
    tv.volume_up()  # 1
    tv.mute()       # muted (visible volume 0)
    tv.volume_up()  # unmute and increase volume to 2
    expected = "Power = True, Channel = 0, Volume = 2"
    assert str(tv) == expected


def test_volume_up_on_past_maximum() -> None:
    """
    volume_up:
    • The tv details when the tv is on and has increased the volume
      past the maximum value (should stay at max).
    """
    tv = Television()
    tv.power()
    tv.volume_up()  # 1
    tv.volume_up()  # 2 (max)
    tv.volume_up()  # stays 2
    expected = "Power = True, Channel = 0, Volume = 2"
    assert str(tv) == expected


# -------------------- volume_down --------------------


def test_volume_down_off_and_decreased() -> None:
    """
    volume_down:
    • The tv details when the tv is off and the volume has been decreased.
      (Volume should not change when off.)
    """
    tv = Television()
    tv.volume_down()  # should do nothing
    expected = "Power = False, Channel = 0, Volume = 0"
    assert str(tv) == expected


def test_volume_down_on_and_decreased() -> None:
    """
    volume_down:
    • The tv details when the tv is on and the volume has been decreased.
    """
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.volume_up()    # volume 2
    tv.volume_down()  # now 1
    expected = "Power = True, Channel = 0, Volume = 1"
    assert str(tv) == expected


def test_volume_down_on_muted_and_decreased() -> None:
    """
    volume_down:
    • The tv details when the tv is on, muted, and the volume has been decreased.
      (Should automatically unmute and adjust the volume.)
    """
    tv = Television()
    tv.power()
    tv.volume_up()
    tv.volume_up()   # 2
    tv.mute()        # muted (visible 0)
    tv.volume_down()  # unmute and decrease to 1
    expected = "Power = True, Channel = 0, Volume = 1"
    assert str(tv) == expected