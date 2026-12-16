"""
@ Valorisation Recherche HSCM, Societe en Commandite – 2023
See the file LICENCE for full license details.
"""
from qtpy import QtCore
""" 
    Model to placed between the files_check_event_model(QAbstractModel) and 
    the event_treeview (QTreeView) in order to filter groups and names.
    i.e. Filter the Tree viee to see only the artifacts via the search line edit "Comp".

    A custom model has been created to re-implement filterAcceptsRow.
    The default behavior of QSortFilterProxyModel is to filter the parent and 
    all the children.  EventsProxyModel only filters the events group and names 
    (not the filename).
"""
class EventsProxyModel(QtCore.QSortFilterProxyModel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.filenames_filters = None
        self.group_name_search_pattern = None


    # source_row – PySide.QtCore.int, source_parent – PySide.QtCore.QModelIndex
    def filterAcceptsRow(self, sourceRow, sourceParent):
        # index(int row, int column, const QModelIndex &parent = QModelIndex())
        source_model = self.sourceModel()
        index = source_model.index(sourceRow, 0, sourceParent) # string (filename, group, name)
        item = source_model.itemFromIndex(index)

        # Only the file item has a data set to the complete path
        # It is a file, so we display it if it is selected, or if no file is selected
        if item.data():
            return self._file_shown(item.data())

        # Extract the parent item to evaluate if it is a group or a name
        parent_item = item.parent()
        # Extract the grand parent item to evaluate if it is a name item
        grand_parent = parent_item.parent() if parent_item is not None else None
        # The search is not case sensitive, and an empty search shows all the events
        pattern = self.group_name_search_pattern.lower() if self.group_name_search_pattern else None

        # If the parent item is a file item, we know that the item is a group item
        if parent_item is not None and parent_item.data():
            if not self._file_shown(parent_item.data()):
                return False
            if pattern is None:
                return True
            # Display only if it matches the pattern, or if one of its names matches it
            if pattern in item.text().lower():
                return True
            return any(pattern in item.child(i_child).text().lower() for i_child in range(item.rowCount()))

        # If the grand parent item is a file item, we know that the item is a name item
        if grand_parent is not None and grand_parent.data():
            if not self._file_shown(grand_parent.data()):
                return False
            if pattern is None:
                return True
            # Display only if it matches the pattern, or if its group (parent item) matches it
            return pattern in item.text().lower() or pattern in parent_item.text().lower()

        return True


    def _file_shown(self, filename):
        """ True if the events of the file are shown: the file is selected in the list of files,
            or no file is selected (the events of all the files are then shown and searched).
        """
        return not self.filenames_filters or filename in self.filenames_filters


    def set_filenames_filters(self, filenames):
        self.filenames_filters = filenames
        self.invalidateFilter()
    

    def set_groups_names_search_pattern(self, pattern):
        self.group_name_search_pattern = pattern
        self.invalidateFilter()


    @property
    def selection(self):
        return self._selection
    
    
    @selection.setter
    def selection(self, value):
        self._selection = value

    def count_checked_items_cohort(self):
        """ Return the number of event names and groups checked, in all the files.
            Each checked item is counted, so a name checked in 2 files counts 2.
        """
        def count_checked_recursive(item):
            name_checked = 0
            group_checked = 0
            for row in range(item.rowCount()):
                child = item.child(row)
                if child.isCheckable() and (child.checkState() in (QtCore.Qt.Checked, QtCore.Qt.PartiallyChecked)):
                    if child.hasChildren():
                        group_checked += 1
                    else:
                        name_checked += 1
                # Recurse into deeper levels if needed
                child_name_checked, child_group_checked = count_checked_recursive(child)
                name_checked += child_name_checked
                group_checked += child_group_checked
            return name_checked, group_checked

        total_name_checked = 0
        total_group_checked = 0
        model = self.sourceModel()
        if model is not None:
            for row in range(model.rowCount()):
                top_item = model.item(row)
                if top_item is not None:
                    if top_item.isCheckable() and (top_item.checkState() in (QtCore.Qt.Checked, QtCore.Qt.PartiallyChecked)):
                        if top_item.hasChildren():
                            total_group_checked += 1
                        else:
                            total_name_checked += 1
                    top_item_total_name_checked, top_item_total_group_checked = count_checked_recursive(top_item)
                    total_name_checked += top_item_total_name_checked
                    total_group_checked += top_item_total_group_checked

        return total_name_checked, total_group_checked