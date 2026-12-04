#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""main.py - أندرويد: WebView + خدمة خلفية | Termux/Pydroid: python main.py"""
import json, os, re, subprocess, threading, time, urllib.parse, urllib.request, webbrowser

PORT = 8765
URL = "http://127.0.0.1:%d/" % PORT
ANDROID = "ANDROID_ARGUMENT" in os.environ or "ANDROID_PRIVATE" in os.environ


def req(path, data=None, t=3):
    r = urllib.request.Request(URL + path, None if data is None else json.dumps(data).encode(),
                               {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=t))


def is_up():
    try:
        urllib.request.urlopen(URL + "api/jobs", timeout=1)
        return True
    except Exception:
        return False


def wait_up(t=20):
    for _ in range(t * 5):
        if is_up():
            return True
        time.sleep(.2)
    return False


if not ANDROID:
    import core
    if is_up():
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
    LAST = [0]
    SPL = ("<body style='margin:0;background:#0b0d12;display:grid;place-items:center;height:100vh'><i style='width:44px;height:44px;"
           "border:5px solid #2a3042;border-top-color:#ff4d5e;border-radius:50%;animation:r 1s linear infinite'></i>"
           "<style>@keyframes r{to{transform:rotate(360deg)}}</style>")
    SPL_T = "<body style='margin:0;background:transparent'>"  # عند المشاركة: شفاف ليظهر التطبيق الآخر خلفه
    ERR = ""

    class CB(PythonJavaClass):
        __javainterfaces__ = ["android/webkit/ValueCallback"]
        __javacontext__ = "app"

        @java_method("(Ljava/lang/Object;)V")
        def onReceiveValue(self, v):
            if str(v) != "true":
                Act.moveTaskToBack(True)  # زر الرجوع: يخفي التطبيق والتحميل يستمر
    _cb = CB()

    class KL(PythonJavaClass):
        __javainterfaces__ = ["android/view/View$OnKeyListener"]
        __javacontext__ = "app"

        @java_method("(Landroid/view/View;ILandroid/view/KeyEvent;)Z")
        def onKey(self, v, code, ev):
            if code == 4:
                if ev.getAction() == 1:
                    js_back()
                return True
            return False
    _kl = KL()

    def hide_sdl():  # تجريبي: إخفاء سطح Kivy الأسود كي تظهر النافذة فوق التطبيق الآخر
        try:
            autoclass("org.libsdl.app.SDLActivity").mSurface.setVisibility(8)
        except Exception as e:
            print(e)

    def storage_access():  # أندرويد 11+: صلاحية الكتابة في مجلد Download
        try:
            Env = autoclass("android.os.Environment")
            if not Env.isExternalStorageManager():
                It, St, Uri = autoclass("android.content.Intent"), autoclass("android.provider.Settings"), autoclass("android.net.Uri")
                Act.startActivity(It(St.ACTION_MANAGE_APP_ALL_FILES_ACCESS_PERMISSION,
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

    def shared_url(i):  # رابط من مشاركة خارجية -> نافذة التحميل المنبثقة
        try:
            t = i.getStringExtra("android.intent.extra.TEXT") or i.getDataString()
            m = re.search(r"https?://\S+", str(t or ""))
            if m:
                i.removeExtra("android.intent.extra.TEXT")
                return URL + "#share:" + urllib.parse.quote(m.group(0), safe="")
        except Exception as e:
            print(e)
        return None

    @run_on_ui_thread
    def make_webview(share):
        global WV, ERR
        try:
            W, LP = autoclass("android.webkit.WebView"), autoclass("android.view.ViewGroup$LayoutParams")
            wv = W(Act)
            s = wv.getSettings()
            s.setJavaScriptEnabled(True)
            s.setDomStorageEnabled(True)
            wv.setBackgroundColor(0)
            wv.setWebViewClient(autoclass("android.webkit.WebViewClient")())
            wv.setWebChromeClient(autoclass("android.webkit.WebChromeClient")())
            wv.setFocusableInTouchMode(True)
            wv.setOnKeyListener(_kl)
            Act.addContentView(wv, LP(LP.MATCH_PARENT, LP.MATCH_PARENT))
            WV = wv
            wv.requestFocus()
            wv.loadDataWithBaseURL(None, SPL_T if share else SPL, "text/html", "utf-8", None)
            if share:
                hide_sdl()
        except Exception:
            import traceback
            ERR = traceback.format_exc()

    @run_on_ui_thread
    def go(url):
        if WV is not None:
            WV.loadUrl(url)

    @run_on_ui_thread
    def js_back():
        if time.time() - LAST[0] < .4:
            return
        LAST[0] = time.time()
        WV.evaluateJavascript("window.onBack?window.onBack():false", _cb)

    @run_on_ui_thread
    def hide():
        Act.moveTaskToBack(True)

    @run_on_ui_thread
    def open_shared(intent):
        u = shared_url(intent)
        if u and WV is not None:
            hide_sdl()
            WV.loadUrl(u)

    def uri_path(u):  # content://...tree/primary:Download/X -> مسار حقيقي
        m = re.match(r"/tree/([^:]+):(.*)", urllib.parse.unquote(str(u.getPath())))
        if not m:
            return ""
        v, rest = m.groups()
        return (("/storage/emulated/0" if v == "primary" else "/storage/" + v) + "/" + rest).rstrip("/")

    def on_result(rc, res, data):
        if rc == 7 and res == -1 and data is not None:
            p = uri_path(data.getData())
            if p:
                threading.Thread(target=lambda: req("api/settings", {"folder": p}), daemon=True).start()

    @run_on_ui_thread
    def pick_folder():
        It = autoclass("android.content.Intent")
        Act.startActivityForResult(It(It.ACTION_OPEN_DOCUMENT_TREE), 7)

    def bridge():  # أوامر الصفحة: إخفاء التطبيق / اختيار مجلد
        while True:
            time.sleep(.6)
            try:
                f = req("api/ui", t=2)
            except Exception:
                continue
            if f.get("pick"):
                pick_folder()
            elif f.get("hide"):
                hide()
            elif f.get("storage"):
                storage_access()

    class YT(App):
        def build(self):
            Window.bind(on_keyboard=self.key)
            activity.bind(on_new_intent=open_shared)
            activity.bind(on_activity_result=on_result)
            threading.Thread(target=self.boot, daemon=True).start()
            self.lb = Label(text="", halign="left", valign="top", font_size="12sp")
            self.lb.bind(size=lambda w, s: setattr(w, "text_size", s))
            return self.lb

        def boot(self):
            if not is_up():
                start_service()
            su = shared_url(Act.getIntent())
            make_webview(bool(su))  # واجهة فورية بدل الشاشة السوداء
            if not wait_up(25):  # احتياط: تشغيل السيرفر داخل التطبيق
                import core
                threading.Thread(target=core.serve, daemon=True).start()
                wait_up(10)
            if WV is None:
                time.sleep(2)
            if WV is None:
                Clock.schedule_once(lambda dt: setattr(self.lb, "text", ERR or "WebView failed"))
            go(su or URL)
            bridge()

        def on_start(self):  # أذونات أندرويد العادية فقط عند الفتح؛ صلاحية كل الملفات تُطلب لاحقاً وبطلب صريح من المستخدم فقط
            request_permissions(["android.permission.WRITE_EXTERNAL_STORAGE",
                                 "android.permission.READ_EXTERNAL_STORAGE",
                                 "android.permission.POST_NOTIFICATIONS"])

        def on_pause(self):
            return True

        def key(self, w, k, *a):
            if k == 27 and WV is not None:
                js_back()
                return True
            return False

    YT().run()
