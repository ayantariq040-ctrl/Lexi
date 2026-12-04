#!/usr/bin/env python3
# Lexi Android project generator. GitHub Actions isay chalakar APK banata hai.
import os, shutil, base64, struct, zlib

OUT = 'lexi-android'
PKG = 'pk.lexi.app'
# Phone-control (Accessibility) ON/OFF. Play Protect agar app block kare to False kar dein.
ENABLE_A11Y = False
ASSET_FILES = ['admin-index.html', 'admin-manifest.json', 'avatar.jpg', 'admin-icon-192.png', 'admin-icon-512.png']

def w(path, text, mode='w'):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if mode == 'wb':
        open(full, 'wb').write(text)
    else:
        open(full, 'w', encoding='utf8').write(text)

if os.path.isdir(OUT):
    shutil.rmtree(OUT)

w('settings.gradle', '''pluginManagement {
    repositories { google(); mavenCentral(); gradlePluginPortal() }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories { google(); mavenCentral() }
}
rootProject.name = 'Lexi'
include ':app'
''')
w('build.gradle', '''plugins {
    id 'com.android.application' version '8.5.2' apply false
}
''')
w('gradle.properties', '''org.gradle.jvmargs=-Xmx2g -Dfile.encoding=UTF-8
android.useAndroidX=true
android.nonTransitiveRClass=true
''')
w('app/build.gradle', '''plugins {
    id 'com.android.application'
}

android {
    namespace 'pk.lexi.app'
    compileSdk 34

    defaultConfig {
        applicationId 'pk.lexi.app'
        minSdk 29
        targetSdk 34
        versionCode 1
        versionName '1.0'
    }

    signingConfigs {
        lexi {
            storeFile file('lexi.keystore')
            storePassword 'android'
            keyAlias 'androiddebugkey'
            keyPassword 'android'
        }
    }

    buildTypes {
        debug {
            signingConfig signingConfigs.lexi
        }
    }

    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }
}

dependencies {
    implementation 'androidx.webkit:webkit:1.11.0'
}
''')
w('app/lexi.keystore', base64.b64decode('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'), 'wb')

w('app/src/main/AndroidManifest.xml', '''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-permission android:name="android.permission.MODIFY_AUDIO_SETTINGS" />
    <uses-permission android:name="android.permission.CALL_PHONE" />
    <uses-permission android:name="android.permission.SEND_SMS" />
    <uses-permission android:name="android.permission.READ_CONTACTS" />
    <uses-permission android:name="com.android.alarm.permission.SET_ALARM" />
    <uses-permission android:name="android.permission.VIBRATE" />
    <uses-permission android:name="android.permission.WRITE_SETTINGS" />

    <uses-feature android:name="android.hardware.telephony" android:required="false" />
    <uses-feature android:name="android.hardware.microphone" android:required="false" />

    <queries>
        <intent>
            <action android:name="android.intent.action.MAIN" />
            <category android:name="android.intent.category.LAUNCHER" />
        </intent>
        <intent>
            <action android:name="android.speech.RecognitionService" />
        </intent>
        <intent>
            <action android:name="android.intent.action.TTS_SERVICE" />
        </intent>
    </queries>

    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="Lexi"
        android:theme="@android:style/Theme.DeviceDefault.NoActionBar"
        android:usesCleartextTraffic="false">

        <activity
            android:name=".MainActivity"
            android:exported="true"
            android:configChanges="orientation|screenSize|keyboardHidden|smallestScreenSize|screenLayout|uiMode"
            android:windowSoftInputMode="adjustResize">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <service
            android:name=".LexiA11y"
            android:exported="true"
            android:label="Lexi"
            android:permission="android.permission.BIND_ACCESSIBILITY_SERVICE">
            <intent-filter>
                <action android:name="android.accessibilityservice.AccessibilityService" />
            </intent-filter>
            <meta-data
                android:name="android.accessibilityservice"
                android:resource="@xml/lexi_a11y" />
        </service>
    </application>
</manifest>
''')

w('app/src/main/res/xml/lexi_a11y.xml', '''<?xml version="1.0" encoding="utf-8"?>
<accessibility-service xmlns:android="http://schemas.android.com/apk/res/android"
    android:accessibilityEventTypes="typeWindowStateChanged|typeWindowContentChanged"
    android:accessibilityFeedbackType="feedbackGeneric"
    android:accessibilityFlags="flagReportViewIds|flagRetrieveInteractiveWindows|flagIncludeNotImportantViews"
    android:canRetrieveWindowContent="true"
    android:canPerformGestures="true"
    android:description="@string/a11y_desc"
    android:notificationTimeout="100" />
''')

w('app/src/main/res/values/strings.xml', '''<?xml version="1.0" encoding="utf-8"?>
<resources>
    <string name="a11y_desc">Lexi aap ke kehne par screen padhti hai aur tap, typing aur scroll karti hai. Password, paisa aur delete wale kaam kabhi nahi karti.</string>
</resources>
''')

w('app/src/main/java/pk/lexi/app/LexiA11y.java', r'''package pk.lexi.app;

import android.accessibilityservice.AccessibilityService;
import android.accessibilityservice.GestureDescription;
import android.content.Intent;
import android.graphics.Path;
import android.graphics.Rect;
import android.os.Build;
import android.os.Bundle;
import android.view.accessibility.AccessibilityEvent;
import android.view.accessibility.AccessibilityNodeInfo;

import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.regex.Pattern;

public class LexiA11y extends AccessibilityService {
    static volatile LexiA11y inst;

    private static final Pattern DENY = Pattern.compile(
            "\\b(pay|payment|pay now|transfer|purchase|buy|buy now|send money|delete|uninstall|factory reset|erase|remove account|confirm order|place order|checkout|donate|subscribe|bhejo paisa)\\b");

    @Override
    protected void onServiceConnected() {
        inst = this;
        super.onServiceConnected();
    }

    @Override
    public void onAccessibilityEvent(AccessibilityEvent event) {
    }

    @Override
    public void onInterrupt() {
    }

    @Override
    public boolean onUnbind(Intent intent) {
        inst = null;
        return super.onUnbind(intent);
    }

    @Override
    public void onDestroy() {
        inst = null;
        super.onDestroy();
    }

    // ---------- screen reading ----------
    static String dump() {
        LexiA11y s = inst;
        if (s == null) {
            return "NOSERVICE";
        }
        AccessibilityNodeInfo r = s.getRootInActiveWindow();
        if (r == null) {
            return "EMPTY";
        }
        String pkg = String.valueOf(r.getPackageName());
        StringBuilder sb = new StringBuilder();
        sb.append("APP:").append(pkg);
        if ("pk.lexi.app".equals(pkg)) {
            sb.append(" (ye Lexi khud hai: pehle koi doosri app kholo ya home dabao)");
        }
        sb.append("\n");
        int[] n = {0};
        walk(r, sb, n, 0);
        return sb.toString();
    }

    private static void walk(AccessibilityNodeInfo node, StringBuilder sb, int[] n, int depth) {
        if (node == null || n[0] > 80 || sb.length() > 3800 || depth > 40) {
            return;
        }
        if (!node.isVisibleToUser()) {
            return;
        }
        CharSequence t = node.getText();
        CharSequence d = node.getContentDescription();
        CharSequence h = Build.VERSION.SDK_INT >= 26 ? node.getHintText() : null;
        String label = "";
        if (node.isPassword()) {
            label = "[password field]";
        } else if (t != null && t.length() > 0) {
            label = t.toString();
        } else if (d != null && d.length() > 0) {
            label = d.toString();
        } else if (h != null && h.length() > 0) {
            label = h.toString();
        }
        boolean edit = node.isEditable();
        boolean click = node.isClickable();
        boolean scroll = node.isScrollable();
        if (label.length() > 0 || edit || scroll) {
            if (label.length() > 70) {
                label = label.substring(0, 70);
            }
            label = label.replace("\n", " ");
            StringBuilder f = new StringBuilder();
            if (click) {
                f.append('C');
            }
            if (edit) {
                f.append('E');
            }
            if (scroll) {
                f.append('S');
            }
            sb.append("- [").append(f).append("] ").append(label).append("\n");
            n[0]++;
        }
        int c = node.getChildCount();
        for (int i = 0; i < c; i++) {
            walk(node.getChild(i), sb, n, depth + 1);
        }
    }

    // ---------- helpers ----------
    private static void collect(AccessibilityNodeInfo node, String q, List<AccessibilityNodeInfo> out, int depth) {
        if (node == null || depth > 40 || out.size() > 30) {
            return;
        }
        if (node.isVisibleToUser() && !node.isPassword()) {
            String a = node.getText() == null ? "" : node.getText().toString().toLowerCase(Locale.ROOT);
            String b = node.getContentDescription() == null ? "" : node.getContentDescription().toString().toLowerCase(Locale.ROOT);
            String c = (Build.VERSION.SDK_INT >= 26 && node.getHintText() != null) ? node.getHintText().toString().toLowerCase(Locale.ROOT) : "";
            if (a.contains(q) || b.contains(q) || c.contains(q)) {
                out.add(node);
            }
        }
        int cc = node.getChildCount();
        for (int i = 0; i < cc; i++) {
            collect(node.getChild(i), q, out, depth + 1);
        }
    }

    private static String labelOf(AccessibilityNodeInfo n) {
        String a = n.getText() == null ? "" : n.getText().toString();
        String b = n.getContentDescription() == null ? "" : n.getContentDescription().toString();
        return (a + " " + b).toLowerCase(Locale.ROOT);
    }

    private static AccessibilityNodeInfo findEditable(AccessibilityNodeInfo node, int depth) {
        if (node == null || depth > 40) {
            return null;
        }
        if (node.isVisibleToUser() && node.isEditable()) {
            return node;
        }
        int c = node.getChildCount();
        for (int i = 0; i < c; i++) {
            AccessibilityNodeInfo r = findEditable(node.getChild(i), depth + 1);
            if (r != null) {
                return r;
            }
        }
        return null;
    }

    private static AccessibilityNodeInfo findScrollable(AccessibilityNodeInfo node, int depth) {
        if (node == null || depth > 40) {
            return null;
        }
        if (node.isVisibleToUser() && node.isScrollable()) {
            return node;
        }
        int c = node.getChildCount();
        for (int i = 0; i < c; i++) {
            AccessibilityNodeInfo r = findScrollable(node.getChild(i), depth + 1);
            if (r != null) {
                return r;
            }
        }
        return null;
    }

    private boolean gestureTap(int x, int y) {
        Path p = new Path();
        p.moveTo(x, y);
        GestureDescription.Builder b = new GestureDescription.Builder();
        b.addStroke(new GestureDescription.StrokeDescription(p, 0, 80));
        return dispatchGesture(b.build(), null, null);
    }

    private boolean swipe(int x1, int y1, int x2, int y2) {
        Path p = new Path();
        p.moveTo(x1, y1);
        p.lineTo(x2, y2);
        GestureDescription.Builder b = new GestureDescription.Builder();
        b.addStroke(new GestureDescription.StrokeDescription(p, 0, 350));
        return dispatchGesture(b.build(), null, null);
    }

    // ---------- actions ----------
    static String tap(String text) {
        LexiA11y s = inst;
        if (s == null) {
            return "NOSERVICE";
        }
        String q = text == null ? "" : text.toLowerCase(Locale.ROOT).trim();
        if (q.length() == 0) {
            return "notfound";
        }
        if (DENY.matcher(q).find()) {
            return "blocked";
        }
        AccessibilityNodeInfo r = s.getRootInActiveWindow();
        if (r == null) {
            return "EMPTY";
        }
        List<AccessibilityNodeInfo> hits = new ArrayList<AccessibilityNodeInfo>();
        collect(r, q, hits, 0);
        if (hits.isEmpty()) {
            return "notfound";
        }
        AccessibilityNodeInfo pick = hits.get(0);
        for (AccessibilityNodeInfo h : hits) {
            String t = h.getText() == null ? "" : h.getText().toString().toLowerCase(Locale.ROOT).trim();
            String d = h.getContentDescription() == null ? "" : h.getContentDescription().toString().toLowerCase(Locale.ROOT).trim();
            if (t.equals(q) || d.equals(q)) {
                pick = h;
                break;
            }
        }
        if (DENY.matcher(labelOf(pick)).find()) {
            return "blocked";
        }
        AccessibilityNodeInfo c = pick;
        int guard = 0;
        while (c != null && !c.isClickable() && guard++ < 8) {
            c = c.getParent();
        }
        if (c != null && c.isClickable()) {
            if (c.performAction(AccessibilityNodeInfo.ACTION_CLICK)) {
                return "ok";
            }
        }
        Rect b = new Rect();
        pick.getBoundsInScreen(b);
        if (b.width() > 0 && b.height() > 0 && s.gestureTap(b.centerX(), b.centerY())) {
            return "ok";
        }
        return "error";
    }

    static String type(String text) {
        LexiA11y s = inst;
        if (s == null) {
            return "NOSERVICE";
        }
        AccessibilityNodeInfo r = s.getRootInActiveWindow();
        if (r == null) {
            return "EMPTY";
        }
        AccessibilityNodeInfo f = r.findFocus(AccessibilityNodeInfo.FOCUS_INPUT);
        if (f == null || !f.isEditable()) {
            f = findEditable(r, 0);
        }
        if (f == null) {
            return "noinput";
        }
        if (f.isPassword()) {
            return "blocked";
        }
        f.performAction(AccessibilityNodeInfo.ACTION_FOCUS);
        Bundle a = new Bundle();
        a.putCharSequence(AccessibilityNodeInfo.ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE, text == null ? "" : text);
        return f.performAction(AccessibilityNodeInfo.ACTION_SET_TEXT, a) ? "ok" : "error";
    }

    static String scroll(String dir) {
        LexiA11y s = inst;
        if (s == null) {
            return "NOSERVICE";
        }
        boolean down = !"up".equalsIgnoreCase(dir);
        AccessibilityNodeInfo r = s.getRootInActiveWindow();
        if (r != null) {
            AccessibilityNodeInfo sc = findScrollable(r, 0);
            if (sc != null && sc.performAction(down ? AccessibilityNodeInfo.ACTION_SCROLL_FORWARD : AccessibilityNodeInfo.ACTION_SCROLL_BACKWARD)) {
                return "ok";
            }
        }
        int w = s.getResources().getDisplayMetrics().widthPixels;
        int h = s.getResources().getDisplayMetrics().heightPixels;
        boolean ok = down ? s.swipe(w / 2, (int) (h * 0.75), w / 2, (int) (h * 0.30)) : s.swipe(w / 2, (int) (h * 0.30), w / 2, (int) (h * 0.75));
        return ok ? "ok" : "error";
    }

    static String key(String name) {
        LexiA11y s = inst;
        if (s == null) {
            return "NOSERVICE";
        }
        String k = name == null ? "" : name.toLowerCase(Locale.ROOT).trim();
        boolean ok;
        if ("back".equals(k)) {
            ok = s.performGlobalAction(GLOBAL_ACTION_BACK);
        } else if ("home".equals(k)) {
            ok = s.performGlobalAction(GLOBAL_ACTION_HOME);
        } else if ("recents".equals(k)) {
            ok = s.performGlobalAction(GLOBAL_ACTION_RECENTS);
        } else if ("notifications".equals(k)) {
            ok = s.performGlobalAction(GLOBAL_ACTION_NOTIFICATIONS);
        } else if ("quick".equals(k)) {
            ok = s.performGlobalAction(GLOBAL_ACTION_QUICK_SETTINGS);
        } else if ("lock".equals(k)) {
            ok = s.performGlobalAction(GLOBAL_ACTION_LOCK_SCREEN);
        } else if ("screenshot".equals(k)) {
            ok = s.performGlobalAction(GLOBAL_ACTION_TAKE_SCREENSHOT);
        } else if ("enter".equals(k)) {
            AccessibilityNodeInfo r = s.getRootInActiveWindow();
            AccessibilityNodeInfo f = r == null ? null : r.findFocus(AccessibilityNodeInfo.FOCUS_INPUT);
            ok = false;
            if (f != null && Build.VERSION.SDK_INT >= 30) {
                ok = f.performAction(AccessibilityNodeInfo.AccessibilityAction.ACTION_IME_ENTER.getId());
            }
            if (!ok) {
                String[] tries = {"send", "search", "go", "done", "enter", "next"};
                for (String t : tries) {
                    if ("ok".equals(tap(t))) {
                        ok = true;
                        break;
                    }
                }
            }
        } else {
            return "notfound";
        }
        return ok ? "ok" : "error";
    }
}
''')

w('app/src/main/java/pk/lexi/app/MainActivity.java', r'''package pk.lexi.app;

import android.Manifest;
import android.app.Activity;
import android.app.AlertDialog;
import android.content.DialogInterface;
import android.content.ContentValues;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.content.pm.ResolveInfo;
import android.database.Cursor;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.provider.AlarmClock;
import android.provider.ContactsContract;
import android.provider.MediaStore;
import android.speech.RecognitionListener;
import android.speech.RecognizerIntent;
import android.speech.SpeechRecognizer;
import android.speech.tts.TextToSpeech;
import android.speech.tts.UtteranceProgressListener;
import android.telephony.SmsManager;
import android.util.Base64;
import android.webkit.JavascriptInterface;
import android.webkit.JsPromptResult;
import android.webkit.JsResult;
import android.webkit.PermissionRequest;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.EditText;
import android.widget.Toast;

import androidx.webkit.WebViewAssetLoader;

import org.json.JSONObject;

import java.io.OutputStream;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

public class MainActivity extends Activity {
    private static final int RC_FILE = 11;
    private static final int RC_PERM = 12;
    private static final int RC_PERM_WEB = 13;

    private WebView web;
    private WebViewAssetLoader loader;
    private SpeechRecognizer recognizer;
    private ValueCallback<Uri[]> fileCallback;
    private PermissionRequest webPermission;
    private TextToSpeech tts;
    private boolean ttsReady = false;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        getWindow().setStatusBarColor(0xFF0B0518);
        getWindow().setNavigationBarColor(0xFF0B0518);

        web = new WebView(this);
        web.setBackgroundColor(0xFF0B0518);
        setContentView(web);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(true);
        s.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);

        loader = new WebViewAssetLoader.Builder()
                .addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this))
                .build();

        web.addJavascriptInterface(new Bridge(), "LexiAndroid");

        web.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                return loader.shouldInterceptRequest(request.getUrl());
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                Uri u = request.getUrl();
                if ("appassets.androidplatform.net".equals(u.getHost())) {
                    return false;
                }
                openExternal(u);
                return true;
            }
        });

        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onPermissionRequest(final PermissionRequest request) {
                runOnUiThread(new Runnable() {
                    @Override
                    public void run() {
                        if (checkSelfPermission(Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) {
                            request.grant(request.getResources());
                        } else {
                            webPermission = request;
                            requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, RC_PERM_WEB);
                        }
                    }
                });
            }

            @Override
            public boolean onJsAlert(WebView view, String url, String message, final JsResult result) {
                new AlertDialog.Builder(MainActivity.this)
                        .setMessage(message)
                        .setPositiveButton("OK", new DialogInterface.OnClickListener() {
                            @Override public void onClick(DialogInterface d, int w) { result.confirm(); }
                        })
                        .setOnCancelListener(new DialogInterface.OnCancelListener() {
                            @Override public void onCancel(DialogInterface d) { result.cancel(); }
                        })
                        .show();
                return true;
            }

            @Override
            public boolean onJsConfirm(WebView view, String url, String message, final JsResult result) {
                new AlertDialog.Builder(MainActivity.this)
                        .setMessage(message)
                        .setPositiveButton("Haan", new DialogInterface.OnClickListener() {
                            @Override public void onClick(DialogInterface d, int w) { result.confirm(); }
                        })
                        .setNegativeButton("Nahi", new DialogInterface.OnClickListener() {
                            @Override public void onClick(DialogInterface d, int w) { result.cancel(); }
                        })
                        .setOnCancelListener(new DialogInterface.OnCancelListener() {
                            @Override public void onCancel(DialogInterface d) { result.cancel(); }
                        })
                        .show();
                return true;
            }

            @Override
            public boolean onJsPrompt(WebView view, String url, String message, String defaultValue, final JsPromptResult result) {
                final EditText input = new EditText(MainActivity.this);
                input.setText(defaultValue == null ? "" : defaultValue);
                input.setSingleLine(false);
                new AlertDialog.Builder(MainActivity.this)
                        .setMessage(message)
                        .setView(input)
                        .setPositiveButton("OK", new DialogInterface.OnClickListener() {
                            @Override public void onClick(DialogInterface d, int w) { result.confirm(input.getText().toString()); }
                        })
                        .setNegativeButton("Cancel", new DialogInterface.OnClickListener() {
                            @Override public void onClick(DialogInterface d, int w) { result.cancel(); }
                        })
                        .setOnCancelListener(new DialogInterface.OnCancelListener() {
                            @Override public void onCancel(DialogInterface d) { result.cancel(); }
                        })
                        .show();
                return true;
            }

            @Override
            public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback, FileChooserParams params) {
                if (fileCallback != null) {
                    fileCallback.onReceiveValue(null);
                }
                fileCallback = callback;
                try {
                    startActivityForResult(params.createIntent(), RC_FILE);
                } catch (Exception e) {
                    fileCallback = null;
                    return false;
                }
                return true;
            }
        });

        web.setDownloadListener(new android.webkit.DownloadListener() {
            @Override
            public void onDownloadStart(String url, String userAgent, String contentDisposition, String mimeType, long contentLength) {
                if (url.startsWith("http")) {
                    openExternal(Uri.parse(url));
                }
            }
        });

        tts = new TextToSpeech(this, new TextToSpeech.OnInitListener() {
            @Override
            public void onInit(int status) {
                ttsReady = (status == TextToSpeech.SUCCESS);
                if (ttsReady) {
                    tts.setOnUtteranceProgressListener(new UtteranceProgressListener() {
                        @Override public void onStart(String utteranceId) { js("window.__lexiTTS&&window.__lexiTTS('start')"); }
                        @Override public void onDone(String utteranceId) { js("window.__lexiTTS&&window.__lexiTTS('end')"); }
                        @Override public void onError(String utteranceId) { js("window.__lexiTTS&&window.__lexiTTS('end')"); }
                    });
                }
            }
        });

        web.loadUrl("https://appassets.androidplatform.net/assets/admin-index.html");
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode == RC_FILE && fileCallback != null) {
            Uri[] result = WebChromeClient.FileChooserParams.parseResult(resultCode, data);
            fileCallback.onReceiveValue(result);
            fileCallback = null;
        }
    }

    @Override
    public void onRequestPermissionsResult(int requestCode, String[] permissions, int[] grantResults) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        if (requestCode == RC_PERM_WEB && webPermission != null) {
            if (grantResults.length > 0 && grantResults[0] == PackageManager.PERMISSION_GRANTED) {
                webPermission.grant(webPermission.getResources());
            } else {
                webPermission.deny();
            }
            webPermission = null;
        }
    }

    @Override
    public void onBackPressed() {
        if (web.canGoBack()) {
            web.goBack();
        } else {
            moveTaskToBack(true);
        }
    }

    @Override
    protected void onDestroy() {
        if (recognizer != null) {
            recognizer.destroy();
            recognizer = null;
        }
        if (tts != null) {
            tts.stop();
            tts.shutdown();
        }
        web.destroy();
        super.onDestroy();
    }

    private void openExternal(Uri uri) {
        try {
            startActivity(new Intent(Intent.ACTION_VIEW, uri));
        } catch (Exception e) {
            toast("Ye link khul nahi saka");
        }
    }

    private void toast(final String msg) {
        runOnUiThread(new Runnable() {
            @Override
            public void run() {
                Toast.makeText(MainActivity.this, msg, Toast.LENGTH_SHORT).show();
            }
        });
    }

    private void js(final String code) {
        runOnUiThread(new Runnable() {
            @Override
            public void run() {
                web.evaluateJavascript(code, null);
            }
        });
    }

    private void stt(String kind, String text) {
        js("window.__lexiSTT&&window.__lexiSTT('" + kind + "'," + JSONObject.quote(text == null ? "" : text) + ")");
    }

    private boolean has(String permission) {
        return checkSelfPermission(permission) == PackageManager.PERMISSION_GRANTED;
    }

    private void ask(final String permission) {
        runOnUiThread(new Runnable() {
            @Override
            public void run() {
                requestPermissions(new String[]{permission}, RC_PERM);
            }
        });
    }

    private void launch(final Intent intent) {
        runOnUiThread(new Runnable() {
            @Override
            public void run() {
                try {
                    startActivity(intent);
                } catch (Exception e) {
                    Toast.makeText(MainActivity.this, "Ye kaam is phone par nahi ho saka", Toast.LENGTH_SHORT).show();
                }
            }
        });
    }

    /** Returns a dialable number, "need_contacts" or null when not found. */
    private String resolveNumber(String to) {
        if (to == null) {
            return null;
        }
        String t = to.trim();
        if (t.matches("^\\+?[0-9][0-9\\s\\-()]{4,}$")) {
            return t.replaceAll("[\\s\\-()]", "");
        }
        if (!has(Manifest.permission.READ_CONTACTS)) {
            ask(Manifest.permission.READ_CONTACTS);
            return "need_contacts";
        }
        Cursor c = null;
        try {
            c = getContentResolver().query(
                    ContactsContract.CommonDataKinds.Phone.CONTENT_URI,
                    new String[]{ContactsContract.CommonDataKinds.Phone.NUMBER, ContactsContract.CommonDataKinds.Phone.DISPLAY_NAME},
                    ContactsContract.CommonDataKinds.Phone.DISPLAY_NAME + " LIKE ?",
                    new String[]{"%" + t + "%"},
                    ContactsContract.CommonDataKinds.Phone.TIMES_CONTACTED + " DESC");
            if (c != null && c.moveToFirst()) {
                return c.getString(0).replaceAll("[\\s\\-()]", "");
            }
        } catch (Exception e) {
            return null;
        } finally {
            if (c != null) {
                c.close();
            }
        }
        return null;
    }

    private void startListening(String lang) {
        if (!has(Manifest.permission.RECORD_AUDIO)) {
            ask(Manifest.permission.RECORD_AUDIO);
            stt("error", "not-allowed");
            stt("end", "");
            return;
        }
        if (!SpeechRecognizer.isRecognitionAvailable(this)) {
            stt("error", "service-not-allowed");
            stt("end", "");
            return;
        }
        if (recognizer != null) {
            recognizer.destroy();
        }
        recognizer = SpeechRecognizer.createSpeechRecognizer(this);
        recognizer.setRecognitionListener(new RecognitionListener() {
            @Override public void onReadyForSpeech(Bundle params) { stt("start", ""); }
            @Override public void onBeginningOfSpeech() { }
            @Override public void onRmsChanged(float rmsdB) { }
            @Override public void onBufferReceived(byte[] buffer) { }
            @Override public void onEndOfSpeech() { }
            @Override public void onEvent(int eventType, Bundle params) { }

            @Override
            public void onError(int error) {
                String e = "aborted";
                if (error == SpeechRecognizer.ERROR_NO_MATCH || error == SpeechRecognizer.ERROR_SPEECH_TIMEOUT) {
                    e = "no-speech";
                } else if (error == SpeechRecognizer.ERROR_NETWORK || error == SpeechRecognizer.ERROR_NETWORK_TIMEOUT) {
                    e = "network";
                } else if (error == SpeechRecognizer.ERROR_INSUFFICIENT_PERMISSIONS) {
                    e = "not-allowed";
                }
                stt("error", e);
                stt("end", "");
            }

            @Override
            public void onResults(Bundle results) {
                ArrayList<String> list = results.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION);
                if (list != null && !list.isEmpty()) {
                    stt("final", list.get(0));
                }
                stt("end", "");
            }

            @Override
            public void onPartialResults(Bundle partialResults) {
                ArrayList<String> list = partialResults.getStringArrayList(SpeechRecognizer.RESULTS_RECOGNITION);
                if (list != null && !list.isEmpty()) {
                    stt("partial", list.get(0));
                }
            }
        });
        Intent i = new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH);
        i.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL, RecognizerIntent.LANGUAGE_MODEL_FREE_FORM);
        i.putExtra(RecognizerIntent.EXTRA_LANGUAGE, lang == null || lang.length() == 0 ? "ur-PK" : lang);
        i.putExtra(RecognizerIntent.EXTRA_PARTIAL_RESULTS, true);
        i.putExtra(RecognizerIntent.EXTRA_CALLING_PACKAGE, getPackageName());
        recognizer.startListening(i);
    }

    public class Bridge {
        @JavascriptInterface
        public String isApp() {
            return "1";
        }

        @JavascriptInterface
        public void listen(final String lang) {
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    startListening(lang);
                }
            });
        }

        @JavascriptInterface
        public void ttsSpeak(final String text, final String lang, final double rate, final double pitch) {
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    if (!ttsReady) {
                        js("window.__lexiTTS&&window.__lexiTTS('end')");
                        return;
                    }
                    String tag = (lang == null || lang.length() == 0) ? "en-IN" : lang;
                    int r = tts.setLanguage(Locale.forLanguageTag(tag));
                    if (r == TextToSpeech.LANG_MISSING_DATA || r == TextToSpeech.LANG_NOT_SUPPORTED) {
                        tts.setLanguage(Locale.forLanguageTag("hi-IN"));
                    }
                    tts.setSpeechRate((float) rate);
                    tts.setPitch((float) pitch);
                    tts.speak(text, TextToSpeech.QUEUE_FLUSH, new Bundle(), "lexi");
                }
            });
        }

        @JavascriptInterface
        public void ttsStop() {
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    if (tts != null) {
                        tts.stop();
                    }
                }
            });
        }

        @JavascriptInterface
        public void stopListen() {
            runOnUiThread(new Runnable() {
                @Override
                public void run() {
                    if (recognizer != null) {
                        recognizer.stopListening();
                    }
                }
            });
        }

        @JavascriptInterface
        public String call(String to) {
            final String n = resolveNumber(to);
            if (n == null) {
                return "notfound";
            }
            if ("need_contacts".equals(n)) {
                return n;
            }
            if (has(Manifest.permission.CALL_PHONE)) {
                launch(new Intent(Intent.ACTION_CALL, Uri.parse("tel:" + Uri.encode(n))));
            } else {
                ask(Manifest.permission.CALL_PHONE);
                launch(new Intent(Intent.ACTION_DIAL, Uri.parse("tel:" + Uri.encode(n))));
            }
            return "ok";
        }

        @JavascriptInterface
        public String sms(String to, final String text) {
            final String n = resolveNumber(to);
            if (n == null) {
                return "notfound";
            }
            if ("need_contacts".equals(n)) {
                return n;
            }
            if (has(Manifest.permission.SEND_SMS)) {
                try {
                    SmsManager m = Build.VERSION.SDK_INT >= 31 ? getSystemService(SmsManager.class) : SmsManager.getDefault();
                    ArrayList<String> parts = m.divideMessage(text);
                    m.sendMultipartTextMessage(n, null, parts, null, null);
                    toast("SMS bhej diya");
                    return "ok";
                } catch (Exception e) {
                    // fall through to composer
                }
            } else {
                ask(Manifest.permission.SEND_SMS);
            }
            Intent i = new Intent(Intent.ACTION_SENDTO, Uri.parse("smsto:" + Uri.encode(n)));
            i.putExtra("sms_body", text);
            launch(i);
            return "ok";
        }

        @JavascriptInterface
        public String whatsapp(String to, String text) {
            String n = resolveNumber(to);
            if ("need_contacts".equals(n)) {
                return n;
            }
            String url;
            if (n == null) {
                url = "https://wa.me/?text=" + Uri.encode(text);
            } else {
                String d = n.replaceAll("[^0-9]", "");
                if (d.startsWith("00")) {
                    d = d.substring(2);
                } else if (d.startsWith("0")) {
                    d = "92" + d.substring(1);
                }
                url = "https://wa.me/" + d + "?text=" + Uri.encode(text);
            }
            Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse(url));
            i.setPackage("com.whatsapp");
            try {
                startActivity(i);
            } catch (Exception e) {
                launch(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
            }
            return "ok";
        }

        @JavascriptInterface
        public String openApp(String name) {
            PackageManager pm = getPackageManager();
            Intent main = new Intent(Intent.ACTION_MAIN);
            main.addCategory(Intent.CATEGORY_LAUNCHER);
            List<ResolveInfo> list = pm.queryIntentActivities(main, 0);
            String q = name == null ? "" : name.toLowerCase(Locale.ROOT).trim();
            if (q.length() == 0) {
                return "notfound";
            }
            for (ResolveInfo r : list) {
                String label = String.valueOf(r.loadLabel(pm)).toLowerCase(Locale.ROOT);
                if (label.contains(q) || q.contains(label)) {
                    Intent i = pm.getLaunchIntentForPackage(r.activityInfo.packageName);
                    if (i != null) {
                        launch(i);
                        return "ok";
                    }
                }
            }
            return "notfound";
        }

        @JavascriptInterface
        public String alarm(int hour, int minute, String label) {
            Intent i = new Intent(AlarmClock.ACTION_SET_ALARM);
            i.putExtra(AlarmClock.EXTRA_HOUR, hour);
            i.putExtra(AlarmClock.EXTRA_MINUTES, minute);
            i.putExtra(AlarmClock.EXTRA_MESSAGE, label);
            i.putExtra(AlarmClock.EXTRA_SKIP_UI, true);
            launch(i);
            return "ok";
        }

        @JavascriptInterface
        public String timer(int seconds, String label) {
            Intent i = new Intent(AlarmClock.ACTION_SET_TIMER);
            i.putExtra(AlarmClock.EXTRA_LENGTH, seconds);
            i.putExtra(AlarmClock.EXTRA_MESSAGE, label);
            i.putExtra(AlarmClock.EXTRA_SKIP_UI, true);
            launch(i);
            return "ok";
        }

        @JavascriptInterface
        public String map(String query) {
            launch(new Intent(Intent.ACTION_VIEW, Uri.parse("geo:0,0?q=" + Uri.encode(query))));
            return "ok";
        }

        @JavascriptInterface
        public String openUrl(String url) {
            if (url == null || !url.matches("^https?://.*")) {
                return "notfound";
            }
            launch(new Intent(Intent.ACTION_VIEW, Uri.parse(url)));
            return "ok";
        }

        private boolean torchOn = false;

        @JavascriptInterface
        public String torch(String mode) {
            try {
                android.hardware.camera2.CameraManager cm = (android.hardware.camera2.CameraManager) getSystemService(android.content.Context.CAMERA_SERVICE);
                for (String id : cm.getCameraIdList()) {
                    Boolean f = cm.getCameraCharacteristics(id).get(android.hardware.camera2.CameraCharacteristics.FLASH_INFO_AVAILABLE);
                    if (f != null && f.booleanValue()) {
                        boolean v = "toggle".equals(mode) ? !torchOn : ("on".equals(mode) || "true".equals(mode));
                        cm.setTorchMode(id, v);
                        torchOn = v;
                        return "ok";
                    }
                }
                return "notfound";
            } catch (Exception e) {
                return "error";
            }
        }

        @JavascriptInterface
        public String volume(String action, int level) {
            try {
                android.media.AudioManager am = (android.media.AudioManager) getSystemService(android.content.Context.AUDIO_SERVICE);
                int st = android.media.AudioManager.STREAM_MUSIC;
                int max = am.getStreamMaxVolume(st);
                int cur = am.getStreamVolume(st);
                int step = Math.max(1, Math.round(max / 6f));
                int v = cur;
                if ("up".equals(action)) {
                    v = Math.min(max, cur + step);
                } else if ("down".equals(action)) {
                    v = Math.max(0, cur - step);
                } else if ("max".equals(action)) {
                    v = max;
                } else if ("mute".equals(action)) {
                    v = 0;
                } else if ("set".equals(action)) {
                    v = Math.max(0, Math.min(max, Math.round(max * level / 100f)));
                } else {
                    return "notfound";
                }
                am.setStreamVolume(st, v, android.media.AudioManager.FLAG_SHOW_UI);
                return "ok";
            } catch (Exception e) {
                return "error";
            }
        }

        @JavascriptInterface
        public String ringer(String mode) {
            try {
                android.media.AudioManager am = (android.media.AudioManager) getSystemService(android.content.Context.AUDIO_SERVICE);
                int m = "silent".equals(mode) ? android.media.AudioManager.RINGER_MODE_SILENT : ("vibrate".equals(mode) ? android.media.AudioManager.RINGER_MODE_VIBRATE : android.media.AudioManager.RINGER_MODE_NORMAL);
                try {
                    am.setRingerMode(m);
                    return "ok";
                } catch (SecurityException se) {
                    if (m == android.media.AudioManager.RINGER_MODE_SILENT) {
                        try {
                            am.setRingerMode(android.media.AudioManager.RINGER_MODE_VIBRATE);
                            return "ok";
                        } catch (SecurityException se2) {
                            // needs Do Not Disturb access
                        }
                    }
                    launch(new Intent(android.provider.Settings.ACTION_NOTIFICATION_POLICY_ACCESS_SETTINGS));
                    return "need_dnd";
                }
            } catch (Exception e) {
                return "error";
            }
        }

        @JavascriptInterface
        public String brightness(int pct) {
            try {
                if (!android.provider.Settings.System.canWrite(MainActivity.this)) {
                    launch(new Intent(android.provider.Settings.ACTION_MANAGE_WRITE_SETTINGS, Uri.parse("package:" + getPackageName())));
                    return "need_write";
                }
                android.content.ContentResolver cr = getContentResolver();
                android.provider.Settings.System.putInt(cr, android.provider.Settings.System.SCREEN_BRIGHTNESS_MODE, android.provider.Settings.System.SCREEN_BRIGHTNESS_MODE_MANUAL);
                android.provider.Settings.System.putInt(cr, android.provider.Settings.System.SCREEN_BRIGHTNESS, Math.max(1, Math.min(255, Math.round(pct * 2.55f))));
                return "ok";
            } catch (Exception e) {
                return "error";
            }
        }

        @JavascriptInterface
        public String battery() {
            try {
                Intent b = registerReceiver(null, new android.content.IntentFilter(Intent.ACTION_BATTERY_CHANGED));
                int lv = b.getIntExtra(android.os.BatteryManager.EXTRA_LEVEL, -1);
                int sc = b.getIntExtra(android.os.BatteryManager.EXTRA_SCALE, 100);
                int stt = b.getIntExtra(android.os.BatteryManager.EXTRA_STATUS, -1);
                boolean ch = stt == android.os.BatteryManager.BATTERY_STATUS_CHARGING || stt == android.os.BatteryManager.BATTERY_STATUS_FULL;
                int pct = Math.round(lv * 100f / sc);
                return "Battery " + pct + "% hai" + (ch ? " aur charge ho rahi hai." : ".");
            } catch (Exception e) {
                return "error";
            }
        }

        @JavascriptInterface
        public String settingsPage(String which) {
            String a;
            if ("wifi".equals(which)) {
                a = android.provider.Settings.Panel.ACTION_WIFI;
            } else if ("internet".equals(which)) {
                a = android.provider.Settings.Panel.ACTION_INTERNET_CONNECTIVITY;
            } else if ("bluetooth".equals(which)) {
                a = android.provider.Settings.ACTION_BLUETOOTH_SETTINGS;
            } else if ("location".equals(which)) {
                a = android.provider.Settings.ACTION_LOCATION_SOURCE_SETTINGS;
            } else if ("display".equals(which)) {
                a = android.provider.Settings.ACTION_DISPLAY_SETTINGS;
            } else if ("sound".equals(which)) {
                a = android.provider.Settings.ACTION_SOUND_SETTINGS;
            } else if ("airplane".equals(which)) {
                a = android.provider.Settings.ACTION_AIRPLANE_MODE_SETTINGS;
            } else if ("battery".equals(which)) {
                a = "android.intent.action.POWER_USAGE_SUMMARY";
            } else if ("dnd".equals(which)) {
                a = android.provider.Settings.ACTION_NOTIFICATION_POLICY_ACCESS_SETTINGS;
            } else if ("accessibility".equals(which)) {
                a = android.provider.Settings.ACTION_ACCESSIBILITY_SETTINGS;
            } else {
                a = android.provider.Settings.ACTION_SETTINGS;
            }
            launch(new Intent(a));
            return "ok";
        }

        @JavascriptInterface
        public String music(String action, String query, String app) {
            try {
                if ("search".equals(action)) {
                    String q = query == null ? "" : query;
                    if ("spotify".equals(app)) {
                        launch(new Intent(Intent.ACTION_VIEW, Uri.parse("spotify:search:" + Uri.encode(q))));
                    } else {
                        launch(new Intent(Intent.ACTION_VIEW, Uri.parse("https://www.youtube.com/results?search_query=" + Uri.encode(q))));
                    }
                    return "ok";
                }
                int code;
                if ("play".equals(action)) {
                    code = android.view.KeyEvent.KEYCODE_MEDIA_PLAY;
                } else if ("pause".equals(action)) {
                    code = android.view.KeyEvent.KEYCODE_MEDIA_PAUSE;
                } else if ("next".equals(action)) {
                    code = android.view.KeyEvent.KEYCODE_MEDIA_NEXT;
                } else if ("prev".equals(action)) {
                    code = android.view.KeyEvent.KEYCODE_MEDIA_PREVIOUS;
                } else if ("stop".equals(action)) {
                    code = android.view.KeyEvent.KEYCODE_MEDIA_STOP;
                } else {
                    code = android.view.KeyEvent.KEYCODE_MEDIA_PLAY_PAUSE;
                }
                android.media.AudioManager am = (android.media.AudioManager) getSystemService(android.content.Context.AUDIO_SERVICE);
                am.dispatchMediaKeyEvent(new android.view.KeyEvent(android.view.KeyEvent.ACTION_DOWN, code));
                am.dispatchMediaKeyEvent(new android.view.KeyEvent(android.view.KeyEvent.ACTION_UP, code));
                return "ok";
            } catch (Exception e) {
                return "error";
            }
        }

        @JavascriptInterface
        public String uiEnabled() {
            return LexiA11y.inst != null ? "1" : "0";
        }

        @JavascriptInterface
        public String uiScreen() {
            return LexiA11y.dump();
        }

        @JavascriptInterface
        public String uiTap(String text) {
            return LexiA11y.tap(text);
        }

        @JavascriptInterface
        public String uiType(String text) {
            return LexiA11y.type(text);
        }

        @JavascriptInterface
        public String uiScroll(String dir) {
            return LexiA11y.scroll(dir);
        }

        @JavascriptInterface
        public String uiKey(String name) {
            return LexiA11y.key(name);
        }

        @JavascriptInterface
        public String saveFile(String base64, String mime, String name) {
            try {
                byte[] bytes = Base64.decode(base64, Base64.DEFAULT);
                ContentValues v = new ContentValues();
                v.put(MediaStore.MediaColumns.DISPLAY_NAME, name);
                v.put(MediaStore.MediaColumns.MIME_TYPE, mime);
                v.put(MediaStore.MediaColumns.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS);
                Uri uri = getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, v);
                if (uri == null) {
                    return "error";
                }
                OutputStream out = getContentResolver().openOutputStream(uri);
                out.write(bytes);
                out.close();
                toast("Downloads mein save ho gaya: " + name);
                Intent i = new Intent(Intent.ACTION_VIEW);
                i.setDataAndType(uri, mime);
                i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);
                try {
                    startActivity(i);
                } catch (Exception e) {
                    // no viewer installed; file is still saved
                }
                return "ok";
            } catch (Exception e) {
                toast("File save nahi ho saki");
                return "error";
            }
        }
    }
}
''')

# ---- assets: web app files from repo root ----
found = []
for f in ASSET_FILES:
    if os.path.exists(f):
        os.makedirs(os.path.join(OUT, 'app/src/main/assets'), exist_ok=True)
        shutil.copy(f, os.path.join(OUT, 'app/src/main/assets', f))
        found.append(f)
if 'admin-index.html' not in found:
    raise SystemExit('admin-index.html repo ke root mein nahi mili. Isay isi folder mein upload karein.')

# ---- icon ----
import base64
ICONS = {'mdpi': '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', 'hdpi': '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', 'xhdpi': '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', 'xxhdpi': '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', 'xxxhdpi': 'iVBORw0KGgoAAAANSUhEUgAAAMAAAADACAYAAABS3GwHAAAABmJLR0QA/wD/AP+gvaeTAAAgAElEQVR4nO29a7Blx3Ue9vW5d94DYGYwgxdJ8AVwQAESSZFSRBKQCJG2KUuirNhSWVEUyT/spCxbrlQlsaRUpZz8jF1RKpHsH0mKccWSyqGSKLEescJQImmSlhNKZCiQAEhCBEkQJIHB4DlzB/fevfJj77XWt1b33ud152IGmJ46c8/Z/dy9v/Xs1b0LrqB05vp33rGxUc6izO4SwdmC7k1FygkBrgPkBgiOoeBwq65A5rS+YH78s3z90dxGvlRflmpb5uRXJUeLyZxWptqv8rYAvCCCZwA8VyBPC+QhSHlYNvDgJuShJ5594EtzBrxvqbyUnd98w71vKAX3SsG7C+SHALwmFFgQINfAv0D9/QG/XZ7T6rcBfBSCT8yk/KsnL3zu0xOdXNa07wRw+vS7b9vYKT9RivwsUN7WX10dINfAv0D9Kwv8rfqfB8qHus2d//Hppx/8ypyKe5r2iwDKbSfu+4BAfl4K3gtg5lnXwL9M2y9D8HPaBfCRWcGvPvncA/9igYbWTpebAGa3nbz3hwX4BwJ8d519DfzLtP0yB3/O/7NO5B8+/cLNvwH80c6cSiuny0YAt52478dkJv8QgjvnPc760jXwj199RYCfvpWHUPAfn+8lwp6nPSeAV516z6u7budXUPDXsMDjrC9dA//41Vca+Dlbfqfb7H7hmWce+vM5DS2VNvawrdmtJ+/7RUH3Wyh4C66BP1W5Bv5F8kdnoeBNpSt/88jBMztb209+aq/sgz2RALccv+9MOYD/CZC/pNeugf8a+Oe3jcXAX2WWP9wQ+eknL3zh8TmNz01rE8AtJ+59z6yU3xDIrXrtGvivgX9+21gR/H0qkG8D+JmnXnjwD+Z0MpnWUoFuOXnv3y6l/CYg1+u1a+C/Bv75bWMt8A/pGIB/5+iB09+8uP3kygtpKxPAbSfv/ftA+RVAzKd/DfzXwD+/bewB+C1jhoIfPXLwxiNb2+c+PKfTZlqFAGa3nbzv1wTllxa+keallzv4S/jEf/WVeBVV/al7GxvIyxz8lMq9Rw6cPrO1/eT/ucAAQlqaAG499f3/NYC/cw38mgbgSkEpBaUApcyG7/6BfUDf/SMpP9f3tnsygbQIA69A8A+p4HsPHbrx5ksvnvvdOYMIaSkCuO3Uff85BP/JKxf8ZeDtCsgB6BiQOZTJvNs/MkceyERdHwPQIAyUMMbl7+0qBv+AmwK84/CB093W9rmPzRmMpYW9QLeevO8/APBPXnngH6BV6tyCdG9lejrH+XXrW+6NbkqkkZP+r4D78gY/p1LK3z3//IO/OmdQfdlFCr3qhvve283wLwExifHyBr+CvlCuxMkqJdxbGZ3K0u67JFhMPvz6puJ8CSB+pWpKugkgv7zAP6RdlPLep59/8KNzBjefAG4+/q6bNg5sfObl7+evQQ+Db+TuBSXdW/HCod4I+BeABZcskMj0Q99C35hC9Hpq3whFxvu+usGvud86gANvfeKFB7451cZsKhPAbLY5+2cvX/APGjgbqqx3lzLYmrOoswsbrDM3Zittv+5b1am+iiDbx62xi8S2mwZ0tivKbCjqNkk/gGw3lKrLlwH4AeDmbWz/+jw7dzLz1pP3/SIK/tb0kK5G8A8wUY8MG64DqEqZcUkC+SwYvKHVguSxqT05ghnVq01drwczsLPBy/ch2k72IrEDdrjuxCBWR6+pTvYyAb+m1x86ePqFS9vnPjFWelQFuvXEu16LMntgWHF7mYBfAeTcOao9rsnLkOmqTLw3b4e79Nr1xJJ3poyrHv4l2gWhRumqa9Eu7qxHsYKsEolV4i4FApEJ1ageyWT+Swx+TRdlt9z9zFY7inRzrKlSZr8qLxvwlwBYg6KpPGWo1as8xiGpJSeUIU9cXbIS5hZi+Md2MGEwC9cXbo9bFEBmZpTb+Iyo+voiZIMYIQuKlNBfAYBOqJ1hvEQ04/Na3cGckvsOfkBwpMzkVwD8lVZ280ncduK+vyJF/rfxZq8W8GfgD/kN4GPQiXl8Pd6V+wdZkIzlRFhTdzTpdhBj/u0W+r9dq+WBc7ekjIOZ2hH/25nEyQqQNOpOjL11v/nq/oLfvhTIB85f+FK1qabxOH5i49ZTj3/h6t7JFT06DlrPY9Dz+ALoB7041kciKOq7kT8PFmP3VufQ/zKWw20wMRDJcAOD2hOJp0EIk25ULHCXLy340fODh85f/OLdw75jS5UX6LaTj//k1Qx+N/rIx1EY7L3XxFZwKXGIQaHwBjcsee0Wfp0NVrjHyNd1rXDvUao+anTPvFwwY9P/5nTi+2QPUDRwi5DKNowVUkwZ8/lK9VWqjcxXfhJXKvjR87SzNxy546/mopkACoBfujrBX7sy+UECsybwOYTAAKwuzQAuBry2MyNer+AmAgzeoAHsFcBhOn9PvLMUS4TQHsqMCGOMIGhsPBaZOTEMbliBEgIzjmGc5FEC/N593FcH+C2V8stZcIcft52478e6Ir+9UGdXEPg5FieqPoPpV4He/5eWJ4jvLalJweytGGI2nCVOcVV+5KbC3Arp/LnAoJi0V8kG9Sb8Is9PUmtE50KvdvViWvAadaw0NdKVBX69Mku2wCwWkr+zUGdXDPjR5PqugvhvEN9k7uv1Ve0hhj5wQ6uZojwjJ9Z1hcyRE7OneysY8YhqRoFLrQnJE8c1o2ZiJGoJEaRJobNpjAF/oVxDGrQcvlcq+NE7EH6e82z0p0+/+7bN3fLVuDh2FYC/wfV7A1cS1y/hm5R4NZZyzl0Cm0/enqJjy9KlihwK5ecCRFoZLW7L7bRDHEw6mINJqP1YRyUDD6H3iwn10Vl7JkPC2sGVC/7hV7cps9vPXXz4MbAE2NwtP3O1gL80wG9cP4UHM5dTribFr2YDt680a3N51ZuHNnqQk14/hE4IhUfUnHv4K7Phd/5Erm19DW1GocIiZ0bGOEstnxeTOiwV7L5n0dguGu/H9oHPpxQuq21c8eAHgNnObPen7AeV+OnJzq4I8Hv4gj0sfcAKfi3JD6hpIBPwhR96JpgBCMXDDkpq041rBC+Qq1uDh0fVItaTcjCQhUvMYl+sSxFhOEGIl2Gik1nw9jDjKGBCSPNFhIDiahGKG81mJ5sKVciFvNxz3yfw97+k/Jx+LwBw5vrvv3Njo3t4tLMrCfxB5VF1JnKgqO4UQrzKdbIKRKUJqT2WxeYyU06lDGFoKJafuLc5M9C4wgZoLtVZXoEbvmJfu0EFimqKZFWoWg8ApEgqL16DDOr+Z0slmn/T+wl+S93sjc9sPfzIJgBsbuz+4Gjo7hUAfgdxVHmQwO+LWKUmkgGgEb7crn8XMEdE7JvgLYV/tWBf2xRt6pBYSjjHiZMN0AjEaMuIZTsJh7Gqx2foTMTnVVBQFMgF5BVyO0vLSwGKdGYpFP1bNLAuE0Lrzl8C8APArPtBAI/M+mKz+6828AupPwZZWsQC6flSJKo2Qc1hFYd0etPhox2hWUyEWS3i7ZJB7ak+rquHzZAl9R/2A2cZxH0N4yeVLqh62p9t5YTPB6tGDbWIV8dLSYtowioRqWFzn/pLBP4++34MwXAF6H5gmY5iscsPfns0Fq/jD6zi18T1YVzMgW8X4QtB4BpBSgj1CwOd68PioM3jppLO2jMkJGjv4bpQ/aHVXor5LxJZoaQG1Qnp4/29woLh+rZmYbONTY+IqZakW4Fq9kxDerdx/12lgphrV0qf38LISwr+Xlu4H0Ap/WuJZl9ctKNY7DKCf8zFyX79Ionr12qLQVfZoanq4sYcMvAxuFFDQ+b9CPZEBV4Gf7sE54/PkIwcvSKpbtCXBr2fl85Yv0dya0Y1xW2CDkL50Q066P6Frgm3G12l2j4v1r3U4LfUbbxxc7axcVeexEUa2l/wZ2NXdWXm7C0dmSWFL3L1fzxUIAI/cVczvt3gZYnEXo8mIUgrcx74QWpFKlUaTQ4Y7qAr1zMDps/jUEx0XlgiqO6OAcCer/aF2hXFVtZNFjQkgC5C+ve+zAhRp3kZv7yH4Acgs92zm6XgrF2/AsFfG7sBmlHlMRUJgTC0Tt+Gh07UwAe1zN4jeB881uo2HbD9n5KpgtSeRhbPRpJgRjLS2hUmtH1AS1I5DnMYXJqu9jAhOLg7zlcje1AZSyfevqhKVAbVaTC4B0LLBDEOjf0FPwDMRM5u9m9jvNrA39D3CfyB61uvuU4GfvFSqb4QC6y4fKqvrLZaHbZJTjZHmJdar/c2hAbr/NfpRQFHv3UcxbsXGg8TgorHIv1asApRUVVzsClU6yy6oDyAXb0/7CGCEYTeTDFJ0MRETpcR/OhxdXazQO68IsDPAF8Q/Fl/d/Cr3g/jXpW6kwzbPn8WxmKwCkirAayuytqeyPc+mzND2rbQ+ECEwef9OHEGi0S8LVE7Rro4l8q1oYQgg3pT0JHWZW2r2mR2kxMBxA1flwSRCGzKpdCdVGpHPV0j+XsB/iHrTZuQcqNzn6mylxn8ZVHwR2NXAW/+Z5IIQno0kYHp9Nw3EvCRv6WIUqG2bITC7aZU5qk9nKNtuVRwtU5BDTM6fR60HwU0TK0BQP59JgSxOVDvj4116KOUomtdSSUa6khxqZAkQVecuEwdsrJ1nKtNR/xSZ43kT5WuUpFTm4Acv5LAb49tDfCr+632TTM8WZfOPSmWS9DWI+iTMmQseHwWxrMa8qKMlFCuq9cpw/V613kEJXB0QFUWUhtdQxmALwGwYLXHiMD7EhnyTN/vn0dHNgHpSwMReNl449WXOmskf6p0K1+A6zYBuW5usTU7avwZEst5At888FegdkD7A8/EQq0ZoSXJoCMOKkwxgy9epS+kT7RALhhD//jcFWlTlEe6ur2h13ljfI834tTIqo0Mu8L8MfiKcK82FSZ69v4IUPRkCtF5j0TQoavUoRIO5WLdLYNjX8APCK7bhOD4GGva39geFZPLgZ/b6sHfWjyL7biapKuY2oyXdA4bQe2Syo1Gygl4DbSR7r2dQ3oxuXoMNLkvsGeLi/ixLSI6PxI4PNQ4RSHOTqqVgVeSSuRqkPYj5CotAnSlC5KgIoIgTYYxUlxSTpcJ/CjAdZsoODxRbK2OGn8sFZ18uH69PPiduzv4S/CYZHUptE2A0jZ0rLwPwEGPUJ8DbMbMXr9fEHDHrIHicJd4FQYog3ifF/XJ4d5n5J7U9ornK+iMsyP67lEgXQQtuzdVIgZX6kAEXUPFKURMtjrM+UzkE3O4l+Af/hxpngu0H/H8FfjRAr9Lhhb4Xbwz+EHSpYTvahDXXH/wjZuqQ+NsuFT1ibG71Ztzo3UZnd9nisfsE6hqi4Y3GKkS4fJ8kxlAhFBMFWda7IGuUmQAa8kqkYdHRInhC2edGbusDnlZkxSgPjtz4FY4uZzg11QRwH7s5HLdlMCfQok5Hwa/RcCPBP5ATg5+c52WSeAHz5B6k1ipr9a6GivG9mfe3FFL2oeor6Tn7IVYPolyU5tY1w/j4wUrLx7UIh83r97qRfbm0JrWIBU6UmcM5BJ1f8tX4mIiKez52h/wIxPAfm5jZDbkHjzlziWCvywPfm2DajS5vhOJTAA/qT1BI3JWauBAzvP8yXnjX6qPJ08UyHNiEi2EPRQDdTAqzYAVlzAsWUqx44Oy+qJcHkXjfiIRNNcBDOSsYon1W6q7drUq4vDygR9MAJcf/BK5vDoBeDOLbtoOi1kM/iEtCH7NOXX9q3DTqdfhyKHrcfHF5/Dk+a/i3DOPsXwn8BO5tDw/CfgOwkIek1jGo0bTdZsp0kdIWGRlyjguVeV4HLss5Nu3eY0cW6BSMPv1ST3h8IjkAq3dmwhrEj0RDCobiwOwaiUkJSLhj6EopvXAD0hPAPsCfhC4KqOX8kssp9ph7eocAf9QZ4YZ7nrDfbj3rX8dZ06+thrRuWe+jk9+9kP4/CN/lEKik71BXCuC3ttyG6ZFIAzwLAFGCIMMWA+pcE+PEQRv/GfJYM1IHxhn8T5WlNSibNAyXgfiEq/jwPaJj3q+2HhtLoXqdR4Oke0FPm91dJEszN10/jzwA0C5+cQ757S0PviDLl7p/UwcBGp1i5IUWBT8BzYO4Yfv/QXc88b754wd+NJj/y/+xUf/K1zavpg4PvnVxcdueXyHJV+LHB1kqHqZ9ry696drFJH4P3HKkGMh0/3vLiBB63W2Yux1/SxQPRfIu9BITg1tjiHTMb8L4/D8up0y/LV/OrbJU6r3BvyY/4KMvQA/6ficNbCzei1gPfDPygz/9v2/iO9843t0q/zk585XvR0/8d5fxsbGgSCF1GsCe/ujE6mpF8VVLZcexTQ5lBLUqsj/S/0RbimdQdRoq9AXrtkXVekZf4P2NBTiuFwXJuVo3IXvESHatG2zIcyZS3WXaSapgjSNmBnF3GhaHPyYJoA9Av+o6qPFHDjs8Qngx2LgLyj4vrt/HGdf8719KMSCn9tvuhvvvPvHCQBiAGkdDuUcXwFVQEhJSk0+2ArtD/i3H6Pi8CwDUQzzUvjUCCYEVuUItIERjeQHAGdHAqOStkUGIuDnTW2pY4PCU4wYRyQ/t7EMJpcBP8YJYG/AD5rA6O/X3MghtFwF/uKbWSKHKKGNgweO4N63/MRCnD9/3nn3B3Dk0PFhXDN6KASEDIwSH5h9ywDW8zil94b0Z3TGjz4KVl5EQU3HrgSCIOlQqO88Th+Lq6A+eJYeLAlqIuDnqHlOBEIApnK8XlJ43zZsXzdC76wGsNzce/CjTQB7BX4feqDjwgCuVZ+qRXWy8CQx+Ely3Pmqt+PogWP9yuWSn0Obh3HHq767yfHDgyBODwJLAJaCPAAV/bGF/E6xohJFiSkdjMtSBqpytQ7tmg1DjBw6ErBy46FEUImIy4d5JqC31B1jaiPqTsIEP2t2F5utFVQh/nt5wI+aAPYO/M5dECdKb62h+mi9oPdbOcS/jbqvueku5m1Lf15z5mxYh5AE/EJ9G7Axc+5O1xnghaRK/hfloP6LJ1MkgWNyqzrdIRAs6PfwXViSRCnLYwX4sDB6buExRW4t2ob2ySdTZGKSEtoTmgGWAkEaTGByVfCbG3R+QSwJ/pYRw+sAteqjpzcE1Scft8H6YeqgALjuyEmKolw+XX/k5MDtaGT2nBIQCPT9F91M00iNscL8/F4rzaAFaDjB00YWfokFRWmCxi0Qk55CY+ONLu4yJUKnxauu5IA2DmNWaV7Me4RhQS3EDcHdrZ0ORGAGsdicJhcrqbvtx7oe+OELYXsLfueS9HASt47isL1K2pfxPOdcmk/XS8GBjQMUiLB82pwdSMcrZsmUgJ/G4UUjyVRpZGvsGJ+TVhkFOOjtjubfJ+JS3zt5W+qozgSyAbwdb2BpHH3Cx55YPi3guY8/3rM/87QIBr+JuILcmon1wY+eAPYa/JnhCcQOkHUOruIyLnIR988KQkOUgsA/IGL0BYyLpELtBVIdBX686UimYhpmmA8F1Oi80+M2gzFAB8r7tUcpLULwVdjqTCDmziG02aNEhVdptTcjAo7qZNAzMZhsHIbuG/ptEcyEW+jIUBHIIkiBvQE/pt4SGQovAf7I/ZEMqPhXRWYAtsW/sE6JWkcM6kMZtGyZu+t2KhXaWeaAGOP49cv2LHfkwCzYnti2ZHBTcXjNKbP7oOLIsL84reEbIThbQYjq1LCHOrwB6fgSfW5RjQGFPqf9wbplUsFrao7DxNtw8Ns1cH2VQulUCcDPQd0D8GOaAFYBPz80fUis+jD39yuhSeWOJdYKX3jZXJfuFZNr2ACuxTv4i6PeCS64PhEkFOvsYdyB87eVnULzxjqDcfxCpVjfp6dRBbYRqEEcPxOBxuV0NKmuomRdXkLAmyPYo9wi9+dwh3i/tqOs6GG8pa5vtkAfcr1X4Mc4AawGfn/wFH3Y4P6unxL35611xNVr1QchpFk9CJIguUpiFSh7KlwVk3A3DEorl64hgHVqhN62Rl+GGhaaoESYCcHVGZNOVew+klHbjupEAmLg+Gm8pvqYS1RsA44XTgSoxGMdCPVFqhypWR2qMNc0d1Pz2r7aIIBVwc8cTEvW3F8IH0FYWI1Z5WKLHDWpRyRRdFFr9TQ86mpDPZKOH4GfVSLP8Z1Yed4iMRCwOV8cQa7b09mdNo4Y5txjRCmDzuekkOh8kFUVDUe6fAzVpGKdShy4sRxii9igbZ8TWhANYpWUUQq42lOWxOQU+FETwOrgD4i2kIdW/ZmXZ72+SMXFqTkDGK+Z8DOxFeI18G8LbhXX93usgM95dpf0EFU3qxW62PfIRVN/Ukiz/SGuDrC+D3JNIhjJpufTESoIHh06KQJdJSlM2ylB67FyMS/q+LUUEL9RsgnCQ5ESCCpKgdXBj+Y6wErgh+m2JVxzoOhDCtw/3DQt5BD3D3zf9ClXfaz1UgaLY3UKYM1Fx1Lo8YZ1jBLrCUk3BZs9Ldp9VqfaJijk5WAbxPR8jdPnuVTfeyO0mSpWZ3Xys6rP9pGoCnF9U3sQjN6g1aCrDOLgJiW5ZxpT+KHEQeUCMa0HflTrACuCP4j/RsyPhF/DrYgDKoMpXCI1iFUQDqe2Jf81jeCiB0Ml8MewAx+TEq6wqoRi08FqTQv87BPiZNqw2QBlCGlWYle1eYCBbnhnfR+A6NEmlVFb0Wc4Ej1LAivHun7aJFBQ+m2RBuLhQC5p6PbwgsG9GWwBdnWqPZnPZRxLi4EfYR1gHfAHgNIN8g8KK3A1RYhYWty/bip4fQKs3DBcL8UQixgUpiU8NodHqQtlwtyaxhaTcG6d6Hn09+sthuNK0glwKlml1Kcx8Pd69xb7+CWqOzp+Q3jiyMMKbyG1K4I+S4GsFkUVCXTKhCTFP5RrYnNx8MMkwFrgbwnwQvwxA7k4WBqqhP+V4QUOzHk9ftPIiQzmtSUAAR72nVUe8ntn4EN1bFfJWu17ynGI/Ih4jcGzzR4Y+tOjS1gimFpUreDycShdU+ePawC+CkwGQdPo9U37hU5+Y/WdCYJ0/ELS0tThrqczEhUR6p3Ny6J4HQM/AGyuC367ESgYddE0byX0m816b839K3kSkmErqCYqS9a0ASrOr8MaWudzRpkQwmb5UrU3XzS5wugGqy9A2dQoFlnNSj57IHpkAme2Vdq0WV0ZFq0Gm+1jj1FXc32rJntdTeVq3Jm5dYO6JqmcoGODl0IsTHI4B0pq0PLgh0qAtcDfEOO2GkiRnO4+F9rMgcjNSS92NUSJSiGOVD52vo4XyLicrU9oH7yJR/NIAgjZ5/q/jWmKlFsDIGDxTEuvZfc6uvBM9bwlnOJGXBjucelos7zrHkolMaDIsNpJIEQjukotIWUm+e970DpxRNWnGHHR8aGDN4nlLL8JM6tBq4EfAmyuB/4M/EIDo3xBKuWZDmCnkgwZnrQSpE2h8nshAWQO+HO/w/j46BJSlTJlTpOCg78Dn+6sBDEwFT6xDRzCoEwnqTDwFdTs+48eGY7TIZpInNcMUzrZT0wyxPp8bw50MnZJRRpuMuh8pTE3TGyR8OrZzN9aBdrrAJMPKSUCZNBdTRdS9SYCwK8U+kWZzOeTPl2qH8Ox4euGQoi2pU1Hzl9oXKzeFRtjBL5LCZmz/Zo4v7bCB2AJqUWV2jMAbuJok45Vn1aszyBVYsCb2xwRfBHE2SC2hxLCH5zaIveGW9Yj7UhSg5wbhlW3ajbzt3aBVfYDhBSpkr3m9qQstgekOmTjlxUbUnvsl0S1o+L+PnmLqxvtuyHFJoGfcvQB2BQQ8LNL1Fa323PH8i1YRhRzrzu5hOhCkuHLujuDuAu+e1djHIxk2OsBWKZrdA1VJt4B10cwpDOnjves+Qx2B7oQ8Xi9EhStunUsCX4svR8gJb8dsXfeJsck8bQamlH9Ga4NfyUwwZFYH64j668DKCrGwO/6sxLxiEGc1gt41LWNorNE6oRNyUASnTMYGPD7WnykoBEK6vP5KyArR86bTbI3iFQkswF44wrhr1Z9WEVib0+xdYLexsgzEuGd5yrJGvu1LPix1H6AVio+2f7Ahz/iYGhUay2N0bcSWQprQXlRCvEBrCUBlgI/XAqxdLCbGeqx5RZupP243KskFvJs/EGYEMhX7mLX3Jt+Pn+LCIZ1AeY/wR6AgV8Rxu//jQAkq6vXxWqVxeS0gno49oo6KIG/xxkxG6eyHXzgq4AfC+8HaKaRwN4gYxNhBPUnhjyrlIjasE5wlCB9m0Jw0b2u67tBmTBDTJC5DHnBraR1A79Z3xJgylFD7UF7DkGvNQL8AZv3T1XCuEEFw/eO3ZtWRmfGWXGICrV2glbWq1E0N9W6gRJopY5H0PMca1Rn3V+xzTuo1K6WfAE9cVka/FhoP8BobsOrIf6Aa/5eQm1XaFz94eC5HkttAQid3uA1GB7YOiqQ7ulDCZJGH46DP0kAH3AAPoPeAR0hn8Fv/JduQ7IEMFWHVsbNdUgN23d3dcYV3uE2uxRDRKPsuK3BJkgDto3zFjjH+bRzDOpNCjETIN5PBk7x3zVDXF3nz2mlc4EkaPoExqpu5HsgfTKDwG+vTqz+FKSHiwjE9T/6v6o3DbUnqD86LgX/8H3Ij6fHgXqapY/JlP6fTRG1V3xkPY3SWMmlHFUz7pnWVzSyVgkboLzhSZoE5CdVS+Q+S6xdm5eEmgIGfajcwAlfaVkJLutHpf4c8GNyP8BIMuojUDpTEwdMIxQgpygvWBZqvk92UBhUr/Qnbo9mtpYbVCJwKvBngA3jUF2UYoMkgD6qRzXfr1MIa4a6EGl7aQ5jSJvQc9SnrwDTEzbjNLsoESAY1Bxe1OSQ5iS9maHJsIjl9r2rLYUx1QQ8xTyR4V27RfMEVl+aaal1gKjPFZZSNJIk3hUk+dkP132DjDjQBCMgSVGkVe4ebIhhrkcqRFMyEPiZ4wdJ0hjq6OjJ9aWRrpEQ2A1Kx5MkcAdi4O3lBJgSQi2iQew6FRGJ83CfqzB6nvkIYDHp2NC/quuoTn8AACAASURBVA0F5NJVN2yYuYxC8B2m7udhYYl1gLpbZtgStKlavNWcHUEbJuJJcpcJJ+1GDOId0GC4Ofc8kYo4wL3ThkoRwI8E/oFzFr7fYbqK322VCIH+Pl+PAs0eH/6u81RHdYIC2kDhiVqN9vAWMrZp3Blc+ivHKdl08b7e0g1h3HqLuS33C1UbYRJrj9oCGsen5xuYD34sug7QXG4OHbVMCRWhQt8RHkCESG02B1M6WlZ+XV/qZnSzOgXYc+STKTL4tf/E+cPiHNOwSrrqDumm0pCDwWxRnf5iClMBhriIuEml4dsn3lktNhH3Fi7HAtA4snPwEjbAUz7dmy6qlaTktIIlNLfaKBPJleat0caS4JdF1gFa4OfAtjIB/gzzPHyMwMLbGPKZO1ZiuJhRXaSsJwEABxxqN64WUpWNwe+EQm1V6wNOUlaK5tI1LtKQWffmLYQaf4P6ACrl7NXiV8cctVSwiv5787mmJ1JGAeht0pEUVNOThLbGyAGNGi1pBKLNZcCPeesAo5xf1Z7wtCn+J4Q/wAES1Bex4wQ5VbJCYk4sG1eI98QGCCNRrh9VH2OzQe0h8BOxynChSeaVVHN9po/oHIopFmmF1+ZTAW+qVzy3h/uqpQDs7B334kVXZk0oDMVibXJHGpSHAFJ2ZPBtsx3Acd1h0Cb16rgg3Y2DWuyNTDiXGiWA+WpPi2+3OH+prnroRKpmlJSU/RA1CjuapFpsLrL2lkjuK/Sp9yIO6LngT2qUMYbA+WNijw/I8NXiHdICFgWduWGLKAWMqXM0HXxFNjwXf1o1IdQGq6lBg7eqD6GG7zoL5eqFNu89E15v91hoSFKiaMKs/nRqy4fmOsAi4G+rLbmL0rgabQIvmVqUXAKhNE8Ht7Dux1uN3D/RY+h7HPxal09lng2qS/zH/fWnS3tbRnCtPnks9MMIQeo78yl2uenep9QgMZc4N/XTESk1wgL74yfFueOq8iSjJUIexwpGwY+F3xM8h/MX6qJFGrX212rB22dO1irdsEr6/9deCfbmInEicH8QwEvQ68ckg+dWjVsfLhnc5OE3MlJUpwaSkUHLC0yupYq1HWNnSjJokZ5BHFltxMZvSPBulShVy3ql/bzGWrbvTZ2/7mWeZTD/PcFSfWkUKU3i4KvjVBrBH6/VJb09hG+w3cJrqEAplrUK3Q5fEyccVYvIAA7rRe17jGEP0fvTCmhTVmGeG8JAH99Ph98y5Ejnj/Or95TCE5rgqp2Xsad59dtPoWVvxEnScqupPZw//Z7gBcA/NjGxloyuE1QicEKa1VOt35x7rrcOoO1GRaHN/bO6kEh4DPwcXUp3ZcDjwLdhw7kTQVKbq80i3MbYM4mOxZYH3st36UqOwl8FFxncDeJsgrs4V7B5myKq+eCH7wleFfwYRaygAe6QEueX9uLRdC9wg7lgTyRA7FvoRXX1yP27Sor41ySDIRpJscv2kB8hCNvMAnOHssoSNR8CtYyPM56nkD0sxUMiLLyh0HbIJIJtxw33EJXdVk6ZAHdL7QlpKUzOBz8AbC4L/hHmHErU4B+r5eCvtB/VA1quVs63nsraBBB0lDJIraT+uO5f3YWrPjxYAz8topWCeNNDO7SCK8KdRkLJq6D8hpZ+jBKAjbx5ZZAWWbcPxOGtzwdk8UdVx+yPEI60mxpVmRZQe5iMFgE/mm7QJahsnsFbjc7+loau0uL5sxHLIvdPkmMN/LNLrO3nqjm3UHSlF/E1DLtdIK0HuAGtRxT65q6GCxMMoBJsABvSaOI540c8pULk+gmiya7wciOqCw1SUlbe3DIuTNoMORPPouBHRQBLiphqIHaMhWTfYKP+uC9cM0azG6nYZx0VaOS6gHT36VGVgXCDCpQkgwHffvd17TBbXWAKK7zS1tYJxPwtKxXTdx0B2mLR2p6pXs22pvqbV6ORnxfJSNLXpZcHPwIBLK3zJ/FtYq4+/aFZf7SbKYC1VIfI/dc3gqdS1NVKgox9q26B3KX6gmnmDXrciIY3kOcm9u5EGKG6CCdfLD/fU8WIQzOLEc9K4Ed0dRY0VKqFepnO2Yz5i4KfRxk18WmevQjnZx64QP8hby9DITTVas/kPSZXZ70OzmqRqlHixxqGnnPcPI+pqSM0xi5zn+t88uGDapdNbcTOA/9CmAySYar/8bS5UEcT+fFGpsFP403JSXu8lXngL/bS61XT6nUXU+mM+ydvEHM3D3jjuvP6Xj7fITm//jT4V52ztkEbMbLYva0Kfvg6wF6Af179xXT+5VPkrFPHT81L8whvksRXUunmpeWfy3JzeDnBvyLh7iP4sc6xKKuoPVNk1PYpzWs/5pW1uPiEvbII+BfAuL2YWt9+aNX1hDUh7r/8fYwpGe2y89vfa/DHaWor8YtKpelSC2JaVjwWJcAin8zQKjkHIO1s7Xtx7rlXC2FxVPkIgDQ2yeWjPGsRtgC+wATYa45y0pPhsAC42/ljczG/tb0F/2Va5GoWXRz8WOVYFL/aRYWD5tw2lIA2dzdbmoJriywclE3jtNsrL9A8zq/3RicoVHdTQnlJC0XxAWp7LAXqG9HdUplM6ytTab5k0LHNJ6rcVnvcq4K/6sneiDPWwHLgx9zXpDaulpF8AeyFy0YFmlOtBThc1lV77KqsLwH8AUbwC7l2w3lIpR6LyYuwG4t91xS5af5/odrif1UyCF2rRiyN72MKTps7V621tZPJVuZfXYXzM2BXubextjwtfCxKvJF53LGh9hia6BSDwMzr1moSIdUjVPXV0XUkAN96N668xDHS6cp8REyQVeEY8EIb3RPHM6ATB2a92DAwSIKGt6i1SDSqSpUYXMZcdnRitGqz1RYHb0mF4bc6gex49NHuRi837mq8ZqPYQseiRB7DsBgBqIwBxzl/s5NCNgVV0fBf0JF8IR+gUK/VKaAMjUlG7gBeC1SzN6W3uH8JUsBUJFHf/6A6VTevLWTky3BvYiWQnpSpTJI4uLXTAlhDdoyCfwTA6Sfb7372p6R+c5NjzytWkhHini9jxsEvixyLMleEhfz5i1xV+TAcWhyaULe4LyHVa2/OBvXvOioPb8gjF7N3/OwbmO6jNNTpOaYhepNtGIJjALFA0PXtE5g7qKQY4ezWYitfalAIwnvAHMhMkC1A1xIofuvSb6LpagCtNI+/r875db4n1wEWA780vrYlQ30kivNMK1/p1RmSellIt6ZNhavjHwhHeEQjO/iCxI8mKSV6wowGhryObklofA0+7v83wd9mnAzW2kjO7bd6lYU5f9veiC1OYYbvJcuy3FObcKfHV+dPgx9T6wDLcH4T6yVeZ3B3Y4JhXGRUefZLN4qk/L1wg4bHOpygTMcjxxMatFzjCJICOs4P+uoi1g5Hxmku0Qz+Xud341gMBAFKgTtHOyH0WCRwfaRn3rIkmt9Li0BHCGohzh/vp93e3oAfY16gafBLzR2lnevcc7r+eK0McT8oqtnOmnuCi+ratlBFL5zIo9QuNXiNTJeZqUsUh6/zQMeF5Fnxb+J1M/jZU0S6f+T+XS0H9D+RPt+7qeDWkBGNX/VTnfrm7vBp8M8hocn8cA8LgB/tTfH1t7GmClYLaW4tEkmlF9eE4WAU08m9hJ5xsH4a3qpFHD+6dZQ47JIAJ6+/Bfe88Qdw+83fgaNHTgACPH/xKXztmw/gc1/+OJ6/8NRgBMuonLJT0ZKaEMCffOEBTgZyrcu5gnBV+Drr//Ylcm0qHz1ADMnWZpU6BKCtpE2Dv3G36ery4Ee9Kb7+Nj6QVkhzBK4AQUdHyAG5SKKLlNmpbtPz2Hmh7Xt5q+AeBMPpRpMunoTsUiC+CBql4B13vR9vP/uXUPSgr2EMNxw5iRtefy/e/Np34t98/nfwZ498bAG2Qt/FeX4EP0mC4AFiCRFowaQP30fk7PytBqKYdIwV1DgXyX0O7VSuzjGQjhFVHuG05FgG/GACWAr8eZFLQTIciAqZDW8pGQc2WYrVUAupDK7t1LLE9XA/km8vvEAlvepTpZ3ZBNTHu77jR/G2O987FGz3vVFmuPfuD2BztoE//dJHRuQiPSbRu3HQmF4cdBdXffRaIA4bfc+dO2vDswIRjcIucnarXsZWrRMxVMegc1GXNLVk4jEOc5TpgCXVkuCH6hHLcf74nNue2bF2OiqTS8+fxOnbEfMCrfNRwzByzsZ4BLj9zJvwjjvux4Z0C33edfb9uOn6V/cqjXTpo0apDP6fBmcnoAqDX+IQ8ziF3KjufWvw2wpUkp6UsppxJabGSBuZ+ZmOY7D/3WJs7f44fz6eZ8uCv12sxT3qiWoDHY26/GjaHCaKeT1O0D1Bq3zi5gqxh90bjZGzCgTvPPtDmIks/NkA8G+dfR/xa20x/VNCaIBf881jJT5HWVWysfO4A/fPzyV5lLRoIAhyHgm3ELjikLoKhtxXCzOxbCxXY2Yck4uAH0u/JjVQdcvPj+oIv1Z5mbQQ4Itcg5pkZ9cXXmwaXHC0CiB7sCXS1Cr1BNl6g2tsIsB1R07g1SduR+nmHc4U0+tP3YmDGwfx4s6lat5rGUcLYAb4zPkTgTAoZVB7Aidn7t9NBpi1mI+fgtIRYfgN9JfEPU3IuGmxtmyRoDk3zXFJu8R08vzF9wM0J6gQkNs19cBZCx0IAFZLM3lZTOzFVHuPmLD25mQ4bZKHqcSoXLcAuPHYGWyORG1OpY1ScOLoKXzr2ceqvCAvJT3QHDDXAj9zVPHDUyqMBKmhGc7lpX8xcagTuXF9zy4R6nzT/61NJbqELfvpBnebDLzetAxppZi/2H6AcXQbZzbgkOdG/d91576U5DqpuxsD2EouS7dqcUHF4oXWeUeY6bfC3iYPOFIJJEVw+MBhbKzY1+HNw3UgXPVLCFS0SMcBcxn8ppp0Hi4RuLQSSfToRBySBGFuO2IXVVKgoVLVrou2qmVSKaViwX80AAHZKrHn8VTnz98PMNIm83+QN6bVWe0GjevCRiuiUZixrYqoBMF7pJO87jqAk5oTnAe9eaBcEQx6/XLqj/cjaX5A3yMqC0GROXfk4nPAby33apFKlJr7d9YWDyyOVIbVX0G+LKZSSUOlcs5ey4gowbzPXNLnJl9dBfyYux9gtE0ZWeSSBnev85AVJ6E1wgF17Geve9XvsYd11wHUCxPOo7HOioUmqITaWFL/j12NccAYkhHAHYCN8F3B7wQixph4cSthm9zzDraa+ycpkOasv1YHvoHsKgzMomUX1DPRmhUJ8xbzVwM/JvcDTILfuW4NdOLukhaTpBvsAF8P8JOOMbQ2S72x7138tDhrkw6I3aNjUUy60Ysf+qjOvlQZzi5cVQVyoNZ92+OsHkNnPOTQwWPY2dnCzu62lyHOH9cNtJ3O57BaUOuqfmP/RAzk+xd9A55k3u0EVEIrzP+5v8bqdWtdoKE2CoWKj0z25KNo7weYC376aRy7pJh9ZhfjC1jM3UqQHmL5blvAvUKVFFg/FEK9K4U2rasK1KGzt0IqAW6sqgJJfphZ9MdfBcBrb30L3vjqd+CmU6/tV5wFeO7CU/jK45/F5x/5GLa2X6jA76DqKLQ5qz6c1+L+/r4vqYcWjePsUSLwGnFW99hRfznJEJYiNgwnjGSsN9N8yVDvB1gU/IR/v5FiUiHm6/6qRAjKtfUktLThxU9O0ItJ7UpSYO9CIRCIoBtWgBUkvVToVrYBBFMSwH8KBIcPHsV73vpTuOnka/vrnf2HE4dP4K2v/wG8+dXfgz/87G/gsSceTs9xHPzuNm2ML0gN1NxfWsZvJmMK0JPYrl/oRmDvbQSpFIioRUwT8zmSP+Mfy4A/Xs8cjGcliXSKEUnSNolPvxbnLS7dVyclr/kJIl9A4QPU57D1cmNQg5b99JHIeTVY4gcdDmwcwPvf/nO49YbXYKPr+k9jhfno5mG8/7t/Frfd+AYPHcngb8xjbUQTNx8eUNJQAhhjfZ8bfqaR79cARhivE5UZ49SxpJ4zejIux5Pnz1YHv2ariIztiAx+/pboM2BF/U3yF/JYNMvRk+mk77Ss8QFA8e2CLgBIV0AH7ia7DsolP0X43uuPoCeK773zfThz9DQ2u27is4vNbheHBPgL9/wkNmYH2uAPDIg9Qa01hS4Y2oH7oyfcDIqIj34+wyJcBTO+3xYD1WcS438CHprSfnHwoz4btF14SszUIc3MSfu/bAhBSh8oByH/vb8FBSMR1oIcCeqBdNqXK0mrpaLcXd+8yW9ppLBoGR7OqjYAZLfpzaACOHboOtxz69tQJvuIbVx/8BjufvX34DOPfnxx8Btv5TUFal2xa5t8o1pUc/8xtYZBG9cVEJCW8kMLse26n+XAL/Fs0HbhKfD736ib+xT6Fil/feYgNQrXKXVrtvAkwZOki2tChGYvidmT06HFdf78IuqhkJL8qotuLkmauQCA1526A5tCErZRppXuOP0mfOYrH0s6v4M/gBAOcL13cL3mJhyEenE0rg1ECcOEFqVAVLvy8DyvC7Va87A8+DFvHWA++PWn+87VgAyem0TRrUDgYseCCxFHayXBT2QQ9tUDa4dDK0A89DlKAEBIGnSre4EoBicmn/dTx05hs2p//r3ddOTGSfDno1c6M1Y5HwF8WS2qPT+uFo1zfzX6kqcqlfL1i6EXsgc4f8yL1k5t8KN9NOKS4G+pOSExJMUWt4SC3FyVSdKE3Kt8NApsLw7nDadCrOkFUqIKRMDHsii37NZQgZpuv/j7SDmYFtrm35cAOLpxKHl7ENSeJvglgr/m3onnSirDtlyT+ye1yhrTvOE+u7qce8xGQLwG+DG2DrAM+P16tAcUxdKp2uA6jAR1Kfrfa1sg7g7WPMS9OPam8XXWAWxESedHEXvz+RB6NKwEr0ZspeuGkGbtsW5nhg4bsrvoiGns5rdq7hybD/6s3kjIZ4KIRBaZMgOY2HfDKyWprr4rQdCNGtskgRacmfCLvlTrAMuDX2+MD5BSDt4KenZFyKWAAGUWclkKKOqEFPwgPexNhmtKgM4fSzjtRPVkkwCCIquvA+gdjs546dvfnBNq0eKCSlzOlOrFsQz+goLX3voWvObmu3Hi+C04uHkIW9sv4Inzj+LPH/80Hn/ySzRiJqgucfgkNZJaVHN/jj2KhBWZQlSPvPxisxN+pS9hP8DK4CfAOnB1IYs8NzrdDC4jjkEBqqQAB92VGLIcDqXai7dEariBjkXohRZk6gzEu3IoRDD+6jwMwXZjKtaYMtD/VHVE4/GnwX/8yEncd89P4sSxM6G1gweuw/U33YM33nQ3vvbEg/jE5/8XvLh9kQgqreBmomPVpcn9fUwsdXr3ab0Bicc27kCYM0P1F98PsA74w50MPkTfE9wOZrNrHHtGHh4waUhwKIWQOj1jdMDtel4gnVx7XalHhEIJtvO+V7cButF9tppmshvar28rA1//dhSV6fejUArgP3QCf/mtP4tDB44A3S7hI/Ls1914J65768/idz/9P2Cne9EA2KU3ngr9l5aFAoyz2sUqTeVErYzf5WJ/psAPf1H2Yo3Ny1MQMkm5RPBXowr8NZ9jHiF+ZWaQLhM7tbBnG2KExjjk0dJDb2yv4QXq8sG2OQ3rDKMqkDS/9uPcrVQe5br9lDqA7v+OH8OxzUMxJKHhXREANx+/Gd93x/vwrx76nR6oYVumVJLBPpXB3ACogTy6aevy83j/cuBH/6LsxRpbKC8DhrYwRhWpo4vkbWG36RA7pF4ZSUav6EJzoqD19wP0LF5VnSIOAjupbSC82YpGcF4Bj6l/yLMuE9gIx6+qi3F9b63eUP/6G9+EW4+eGeH83gFz7ntufis+85WP4tlLz1AoO6s1ydVqIkE/pNpURrUTIePVCSxGFbTmrflrAvxY9v0Ak3k0WD81uSUF4qGGVTg1ncLcpVNUXMQULk7h++sZwQ4SXgfQF15H4kYF0MVTHQ069E8cdSYdNrrdXGDeHfRcNCy01eAHgDtO3YnNJcCPwWf+xtNn8Sdf/zeuGub6LdWHY3savfBGmjb3l3qIExOzKPixzPsBJvOkNWXRR+8GbVZphKSAe4v8UFkNs9b6Q8QoKGRZHawiw26B1dIMvA7gz8Tf4O79Yg0boEwuBA1jEZnrBeK6/rUjrq95nRGW9nTzkVOuYi0Afr125shp2rCj0ob6JNVHAR0N5sj9O8JE6JfUIieG1rNdHfxY9P0Ak3kt8FcvhRECr3uEuOUecH1eR/VVGbLwiY5jdNQegP1d93RoMV2Z1ipkIEsmhLW8QJ0HlNEc8BSXIXBuoUHzL4kBfHEFFwbKY7MD2Ox2lwI/ILhu4yCpJQn8SfXhRbLWqRV6+nWMJZIm4NtTvR74scj7ASbzGuDn8i4FxKQArxn7icpk0HLb5vmhzSms9vDmFQG2ZXstI/jFbpvCOYaxlM7dsHTAHQRrrANE0Lma4Gk2N9SifZ8iu1EnZwATwA50HQ7s7lZtTYEfADa6FvgrDYiIpB6qDEzFMJBzR07Bnrr/VcCPxc4FWhb8Q3YyaP2apBOVxQxiGdBV1A8PAjkoMM3aYoco8O1Lz6xlAzz54rN9a53E2B+4G1SDIi/tXlp5T/Clne0qJien3d0Xkwq02H29uPuigdNrkTdmAFa3u4XNjUNLgR8AdncuVd6Z+mSKtlrkZ5vqAlzOm96gMzYXq4If888FWg38XijF8gRyKI3pjaqQncWpBcge6Cvya4sK/uTZR/E3brt3zs2Pp08/++jAddT7U5xI9ZzX4T6+den8yirQ45eedo/3iGh/6tIzC4dCeC3gqa3zBH7XxU3xGID2wsVncWbzuNULrYyAHwCevfRMxaWNQ5soc49NVn26am+yfwLBjMQi7SX4scprUhcDP5R3J9D7DwW30LW8QgzQKc22kKMuHwWqq0ofP/8wntm+gBObR+aMrU7P717Cx5562I8dZHcuGdx6/1++8G08eekZ3HTwuqX6eeTiE3ji0tMj4HfN/XNPP4qfvvVdC7XJzXzu6Udq4BfdgSe2APflZx/FncdvXgr8APClZx5pqiiu93f0O6bOJERUfaT6klSp5p2uD37EF/1OF9TLi4LfK+iMRn+xbj4RwLwqXl5f4MATHZ4PPWDnGi/sXMI//tpHVjoX9L977ON4dmdreEx+WK3AdzbJsJAkw2rmh77xxwsfjKuff/74p4al/qGf8PF5+MrFb+MLz34Vm9I1P9ymXsPuNj787c/auHVepVNg+tbL/+fc57GzcynuLNvtv2/YTrO4++xbz38Ljzz79YZqo49E6JFH9Ya5eVP14Y02ySXawuRegB9tAtgr8Osvsf/NJdY0btxrIAS4WjRmwyt6Dz74jU/gI089uNSJ0J96+sv47x//5BAN54fiCvwgWntIRBi//s1/jYee+8bCe4H/9Jmv4Le//RmIN5M+cV/wB7/2R7i0vYWNrsMsfRSU/TbLXWx0u/ifv/EJPH7pfA/84u1A55W8Qc9vX8TvPfZJbHY7/We331q5ob+HrZb6kZ1L+NCjHzYVJuvs9lxNOkfwh+ddqT60dtGKF7pM4AeAjaOHbv4HcwuuCH5PxRbHisbaD9eE80T1fIq9GYLR+royXNH8wYRW/WqY+D849wBeffgk3nzslubGd/589PzD+Htf/C1c6rb7NmOcdri36JoFdqXDR88/jHdd/zrctHls8mTozz77VfzClz6Ei8NZPmNzx0rA09sX8OUL38T3Xf86HCob2EC/zlGG40LK8HsGwf/x7T/BP/vmJ+OpbcHo1FZdPfrqxSew0XV409Gbh836XWPsHXZ2XsQHv/oHePD5ry0GfmmAv+H1sXUKgk2tDV0+8ANAufG675LJgmuDf+gIGkKghmXx3wzyIcyT82HgV2Ipqb6/jE7zZ5jhh07fg1949f1489FbqvE8fPHb+LWvfxS/e+4BC7O2d00aETjR0l3YmgAGgX50tom/edu78TM3fw+u2zgc+jm/cxEffPxT+Kff+mNcWiS2JwUMCgS3HrweP3fLO3HviTdgVqLQ/srWOXzw8U/iXz/z55FjCq9sR+BbuUEif8exV+HHb347Xnv4dGi7kw6fff5R/Nbjf4zHL51fEfyuyhZIMoo9HDobvtnThMsAfoEoAVxe8Gu+cfwBQA5ihHOD9PS4kiRHn2oisJxC7RjxCF535DTuOnoLbjxwDOd3LuChi9/Cn194KrZpnZg4cVoQ+Li8N/9/uLxZNvG2616F1xw4AYHgq5eexmde+Dp2kaeY25GR74ENAgCObx7G3UdvxsnNo7jQbeORrSfx6Na5qq6d2EauSVND2aYa1JluCPW46eD1uP3QKRzdOIindy7iyxcex3M7WyMG7zj4MRBPfwtLgh+xnWpm9hD86CXAd7ZL7jH4oSA38KpEEDouMeUJEYRJiQZYg6RAIDKrQWUQvjl19dKJuLwqO4VqNImB+2ncudZZcO6qq7S8LezPp9KV2kPABz3wwF3DyRC5btesMwZ+JyoJ4EfVF4dDe78R/COh4nsMfoy6QS8L+GE3XYxtDoFxGt4QjiLxFWQPeCuu6oh6OXiDDb+bV4ZFtWHLjPgKrq7mquSBHoUCzid7gxfDdP+yIoGIw0HXSK13Ck7NGz3suMraUmu8jgO5BXyt75tl7P8QQs2OBgfx+uD3eYs6/ksDfjQJ4LKBP3Zg4LYTjJkIImjDyegaL2RGsxIME4EfZRiIyqKwtW8HcDcAQkMsehUsBJ6Go1EC8OkGS2ndc0b/1Ny1VSJnIHW+YVlAYcUt4PsqrNdjQmn79pcGP4Ha87HA5vv9BT8qArjs4Ndr3WRUJy+ScaCbcu3OiATGvUNZfa76cg3euTQEtvF+3w4uldRjEiNAGcOdqWZKQHxWUE90WdkRknqLgD8uJPnXxg4xYRATgCrgR4AFcFt5P4E2gtTurKHzowa/+fGZcOMWytrluf/gx0AAWwAO7xf4rReL6pQ64w3KUQAADcRJREFUqtNUmVLldykfRjDcFhmv+lYX3S2WJIYTnQIZAyH043RCGH43pALdVXiLfTB1B+4Ma6U1L/WMCdJzSYBgIGfQ69z0iWKDKq4PW8EF2RjiFdxXP2XwVuBX6UHgr4xeJKm2f+AHcHGzQJ4XKYf3E/w2qcTJe0B2AcCZCLqRfAziNbSFQb3RPby8uWUIthNhQGe1CBUh0NCd35sxPJyA3fm9hpcDhTjtPDuN2ZL2bFbEYIuAXI7VF3h+AD4CB2auzxJIDWK7tifgp5GlPb77CH5A8NwmuvKcFJzeX/DTNYkMUcwAjiDX8/lNUsBtBkCPMtRze4bVAY4jEndrymANM3dnzp4jQGHY8TWJ+HwIUOnF32Zqj05fO2N0O3xlRLLakuuIzScYDKMGceb6iOBPrsyWoTwNfh6fVBvc9xX8AFDkuc2u4PmXBvw+SNsPEF8nQzq/NNUh9fggGb682sjEBAI2zAbpIHziW0UIEtcEKmLoTLJQJtG0hDYXSQ7CFhkwkroG6J3LlkEG8RvnwcAIb6qJBJR1dK+3Gvh97HotviNh38Hf5z+3KZBz08/m8oFfMwTkxbEXU/REkHX+6B3KnJ3ODOXV4QB8Z8zmg2pIAKDlCvWtaqoCdY4PWhTjN5nxNIwtgOWrMpLP71WQNPdiYydz3CQcl6kMXuuYy+cT5vx7bFfBT+ZtA/zR43NFgB8QPLVZUL4IyHtW6WgvwO/fyBPEp8CR9yfaDOJ+fS7T0atV6XRn685ALobJsB4AtwncFeoVfVj8Pktx0AuqG3bCkHogYQZoXqolhcRJCbgl0LaD0haaAvClqh/qjRjEAAj8nqdbGhcGP64Y8EOAhzch8lDTKbGP4LcrIsH9aL72yiZwQtEXWsS1ApUAcPVEublyOj2TKOn7ffluWNWNIAMRh6D2AHHsRJQTrQdcwXtiNkk9oTNFI+j1R8/ZwyEjwmXyRpzIzVnN8b5dgjiYQeBXAlkA/NK405cA/Ojn76FNmeGh2kDbf/BbjqJ5OO7QV3slGLT+zq7i2yz1YaUDs/oHrNJA24vAd0KgUwqGArY4BgdgGSiAPT0FIHVD/y+cufhs2kNSfZ6zJNYmqcR9156gtMIcxiv0WqTI9WGbWVxycGwPGuC3+79CwQ8ApSsPbXYzfGFjt1FwgYHsNfhhHKPB5U3tyafBAdI5uHULJS+aIS9sWbx6JgSxA31ro9ddprbQNTTIBm9t7Lo9M5ZITlQzVRm5FYhYoqjaEwlEQr0W8Me5PnQbo3gfRVr1kqtz6ONKBT8AdAdmDxYA5dTxe74B4JYrAvyUclSnhx8U8v9TxCj9Z+5OOn7RA9jUg0PfrdOSr1jQHnt7YuBbXOFtHfiIHA0xZyaICTNPr8vBgcZPJ4K+vha9P11ojzfOOGdHQ98XX2AbXTm+cnT+kAoev/jik7dtDll/BMhfX3Qg+wF+vaarw8at0xEpqvN7aEQP1k6DS9PqMnhRayjL4AzxPgplEX9FFm3u54fItKBwmZoX0cIR6Y3pkvg3/CEVJHlz4rwmnVzrZjenxHrs4ixN1Sju/2X7AFcy+Psb+AgsFqjIH0IwQQD7D37Pyy+ojothCG7Svk5HxIIQG0RhD6YWubcHalcEA1dfjpFUJIhJBjAJpIcbZEEukuJf6ssEpsbMGCRHQwmSqzNIDFTc20oMbtIW13fA89n+DH6xvq9Y8PdP9Q+hBLBR8JHdBcC73+APop/XATp3k7ZeZAHW9zF4bporwkMb7Hka+H6vyw8g6AYosFYEBpJ2Vvl+YjjESHhDe7qkKudZzPkbpQyg8Vrg/pW3xtvVdwi0uX6s69y+9gaN3tJLDH4AwMbuR7BNDOrU8bv/PwDfOTaQlwr8Mbl+ziqH2gUSbAT10Ch3pxZoxZkhG20Eafjq2WKgMNFQsjTGPpCEFZoDfpHpchGWAVjMqT07tmeLYJLbEMprcX1Jp80lfT95hsIdXEHgF+DPtrbPfScAbGjW4UM3XVeAv9AayJUBfubQDj4G95AZj0ckSrGydMZP8FJaUVcVQu3Gekmt4nSNfKlAOH7LI+qM/UrBZKEE52fQU77dGgMY9sqjUCNImwx+1vflJQtprupPcf5ejf4vd7oLnwI/v9NHz97WzTa/2hPFlQt+/1Iixw5A5m2MmpH89UxA4mX8pQ9ZKsC4O/fBvSIqPPXQmwuOjXsbfYDM+XP5NpE1CSHsGR6uStxIE1yiEFTeoyoe6OoAP4AOm7j94sVzj4ElwIXtc88dOXjTvYC8cXpIVwL4KQUOL8iMmk+idsmBSiL09TozlkFepFZbcQhCKlGdMzb2YLfMnRcqFbi2pnT0SfVLXauRw5fkCRpTfaylEYM4j3bky8T9TeXuGfghpfzLrUvn/on+3uDMo4fOPAv03qCrAfwuC1xtKZU0qNWigkw4ZDg31KGiRIKob7twkJHxJ47cWB5o3pvEH7UvKD3UAMBUyv6LYPYQ6ZbOj7lcP7tQx2/pygE/AEhX/sNdufCw/s6PpJw6/ubPCMp3LdfRZMaQe3nA778KLWxlwxdJLeLMMoxuOJAriZBaxycDXCoRkb3/mUwXurd4XSZ+6fd0lb6EdQB90w3lieSWs2E7JRWuLvAD8tmL20+9jTM3cpHDB888DZS/tnhHkxlD7uUGv6fK4wNVTSRJhDi69m9/sZ83y4DvXFUifabNqQ2B1GTrThhYNdxj6/m5SPp/cB83vEpdXv1FNojnSICrDPzS86e/u7N78fN8vWWWbZw8fvcDgJyd39FkxpC7f+D31HB9InNw3nxD9ahi5N3ZC1SFwVFTJeUvdm+tgjWf1QsNzk/PqoSoTwetWLizXUnARzxeHVkC1GO/GsAP4Atb2+fuyQZLJQEAyNEDN30JBf/u1Qn+mF+COsOEkN6PVXk5+3eWZZXGSKNxMNbcsQlJigWqtiUJmly4SAzKc1FU7/Ri0IdWQkg0182SrPHrygY/pCt/g3V/TaNP8eTxu/53oHzgaga/p1IFvknMtW9uMEdbIR9rEiP+h99NcJfq3qa9oSNcnX9rWEaz3ADirr6u5/O3gY90LMpI361fVzr4Bf/rpZ1zf7VVa5wAjtx9O2bd5wEcW6SzmHslgZ8TrRALGgtphbxFvA+4sSLcUJUiUeUhEdmNUoADM7/rbEoFqQBbhT4j7RXw/rxdmQB+fe1qAT+AC9jYvXtr6+mvtGq2VCAAwNbOE88cOXhmB2F1eHQElHulgh8BEE1XKNyXX7v0pcG9YyyQqkw1+OGRk3PHLnMAmN++EonCzwila0G/b8iZtAg23nf6deWDH0Xkl7ZePP/7Yy1PKbIAMDt57M2/D+AvToyAOr46wO+pEUqR4owaX006CHuacj7a91b35/kiY3cxxvn1rnyRq64hbdCj3vPbTlcv+FHk97defOpHxsNu5xMAjh//rpsOyPafAnLb9DCvNvDn+nzqtCZSiUrzqtWtymS1Z87YpyVDml2Jefq1Vm/qJbRa7Zk/tma3c0a9SP5lBb/I1w/sbL/tOTz35FQPcwkAAE4cv+s9RfDhMZXp6gd/TtOSQaq8MbVHxqeYDObx8Y2DNKowNfefOicU1ffxHqpfVwP4ITsQ+cGtnfMfn9PJuA3AaevFJ79y9MDpb6LgR+uOX27g57w+n0Mtgn6Zq/ArXRttZ/thbATzZALvB0AjlsjfuTXdw0QH7V9XB/gFwL+/tXP+t+d0AixKAABwcfvJTx8+cKYrBfd7xy9n8I9f7YPqGmXsVLh5YxvrRUZz/Ko0AOIr0Mvq9PPyrzLwA1L+062dp/6bOZ1YWpgAAGBr+8mPHT145iSA73ulgn9MjfCzs+a9PV5hKvY9qjoLSCVBWNzyb+vPW/PXVQL+gvKPt3bO/dKcTkJaigDQS4I/OHzg9GkUfG+7xCsF/K0C4yDmFYPxEUz11OL8nPtKB7/8txe3n/p7Cww0pKUJAIBsbT/5e4cOnt4qwHujansN/PPaXwT8k/nXwJ9HKyj4L7a2z//9ZcGPFQkAAHBp+9wnDh248RullL/cv3D7GvjntX8N/BP1VwP/DoC/tbX91K/M6WQ0LeQGnUonjt/5/ZDymwDqdYJr4L8G/kXqrwJ+kccA+alFXJ1TabZAmcn09PNf/NjuDG8RIC43XwP/NfAvUn81zv9/b+xsvGNd8GMdFYjTiy+eu3Bp+9xvHjp4+kJBeTcEB/qca+C/Bv6J+suD/4Ui8stbO0/97W1ceH5OJwulPSGAIcml7XOfOLZ54z8V4AyKvKUqMPGr0dzc/GvgX6Pt/OsKB38p+B1s7P7oVGDbKmltG2AsnTx6549A8I+k4CyugX/BseEa+OsrX5Bu9h9d2n3i9+Y0vlK6bAQwpNnJo3f8cAf8Z0B5R3/pGvjnju8a+AHgcwL8o63tc78OYLdVYC/S5SYA6+fk0Tt+pAN+HsD7xlWva+B/hYN/V0r5v2QXv3Zp98nfXWBga6f9IgBLR4+++daDsvOTUuTfA/DdnnMN/K9U8Bfg8yjlQ91s54NbW08/OqfBPU37TgCcTh89e9u27L4bRd4H4P0Abm+XvAb+tdrOv1568H8LwMcK8OFZ6T7x/ItPPTCnocuWXlICyOmGw296g8x2z86k3CVFzkLwJpTuhAA3QMr1BTgmwJFY6xr4F8nfR/BfRMELEHkWwDMQPC3AwwV4qHTlwe7A7KGtrW89MqfzfUv/P4MbGWFI3LMnAAAAAElFTkSuQmCC'}
for d, b64 in ICONS.items():
    w('app/src/main/res/mipmap-%s/ic_launcher.png' % d, base64.b64decode(b64), 'wb')

if not ENABLE_A11Y:
    import re
    mp = os.path.join(OUT, 'app/src/main/AndroidManifest.xml')
    m = open(mp, encoding='utf8').read()
    m = re.sub(r'\s*<service.*?</service>', '', m, flags=re.S)
    open(mp, 'w', encoding='utf8').write(m)
    jp = os.path.join(OUT, 'app/src/main/java/pk/lexi/app/MainActivity.java')
    j = open(jp, encoding='utf8').read()
    j = j.replace('return LexiA11y.inst != null ? "1" : "0";', 'return "na";')
    open(jp, 'w', encoding='utf8').write(j)

print('Project tayyar:', OUT, '| assets:', ', '.join(found))
