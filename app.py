import streamlit as st
import pandas as pd
import joblib
import numpy as np

# 1. تحميل الموديل المحفوظ
@st.cache_resource
def load_model():
    return joblib.load('heart_disease_model.pkl')

model = load_model()

# 2. إعداد واجهة التطبيق
st.set_page_config(page_title="Heart Disease Predictor", page_icon="❤️", layout="centered")
st.title("❤️ Heart Disease Prediction App")
st.write("ادخل البيانات الطبية والحياتية أدناه للتنبؤ باحتمالية الإصابة بأمراض القلب.")

st.divider()

# 3. بناء استمارات إدخال البيانات (Inputs)
st.subheader("📊 المؤشرات الحيوية والشخصية")
col1, col2 = st.columns(2)

with col1:
    bmi = st.number_input("مؤشر كتلة الجسم (BMI):", min_value=10.0, max_value=60.0, value=25.0, step=0.1)
    smoking = st.selectbox("هل أنت مدخن؟", options=["No", "Yes"])
    alcohol = st.selectbox("هل تشرب الكحول بكثرة؟", options=["No", "Yes"])
    stroke = st.selectbox("هل أصبت بسكتة دماغية من قبل؟", options=["No", "Yes"])
    diff_walking = st.selectbox("هل تعاني من صعوبة في المشي؟", options=["No", "Yes"])

with col2:
    sex = st.selectbox("الجنس:", options=["Female", "Male"])
    age_cat = st.selectbox("الفئة العمرية:", options=['18-24', '25-29', '30-34', '35-39', '40-44', '45-49', '50-54', '55-59', '60-64', '65-69', '70-74', '75-79', '80 or older'])
    race = st.selectbox("العرق/الأصل:", options=['White', 'Black', 'Asian', 'American Indian/Alaskan Native', 'Hispanic', 'Other'])
    gen_health = st.selectbox("تقييمك لصحتك العامة:", options=['Excellent', 'Very good', 'Good', 'Fair', 'Poor'])
    physical_activity = st.selectbox("هل مارست نشاط بدني في آخر 30 يوم؟", options=["No", "Yes"])
    asthma = st.selectbox("هل تعاني من الربو؟", options=["No", "Yes"])
    kidney = st.selectbox("هل تعاني من أمراض الكلى؟", options=["No", "Yes"])
    skin_cancer = st.selectbox("هل أصبت بسرطان الجلد؟", options=["No", "Yes"])

# 4. زر التنبؤ ومعالجة البيانات المدخلة لتطابق الموديل
if st.button("🔮 احسب احتمالية الإصابة", type="primary"):
    
    # تحويل المدخلات الثنائية إلى 0 و 1
    binary_map = {"Yes": 1, "No": 0}
    
    # بناء الـ DataFrame للمدخلات بنفس أسماء وأعمدة الموديل بعد الـ One-Hot Encoding
    input_data = {
        'BMI': [bmi],
        'Smoking': [binary_map[smoking]],
        'AlcoholDrinking': [binary_map[alcohol]],
        'Stroke': [binary_map[stroke]],
        'DiffWalking': [binary_map[diff_walking]],
        'Sex': [1 if sex == "Male" else 0],
        'PhysicalActivity': [binary_map[physical_activity]],
        'Asthma': [binary_map[asthma]],
        'KidneyDisease': [binary_map[kidney]],
        'SkinCancer': [binary_map[skin_cancer]]
    }
    
    # إضافة الفئات العمرية كـ One-Hot Encoding
    age_categories = ['25-29', '30-34', '35-39', '40-44', '45-49', '50-54', '55-59', '60-64', '65-69', '70-74', '75-79', '80 or older']
    for age in age_categories:
        input_data[f'AgeCategory_{age}'] = [1 if age_cat == age else 0]
        
    # إضافة العرق كـ One-Hot Encoding
    races = ['Asian', 'Black', 'Hispanic', 'Other', 'White']
    for r in races:
        input_data[f'Race_{r}'] = [1 if race == r else 0]
        
    # إضافة الصحة العامة كـ One-Hot Encoding
    health_statuses = ['Fair', 'Good', 'Poor', 'Very good']
    for h in health_statuses:
        input_data[f'GenHealth_{h}'] = [1 if gen_health == h else 0]
        
    input_df = pd.DataFrame(input_data)
    
    # ⭐ التعديل السحري لحل المشكلة الترتيب فوراً ⭐
    # الكود دا بياخد الترتيب الصح للأعمدة من الموديل مباشرة ويعيد ترتيب الـ input_df على أساسه
    model_features = model.feature_names_in_
    
    # لو في عمود ناقص في الـ input_df بنحطه بـ 0 عشان الموديل ميزعلش
    for col in model_features:
        if col not in input_df.columns:
            input_df[col] = 0
            
    # إعادة ترتيب الأعمدة لتطابق الموديل تماماً
    input_df = input_df[model_features]
    
    # 5. عمل التنبؤ الآن بأمان تام
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]
    
    st.divider()
    # عرض النتيجة بشكل جذاب
    if prediction == 1:
        st.error(f"⚠️ تحذير: بناءً على المدخلات، هناك احتمالية مرتفعة للإصابة بأمراض القلب. (نسبة المخاطرة: {probability*100:.1f}%)")
    else:
        st.success(f"🎉 مؤشرات جيدة! احتمالية الإصابة منخفضة. (نسبة المخاطرة: {probability*100:.1f}%)")
