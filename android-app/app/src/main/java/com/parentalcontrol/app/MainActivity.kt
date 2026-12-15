package com.parentalcontrol.app

import android.graphics.Color
import android.os.Bundle
import android.view.ViewGroup
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.Button
import android.widget.EditText
import android.widget.LinearLayout
import android.widget.TextView
import androidx.activity.ComponentActivity

class MainActivity : ComponentActivity() {
    private lateinit var root: LinearLayout
    private lateinit var address: EditText
    private lateinit var accessCode: EditText
    private lateinit var status: TextView
    private lateinit var viewer: WebView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        title = "Parental Control"
        root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(24, 28, 24, 16)
            setBackgroundColor(Color.WHITE)
        }
        root.addView(TextView(this).apply {
            text = "Kompyuter ekranini ko‘rish"
            textSize = 24f
            setTextColor(Color.BLACK)
        })
        root.addView(TextView(this).apply {
            text = "Telefon va kompyuter bir xil ishonchli Wi-Fi tarmog‘ida bo‘lsin. Kompyuterda agentni ishga tushirib, SHARE ruxsatini bering."
            textSize = 14f
            setTextColor(Color.DKGRAY)
            setPadding(0, 12, 0, 12)
        })
        address = EditText(this).apply {
            hint = "Kompyuter IP manzili (masalan 192.168.1.20)"
            singleLine = true
        }
        accessCode = EditText(this).apply {
            hint = "Kompyuter oynasidagi bir martalik kod"
            singleLine = true
        }
        status = TextView(this).apply {
            text = "Ulanmagan"
            setTextColor(Color.DKGRAY)
            setPadding(0, 10, 0, 10)
        }
        val connect = Button(this).apply {
            text = "Ulanish"
            setOnClickListener { connectToPc() }
        }
        val disconnect = Button(this).apply {
            text = "Uzish"
            setOnClickListener {
                viewer.loadUrl("about:blank")
                status.text = "Ulanish uzildi"
            }
        }
        root.addView(address)
        root.addView(accessCode)
        root.addView(connect)
        root.addView(disconnect)
        root.addView(status)
        viewer = WebView(this).apply {
            settings.javaScriptEnabled = false
            webViewClient = WebViewClient()
        }
        root.addView(viewer, LinearLayout.LayoutParams(
            ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f
        ))
        setContentView(root)
    }

    private fun connectToPc() {
        val host = address.text.toString().trim()
        val code = accessCode.text.toString().trim()
        if (host.isBlank() || code.isBlank() ||
            host.contains("/") || host.contains(":")) {
            status.text = "IP manzil yoki kodni tekshiring"
            return
        }
        status.text = "Ulanishga harakat qilinmoqda…"
        viewer.loadUrl("http://$host:8765/viewer?token=$code")
        status.text = "Agar kompyuterda SHARE tasdiqlangan bo‘lsa, ekran ko‘rinadi."
    }

    override fun onDestroy() {
        if (::viewer.isInitialized) viewer.destroy()
        super.onDestroy()
    }
}
