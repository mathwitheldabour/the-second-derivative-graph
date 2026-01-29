import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import random

# إعدادات الصفحة
st.set_page_config(layout="wide", page_title="Calculus Quiz: Concavity & Inflection")

# --- دوال الرسم والتوليد ---

def plot_clean_graph(x, y, func_label):
    """
    يرسم دالة بأسلوب نظيف جداً (بدون تسميات للنقاط)، مع شبكة واضحة للقراءة.
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    
    # رسم المنحنى
    ax.plot(x, y, color='#2980b9', linewidth=3, label=func_label)
    
    # تنسيق المحاور لتكون في المنتصف (Centred Spines)
    ax.spines['left'].set_position('zero')
    ax.spines['bottom'].set_position('zero')
    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')
    
    # إضافة أسهم نهايات المحاور
    ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False)
    ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False)
    
    # إعداد الشبكة (Grid) لتسهيل القراءة بدلاً من كتابة الأرقام
    ax.grid(True, which='both', linestyle='--', linewidth=0.5, alpha=0.7)
    
    # تحديد التدرج (Ticks) ليكون كل 0.5 أو 1 لسهولة القراءة
    # نضبط المحاور لتظهر الأرقام الصحيحة بوضوح
    ax.xaxis.set_major_locator(plt.MultipleLocator(1))
    ax.yaxis.set_major_locator(plt.MultipleLocator(1))
    
    # تسمية المحاور
    ax.set_xlabel('$x$', loc='right', fontsize=14)
    ax.set_ylabel('$y$', loc='top', rotation=0, fontsize=14)
    
    # تسمية الدالة بعيداً عن التقاطعات
    # نضع التسمية في ركن واضح
    ax.text(x[-20], y.max()*0.8, f"${func_label}$", fontsize=16, color='#2980b9', fontweight='bold')
    
    return fig

def generate_smart_question():
    """
    يولد سؤالاً بحيث تكون الإجابات (نقاط الانقلاب) أرقاماً "نظيفة" (أنصاف أو أعداد صحيحة)
    قابلة للقراءة من الرسم دون الحاجة لكتابتها.
    """
    q_type = random.choice(['f_prime', 'f_double_prime'])
    
    if q_type == 'f_prime':
        # نريد السؤال عن نقاط الانقلاب لـ f من رسم f'
        # نقاط الانقلاب هي القمم والقيعان لـ f'
        # لضمان سهولة القراءة، نختار مواقع القمم (x) مسبقاً لتكون أرقاماً نظيفة
        # مثلاً: -1 و 2
        peak1 = random.choice(np.arange(-2, 0, 0.5)) # قمة في السالب
        peak2 = random.choice(np.arange(0.5, 2.5, 0.5)) # قمة في الموجب
        
        # لبناء دالة كثيرة حدود لها قمم عند peak1 و peak2
        # f'(x) هي تكامل لـ (x - peak1)(x - peak2) مضروباً في ثابت
        # f''(x) = k * (x - peak1) * (x - peak2)
        # f'(x) = k * integral ...
        
        # نحسب المعاملات لإنشاء الـ y
        x = np.linspace(-3.5, 3.5, 400)
        
        # نقوم بإنشاء الدالة مباشرة بحيث تكون مشتقتها صفر عند peak1 و peak2
        # الدالة المكعبة: a*x^3 + b*x^2 + c*x + d
        # مشتقتها: 3ax^2 + 2bx + c
        # الجذور للمشتقة هما peak1 و peak2.
        # المعادلة: k * (x - peak1) * (x - peak2) = k(x^2 - (p1+p2)x + p1p2)
        # بالمقارنة: 3a=k, 2b = -k(p1+p2), c = k(p1p2)
        k = -1 if random.random() > 0.5 else 1 # تحديد الاتجاه
        # نكامل عددياً أو نستخدم الصيغة
        def f_prime_func(val):
            # التكامل لـ k(x-p1)(x-p2) هو:
            # k * ( (x^3)/3 - (p1+p2)x^2/2 + p1*p2*x )
            term1 = (val**3) / 3
            term2 = (peak1 + peak2) * (val**2) / 2
            term3 = peak1 * peak2 * val
            return k * (term1 - term2 + term3)

        y = f_prime_func(x)
        
        # الإجابة الصحيحة (القمم والقيعان لـ f')
        correct_x = sorted([peak1, peak2])
        label = "y = f'(x)"
        question_text_ar = "حدد الإحداثيات السينية لنقاط الانقلاب للدالة $f$."
        question_text_en = "Determine the x-coordinates of the inflection points of $f$."
        
        # تنسيق الإجابة
        ans_str = f"$x = {correct_x[0]}, x = {correct_x[1]}$"
        
        # خيارات خاطئة (مضللة)
        # 1. عكس الإشارات
        w1 = f"$x = {-correct_x[0]}, x = {-correct_x[1]}$"
        # 2. أصفار الدالة (تقريبي) - يتطلب حل المعادلة التكعيبية، سنضع قيماً قريبة ومضللة
        w2 = f"$x = {correct_x[0]-0.5}, x = {correct_x[1]+0.5}$"
        # 3. فترة
        w3 = f"$({correct_x[0]}, {correct_x[1]})$"

    else: # f_double_prime
        # السؤال عن فترات التقعر من رسم f''
        # نقاط الانقلاب هي أصفار f'' (التقاطع مع محور x)
        # نختار الجذور لتكون أرقاماً نظيفة
        root1 = random.choice([-2, -1.5, -1])
        root2 = random.choice([1, 1.5, 2])
        
        # الدالة تربيعية: a(x-r1)(x-r2)
        a = random.choice([0.5, -0.5]) # فتحة للأعلى أو للأسفل
        def f_double_func(val):
            return a * (val - root1) * (val - root2)
        
        x = np.linspace(-3.5, 3.5, 400)
        y = f_double_func(x)
        
        # تحديد المطلوب (تقعر لأعلى أو لأسفل عشوائياً)
        ask_concave_up = random.choice([True, False])
        
        label = "y = f''(x)"
        if ask_concave_up:
            question_text_ar = "حدد الفترات التي تكون فيها الدالة $f$ مقعرة لأعلى (Concave Up)."
            question_text_en = "Determine the intervals where $f$ is Concave Up."
            # التقعر لأعلى يعني f'' > 0
            # إذا كان a موجب (الفتحة لأعلى)، الموجب هو الأطراف
            if a > 0:
                ans_str = f"$(-\\infty, {root1}) \\cup ({root2}, \\infty)$"
                w_inverse = f"$({root1}, {root2})$" # الخطأ الشائع
            else:
                ans_str = f"$({root1}, {root2})$"
                w_inverse = f"$(-\\infty, {root1}) \\cup ({root2}, \\infty)$"
        else:
            question_text_ar = "حدد الفترات التي تكون فيها الدالة $f$ مقعرة لأسفل (Concave Down)."
            question_text_en = "Determine the intervals where $f$ is Concave Down."
             # التقعر لأسفل يعني f'' < 0
            if a > 0:
                ans_str = f"$({root1}, {root2})$"
                w_inverse = f"$(-\\infty, {root1}) \\cup ({root2}, \\infty)$"
            else:
                ans_str = f"$(-\\infty, {root1}) \\cup ({root2}, \\infty)$"
                w_inverse = f"$({root1}, {root2})$"
                
        # خيارات خاطئة إضافية
        w2 = f"$(-\\infty, {root1})$"
        w3 = f"$({root2}, \\infty)$"

        # تجميع الخيارات
        # الخيار المعكوس (w_inverse) هو أهم مشتت
        
    return x, y, label, question_text_ar, question_text_en, ans_str, [w1 if 'w1' in locals() else w_inverse, w2, w3]

# --- واجهة المستخدم ---

st.markdown("""
<style>
    .question-container {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        border-right: 5px solid #2980b9;
        margin-bottom: 20px;
    }
    .rtl-text {
        direction: rtl;
        text-align: right;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        font-size: 18px;
        margin-bottom: 10px;
    }
    .ltr-text {
        direction: ltr;
        text-align: left;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        font-size: 18px;
        margin-bottom: 10px;
        color: #333;
    }
    .stRadio label {
        font-size: 16px !important;
        font-family: 'Consolas', 'Courier New', monospace !important;
    }
</style>
""", unsafe_allow_html=True)

st.title(" Interactive Calculus Quiz (Mr. Ibrahim Eldabour)")

if 'quiz_data' not in st.session_state:
    st.session_state['quiz_data'] = generate_smart_question()

# زر التوليد
if st.button("Generate New Question / سؤال جديد"):
    st.session_state['quiz_data'] = generate_smart_question()
    st.rerun()

# استرجاع البيانات
x, y, label, q_ar, q_en, correct_ans, wrongs = st.session_state['quiz_data']

# عرض السؤال
col_text, col_graph = st.columns([1, 1.2])

with col_text:
    st.markdown('<div class="question-container">', unsafe_allow_html=True)
    
    # النص الإنجليزي
    st.markdown(f"""
    <div class="ltr-text">
    <b>Question:</b><br>
    Use the graph of {label} in the accompanying figure.<br>
    {q_en}
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # النص العربي
    st.markdown(f"""
    <div class="rtl-text">
    <b>السؤال:</b><br>
    استخدم الرسم البياني للدالة {label} في الشكل المقابل.<br>
    {q_ar}
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # الخيارات
    options = [correct_ans] + wrongs
    random.shuffle(options)
    
    st.subheader("Choose the correct answer / اختر الإجابة:")
    selected = st.radio("", options, index=None)
    
    if st.button("Check / تحقق"):
        if selected == correct_ans:
            st.success("✅ Correct! إجابة ممتازة")
            st.balloons()
        elif selected:
            st.error("❌ Incorrect. حاول مرة أخرى وتأكد من قراءة المحاور جيداً.")
        else:
            st.warning("Please select an answer.")

with col_graph:
    # رسم الشكل النظيف
    fig = plot_clean_graph(x, y, label)
    st.pyplot(fig)