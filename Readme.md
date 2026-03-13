1. Work Order SLA Checker
Description

This program determines the Service Level Agreement (SLA) hours for a work order based on its priority level.

In asset management systems like IBM Maximo, work orders are assigned priorities. Each priority has a specific time limit within which the work must be completed.

The program takes the priority as input and returns the corresponding SLA hours.

Priority and SLA Mapping
Priority	SLA Hours
1	4 hours
2	8 hours
3	24 hours
4	72 hours

If an invalid priority is entered, the program returns -1.

Server Log Level Counter
Description

This program analyzes server log messages and counts how many times each log level appears.

Server logs often contain messages categorized by levels such as INFO, WARN, and ERROR. The program processes a list of log messages, extracts the log level, and counts the occurrences of each level.

Example Input
["ERROR: disk full", "INFO: started", "ERROR: timeout", "WARN: low memory"]
Example Output
{'ERROR': 2, 'INFO': 1, 'WARN': 1}
Technologies Used

Python

Basic data structures (lists and dictionaries)

Functions

Loops and conditional statements

String manipulation
