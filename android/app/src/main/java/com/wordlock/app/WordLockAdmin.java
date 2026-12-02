package com.wordlock.app;

import android.app.admin.DeviceAdminReceiver;

/** 设备所有者接收器：使应用可调用 startLockTask() 进入 kiosk 锁定 */
public class WordLockAdmin extends DeviceAdminReceiver {
}
