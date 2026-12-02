import streamlit as st
import time

# 1. สร้างหัวข้อและคำอธิบายบนหน้าเว็บ
st.title("🧠 AI วิเคราะห์ความเครียดแฝงจากการพิมพ์")
st.write("ลองพิมพ์เล่าเรื่องราวในวันนี้ของคุณสั้นๆ ระบบจะจับจังหวะเวลาและวิเคราะห์ข้อความ")

# 2. เก็บเวลาเริ่มต้นตอนเปิดหน้าเว็บ
if 'start_time' not in st.session_state:
    st.session_state.start_time = time.time()

# 3. สร้างกล่องรับข้อความ
user_text = st.text_area("พิมพ์ความรู้สึกของคุณที่นี่...", height=150)

# 4. สร้างปุ่มกดเพื่อส่งข้อมูลให้ AI วิเคราะห์
if st.button("วิเคราะห์ผลด้วย AI"):
    if user_text:
        # คำนวณเวลาที่ใช้พิมพ์และความเร็ว (ตัวอักษรต่อวินาที)
        time_taken = round(time.time() - st.session_state.start_time, 2)
        typing_speed = round(len(user_text) / time_taken, 2)
        
        # แสดงผลลัพธ์เป็นตัวเลขและแถบกราฟสวยๆ
        st.success("วิเคราะห์ข้อมูลสำเร็จ!")
        st.metric(label="ความเร็วในการพิมพ์ของคุณ", value=f"{typing_speed} ตัวอักษร/วินาที")
        
        # จำลองการให้คะแนนความเสี่ยงจาก AI
        stress_score = 35  # (ในของจริง ตรงนี้จะเป็นค่าที่โมเดล AI คำนวณออกมา)
        st.write("ระดับความเครียดแฝงที่ AI ประเมินได้:")
        st.progress(stress_score)
        
        # รีเซ็ตเวลาสำหรับการทดสอบครั้งถัดไป
        st.session_state.start_time = time.time()
    else:
        st.warning("กรุณาพิมพ์ข้อความก่อนกดวิเคราะห์ครับ")
