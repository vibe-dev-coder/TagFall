"""Run after `npx cap add android`: permissions, landscape, fullscreen, icons, version."""
import glob, os, re, shutil

def edit(path, old, new):
    text = open(path).read()
    if old not in text:
        raise SystemExit(f"Could not find {old!r} in {path}")
    open(path, "w").write(text.replace(old, new, 1))

main = "android/app/src/main"
manifest = f"{main}/AndroidManifest.xml"
edit(manifest, "<application", '''<uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.VIBRATE" />
    <uses-feature android:name="android.hardware.camera" android:required="true" />

    <application''')
edit(manifest, "<activity", '<activity\n            android:screenOrientation="sensorLandscape"')

activity = glob.glob(f"{main}/java/**/MainActivity.java", recursive=True)[0]
package = re.search(r"package [\w.]+;", open(activity).read()).group(0)
open(activity, "w").write(package + '''

import android.view.WindowManager;
import androidx.core.view.WindowCompat;
import androidx.core.view.WindowInsetsCompat;
import androidx.core.view.WindowInsetsControllerCompat;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (!hasFocus) return;
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        WindowInsetsControllerCompat bars = WindowCompat.getInsetsController(getWindow(), getWindow().getDecorView());
        bars.setSystemBarsBehavior(WindowInsetsControllerCompat.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
        bars.hide(WindowInsetsCompat.Type.systemBars());
    }
}
''')

shutil.copytree("resources/res", f"{main}/res", dirs_exist_ok=True)
for splash in glob.glob(f"{main}/res/drawable*/splash.png"):
    shutil.copy("resources/splash.png", splash)

build = "android/app/build.gradle"
number = os.environ.get("GITHUB_RUN_NUMBER", "1")
edit(build, "versionCode 1", f"versionCode {number}")
print("Android project ready")
