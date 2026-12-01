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

tree = ET.parse("country_data.xml") # note: Windows requires escaping the backslash for URL strings
# tree is a ElementTree object, which contains the entire XML tree

root = tree.getroot()
# root is the top node in the tree, and is of datatype Element

# Elements have the attributes .tag, .attrib and .text.
#   .tag        returns the tag name (or element name) (e.g., <country name="Singapore"> would return country)
#   .attrib     returns the attribute name associated with a tag, along with its value, as a dictionary (e.g., root[1].attrib is <country name="Singapore">, and would return {'name': 'Singapore'})
#   .text       returns the text between tags (e.g., if root[1].attrib was <country name="Singapore">foo</country>, then it would return foo)

print('Evaluating root.tag. Given that root = <data>, it should return the "data".')
print(root.tag)

print('Evaluating root.attrib. Given that root = <data>, it should return an empty dictionary, or {}.')
print(root.attrib)

print('Evaluating len(root). Given that there are three elements one level below root, and each of these level one elements has either four or five children elements, I expect a two dimentional list [[1,5], [1,4], [1,5]]')
print(len(root)
      )
print('Evaluating root[1].tag. Given that root[1] = <country name="Singapore">, it should return the tag name "country".')
print(root[1].tag)

print('Evaluating root[1][0].text. Given that root[1][0] = <rank>4</rank>, it should return "4".')
print(root[1][0].text)

print('Evaluating root[1].attrib on the next line. Given that root[1] = <country name="Singapore">, it should return a dictionary {name : Singapore}')
print(root[1].attrib)