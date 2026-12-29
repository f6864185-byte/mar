# @KiraDevX
# @zox_z7
# @YO4RU

import random

# @KiraDevX | @zox_z7 | @YO4RU
def get_random_color():
    # @KiraDevX | @zox_z7 | @YO4RU
    colors = ["[FF2E63]","[08D9D6]","[F9ED69]","[6A2C70]","[00B8A9]","[F6416C]","[FFDE7D]","[3EC1D3]","[FF9A00]","[7C4DFF]","[00E676]","[FF4081]","[40C4FF]","[FFEA00]","[B388FF]","[69F0AE]"]
    return random.choice(colors)

# @KiraDevX | @zox_z7 | @YO4RU
def welcome_message():
    # @KiraDevX | @zox_z7 | @YO4RU
    return f"""
[b][c]{get_random_color()} SK7 BoT

[b][c]{get_random_color()} سريع - قوي - سهل الاستخدام

[b][c]{get_random_color()} أرسل لرؤية قائمة الأوامر:

[b][c][FFFFFF]/help

[b][c]{get_random_color()} شكراً لاستخدامك SK7 BoT
"""

# @KiraDevX | @zox_z7 | @YO4RU
def admin_message():
    # @KiraDevX | @zox_z7 | @YO4RU
    return f"""
[b][c][FF4081] ✦ SK7 BoT | خدماتنا ✦

[b][c][FFFFFF] نوفر بوتات جلوري وصديق وكلان وبوتات مخصصة حسب طلبك.

[b][c]{get_random_color()} للشراء والاستفسار تواصل معنا:

[b][c][FFFFFF] Instagram: sk7_py
[b][c][FFFFFF] Telegram: @qk_7x

[b][c][08D9D6] شكراً لثقتكم بـ SK7 BoT ✦
"""

# @KiraDevX | @zox_z7 | @YO4RU
def help_messages():
    # @KiraDevX | @zox_z7 | @YO4RU
    msg1 = f"""
[b][c]{get_random_color()} تحويل سكواد

[b][c][FFFFFF] --> /5 , /6

[b][c]{get_random_color()} - وضع لاعب في سبام

[b][c][FFFFFF] --> /spm <uid>

[b][c]{get_random_color()} - ايقاف سبام على لاعب

[b][c][FFFFFF] --> /stp <uid>

[b][c]{get_random_color()} - دخول لبوت للسكواد

[b][c][FFFFFF] --> /join <teamcode>

[b][c]{get_random_color()} - ارسال اشباح للفريق

[b][c][FFFFFF] --> /ghost <teamcode> <name>

[b][c]{get_random_color()} ✦ خدمات وطلبات البوتات

[b][c][FFFFFF] --> /admin
"""
    msg2 = f"""
[b][c]{get_random_color()} سبام ميساج في سكواد

[b][c][FFFFFF] --> /msg <teamcode> <name>

[b][c]{get_random_color()} - تدمير سكواد 

[b][c][FFFFFF] --> /lag <teamcode>

[b][c]{get_random_color()} - جلب معلومات لاعب 

[b][c][FFFFFF] --> /info <uid>

[b][c]{get_random_color()} - فحص باند 

[b][c][FFFFFF] --> /check <uid>

[b][c]{get_random_color()} - جلب بايو لاعب

[b][c][FFFFFF] --> /bio <uid>

[b][c]{get_random_color()} - خروج بوت من سكواد

[b][c][FFFFFF] --> /leave

[b][c]{get_random_color()} - تشغيل موسيقى في السكواد

[b][c][FFFFFF] --> /song <Team Code> <اسم الأغنية>

[b][c]{get_random_color()} - إيقاف الموسيقى والخروج من السكواد

[b][c][FFFFFF] --> /stop

[b][c]{get_random_color()} - ترقيص لاعبين داخل السكواد (حتى 4 لاعبين)

[b][c][FFFFFF] --> /dance <Team Code> <Dance ID> <UID1> [UID2] [UID3] [UID4]

[b][c][FFFFFF] استخدم رقم رقصة من 1 إلى 36 أو ID مباشر مثل 909000001

[b][c][FFFFFF] مثال: /dance 123456 909000001 12345678 23456789 34567890
"""

    return msg1, msg2

# @KiraDevX | @zox_z7 | @YO4RU
