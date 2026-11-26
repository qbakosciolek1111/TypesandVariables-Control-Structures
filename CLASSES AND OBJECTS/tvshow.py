# main program
from tv import TV


def main():
    tv = TV()
    tv.set_channels(["TVP1", "TVP2", "Polsat", "TVN",
                     "Filmbox", "Discovery", "HBO"])
    tv.turn_on()

    # 3.5: channel names
    tv.show_status()
    tv.set_channel(4)
    tv.show_status()
    tv.set_channel(7)
    tv.show_status()
    tv.set_channel(9)      # beyond the list, no name
    tv.show_status()
    tv.set_channel(2)
    tv.show_status()

    # 3.6: volume
    for _ in range(3):
        tv.volume_up()
    tv.show_status()

    tv.volume_down()
    tv.show_status()

    for _ in range(5):     # cannot go below 0
        tv.volume_down()
    tv.show_status()

    for _ in range(12):    # cannot go above 10
        tv.volume_up()
    tv.show_status()

    tv.turn_off()
    tv.show_status()

if __name__ == "__main__":
    main()