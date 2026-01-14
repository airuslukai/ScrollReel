[app]

# (str) Title of your application
title = ScrollReel

# (str) Package name
package.name = scrollreel

# (str) Package domain (needed for android/ios packaging)
package.domain = org.kushagra

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,txt

# (list) List of inclusions using pattern matching
#source.include_patterns = assets/*,images/*.png

# (list) Source files to exclude (let empty to include all the files)
#source.exclude_exts = spec

# (list) List of directory to exclude (let empty to include all the files)
#source.exclude_dirs = tests, bin, venv

# (list) List of exclusions using pattern matching
#source.exclude_patterns = license,images/*/*.jpg

# (str) Application versioning (method 1)
version = 1.0

# (list) Application requirements
# comma separated e.g. requirements = sqlite3,kivy
requirements = python3,flet,flet-webview

# (str) Custom source folders for requirements
# packagename.search_paths = ../../libs

# (str) Presplash of the application
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Icon of the application
#icon.filename = %(source.dir)s/data/icon.png

# (str) Supported orientation (one of landscape, sensorLandscape, portrait or all)
orientation = portrait

# (list) List of service to declare
#services = NAME:ENTRYPOINT_TO_PY,NAME2:ENTRYPOINT2_TO_PY

#
# Android specific
#

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Permissions
android.permissions = INTERNET,ACCESS_NETWORK_STATE

# (int) Target Android API, should be as high as possible.
android.api = 31

# (int) Minimum API your APK will support.
android.minapi = 21

# (int) Android SDK version to use
#android.sdk = 20

# (str) Android NDK version to use
#android.ndk = 19b

# (str) Android NDK directory (if empty, it will be automatically downloaded.)
#android.ndk_path =

# (str) Android SDK directory (if empty, it will be automatically downloaded.)
#android.sdk_path =

# (str) ANT directory (if empty, it will be automatically downloaded.)
#android.ant_path =

# (bool) If True, then skip trying to update the Android sdk
# This can be useful to avoid excess downloads or network errors
#android.skip_update = False

# (bool) If True, then automatically accept SDK license
# agreements. This is intended for automation only.
android.accept_sdk_license = True

# (str) Android entry point, default is ok for Kivy-based app
#android.entrypoint = org.kivy.android.PythonActivity

# (str) Android app theme, default is ok for Kivy-based app
# android.apptheme = "@android:style/Theme.NoTitleBar"

# (list) Pattern to whitelist for the libpybundle.so
#android.libpybundle_whitelist =

# (str) Extra xml to write directly inside the <manifest> element of AndroidManifest.xml
# use BackupRules to disable backup of your app data
#android.manifest.xml_extras =

# (str) Extra xml to write directly inside the <application> element of AndroidManifest.xml
# android.manifest.application_xml_extras =

# (str) launchMode to set for the main activity
#android.manifest.launch_mode = standard

# (list) Android brightnes configuration
#android.manifest.brightness =

# (list) Android screen length configuration
#android.manifest.screen_length =

# (str) Android manifest intent filters
#android.manifest.intent_filters =

# (str) Android logcat filters to use
#android.logcat_filters = *:S python:D

# (str) Android additional libraries to copy into libs/armeabi
#android.add_libs_armeabi = lib/armeabi/libtest.so

# (str) Android additional libraries to copy into libs/armeabi-v7a
#android.add_libs_armeabi_v7a = lib/armeabi-v7a/libtest.so

# (str) Android additional libraries to copy into libs/arm64-v8a
#android.add_libs_arm64_v8a = lib/arm64-v8a/libtest.so

# (str) Android additional libraries to copy into libs/x86
#android.add_libs_x86 = lib/x86/libtest.so

# (str) Android additional libraries to copy into libs/x86_64
#android.add_libs_x86_64 = lib/x86_64/libtest.so

# (list) Android architectures to build for, choices: armeabi-v7a, arm64-v8a, x86, x86_64
android.archs = arm64-v8a, armeabi-v7a

# (bool) enables Android auto backup
android.allow_backup = True

# (list) Android gradledependencies
#android.gradle_dependencies =

# (str) Android application name
#android.app_name = ScrollReel

[buildozer]

# (int) Log level (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Display warning if buildozer is run as root (0 = off, 1 = on)
warn_on_root = 1

# (str) Path to build artifact storage, default is .buildozer
#build_dir = ./.buildozer

# (str) Path to binary installation directory, default is bin
#bin_dir = ./bin
