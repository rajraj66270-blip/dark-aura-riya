[app]
title = Dark Aura Riya
package.name = darkaurariya
package.domain = org.raj
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy==2.3.1,pyjnius,plyer,requests,cython==0.29.36
orientation = portrait
fullscreen = 0
android.permissions = RECORD_AUDIO,CAMERA,FLASHLIGHT,INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE
android.api = 33
android.minapi = 21
android.archs = arm64-v8a
android.allow_backup = True
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 0



