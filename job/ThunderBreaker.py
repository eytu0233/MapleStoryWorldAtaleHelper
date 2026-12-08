import pyautogui

from controller.MapleTask import MapleTask
from util.logger import MSLogger

_logger = MSLogger('ThunderBreaker')


class ThunderBreaker(MapleTask):

    def task(self):
        _logger.info('[ThunderBreaker] 按住 z')
        pyautogui.keyDown('z')
        self.wait_stop_event()
        pyautogui.keyUp('z')
        _logger.info('[ThunderBreaker] 釋放 z')
