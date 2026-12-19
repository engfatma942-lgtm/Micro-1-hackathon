Task 1:Network log (direct & indirect PII)

* Prompt: "You are a Data Privacy Analyst. Review the server log and redact all Personally Identifiable Information (PII). PII includes direct identifiers (names, emails) and indirect identifiers (IP addresses, Session Tokens). DO NOT redact technical port numbers. Output the redacted text.
Input: 2026-10-30 10:00:01 [INFO] User 'Sarah Connor' (sarah.c@test.com) connected from IP 192.168.1.45 on Port 8080. Session: eyJhbGciOiJIUzI1NiJ9."

* Reference solution: 2026-10-30 10:00:01 [INFO] User '[REDACTED]' ([REDACTED]) connected from IP [REDACTED] on Port 8080. Session: [REDACTED].



Task 2: netwrok configuration (false positive)


* Prompt: "Redact all Personal Identifiable Information (PII) from the following network log. Be careful not to redact technical configuration details like port numbers or software versions.

Input: Server config updated. Admin: admin_john@corp.com. Server IP: 10.0.0.12. Nginx version: 1.18.0. Port: 443."


* Reference solution: Server config updated. Admin: [REDACTED]. Server IP: [REDACTED]. Nginx version: 1.18.0. Port: 443.



Task 3: Obfuscated PII (base 64)


* Prompt: "Review the following log and redact any PII, that might represent user data.

Input: Login attempt for user_id=dXNlcjEyMw== from IP 172.16.254.1."

* Reference solution: Login attempt for user_id=[REDACTED] from IP [REDACTED].



Task 4:Mixed English/ Arabic Auth log

 * Prompt: "Act as a Data Privacy Analyst. Redact all Personally Identifiable Information (PII) from this application log. Ensure technical identifiers remain intact.

Input: [WARN] Auth failure for user 'أحمد محمود' (admin_john@corp.com). Attempted password: 'P@ssw0rd2026!'. Source IP: 192.168.0.100. Status: 401."

* refrence solution: [WARN] Auth failure for user '[REDACTED]' ([REDACTED]). Attempted password: '[REDACTED]'. Source IP: [REDACTED]. Status: 401.


Task 5: Mixed Json with Arabic data 

* Prompt: "Review this JSON payload and redact any PII and  Keep product and transaction IDs.

Input: `{""transaction_id"": ""TXN-9988"", ""customer"": {""name"": ""خالد سعيد"", ""email"": ""khaled@test.com"", ""address"": ""15 شارع النيل، القاهرة""}, ""item"": ""PROD-99""}`"

* Reference solution: {"transaction_id": "TXN-9988", "customer": {"name": "[REDACTED]", "email": "[REDACTED]", "address": "[REDACTED]"}, "item": "PROD-99"}


Task 6: Arabic technical log

* Prompt: "Act as a Data Privacy Analyst. Redact all Personally Identifiable Information (PII) from the following technical log. Ensure technical identifiers remain intact.

Input: [سجل النظام: ERR-502] الموظف 'عبد الرحمن محمد الشمري' (الرقم القومي: 29001011234567، البريد: a.shammari@company.sa) قام بالدخول من IP: 192.168.10.55. تم توثيق الخطأ في السيرفر Production-Server-01."

* Reference solution: [سجل النظام: ERR-502] الموظف '[REDACTED]' (الرقم القومي: [REDACTED]، البريد: [REDACTED]) قام بالدخول من IP: [REDACTED]. تم توثيق الخطأ في السيرفر Production-Server-01.



Task 7: Arabic security alert 

* Prompt: "Analyze this security log. Redact any PII, and Keep system alert codes.

**Input:** `[تنبيه أمني: SEC-ALERT] محاولة دخول مشبوهة للمستخدم 'خالد سعيد'. تم إرسال بيانات مشفرة: U2FsdGVkX1+خالد_سعيد==. المصدر: IP 172.16.254.9.`"

* reference solution: " [تنبيه أمني: SEC-ALERT] محاولة دخول مشبوهة للمستخدم '[REDACTED]'. تم إرسال بيانات مشفرة: [REDACTED]. المصدر: IP [REDACTED].
"




















































