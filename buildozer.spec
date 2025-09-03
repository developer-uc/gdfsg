[app]
# Name of your app
title = TodoApp
package.name = todoapp
package.domain = org.test

# Source file to launch
source.dir = .
source.include_exts = py,png,jpg,kv,atlas

# Main Python file
main.py = main.py

# Icon (optional, replace with your own later)
icon.filename = %(source.dir)s/icon.png

# Supported orientation (landscape, portrait or all)
orientation = portrait

# Permissions (for future use like notifications, storage, etc.)
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# Requirements (Python libraries to include)
requirements = python3,kivy==2.2.1,kivymd==1.1.1,plyer

# Minimum API your phone supports (Android 7 = API 21)
android.minapi = 21

# Target API (safe latest stable)
android.api = 31

# Architecture (keep both for compatibility)
android.archs = armeabi-v7a, arm64-v8a

# APK name
package.version = 1.0
package.version_code = 1

# Entry point
entrypoint = main.py

[buildozer]
log_level = 2
warn_on_root = 1
