[app]
title = Meu App
package.name = meuapp
package.domain = org.gatoloko898
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,pem
icon.filename = %(source.dir)s/icon.png
version = 0.1
requirements = python3,kivy,cryptography
orientation = portrait
fullscreen = 0
android.api = 33
android.minapi = 21
android.accept_sdk_license = True
log_level = 2

[buildozer]
log_level = 2
warn_on_root = 1
