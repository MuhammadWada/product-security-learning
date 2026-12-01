'''
I'm following the tutorial outlined in the XML ElementTree API documentation.
I think it is a useful skill to read documentation instead of just doing
Google searches on it so that I can get used to researching and experimenting
https://docs.python.org/3/library/xml.etree.elementtree.html
'''

import xml.etree.ElementTree as ET # Imports the ElementTree XML API

# The ELementTree XML API represents XML data as two classes:
#  1. ElementTree - the entire XML document, represented as a tree
#  2. Element -     a node on the tree
#
# The XML API permits operations on the entire tree or on a node of the tree

# Import the XML tree as an ElementTree object

tree = ET.parse(".\\data\\Windows-System-Event-Log_20260911_130622.xml") # note: Windows requires escaping the backslash for URL strings