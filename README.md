# Smart Home Device Manager

A simple Python console program for managing smart classroom devices at a small tutoring centre.

## Main features
- Add a new device with its room or location (default status: Offline)
- Update a device's status
- View all devices
- Search by device name (ignores capitalisation)
- Exit safely

## Main functions
`display_menu()`, `find_device()`, `add_device()`, `update_device_status()`, `view_all_devices()`, `search_device()`, `main()`

## Approved status values
Online, Offline, Under Maintenance

## Requirements
Any standard Python 3 version. No modules or installation needed.

## How to run
Open `smart_device_manager.py` in PyCharm (or any Python 3 environment) and run the file.

## Known limitation
Device data is stored in memory only and is cleared when the program closes.

## Possible future improvements
Permanent file or database storage, delete-device option, device categories, alphabetical sorting, date and time records, graphical interface.
