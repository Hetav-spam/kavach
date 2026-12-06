package com.vaqard.app;

import android.os.Bundle;
import android.view.WindowManager;
import androidx.activity.EdgeToEdge;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        // Screenshot protection: FLAG_SECURE makes Android refuse screenshots and screen recordings of this window
        // (they come out black), hides it in the recent-apps preview and blocks casting it to non-secure displays.
        // Set before the window gets content and never cleared, so no web code can turn it off.
        getWindow().setFlags(WindowManager.LayoutParams.FLAG_SECURE, WindowManager.LayoutParams.FLAG_SECURE);
        super.onCreate(savedInstanceState);
        EdgeToEdge.enable(this);
    }
}
