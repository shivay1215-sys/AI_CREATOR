[app]

# ऐप का नाम और पैकेज पहचान
title = AI_CREATOR
package.name = aicreator
package.domain = org.aicreator

# मुख्य सोर्स फ़ोल्डर और शामिल की जाने वाली फ़ाइलें
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json,txt

# ऐप वर्ज़न
version = 0.1.0

# ज़रूरी Python पैकेज (शुरुआती हल्का सेट)
requirements = python3,kivy,feedparser,urllib3,certifi,charset-normalizer,idna

# ओरिएंटेशन (9:16 Shorts ऐप के लिए Portrait)
orientation = portrait

# फुलस्क्रीन बंद रखें ताकि स्टेटस बार दिखे
fullscreen = 0

# इंटरनेट अनुमति (RSS/News ट्रेंड्स के लिए)
android.permissions = INTERNET,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE

# Android API स्तर
android.api = 34
android.minapi = 21
android.archs = arm64-v8a

[buildozer]

# लॉग स्तर
log_level = 2

# रनटाइम पर root/रिपॉज़िटरी में रन करने की अनुमति
warn_on_root = 1
