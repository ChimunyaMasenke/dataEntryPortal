#!/bin/bash

echo "Starting build process for StudentAID..."

# Run the flet pack command
/Users/nchimunyamasenke/Library/Python/3.9/bin/flet pack main.py --name "StudentAID" --icon "assets/Icon.icns" -y

echo "Build finished! You can find the app in the 'dist' folder."
