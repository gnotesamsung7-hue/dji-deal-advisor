package com.gabrielfpv.dealadvisor;

import android.Manifest;
import android.app.Activity;
import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.ContentValues;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.provider.MediaStore;
import android.webkit.JavascriptInterface;
import android.webkit.PermissionRequest;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

import androidx.webkit.WebViewAssetLoader;

import org.json.JSONObject;

import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;

/** Shows www/index.html in a WebView and gives it a small bridge: window.AndroidBridge. */
public class MainActivity extends Activity {
    private static final String HOST = "appassets.androidplatform.net";
    private static final String START_URL = "https://" + HOST + "/assets/index.html";
    private static final int FILE_REQUEST = 1001;
    private static final int CAMERA_REQUEST = 1002;
    private static final int NOTIFY_REQUEST = 1003;
    private static final String NOTIFY_PERMISSION = "android.permission.POST_NOTIFICATIONS";

    private WebView web;
    private ValueCallback<Uri[]> fileCallback;
    private PermissionRequest pendingCamera;
    private volatile String pendingShare = "";

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        web = new WebView(this);
        setContentView(web);

        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);          // localStorage keeps the ledger and deals
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(true);
        s.setMediaPlaybackRequiresUserGesture(false);  // live camera preview

        // Serve the bundled web app from a proper https address.
        final WebViewAssetLoader loader = new WebViewAssetLoader.Builder()
                .addPathHandler("/assets/", new WebViewAssetLoader.AssetsPathHandler(this))
                .build();

        web.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest req) {
                return loader.shouldInterceptRequest(req.getUrl());
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest req) {
                Uri u = req.getUrl();
                if (HOST.equals(u.getHost())) return false;
                openExternal(u.toString());        // FB / Carousell links open in their own app
                return true;
            }
        });

        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback,
                                             FileChooserParams params) {
                if (fileCallback != null) fileCallback.onReceiveValue(null);
                fileCallback = callback;
                boolean images = Arrays.asList(params.getAcceptTypes()).contains("image/*");
                Intent pick = new Intent(Intent.ACTION_GET_CONTENT);
                pick.addCategory(Intent.CATEGORY_OPENABLE);
                pick.setType(images ? "image/*" : "*/*");
                try {
                    startActivityForResult(Intent.createChooser(pick, "Choose a file"), FILE_REQUEST);
                } catch (Exception e) {
                    fileCallback = null;
                    return false;
                }
                return true;
            }

            /** The page asks for the camera (Camera button). Only our own page gets it. */
            @Override
            public void onPermissionRequest(PermissionRequest request) {
                boolean camera = Arrays.asList(request.getResources())
                        .contains(PermissionRequest.RESOURCE_VIDEO_CAPTURE);
                if (!camera || !HOST.equals(request.getOrigin().getHost())) {
                    request.deny();
                    return;
                }
                if (checkSelfPermission(Manifest.permission.CAMERA) == PackageManager.PERMISSION_GRANTED) {
                    request.grant(new String[]{PermissionRequest.RESOURCE_VIDEO_CAPTURE});
                } else {
                    if (pendingCamera != null) pendingCamera.deny();
                    pendingCamera = request;
                    requestPermissions(new String[]{Manifest.permission.CAMERA}, CAMERA_REQUEST);
                }
            }
        });

        web.addJavascriptInterface(new Bridge(), "AndroidBridge");
        pendingShare = sharedText(getIntent());
        web.loadUrl(START_URL);
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        if (requestCode == FILE_REQUEST && fileCallback != null) {
            fileCallback.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(resultCode, data));
            fileCallback = null;
            return;
        }
        super.onActivityResult(requestCode, resultCode, data);
    }

    @Override
    public void onRequestPermissionsResult(int requestCode, String[] permissions, int[] results) {
        if (requestCode == CAMERA_REQUEST && pendingCamera != null) {
            if (results.length > 0 && results[0] == PackageManager.PERMISSION_GRANTED) {
                pendingCamera.grant(new String[]{PermissionRequest.RESOURCE_VIDEO_CAPTURE});
            } else {
                pendingCamera.deny();
            }
            pendingCamera = null;
            return;
        }
        super.onRequestPermissionsResult(requestCode, permissions, results);
    }

    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        String text = sharedText(intent);
        if (!text.isEmpty()) {
            web.evaluateJavascript("window.onAndroidShare && window.onAndroidShare("
                    + JSONObject.quote(text) + ")", null);
        }
    }

    @Override
    public void onBackPressed() {
        // Back closes an open window in the app first; otherwise it leaves the app.
        web.evaluateJavascript(
                "(function(){var m=document.querySelectorAll('.modal.on');"
                        + "m.forEach(function(x){x.classList.remove('on')});return m.length>0})()",
                result -> { if (!"true".equals(result)) finish(); });
    }

    @Override
    protected void onPause() {
        web.onPause();
        super.onPause();
    }

    @Override
    protected void onResume() {
        super.onResume();
        web.onResume();
    }

    private static String sharedText(Intent intent) {
        if (intent != null && Intent.ACTION_SEND.equals(intent.getAction())) {
            String t = intent.getStringExtra(Intent.EXTRA_TEXT);
            return t == null ? "" : t;
        }
        return "";
    }

    private boolean canNotify() {
        return Build.VERSION.SDK_INT < 33 || checkSelfPermission(NOTIFY_PERMISSION) == PackageManager.PERMISSION_GRANTED;
    }

    private void showNotification(String title, String text) {
        if (!canNotify()) return;
        NotificationManager nm = getSystemService(NotificationManager.class);
        nm.createNotificationChannel(new NotificationChannel("alerts", "STRONG BUY alerts", NotificationManager.IMPORTANCE_HIGH));
        Intent open = new Intent(this, MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_SINGLE_TOP);
        PendingIntent pi = PendingIntent.getActivity(this, 0, open, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT);
        Notification n = new Notification.Builder(this, "alerts")
                .setSmallIcon(android.R.drawable.ic_dialog_info)
                .setContentTitle(title).setContentText(text)
                .setAutoCancel(true).setContentIntent(pi).build();
        nm.notify((int) (System.currentTimeMillis() & 0x0fffffff), n);
    }

    private void openExternal(String url) {
        Uri u = Uri.parse(url);
        String scheme = u.getScheme();
        if (!"https".equals(scheme) && !"http".equals(scheme)) return;
        try {
            startActivity(new Intent(Intent.ACTION_VIEW, u));
        } catch (Exception e) {
            Toast.makeText(this, "No app can open this link.", Toast.LENGTH_SHORT).show();
        }
    }

    /** Methods the web page can call as window.AndroidBridge.xxx(). */
    private class Bridge {
        @JavascriptInterface
        public String getSharedText() {
            String t = pendingShare;
            pendingShare = "";
            return t;
        }

        /** Shows a phone notification (used for STRONG BUY alerts). */
        @JavascriptInterface
        public void notify(String title, String text) {
            runOnUiThread(() -> showNotification(title == null ? "" : title, text == null ? "" : text));
        }

        /** Asks once for permission to show notifications (Android 13 and newer). */
        @JavascriptInterface
        public void askNotify() {
            runOnUiThread(() -> { if (!canNotify()) requestPermissions(new String[]{NOTIFY_PERMISSION}, NOTIFY_REQUEST); });
        }

        @JavascriptInterface
        public void openUrl(String url) {
            runOnUiThread(() -> openExternal(url));
        }

        /** Opens a 3D model (.glb on https) in Google's Scene Viewer, starting in AR. Needs Google Play Services for AR. */
        @JavascriptInterface
        public void openAR(String fileUrl, String title) {
            runOnUiThread(() -> {
                if (fileUrl == null || !fileUrl.startsWith("https://")) return;
                Uri.Builder u = Uri.parse("https://arvr.google.com/scene-viewer/1.0").buildUpon()
                        .appendQueryParameter("file", fileUrl).appendQueryParameter("title", title == null ? "" : title);
                Intent viaGoogle = new Intent(Intent.ACTION_VIEW, u.build().buildUpon().appendQueryParameter("mode", "ar_preferred").build());
                viaGoogle.setPackage("com.google.android.googlequicksearchbox");
                Intent viaArCore = new Intent(Intent.ACTION_VIEW, u.build().buildUpon().appendQueryParameter("mode", "ar_only").build());
                viaArCore.setPackage("com.google.ar.core");
                try { startActivity(viaGoogle); }
                catch (android.content.ActivityNotFoundException e1) {
                    try { startActivity(viaArCore); }
                    catch (android.content.ActivityNotFoundException e2) {
                        Toast.makeText(MainActivity.this, "AR needs the Google app or Google Play Services for AR.", Toast.LENGTH_LONG).show();
                    }
                }
            });
        }

        /** Saves a backup or ledger export to Downloads/GabrielFPV. */
        @JavascriptInterface
        public String saveFile(String name, String content) {
            String safe = new File(name == null ? "" : name).getName();
            boolean csv = safe.endsWith(".csv");
            if (!csv && !safe.endsWith(".json")) return "Save failed: only .json or .csv files.";
            byte[] bytes = (content == null ? "" : content).getBytes(StandardCharsets.UTF_8);
            try {
                if (Build.VERSION.SDK_INT >= 29) {
                    ContentValues v = new ContentValues();
                    v.put(MediaStore.Downloads.DISPLAY_NAME, safe);
                    v.put(MediaStore.Downloads.MIME_TYPE, csv ? "text/csv" : "application/json");
                    v.put(MediaStore.Downloads.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS + "/GabrielFPV");
                    Uri uri = getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, v);
                    if (uri == null) return "Save failed: storage not available.";
                    try (OutputStream out = getContentResolver().openOutputStream(uri)) {
                        out.write(bytes);
                    }
                    return "Saved " + safe + " to Downloads/GabrielFPV";
                }
                File dir = new File(getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS), "GabrielFPV");
                if (!dir.exists() && !dir.mkdirs()) return "Save failed: cannot make folder.";
                File f = new File(dir, safe);
                try (OutputStream out = new FileOutputStream(f)) {
                    out.write(bytes);
                }
                return "Saved " + f.getAbsolutePath();
            } catch (Exception e) {
                return "Save failed: " + e.getMessage();
            }
        }
    }
}
