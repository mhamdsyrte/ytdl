[app]
title = YT Downloader
package.name = ytdownloader
package.domain = org.ytdl
source.dir = .
source.include_exts = py
version = 1.0
requirements = python3==3.11.9,hostpython3==3.11.9,kivy,pyjnius,android,certifi,openssl,yt-dlp
orientation = portrait
icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/presplash.png
android.presplash_color = #0B0D12
android.manifest.launch_mode = singleTask
services = downloader:service.py:foreground
android.permissions = INTERNET,FOREGROUND_SERVICE,POST_NOTIFICATIONS,WAKE_LOCK,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE,MANAGE_EXTERNAL_STORAGE
android.manifest.intent_filters = intent_filters.xml
android.api = 33
android.build_tools_version = 34.0.0
android.build_tools = 34.0.0
android.minapi = 24
android.archs = arm64-v8a
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
p4a.branch = master
