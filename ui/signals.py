from PySide6.QtCore import QObject, Signal


class UISignals(QObject):

    # ==========================================
    # CHAT
    # ==========================================

    user = Signal(str)

    neuro = Signal(str)

    # ==========================================
    # UI STATE
    # ==========================================

    status = Signal(str)

    orb = Signal(str)

    mode = Signal(str)

    # ==========================================
    # SYSTEM
    # ==========================================

    boot = Signal()

    ready = Signal()

    shutdown = Signal()

    error = Signal(str)

    # ==========================================
    # WORKER
    # ==========================================

    listening = Signal()

    thinking = Signal()

    speaking = Signal()

    idle = Signal()