[app]
title = Dark Aura Riya
package.name = darkaurariya
package.domain = org.raj
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3==3.11.9,kivy==2.3.1,pyjnius,android
orientation = portrait
fullscreen = 0
android.permissions = RECORD_AUDIO,CAMERA,FLASHLIGHT,INTERNET
android.api = 33
android.minapi = 21
android.archs = arm64-v8a
android.allow_backup = True
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 0

