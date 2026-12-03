#!/usr/bin/env python3
# Lexi Android project generator. GitHub Actions isay chalakar APK banata hai.
import os, shutil, base64, struct, zlib

OUT = 'lexi-android'
PKG = 'pk.lexi.app'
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
    </application>
</manifest>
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
def png(size):
    # pink-violet gradient rounded square with a white L
    rows = []
    for y in range(size):
        row = bytearray([0])
        for x in range(size):
            t = (x + y) / (2.0 * size)
            r = int(224 - 90 * t); g = int(16 + 40 * t); b = int(122 + 120 * t)
            cx = min(x, size - 1 - x); cy = min(y, size - 1 - y); rad = size * 0.22
            a = 255
            if cx < rad and cy < rad:
                dx = rad - cx; dy = rad - cy
                if dx * dx + dy * dy > rad * rad:
                    a = 0
            lx0, lx1, ly0, ly1, lt = size * .33, size * .67, size * .22, size * .78, size * .13
            if (lx0 <= x <= lx0 + lt and ly0 <= y <= ly1) or (lx0 <= x <= lx1 and ly1 - lt <= y <= ly1):
                r, g, b = 255, 255, 255
            row += bytes([r, g, b, a])
        rows.append(bytes(row))
    raw = b''.join(rows)
    def ch(t, d):
        c = struct.pack('>I', len(d)) + t + d
        return c + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    return b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', size, size, 8, 6, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw)) + ch(b'IEND', b'')

for d, sz in [('mdpi', 48), ('hdpi', 72), ('xhdpi', 96), ('xxhdpi', 144), ('xxxhdpi', 192)]:
    w('app/src/main/res/mipmap-%s/ic_launcher.png' % d, png(sz), 'wb')

print('Project tayyar:', OUT, '| assets:', ', '.join(found))
