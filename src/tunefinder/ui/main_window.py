from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QFrame,
    QLabel,
    QPushButton
)
from PySide6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Window settings
        self.setWindowTitle("TuneFinder")
        self.resize(800, 600)

        # Create widgets
        central_widget = QWidget()
        content_widget = QWidget()
        side_frame = QFrame()
        sidebar_header = QLabel("TuneFinder")
        sidebar_separator = QFrame()
        home_button = QPushButton("Home")

        #Button settings
        home_button.setFixedHeight(40) 
        
        # Central widget
        self.setCentralWidget(central_widget)

        # Create layouts
        main_layout = QHBoxLayout(central_widget)
        main_content = QVBoxLayout(content_widget)
        side_bar = QVBoxLayout(side_frame)

        # Object names (QSS)
        side_frame.setObjectName("sidebar-frame")
        content_widget.setObjectName("content-widget-frame")
        sidebar_header.setObjectName("sidebar-header")
        sidebar_separator.setObjectName("sidebar-separator")

        # Sidebar settings
        side_frame.setFixedWidth(180)
        home_button.setCursor(Qt.CursorShape.PointingHandCursor)

        # Header settings
        sidebar_header.setAlignment(Qt.AlignmentFlag.AlignLeft)

        # Separator settings
        sidebar_separator.setFrameShape(QFrame.Shape.HLine)
        sidebar_separator.setFixedHeight(1)

        # Sidebar layout
        side_bar.addWidget(sidebar_header)
        side_bar.addWidget(sidebar_separator)
        side_bar.addWidget(home_button)
        side_bar.addStretch()

        # Main layout
        main_layout.addWidget(side_frame)
        main_layout.addWidget(content_widget)