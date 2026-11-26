# class definition
class TV:
    def __init__(self):
        self.is_on = False
        self.channel_no = 1
        self.channels = []
        self.volume = 0

    def turn_off(self):
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def set_channel(self, new_channel_no):
        self.channel_no = new_channel_no

    def set_channels(self, channels_list):
        self.channels = channels_list

    def show_channels(self):
        if len(self.channels) == 0:
            print("No channels available")
        else:
            print("Channel list:")
            for number, name in enumerate(self.channels, start=1):
                print(f"{number}. {name}")

    def volume_up(self):
        if self.volume < 10:
            self.volume += 1

    def volume_down(self):
        if self.volume > 0:
            self.volume -= 1

    def show_status(self):
        if self.is_on:
            status = f"TV is on, channel {self.channel_no}"
            # 3.5: name only if the channel number is on the list
            if 1 <= self.channel_no <= len(self.channels):
                status += f" ({self.channels[self.channel_no - 1]})"
            # 3.6: volume level
            status += f", volume {self.volume}"
            print(status)
        else:
            print("TV is off")