package com.wordlock.app;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

/**
 * 静态注册的亮屏/开机接收器（兜底）。
 * 无障碍服务内还注册了动态接收器；两者都通过 Kiosk 的冷却合并，不会重复拉起。
 */
public class ScreenOnReceiver extends BroadcastReceiver {
    @Override
    public void onReceive(Context context, Intent intent) {
        String a = intent == null ? null : intent.getAction();
        if (Intent.ACTION_SCREEN_ON.equals(a)
                || Intent.ACTION_USER_PRESENT.equals(a)
                || Intent.ACTION_BOOT_COMPLETED.equals(a)
                || "android.intent.action.QUICKBOOT_POWERON".equals(a)) {
            if (!Kiosk.isAllowed(context)) Kiosk.pull(context, true);
        }
    }
}
