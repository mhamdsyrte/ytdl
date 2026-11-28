#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""main.py - أندرويد: WebView + خدمة خلفية | Termux/Pydroid: python main.py ثم يفتح المتصفح"""
import subprocess, threading, time, urllib.parse, webbrowser
import core

URL = "http://127.0.0.1:%d/" % core.PORT


def wait_up(t=20):
    for _ in range(t * 4):
        if core.is_up():
            return True
        time.sleep(.25)
    return False


if not core.ANDROID:
    if core.is_up():
        print("يعمل بالفعل:", URL)
    else:
        print("افتح المتصفح على:", URL)

        def op():
            time.sleep(1)
            try:
                subprocess.Popen(["termux-open-url", URL], stderr=subprocess.DEVNULL)
            except Exception:
                try:
                    webbrowser.open(URL)
                except Exception:
                    pass
        threading.Thread(target=op, daemon=True).start()
        core.serve()
else:
    from kivy.app import App
    from kivy.clock import Clock
    from kivy.core.window import Window
    from kivy.uix.label import Label
    from jnius import autoclass, PythonJavaClass, java_method
    from android import activity
    from android.runnable import run_on_ui_thread
    from android.permissions import request_permissions

    Act = autoclass("org.kivy.android.PythonActivity").mActivity
    WV = None

    class CB(PythonJavaClass):
        __javainterfaces__ = ["android/webkit/ValueCallback"]
        __javacontext__ = "app"

        @java_method("(Ljava/lang/Object;)V")
        def onReceiveValue(self, v):
            if str(v) != "true":
                Act.moveTaskToBack(True)  # زر الرجوع: يخفي التطبيق والتحميل يستمر
    _cb = CB()

    def storage_access():  # أندرويد 11+: صلاحية الكتابة في مجلد Download
        try:
            Env = autoclass("android.os.Environment")
            if not Env.isExternalStorageManager():
                Intent, St, Uri = autoclass("android.content.Intent"), autoclass("android.provider.Settings"), autoclass("android.net.Uri")
                Act.startActivity(Intent(St.ACTION_MANAGE_APP_ALL_FILES_ACCESS_PERMISSION,
                                         Uri.parse("package:" + Act.getPackageName())))
        except Exception as e:
            print(e)

    def start_service():
        try:
            S = autoclass(str(Act.getPackageName()) + ".ServiceDownloader")
            try:
                S.start(Act, "icon", "YT Downloader", "Downloads running", "")
            except Exception:
                S.start(Act, "")
        except Exception as e:
            print(e)

    @run_on_ui_thread
    def make_webview():
        global WV
        W, LP = autoclass("android.webkit.WebView"), autoclass("android.view.ViewGroup$LayoutParams")
        WV = W(Act)
        s = WV.getSettings()
        s.setJavaScriptEnabled(True)
        s.setDomStorageEnabled(True)
        WV.setWebViewClient(autoclass("android.webkit.WebViewClient")())
        WV.setWebChromeClient(autoclass("android.webkit.WebChromeClient")())
        Act.addContentView(WV, LP(LP.MATCH_PARENT, LP.MATCH_PARENT))
        WV.loadUrl(URL)

    @run_on_ui_thread
    def js_back():
        WV.evaluateJavascript("window.onBack?window.onBack():false", _cb)

    @run_on_ui_thread
    def open_shared(intent=None):  # مشاركة رابط من يوتيوب/تطبيق آخر -> معاينة داخل التطبيق
        try:
            i = intent or Act.getIntent()
            t = i.getStringExtra("android.intent.extra.TEXT")
            if t and WV is not None:
                import re
                m = re.search(r"https?://\S+", str(t))
                if m:
                    WV.loadUrl(URL + "#" + urllib.parse.quote(m.group(0), safe=""))
        except Exception as e:
            print(e)

    class YT(App):
        def build(self):
            Window.bind(on_keyboard=self.key)
            activity.bind(on_new_intent=open_shared)
            threading.Thread(target=self.boot, daemon=True).start()
            return Label(text="Starting...")

        def boot(self):
            if not core.is_up():
                start_service()
            if not wait_up(20):  # احتياط: تشغيل السيرفر داخل التطبيق
                threading.Thread(target=core.serve, daemon=True).start()
                wait_up(10)
            make_webview()
            time.sleep(1.5)
            open_shared()

        def on_start(self):
            request_permissions(["android.permission.WRITE_EXTERNAL_STORAGE",
                                 "android.permission.READ_EXTERNAL_STORAGE",
                                 "android.permission.POST_NOTIFICATIONS"])
            storage_access()

        def on_pause(self):
            return True

        def key(self, w, k, *a):
            if k == 27 and WV is not None:
                js_back()
                return True
            return False

    YT().run()
