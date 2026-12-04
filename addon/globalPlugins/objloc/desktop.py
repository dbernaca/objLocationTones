from winAPI.messageWindow   import pre_handleWindowMessage, WindowMessage
import wx

class Display:
    """
    Represents one logical display connected to your machine.
    Not a physical panel. Mirrored displays are represented as one Display() object in DisplayLayout().
    Its identity is managed by the layout.
    """
    __slots__ = ("layout", "name", "index", "top", "left", "right", "bottom", "width", "height", "size", "geometry", "location", "clientArea", "primary", "PPI", "StdPPI", "scale", "depth")
    def __init__ (self, left, top, width, height):
        self.left    = left
        self.top     = top
        self.right   = left+width
        self.bottom  = top+height
        self.width   = width
        self.height  = height
        self.primary = False
        self.size    = (width, height)

    def getSize (self):
        return self.size
     
class DisplayLayout:
    """
    This class provides a cached model of the desktop's addressable display regions, not an inventory of physical panels.
    """
    __slots__ = ("displays", "primary", "getPrimaryDisplaySize", "primaryDisplaySize", "__weakref__")
    DISPLAY_CHANGE = WindowMessage.DISPLAY_CHANGE
    def __init__ (self):
        self.primary = pd = Display(*wx.Display().GetGeometry())
        pd.primary = True
        self.getPrimaryDisplaySize = pd.getSize
        self.primaryDisplaySize = pd.size

    def refresh (self):
        self.displays = displays = []
        for display
        pd = self.primary
        pd.__init__(*getDesktopObject().location)
        pd.primary = True
        self.primaryDisplaySize = pd.size

    def _handleWindowMessage (self, msg, wParam=None, lParam=None):
        if msg==self.DISPLAY_CHANGE:
            self.refresh()
        
    def enableAutoRefresh (self):
        pre_handleWindowMessage.register(self._handleWindowMessage)

    def disableAutoRefresh (self):
        pre_handleWindowMessage.unregister(self._handleWindowMessage)

DisplayLayout = DisplayLayout()
