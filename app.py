import streamlit as st
import asyncio
import edge_tts

# إعدادات ظهور الموقع في جوجل (SEO)
st.set_page_config(page_title="محول النص إلى صوت احترافي مجاني", page_icon="🎙️")

st.title("🎙️ تحويل النص إلى صوت ذكاء اصطناعي")
st.write("احصل على أصوات واقعية تشبه ElevenLabs مجاناً")

text = st.text_area("أدخل النص المراد تحويله:")
if st.button("توليد الصوت"):
    if text:
        async def make_voice():
            # سنستخدم صوت 'Hamed' لأنه الأكثر فخامة في العربية
            communicate = edge_tts.Communicate(text, "ar-SA-HamedNeural")
            await communicate.save("output.mp3")
        
        asyncio.run(make_voice())
        st.audio("output.mp3")
        st.success("تم صنع الصوت بنجاح!")
    else:
        st.warning("يرجى كتابة نص أولاً")
