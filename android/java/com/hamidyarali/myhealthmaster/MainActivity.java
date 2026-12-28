package com.hamidyarali.myhealthmaster;

import android.app.Activity;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;

import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Map;

/** Single-Activity WebView shell. Serves assets/www from https://appassets.androidplatform.net/ (no network). */
public class MainActivity extends Activity {
    private static final String HOST = "appassets.androidplatform.net";
    private WebView web;

    @Override
    protected void onCreate(Bundle b) {
        super.onCreate(b);
        try { // notch / cutout support (API 28+), set reflectively so we can compile against an older android.jar
            WindowManager.LayoutParams lp = getWindow().getAttributes();
            lp.getClass().getField("layoutInDisplayCutoutMode").setInt(lp, 1);
            getWindow().setAttributes(lp);
        } catch (Throwable ignored) { }
        web = new WebView(this);
        web.setBackgroundColor(Color.parseColor("#F5F8FE"));
        setContentView(web);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setSupportZoom(false);
        s.setBuiltInZoomControls(false);
        s.setCacheMode(WebSettings.LOAD_NO_CACHE);
        web.addJavascriptInterface(new Bridge(), "MHMNative");
        web.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
                return serve(r.getUrl());
            }
            // API 24+ overload (minSdk is 24); no @Override because the compile-time android.jar is API 23
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                return !HOST.equals(r.getUrl().getHost()); // never navigate away from the bundled app
            }
        });
        web.loadUrl("https://" + HOST + "/index.html");
    }

    /** Only entry point JavaScript has into the app: status/navigation bar colours. */
    private class Bridge {
        @JavascriptInterface
        public void setDark(final boolean dark) {
            runOnUiThread(new Runnable() {
                public void run() {
                    int c = dark ? Color.parseColor("#0B1220") : Color.parseColor("#F5F8FE");
                    getWindow().setStatusBarColor(c);
                    getWindow().setNavigationBarColor(dark ? Color.parseColor("#121D2E") : Color.WHITE);
                    View d = getWindow().getDecorView();
                    int f = d.getSystemUiVisibility();
                    int light = View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR;
                    if (Build.VERSION.SDK_INT >= 26) light |= 0x00000010; // SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR
                    d.setSystemUiVisibility(dark ? (f & ~light) : (f | light));
                }
            });
        }
    }

    private WebResourceResponse serve(Uri uri) {
        if (!HOST.equals(uri.getHost())) return reply(403, "Forbidden", "text/plain", new byte[0]);
        String path = uri.getPath();
        if (path == null || path.equals("/") || path.length() == 0) path = "/index.html";
        if (path.contains("..")) return reply(403, "Forbidden", "text/plain", new byte[0]);
        try {
            InputStream in = getAssets().open("www" + path);
            return new WebResourceResponse(mime(path), "utf-8", 200, "OK", headers(), in);
        } catch (IOException e) {
            return reply(404, "Not Found", "text/plain", "Not found".getBytes());
        }
    }

    private WebResourceResponse reply(int code, String reason, String mime, byte[] body) {
        return new WebResourceResponse(mime, "utf-8", code, reason, headers(), new ByteArrayInputStream(body));
    }

    private Map<String, String> headers() {
        Map<String, String> h = new HashMap<String, String>();
        h.put("Cache-Control", "no-cache");
        return h;
    }

    private static String mime(String p) {
        p = p.toLowerCase();
        if (p.endsWith(".html")) return "text/html";
        if (p.endsWith(".js")) return "application/javascript";
        if (p.endsWith(".css")) return "text/css";
        if (p.endsWith(".woff2")) return "font/woff2";
        if (p.endsWith(".svg")) return "image/svg+xml";
        if (p.endsWith(".png")) return "image/png";
        if (p.endsWith(".json")) return "application/json";
        return "text/plain";
    }

    @Override
    public void onBackPressed() {
        web.evaluateJavascript("(window.__ic&&window.__ic.back)?window.__ic.back():'exit'", new ValueCallback<String>() {
            public void onReceiveValue(String v) {
                if (v == null || v.contains("exit")) MainActivity.super.onBackPressed();
            }
        });
    }

    @Override
    protected void onPause() {
        web.evaluateJavascript("window.__ic&&window.__ic.save&&window.__ic.save()", null);
        web.onPause();
        super.onPause();
    }

    @Override
    protected void onResume() { super.onResume(); web.onResume(); }

    @Override
    protected void onDestroy() { if (web != null) web.destroy(); super.onDestroy(); }
}
