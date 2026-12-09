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
w('app/lexi.keystore', base64.b64decode('MIIKVgIBAzCCCgAGCSqGSIb3DQEHAaCCCfEEggntMIIJ6TCCBcAGCSqGSIb3DQEHAaCCBbEEggWtMIIFqTCCBaUGCyqGSIb3DQEMCgECoIIFQDCCBTwwZgYJKoZIhvcNAQUNMFkwOAYJKoZIhvcNAQUMMCsEFGy9szWVNVA7+GbYQXjDEk6buzNIAgInEAIBIDAMBggqhkiG9w0CCQUAMB0GCWCGSAFlAwQBKgQQ3LabOSXsjSAPP3D0VhQG3QSCBNBjYc+LH8KAwPlkAuFSFIWdtLbsWzjqlp+JyoRzrtE105Fb5xfioOKm3/T31qYLD9XB5iMAlntlPO9/A9eh6LyQWt8tajIUM+e3m8D4IWXUuqD0tj0897A1axbkt8TdLKCRoQ9kSH0WiAGRa8i/tAPiwnP7F9/Z0MoOsxM+QRO4MWAxu0+pwyJqqRLj15Z6Rn0/5zmBywHVKmnASFNfDfLklnwXGJ4U1pZQudo1wKwEMi4HMUhY1wuS02kOLUP5RPgGXfJA+/DqB7D6gdDQBiVTfIKdAZUdd344qDsrnGryiXknXrZpe1JZ00dawKGjwEXWRUUsbLWA/1oFg0Jx4cFRtg7t92685HsdWMtiRE5jRV93V48sim7mU8Ij0bGDYODNWEf2CvU0F+x/1sRL5tvppST8AfCQitSy9BaYswrO72YPl4s2qZJxCdbM+zGl19EndrltUtg6S1CJpn2Sv51SXQWB/9RgkhgAHyYZbCpjEr17TMtzfOVxDPQ3h04Jp8Zr5AGYZN4TToA5Y6Rt89AZF1lpXoiiFJI0SOkppIsSts2e0/SDFJb/hmJ+n63jkzjKLVtKHTgWeZYLvIOjRmHGSVDJWkJkxGxpQL59zYC8MpKXHg/3Ob7x39iV2Mx4qK5KmkBOCZqyORjKkTa93HuPoXtPZmylSsfHV5+2ZmwE3D2HV/7vthwaS6vCx4RPxEWaocP3YeuoyoMUriMbv4NfUqilnDusYb2Ls7qnXNXCSNbGcWghS1w/W2rB+70RrNCYSJZqphbOfdBJzt5oSNe8fC2Eo1zEoKz3GcVKT7y00jzPOQkmJHAyIoDJ46m//FnQ4MjZn4tsu1SGTaoi6AeMZ5k7Tnhl3JhUsqWJS5hSWMGRETrmpd73+8fuqGT+b60MDMAmX91hO/NCOoHCjqiDa6X9mrWT2WfFpiu6BcdmVAiALNzxeNPooCYmCBtb8QmgMuWpis0dOGeYvH48b+5MpbosoYri/0vurzJ7Ex0ET40yjPIck/UYcCnZfuSOhEROLmAkLjMNKAnUH6B7DLszvFVG2tg3Oss9WWUp6BFb45eYL92l0IFcLVn8eIYGOL0g4WuOXrJYX7rX66Re3tdPHy0fbGwsV/tzA0eZVFDs3BteyY2zSByOVoxGt3vXdABwYQQF7/5CWOISXB3H+ZpKZDjX9ofi29MUyLUku55CyPfgXubqXfNtJo3CEgXePiI4I6ofpqW4t7yszVJv/KxQ2fp4eFAN4FmIV5vSgEZMbGejLVMqfE4v7lsWHEIH1WOX7lAvK+ip8Xj2mBdU1Ha60e7CylDyAJ4u1EeEey9vOhvm9U439uy2X+MibCi+4Hlpjo1xuGfHEhRCvc4xTC8ot15I0M6D9azz+rxb1/7F5v/hpDMMyGzRJfG1F631qCMLEx8OfPmOVnDU22VFj/ap+g/JD+QbLCspQfv5soYeFbX1i23va9BjHOjOzQi8PC1kea74Offn/E0K/fgEkDlnQDczlNnlY4/0mSlY98ri1NcIuvyOUeev9s5O7EM4kfhvp/H2rTgctLY5zea5QbcJZOAZYdLU9m6kdk2neSPm8UgJ79ZVDKSXqibahu/n/up3hKzP6tP8Xx71B7aK5XI9sTOUPD+g9XV6eQ69O7XtazFSMC0GCSqGSIb3DQEJFDEgHh4AYQBuAGQAcgBvAGkAZABkAGUAYgB1AGcAawBlAHkwIQYJKoZIhvcNAQkVMRQEElRpbWUgMTc5NjI0NDgyNTQxNDCCBCEGCSqGSIb3DQEHBqCCBBIwggQOAgEAMIIEBwYJKoZIhvcNAQcBMGYGCSqGSIb3DQEFDTBZMDgGCSqGSIb3DQEFDDArBBRt9vEuS1we9Dw2ysUC3UDOqsdyKQICJxACASAwDAYIKoZIhvcNAgkFADAdBglghkgBZQMEASoEECzaIcjI/BzEbX4310CnpcqAggOQjWEd0caNnvPQ2Ser0jGAT8UWG2VLdARL2Z7Dau4v76Lu/i0yH/QIvDiqc/GX5+QgfvEestyCRRkrET6x8sqXZv8jDHMFkuEJHUpPXRuH+rDtToVofPDhuUALRp/PWhX3agOd61I3awZt7tv5mC0xfT9YdlzaJlZDc8diONMNGbAQmU6qvoZV6OYp4aFKNNCbXAJ5DqrlSzDKJTclv3tXLC9202WNbgmMN6RDiv5cLJR8mBiWm89DCD3pOitKTEutQ+Izcq3Fvra/w/DtvJu2+/gBNctoqUQNJlutTq1U+V8K2mgTh6gpDhjJ4zOw6TnceknDGd6yyCsXWb1g+y/c6x1UFjMqguTLIJARNNl48rDGkMxOMmpeHlAejgMWyVJjGALqAgfTsq27wgHKBD8VcXa3sp5EuQ8K+b10p7d+pp+02E1gAZq1data2U5Wez6fFPzF1/UMDe26Vbk4Wyi8zpszat4iSGjVhaCfopDZnyUCSoi6DZKat/jpf+4B+3KPYWHLPoWApSW7t65ByWdAtlSoMH8QRg26MxxLhUrbwBbiAfSmjWi1kFZ6FHzypFEFbg1TfpW2CKNmpbZb0GXRhsR689FDFFewok0BLFsf0kk+VAOZeNR6DHtm7wljs5iClG4mXFp/DbZgiQB55hZvzhc8VzXM+b5rjbVok0CYBg0agnu4x5IgJQhU/SrROhIuKnASuU0jIOGgUhDrjPUTX/eo9hdPmN9h4kb7yzbGOTrO3ay3SPmn5k7g1n82SB7hCyTdQjfazrivVEGX6bsb2SGUFn3Y8QutfIB4Md9UE4HyMhWWlo3qRvrce1GoOy1+imj0fmahMyEk3iOMVjitEJi5sQI9wkUPcA3WZy9S7YD69hS1kDu1ux+hp5DzNlcwy/AlsH2XcHhcj0umrGdaimaaEhdjm8kuFaaqoF+ueC3DplxNEnW2tTgFRmjqWSk24RlUcETAQiBuD1epvo7/ZPxxQxvDg3/rwhA3/2tqFpOPRlQuHC7+ilFrxGkd/CZed91Y9qY/0Q7NZriqIZri6mLuWg5cccjueST9chbrdo5DGuuTz9RfEof3WRhk9Se4K0K4KAt7YIAETCSGLZqqkqwOLiMzy7CJr2VlWYpTN+VZAow+YXpzU8YewtVkVHKgdttJcel6wSacM6fyuxtHtFZIkomDWFP3JTTn1p+OVJkUeFm5pv9oBndOUOdJT5WdME0wMTANBglghkgBZQMEAgEFAAQgZQV97OlKPNtYy/aZYl5kGZbAzwtODzup2Fj2hI3bIMUEFAVkSe6lE1Hlh109b/u8MEfHXXdMAgInEA=='), 'wb')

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
    <uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
    <uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />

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
        android:roundIcon="@mipmap/ic_launcher_round"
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
        if (requestCode == RC_PERM) {
            boolean granted = grantResults.length > 0 && grantResults[0] == PackageManager.PERMISSION_GRANTED;
            js("window.__perm&&window.__perm(" + granted + ")");
        }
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
        public String appSettings() {
            launch(new Intent(android.provider.Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.parse("package:" + getPackageName())));
            return "ok";
        }

        @JavascriptInterface
        public String locate() {
            try {
                if (!has(Manifest.permission.ACCESS_FINE_LOCATION) && !has(Manifest.permission.ACCESS_COARSE_LOCATION)) {
                    runOnUiThread(new Runnable() {
                        @Override
                        public void run() {
                            requestPermissions(new String[]{Manifest.permission.ACCESS_FINE_LOCATION, Manifest.permission.ACCESS_COARSE_LOCATION}, RC_PERM);
                        }
                    });
                    return "need_perm";
                }
                final android.location.LocationManager lm = (android.location.LocationManager) getSystemService(android.content.Context.LOCATION_SERVICE);
                boolean gps = lm.isProviderEnabled(android.location.LocationManager.GPS_PROVIDER);
                boolean net = lm.isProviderEnabled(android.location.LocationManager.NETWORK_PROVIDER);
                if (!gps && !net) {
                    launch(new Intent(android.provider.Settings.ACTION_LOCATION_SOURCE_SETTINGS));
                    return "off";
                }
                android.location.Location best = bestKnown(lm);
                if (best != null && System.currentTimeMillis() - best.getTime() < 120000L) {
                    return "ok:" + best.getLatitude() + "," + best.getLongitude() + "," + Math.round(best.getAccuracy());
                }
                final String prov = gps ? android.location.LocationManager.GPS_PROVIDER : android.location.LocationManager.NETWORK_PROVIDER;
                runOnUiThread(new Runnable() {
                    @Override
                    public void run() {
                        try {
                            lm.requestSingleUpdate(prov, new android.location.LocationListener() {
                                @Override
                                public void onLocationChanged(android.location.Location l) {
                                    js("window.__loc&&window.__loc(" + l.getLatitude() + "," + l.getLongitude() + "," + Math.round(l.getAccuracy()) + ")");
                                }

                                @Override
                                public void onStatusChanged(String p, int st, Bundle ex) {
                                }

                                @Override
                                public void onProviderEnabled(String p) {
                                }

                                @Override
                                public void onProviderDisabled(String p) {
                                }
                            }, android.os.Looper.getMainLooper());
                        } catch (Exception e) {
                            // ignore, JS falls back to lastLoc()
                        }
                    }
                });
                return "wait";
            } catch (Exception e) {
                return "error";
            }
        }

        private android.location.Location bestKnown(android.location.LocationManager lm) {
            android.location.Location best = null;
            try {
                for (String p : lm.getProviders(true)) {
                    android.location.Location l = lm.getLastKnownLocation(p);
                    if (l != null && (best == null || l.getTime() > best.getTime())) {
                        best = l;
                    }
                }
            } catch (SecurityException e) {
                return null;
            }
            return best;
        }

        @JavascriptInterface
        public String lastLoc() {
            try {
                android.location.LocationManager lm = (android.location.LocationManager) getSystemService(android.content.Context.LOCATION_SERVICE);
                android.location.Location b = bestKnown(lm);
                if (b == null) {
                    return "none";
                }
                return "ok:" + b.getLatitude() + "," + b.getLongitude() + "," + Math.round(b.getAccuracy());
            } catch (Exception e) {
                return "none";
            }
        }

        @JavascriptInterface
        public String mapAt(String lat, String lon, String query) {
            try {
                String la = lat.replaceAll("[^0-9.\\-]", "");
                String lo = lon.replaceAll("[^0-9.\\-]", "");
                String q = (query == null || query.trim().length() == 0) ? (la + "," + lo + "(Meri location)") : query.trim();
                launch(new Intent(Intent.ACTION_VIEW, Uri.parse("geo:" + la + "," + lo + "?q=" + Uri.encode(q))));
                return "ok";
            } catch (Exception e) {
                return "error";
            }
        }

        @JavascriptInterface
        public String navigate(String dest) {
            try {
                String d = dest == null ? "" : dest.trim();
                if (d.length() == 0) {
                    return "notfound";
                }
                Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse("google.navigation:q=" + Uri.encode(d)));
                try {
                    launch(i);
                } catch (Exception e) {
                    launch(new Intent(Intent.ACTION_VIEW, Uri.parse("geo:0,0?q=" + Uri.encode(d))));
                }
                return "ok";
            } catch (Exception e) {
                return "error";
            }
        }

        @JavascriptInterface
        public String prefGet(String k) {
            try {
                return getSharedPreferences("lexi_secure", MODE_PRIVATE).getString(k, "");
            } catch (Exception e) {
                return "";
            }
        }

        @JavascriptInterface
        public void prefPut(String k, String v) {
            try {
                getSharedPreferences("lexi_secure", MODE_PRIVATE).edit().putString(k, v).apply();
            } catch (Exception e) {
                // ignore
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
ICONS = {'mdpi': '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', 'hdpi': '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', 'xhdpi': 'iVBORw0KGgoAAAANSUhEUgAAAGAAAABgCAIAAABt+uBvAAAXt0lEQVR42rVd245l11Udc+19qqq73d123N2yk8iX3BwwIRckQAiEiARPCOUL8heIR/6CB8QT4gN4QTwgQSSkCIHiEBSBQiKcBFvBdILjdl+qztl7jjys25xrrX2quhNK5epT++w65+yxxxzzsuZclnu3v4Rf8JeICACBxB8CicfNY6A8EPOoftH8V48AIGieTI8JACSZf7q/LK/QHaI/i2j/kvP/AzQRnvwAggjYAKMKinQvZf6leUShQAhIeUyIxEsVgPFtlRSP0QCv4a/0R34xAAkkI1Ig6B8gY2cBETn2svHjls9MoTBDJpk4ETcI02MQDBBWbj0Td+I/8y+ONRWRzBjzoEKRETHIyJBD6brLU5kxmSqkiDABJcykyj/jNQrIEXeuhs7PC5AgJPMRGUFTcSlUcpqTEWWjRfmeBwgtVpLAMJQRkpIBbExMhCRFSKql4dXR+XkAEomg2J8ZLafTFSBjYR6jMHz9eLHMly4RNcn/ZuNKbKIICQpIUBggVpUCqAD5lOg8o0gb4oSMijQkctBYjKpit1It3QcX0DwTDQYAIVGh46tmIByJKsky1QKh4hC6HJ1nYNAWcVpoCmXMg3KpA4wEoLG2kGRVzGeN7oqwRhkdfbTT6MzMz/pUcoGBovlvroTO0wLUoBOyAw9ZbCo0iVbV6AoqUrWnw0iqV7feLXNHDDdACLPJIbOFxZdFcwMURccFJUhgtMvL0HkqgAo6ERdHnMagpMY+krHoHZl0+PTxItPFw6ETfX2Of0RICsVTCS5UKhhJgRedrQ1+5VUBEpHg4BjZmmGNJREMRgUUGUTPVm7YBABZZhJHirdicWtOqZKhBYgaGapHAFCCUHkUHV6FQZU1FYiwIUZwzLK4SEucQc7h37PR66TKydQiiZhJBMMYyxcguTMtx3MwFbkoQ9k29+hyL2Zs6jg68dlia31g3Uq1yUDGSJkMgzEKYhUi67MwdFuFR0QEQgBSSlqSDRB97sYawc9X0Z34BYRGdERCvu7gQbk852hNbZxpZDcl6TqkXpnzUKSIaOPgG91Jzp4qKU/JmIs0es2rebEIS8ikCAaXqtZWfao2Z52qUn0k5+ijaBtOS3XnSBfESpN4JIXLIYfO6jEK5kiKFFCBkxxfsEfnCECZOwYCY0fB4dLqjvdiw7xskHaMP0VKx6yHSohVsAqRMhtEumwkR5SFueWgJD9Zje0KqUbhiNUd+INoPX3wyepW6aMpD9U8Yli+yR7H5GHZoGISZnSH0XB8oJg12aS6EY50AhJ2kJj+6+WphiBY0a2qLD13wtDT27gRsEaHJu0wzr9NNiIbxiQq7glWm4PEtJ4aMYoESUFl9F/FTBMcWbOlwmb0aCzSGZbsuYbm1qAzsLU27fBVIV8SaupmNcso8XPy7NlGk334lCLxBRnY6siztiStz7pjYEqpTvr1SKohOdoTROLYQLkK9jhurDmHDOlzrHJWbzNMwmXuvs03+uQrW1OgKPLxEi9lqKrLj2aKTCLGsLOitiHSmSbVjrw2e+445Q697myUQUw6NmBP/qV4rWpvJkRMfGgwChRNOmNsqmhfREHSK0tCPgdXksOkphI+j4yrumtgbG6QbXSaukebtdoqWlN7rh+MBhoULOBF12NU+VLiQ1TW+BqJDRAFBXPHqc7EpEITLymIC45NtuUkqUNHQpCpwJErftJmZC7dKP9mQMhaAqmFMgEVRYBNUdVm6k39EVWGBCbMrDaV/iiLXkInIpi9WInrKk0k17qyp7cEyabUxtZBJqU+ufgQEgBMYT47vV6spcPIpRsl6cq1spyDwaiQhAxHzvOjqjDXzlLmXy0mw4FsfTk+q0qUfH3W7wRqvFez+aCOL+jSq1Z9RXp0Dsv+2tlzv/Grf/DyvdcPy/673//X77z9zZP5tCazo6SsXwDyEVChRBZZVqNDTieMjuf4OHmlLD1FfhyJ6juYmnYpEUDu3f5S8UqCkB6UkCdlqsEcscSpDAoyLevhxedf+uof/cnHX3pt1fQOX//m3/7N1/5ynnc28xjnqkVzBuuCzPUtZVrOiWuEmp+K64VKxpPTg3qwnll/JbU5AvMUSUKnG2cvi4R4zfmCg4yhCVmcS+hYMvsQOfvVP/zjT3zsjYcPP9RlORwOy+Hwxmu//ODRB2+/+52T3RkAmDcqnM3pvsA4gvI42yVETKpifuYTWPxVfVCcohRqll9pTBr1hLLuJgQQTKlT+iwMTpUBUxKznj6EsF8uXnv5M5/86GefPHq4C9MkMotMxOF8+bU3fud0dxY578oD5rt+wVTdumizT2UshBVrsVpR88DygiYR9KLYrdoF57ykFm6M2y+103IpdUG5fHqSt258ZJYgZND8TUKX505vnJ5cI5hsM5ffmu9aM5Ka+o5y4A4dV9uFW+k2cYaB20Vd4iMw8UdmVF5ADH3KDWw5Beli5fyACMpADVVRGJRCNSW3zRw+PZVVSKQJEV09rPg6L7s5mUh5sDlXasrSOL/mCKs7JERmcSbmLLsQHaZmKn5JRyyzgEANZChLTmQgA20p9niVLEdNsKEgk4/mOHePZ4DGlQkbOAyqw4UmNM6rHAmoMiPilkALMzF0/5a0JcMI1r6ylYUUWRTLqjF6+21P8Cv9YkTD3SzYAB1NAbNdcbLab63Q3jRf7Jxb7lQTc4Ub/4lsRmKNDkG1MzENqlUIfBrWm5kNF9uktBRY093PYXeToxuypNjZxJGCGg3WI3ZBFpZxKUH3a7/i+p3EZAmoomf1qN7DQEr7rUKKlf2CVEMiGE9UBQt9LcXdeBnd90Ej0tY9AdrSiwMjAN6fowkwjAd17kCkaVWoGtR/E7boAePoYUMgMQE3rJOSwbX7dFf6uFyaGsHwiLR1hFYf5444rpjavmKlTy1f2Dgu6Y5UkZ6EkpIBMff46L0Un2rkyil9V1UqKNN4vC6TKgYp2SDL3/dH7JPF1gYaZKhm40O0IVKth+RbSkRJ7rwYm96pY6kGS1Xe1IRKbl/1pPp6X+HqNcVee3980NFmn5+NsTZLna5LTmwaJU3ltC5RJJsyS0zZxEwU6rBpml6klnLyyoW/LLHhj2+tK/I9kBcOoBDfdMXBaZI1yNQ7rAn4HgwbBxiLFZNGhUyZ5tvjXX0zrAbBZAZNu0j7zkYNRj1Z6DrZLmn22xbuefgapsYhfUXUfyzXUxZ0DapBDIOgotpRR9oF+uLla22eNm67lD7GwVcabdjSKEJtT00mHHqRhu/BaFoKO+6YDBZj+oQU0BxBxzl+cQddTCYbjcLDTggZyMWYUzarb86du8bAIaGsfnTu1WiIKIUU17hL6fpMbQOVuJtWVoVNea/VjYHXGfRBu7/dptFm+7SrSQuG9iotdm0PeFd/3xBpxfC+om3FSwmU9yW2DdbnU1cxoCta2Gab9twSUY6Emf1Kn9hGcgHbOAgMYFCWBWYOxLSxilRYFinLg+iQkUFr+LbXPoad2GGGwfOz+JcLx2TeRp8jBIlp081vljdGDcDkJRfJ2o8xmDfIkxtHAOp6pmQcCmDulqYwPDLSv+YRq0ibwZOQNIhX8alojGr78rh1xZdAkkvdV7BOtqmG8VJs1WHYCib9IM0QoFAq77bb0FmbSzO6UJcDgoB9Hya34Ohh5OA0jt5i3g4L5FgCLLUcjrK4kosbTRwUVJs7U5t6OX4HDtq9hobKY3DUv+QY3yt8Pfushru0sljAI26ebYO3a7/EKNhn0/JVLzVD1hzpzjlieRzKViNqmx1mNEt449646qriRW5qUDCzJHVGJ/f+wFS6DAq0fTrtYtmYNceO1ItnNUhieE9gz5k9BOlmBlyCj0kM8p0nkEyMQdSnGmltz2bSzbt63cyzg3X8hPWayyQBn+ZIBvpKaJqf89BqOlhaeyqNTlJqNoBhEDyD8mKowM95pSyCXmIKOmgeFJTr+Vuysnlk4+fWeAtm22YcqhaMgKJpISkrCvbOkDkOki4OImq/c1pOX/Swrgsgu3kXwkQ3HZhJlzDKYQ0LrdKxhikZRGvT5Ug5B6NzvIHlk2cYSDbcCm1bk9QWMFYW5U+fI2n4SFrNhYECEdkfzm/f/Mi9Fz+u1Pd+/N+PHj/YzaeMsydFH+r6OquVFcgaNrX2xeaIoxTtn6NT6Gp6M2An07yd0eRerIwpMLUdqTnzahgk5eNKmiPcHy5+6fUv/Pqbv3eyOwXw+Pzh17/1d9//0X+ezCeaP3e8AFrjSigbynpLHPi4caRT6cJBbGVBbIb9yGFsRnral/ernz59wrSGYb5TJJ25IMB+2b/0kY/+7q98+ZTU84d6/vDmfPLlz//+7RvPH9ZDfkEdo+OwaEQKTqc21JquY5zD0MGAyDCaCnKxmXEf9sWrcFq92KgoKss8MrCsh0+/9KlTgofznXKn1PPHN6eT1+++dlj2ki+T1Pjd6lGxOCtB5nj768AGPYhdWmcFaYafmq2hcbGiOjkqdbDEiblUvFMkLT6Stj5IIbgW5t1yOFnXmPcrdV4PZ9Oc+3TU3FiorjFw14ZT5UZ59WUrxqOoEmhMkta0agTPGXZGDcX7lkZcoulsFKNVqfuRjEMSHLt5SYxIo14kZV3nVWcD0G5VUc29TOn2rrqqLrvdqa7rxXI+TzMA1zQF7SIAx7LG61Ulog3NK5vY6fps2vW7OSOWHoDMqirIIvUvy9uPRFo1R9JxPDsQDFxnXSbVkF5fp3UVXVNDGFSAZV2un934zKufu/3ciyvXH93/wfd++O2c8FZJpjdzy5XG68EiWPSjItdhlModyYLsSJ94VkktpvuGijJyFHU4ufmGQWCg+fRQktOqu2XZLUs0RqWeyBJUkxGRK/VkPvnNz/727RsvHJY9BPde/cL1+fSt7/7TNE196FgdRYm/W4XeggweMpshsxNpc0/YUTS3CVaRc3ePMVDsujuUkuxG019Ag67z2n4HXYmkyodl/9rdV++c3VweP5iWfdhfLI8ffOrFV1547oVlPfTEyVP1DZsUndfzkHGLZSUmmG2zcaRSVufaiu1Gi0rkXRqvE7SUbFDOxKAh6m503hIyg9Z5WQuDZllFc+clSMHt3bVpf3GyKjRp9sksN0+u3dd1kpC7MwGAuq66AghBnHdz4ss2aKpJbIXGbz1AMmlQGWEwFeDqtFAHhqqhuTmJZKSawx9XVzJxEABq0iAuM5cIpZI7HgJLtylIDbrs1lXXg+TPsROBrsWCIhDrcjg9u37r5Pp+uXj4+KdlHqqe5oImA1lDH9bI0cLqNSg3oJVcMvdio7Zk117/MgOA7Hp0kGoIgzI11iIASCZ2sAziLNHEWNp3p3XdrQdd10xnzhBJJNPoy1TX117+9EfvvBLCROj7D378nR9+a3+4SDNjLmiCC5pa+ti4wuE4G8rk5tjar17LNAIlg2/fMxihBIobJhabj6GCQDKsuou6kwHahTW6eSCeyaDrbl1WyyCKsDAIy3J49c4rn7n7+v5wQRxAfuy5O/PH3nzr+9+w8ZGJrU060tLHnGC5Bs7M+/KUICWPQeQJDxTnRTtZbDCKWZbGVKP3YpIjl0gfkhPXaV0sQJOsk0YRSgHBpOu8pHPile2CRDKCVOo8Ta/cvCcXT2au8VJ1Obx0dvv5a7d+8uj/pjA1gX4xolawYUyMbDKJOfc9sm4bgjI8Y7cTcQzKXaUhbXtQtoKIGLUMKi3uAgkrdV32O10mPcShl5XcaTis++LFFMSynCzLsi5BAELBmVBdso2tp2F3nZyX/WSYsiOvh919cqpYYyMs6HIXNCF3jOzIUU7cO3jWNDL9THSItjNB3rv4kOsyxWBaGTTKNt4/PHm4noeYK6hOgrc+eGe3rKeryrLIslxXrPuLf3vw7k6CUpUE+F+P7p+s68m6hmWR9XCDeHLx4btP3t+JqK4C7PXAw8XJss7LYbcsu3WZ12U+HM6X86QU7gP7sACwWa4DsdojAE43zl6uTWNi+j3F9b/l2S/axiAx/U07md69ePBbt1559fqdi+U8ZiCB3M3X/uydr//Lh+9cC7t45bsw/fDip1D90vV7N2S6hqC6/sX/vPXPD949C7OShM4i/3vxcEd++vTWNeAaZL/s//r+f7x78cFOQjTxi/VwQn7y7HmuB9E1rHpTph89+sm3P3hnigPiJnd1vHAlMxfxwQyCJAd+99YXy+QEygiFDHZYGA6mlobbScK5rq+evfDnb3zljRsvIa/H/9V73/zTH/z9qcy11CQC4FyXN6/f+fy1uwv0G4/e+975+9fDjm4PJO51/cTZ7ddPb+11/fcnP75/eHwik6ZXJsmV6xefe+nNG3d3EpR85+LBP77/9mPdT3HXl8GQS88p9eWU9qkIEI5P8lxxeHeS8ESXW9PpV+68+bkb9x7r8rWfvv0PH7x9Lcx2b5wyA/FEl4MqwJMwnYU5X3mt/wl4oetCBbiTMItoV6Xec31+Or017Z6sy/3DI4ATRLchQBrmMYi0JSd3RO7e+gL85hO5f95tg7ONkW0JxiRhAR+t+zToEMLN6ZRtdVIyRmVukOprdcUAymqQ5qIS3YAUBVh0XagCziIgtdVNHVXdLGpa8GowKutixoW5ICju9wA3z+f6KcU0mAogK9dJwvPzaYFjpZrNJaQ2uQArRy0+fv2rFjMdNMjVayoYgBMJbI2F2zVJ9XW+sqxk4+9m6Tl1u5nxD1FQIIoOozSHWtpRTUOGCJSqhN8Sp8xr0aw0ilkRGSyeE+OxuiK6pmgNB4dDp8HCAO3sDj4+qnH1bBtwYfZx8ntfxHJZyJPFYobXY7xoOnpgYsraBsEC6KDVoF0qbqpZw9HDBqP4SylF6lEGtZVig0oTCtiSK0AqJNT+5HSNmseqtXY01aY7m8Ka+BrNTg9pPNSsIclg0Ve6hMivGjuX7JcYOYCMHVNa0sEmIu16ZAXIrnRo3PzP21SjPnV9yzcguZEr0+Rc7Eo4Xr906+UgtzGi3de21+wmvu1/ZolRpzg00kOlb15g15cw1B2bYUju+C4bkJRdMwz7wDrHBiFxxZZCX+vrMOpB8QZyCTol9/DKZU7z+yiy3z6VoCgoWXeihIfctyxlg5GiPqZz3ZoY8rwRTF/mVssRweZR15JS6OPWoFol2sKo/ZWKoSQd3UexLA4XmypIad7qAmWPvjz1H7W51qjLxJ8ZInFe7JK+N3YLnmzLNNxQonyysnNtHTpoeMfRbm/z1j1s1MePmpXiRwHMuLA6CFkKbma3kg0CcdSLSbuQZ8vGrSPr1LrAtGF6XWQwXFVuvBi7oRs23cpMe4hKHQysC0NuK5vhFBJM9NNOsbDKVlPWQ828WyWiXdiiXTpsfRls+aGGAvWddKsJdN7cQTi+ugTUjcGE1LQzBEqsGG1NnAsr4Y/xYmVP0c6J+X4vA0rXozhQoiZurKutvb8HWnRaYe57Z0dezG81ogkI8e1hef+dKg7W7dVJFHgvdlyB2Has+sDELOnVVcPjktTXuWiW6unLQ8NtMubj+ysbMYq6I3H/hLLfHGAoZWfQ3WgF3GBbM9TWTuiQox4Kg1EHzahdxqE2NrrL0WEr0hh0G7N0p7oJCufIvTa3XszunTFokKcPgAZezHPHxke9JLmemGPmdhV02lTjyP7KxkWV/xlBUR+XYolZGCl787T7117h/06ArhnDsYk9rQYB5IhZPK7KTYf6fPW9uU16IfDhct0XvITSZejWOHjU/X3sbvVl/6RRP2XbuOh6nMxCxYBHfoXeHuEV0XGpxlV2n64fxbiw6q3qbLLZus6xayuoGHQvoeloxiCkdtD41a5j4fWV0akmdiV00ms3nr4uv9at0lJabmMfkfEQyjARGyu0H+Fpw2u2bXAeIyc6V0UnAfQ06Bibt+iUQlszjV42TjsyG9GWPXqYPEauNnSEPnDtseSxwYQNdJpk9UroeGNz1Z+CjvViZoRya8vW4UhTIxPjhfOt8Hrk1J4FnYEXuyI6nvPV5ly/jN0foRUeORo0NgrdOjIPTWNxG6r0TOi0Xuxp0WmVu/NiuReinT2jr7PJIM1nGxIN62cNRm27GHl8fvUydMYFs6dEx2WY216s7Jw2SvsaA+Px+lnDFPSsGU2EPQs6AH4G/n5rGpRlcpMAAAAASUVORK5CYII=', 'xxhdpi': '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', 'xxxhdpi': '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'}
for d, b64 in ICONS.items():
    w('app/src/main/res/mipmap-%s/ic_launcher.png' % d, base64.b64decode(b64), 'wb')
# adaptive icon (full-bleed, no white border): solid gradient background + logo foreground
ICON_FG = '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'
ICON_BG = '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'
w('app/src/main/res/drawable-nodpi/ic_launcher_fg.png', base64.b64decode(ICON_FG), 'wb')
w('app/src/main/res/drawable-nodpi/ic_launcher_bg.png', base64.b64decode(ICON_BG), 'wb')
for nm in ('ic_launcher', 'ic_launcher_round'):
    w('app/src/main/res/mipmap-anydpi-v26/%s.xml' % nm, '''<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@drawable/ic_launcher_bg"/>
    <foreground android:drawable="@drawable/ic_launcher_fg"/>
</adaptive-icon>
''')
for d2, b64r in ICONS.items():
    w('app/src/main/res/mipmap-%s/ic_launcher_round.png' % d2, base64.b64decode(b64r), 'wb')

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
