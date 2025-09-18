# Importing Necessary Modules
import sys
import csv
from PyQt6.QtWidgets import (QApplication, QMainWindow,QWidget,QLabel,QLineEdit,
                             QPushButton,QVBoxLayout,QHBoxLayout,QTableWidget,
                             QTableWidgetItem,QMessageBox,QFileDialog)

from DatabaseManager import DatabaseManager

class NumericTableWidgetItem(QTableWidgetItem):
    """A custom QTableWidgetItem that sorts numerically."""
    def __lt__(self, other):
        # if one item is "less than" another.
        try:
            return float(self.text()) < float(other.text())
        
        except (ValueError, TypeError):
            return super().__lt__(other)
        
class MainWindow(QMainWindow):
    def __init__(self):
        #calling parent class constructor
        super().__init__()

        #setting window Properties
        self.setWindowTitle("Inventory Management System")
        self.setGeometry(100, 100, 500, 500)

        self.db_manager = DatabaseManager()
        self.current_selected_id = None

        # central widget and layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout()
        self.central_widget.setLayout(self.main_layout)

        self._setup_ui()
        #inital laod of data
        self.load_data()
    
    def _setup_ui(self):
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search by Name...")
            #Table Widget 
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Quantity", "Price"])
        self.table.setSortingEnabled(True)
        self.table.verticalHeader().setVisible(False)

        # Form Widgets
        self.name_input = QLineEdit()
        self.quantity_input = QLineEdit()
        self.price_input = QLineEdit()

        # Buttons
        self.add_button = QPushButton("Add Item")
        self.update_button = QPushButton("Update Item")
        self.delete_button = QPushButton("Delete Item")
        self.export_button = QPushButton("Export to CSV")
       # Set object names for specific styling
        self.update_button.setObjectName("UpdateButton")
        self.delete_button.setObjectName("DeleteButton")

        # --- Layouts ---
        form_layout = QVBoxLayout()
        form_layout.addWidget(QLabel("Name:"))
        form_layout.addWidget(self.name_input)
        form_layout.addWidget(QLabel("Quantity:"))
        form_layout.addWidget(self.quantity_input)
        form_layout.addWidget(QLabel("Price:"))
        form_layout.addWidget(self.price_input)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.export_button)

        # Add all widgets and layouts to the main layout
        self.main_layout.addWidget(self.search_input)
        self.main_layout.addWidget(self.table)
        self.main_layout.addLayout(form_layout)
        self.main_layout.addLayout(button_layout)

        # --- Connections ---
        self.search_input.textChanged.connect(self.search_items)
        self.table.itemClicked.connect(self.table_item_clicked)
        self.add_button.clicked.connect(self.add_item)
        self.update_button.clicked.connect(self.update_item)
        self.delete_button.clicked.connect(self.delete_item)
        self.export_button.clicked.connect(self.export_to_csv)

    def load_data(self, search_text=""):
        """Loads data from the datavse"""
        rows = self.db_manager.get_items(search_text)
        self.table.setSortingEnabled(False)  # Disable sorting while populating

        self.table.setRowCount(0)

        
        for row_data in rows:
            row_position = self.table.rowCount()
            self.table.insertRow(row_position)
            for col_num, data in enumerate(row_data):
                if col_num in [0,2,3]:  # Id,Quantity and Price columns
                    item = NumericTableWidgetItem(str(data))
                else:
                    item = QTableWidgetItem(str(data))

                self.table.setItem(row_position, col_num, QTableWidgetItem(str(data)))

        self.table.setSortingEnabled(True)  # Re-enable sorting after populating

    def search_items(self):
        """Handle the search input text change."""
        self.load_data(self.search_input.text())

    def _validate_inputs(self):
        """Validates the input fields """
        name = self.name_input.text()
        quantity_str = self.quantity_input.text()
        price_str = self.price_input.text()

        if not all([name, quantity_str, price_str]):
            QMessageBox.warning(self, "Input Error", "All fields are required!")
            return None
        
        try:
            quantity = int(quantity_str)
            price = float(price_str)
            return name, quantity, price
        except ValueError:
            QMessageBox.warning(self, "Input Error", "Quantity must be an integer and Price must be a number.")
            return None

    def add_item(self):
        validated_data = self._validate_inputs()
        if validated_data:
            name, quantity, price = validated_data
            success, error = self.db_manager.add_item(name, quantity, price)
            if success:
                self.load_data()
                self.clear_inputs()
            else:
                QMessageBox.critical(self, "Database Error", f"Could not add item: {error}")

    def update_item(self):
        if self.current_selected_id is None:
            QMessageBox.warning(self, "Selection Error", "Please select an item to update.")
            return
            
        validated_data = self._validate_inputs()
        if validated_data:
            name, quantity, price = validated_data
            success, error = self.db_manager.update_item(self.current_selected_id, name, quantity, price)
            if success:
                self.load_data()
                self.clear_inputs()
            else:
                QMessageBox.critical(self, "Database Error", f"Could not update item: {error}")

    def delete_item(self):
        if self.current_selected_id is None:
            QMessageBox.warning(self, "Selection Error", "Please select an item to delete.")
            return

        confirm = QMessageBox.question(self, "Confirm Deletion", "Are you sure you want to delete this item?",
                                       QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if confirm == QMessageBox.StandardButton.Yes:
            success, error = self.db_manager.delete_item(self.current_selected_id)
            if success:
                self.load_data()
                self.clear_inputs()
            else:
                QMessageBox.critical(self, "Database Error", f"Could not delete item: {error}")

    def table_item_clicked(self):
        selected_row = self.table.currentRow()
        if selected_row > -1:
            self.current_selected_id = int(self.table.item(selected_row, 0).text())
            self.name_input.setText(self.table.item(selected_row, 1).text())
            self.quantity_input.setText(self.table.item(selected_row, 2).text())
            self.price_input.setText(self.table.item(selected_row, 3).text())

    def clear_inputs(self):
        self.name_input.clear()
        self.quantity_input.clear()
        self.price_input.clear()
        self.current_selected_id = None
        
    def export_to_csv(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save CSV", "", "CSV Files (*.csv)")
        if path:
            try:
                rows = self.db_manager.get_items()
                with open(path, 'w', newline='', encoding='utf-8') as csvfile:
                    writer = csv.writer(csvfile)
                    writer.writerow(["ID", "Name", "Quantity", "Price"])
                    writer.writerows(rows)
                QMessageBox.information(self, "Success", "Data exported successfully.")
            except Exception as e:
                QMessageBox.critical(self, "Export Error", f"Failed to export data: {e}")

    def closeEvent(self, event):
        """Ensure the database connection is closed when the app exits."""
        self.db_manager.close()
        super().closeEvent(event)

#Application entry point
if __name__ == "__main__":
    app = QApplication(sys.argv)
    # -- ------- STYLESHEET (QSS) ------------------- -----------------
    style_sheet = """
    QWidget {
        background-color: #F0F2F5;
        color: #333333;
        font-size: 14px;
        border: none;
    }

    QMainWindow {
        background-color: #FFFFFF;
    }

    QLineEdit, QTableWidget {
        background-color: #FFFFFF;
        border: 1px solid #D1D1D1;
        border-radius: 5px;
        padding: 6px;
    }

    QLineEdit:focus {
        border: 2px solid #0078D7;
    }

    QTableWidget {
        gridline-color: #E0E0E0;
    }

    QHeaderView::section {
        background-color: #E9ECEF;
        padding: 5px;
        border-bottom: 2px solid #0078D7;
    }

    QPushButton {
        color: #FFFFFF;
        padding: 8px 16px;
        border-radius: 5px;
    }

    QPushButton {
        background-color: #0078D7;
    }
    QPushButton:hover {
        background-color: #005A9E;
    }
    QPushButton:pressed {
        background-color: #004578;
    }

    #UpdateButton {
        background-color: #28A745; /* Professional Green */
    }
    #UpdateButton:hover {
        background-color: #218838;
    }

    #DeleteButton {
        background-color: #DA373C;
    }
    #DeleteButton:hover {
        background-color: #A82A2F;
    }
"""
    app.setStyleSheet(style_sheet)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())