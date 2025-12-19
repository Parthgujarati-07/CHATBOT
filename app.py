import os
import requests
import streamlit as st

st.set_page_config(
    page_title="AI HealthCare Chatbot",
    page_icon="🩺",
    layout="wide"
)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

OPENROUTER_MODELS = [
    "meta-llama/llama-3-8b-instruct:free",
    "qwen/qwen-2.5-7b-instruct:free",
    "mistralai/mistral-7b-instruct:free",
    "nousresearch/nous-hermes-2-mixtral-8x7b-dpo:free"
]

if not OPENROUTER_API_KEY:
    st.error("OPENROUTER_API_KEY not found in environment variables")
    st.stop()

def get_medicine_suggestion(symptoms: str) -> str:
    """
    Calls OpenRouter free chat model and returns response text.
    """
    prompt = f"""
You are a helpful healthcare assistant.

User symptoms:
{symptoms}

Give:
1. Possible condition (simple language)
2. General advice
3. Over-the-counter medicine suggestions (safe, common)
4. When to see a doctor
5. A clear medical disclaimer
"""

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost",
            "X-Title": "AI Healthcare Chatbot"
        },
        json={
            "model": OPENROUTER_MODEL,
            "messages": [
                {"role": "system", "content": "You are a healthcare assistant. Always add a medical disclaimer."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.4
        },
        timeout=60
    )

    data = response.json()

    if "choices" in data:
        return data["choices"][0]["message"]["content"]
    else:
        return f"❌ AI Error:\n{data}"

# --- HARDCODED DOCTOR DATABASE ---
doctors_db = {
    "ahmedabad": [
        # General Physicians
        {"name": "Dr. Aarav Patel", "specialty": "General Physician", "address": "123, C.G. Road, Navrangpura"},
        {"name": "Dr. Meena Shah", "specialty": "General Physician", "address": "24, Sunrise Park, Bodakdev"},
        {"name": "Dr. Rajesh Verma", "specialty": "General Physician", "address": "Opp. Town Hall, Ellisbridge"},
        {"name": "Dr. Sunita Rao", "specialty": "General Physician", "address": "A-101, Galaxy Tower, Vastrapur"},
        {"name": "Dr. Anil Kumar", "specialty": "General Physician", "address": "Near ISKCON Temple, S.G. Highway"},
        # Cardiologists
        {"name": "Dr. Priya Sharma", "specialty": "Cardiologist", "address": "45, Sterling Hospital, Memnagar"},
        {"name": "Dr. Mohan Joshi", "specialty": "Cardiologist", "address": "CIMS Hospital, Science City Road"},
        {"name": "Dr. Kavita Nair", "specialty": "Cardiologist", "address": "UN Mehta Institute of Cardiology, Civil Hospital Campus"},
        # Dermatologists
        {"name": "Dr. Rohan Mehta", "specialty": "Dermatologist", "address": "78, Apollo Hospital, Bhat"},
        {"name": "Dr. Alpa Trivedi", "specialty": "Dermatologist", "address": "SkinFirst Clinic, Prahlad Nagar"},
        {"name": "Dr. Jignesh Kothari", "specialty": "Dermatologist", "address": "305, Shivalik Yash, Naranpura"},
        # Pediatricians
        {"name": "Dr. Sneha Desai", "specialty": "Pediatrician", "address": "9, Anand Complex, Satellite"},
        {"name": "Dr. Rakesh Patel", "specialty": "Pediatrician", "address": "Sunshine Global Hospitals, Maninagar"},
        {"name": "Dr. Falguni Shah", "specialty": "Pediatrician", "address": "Apple Children Hospital, Navrangpura"},
        # Neurologists
        {"name": "Dr. Sudhir Shah", "specialty": "Neurologist", "address": "Zydus Hospital, Thaltej"},
        {"name": "Dr. Keyur Panchal", "specialty": "Neurologist", "address": "Global Hospital, Ambawadi"},
        # Orthopedic Surgeons
        {"name": "Dr. Hitesh Modi", "specialty": "Orthopedic Surgeon", "address": "Shalby Hospitals, S.G. Highway"},
        {"name": "Dr. Tushar Shah", "specialty": "Orthopedic Surgeon", "address": "GCS Medical College, Naroda Road"},
        # Oncologists
        {"name": "Dr. Pankaj Shah", "specialty": "Oncologist", "address": "Gujarat Cancer & Research Institute, Asarwa"},
        {"name": "Dr. Shilin Shukla", "specialty": "Oncologist", "address": "HCG Cancer Centre, Mithakhali"},
        # Gynecologists
        {"name": "Dr. Usha Mehta", "specialty": "Gynecologist", "address": "Bodyline Hospital, Paldi"},
        {"name": "Dr. Vineet Mishra", "specialty": "Gynecologist", "address": "Institute of Kidney Diseases & Research Centre, Civil Hospital"},
        # ENT Specialists
        {"name": "Dr. Kalpesh Patel", "specialty": "ENT Specialist", "address": "Vedanta ENT Hospital, Usmanpura"},
        {"name": "Dr. Deven Shah", "specialty": "ENT Specialist", "address": "Anand Surgical Hospital, Bapunagar"},
        # Psychiatrists
        {"name": "Dr. Himanshu Desai", "specialty": "Psychiatrist", "address": "VIMHANS, Paldi"},
    ],
    "mumbai": [
        # General Physicians
        {"name": "Dr. Vikram Singh", "specialty": "General Physician", "address": "101, Marine Drive, Churchgate"},
        {"name": "Dr. Leena D'souza", "specialty": "General Physician", "address": "Breach Candy Hospital, Breach Candy"},
        {"name": "Dr. Ashok Kumar", "specialty": "General Physician", "address": "Hiranandani Hospital, Powai"},
        {"name": "Dr. Fatima Khan", "specialty": "General Physician", "address": "Global Hospital, Parel"},
        {"name": "Dr. Suresh Menon", "specialty": "General Physician", "address": "Wockhardt Hospital, Mumbai Central"},
        # Neurologists
        {"name": "Dr. Ananya Rao", "specialty": "Neurologist", "address": "22, Kokilaben Hospital, Andheri West"},
        {"name": "Dr. P. N. Renjen", "specialty": "Neurologist", "address": "Indraprastha Apollo Hospitals, Sarita Vihar"},
        {"name": "Dr. Mohit Bhatt", "specialty": "Neurologist", "address": "Jaslok Hospital, Peddar Road"},
        # Orthopedic Surgeons
        {"name": "Dr. Sameer Joshi", "specialty": "Orthopedic Surgeon", "address": "56, Lilavati Hospital, Bandra"},
        {"name": "Dr. Sanjay Agarwala", "specialty": "Orthopedic Surgeon", "address": "P. D. Hinduja Hospital, Mahim"},
        {"name": "Dr. Ram Chaddha", "specialty": "Orthopedic Surgeon", "address": "Nanavati Super Speciality Hospital, Vile Parle"},
        # Cardiologists
        {"name": "Dr. Ashwin Mehta", "specialty": "Cardiologist", "address": "Jaslok Hospital, Peddar Road"},
        {"name": "Dr. Ramakanta Panda", "specialty": "Cardiologist", "address": "Asian Heart Institute, Bandra Kurla Complex"},
        {"name": "Dr. S. K. Sinha", "specialty": "Cardiologist", "address": "Fortis Hospital, Mulund"},
        # Dermatologists
        {"name": "Dr. Madhuri Agarwal", "specialty": "Dermatologist", "address": "Yavana Aesthetics Clinic, Juhu"},
        {"name": "Dr. Jaishree Sharad", "specialty": "Dermatologist", "address": "Skinfiniti Aesthetic Skin & Laser Clinic, Bandra"},
        # Pediatricians
        {"name": "Dr. Mukesh Sanklecha", "specialty": "Pediatrician", "address": "Bombay Hospital, Marine Lines"},
        {"name": "Dr. Fazal Nabi", "specialty": "Pediatrician", "address": "Jaslok Hospital, Peddar Road"},
        # Oncologists
        {"name": "Dr. Suresh Advani", "specialty": "Oncologist", "address": "S. L. Raheja Hospital, Mahim"},
        {"name": "Dr. Boman Dhabhar", "specialty": "Oncologist", "address": "Fortis Hospital, Mulund"},
        # Gynecologists
        {"name": "Dr. Firuza Parikh", "specialty": "Gynecologist", "address": "Jaslok Hospital, Peddar Road"},
        {"name": "Dr. Rishma Pai", "specialty": "Gynecologist", "address": "Lilavati Hospital, Bandra"},
        # Gastroenterologists
        {"name": "Dr. Amit Maydeo", "specialty": "Gastroenterologist", "address": "Global Hospital, Parel"},
        {"name": "Dr. Devendra Desai", "specialty": "Gastroenterologist", "address": "P. D. Hinduja Hospital, Mahim"},
        # Pulmonologists
        {"name": "Dr. Zarir Udwadia", "specialty": "Pulmonologist", "address": "P. D. Hinduja Hospital, Mahim"},
    ],
    "delhi": [
        # General Physicians
        {"name": "Dr. Ishaan Gupta", "specialty": "General Physician", "address": "A-1, Connaught Place"},
        {"name": "Dr. Randeep Guleria", "specialty": "General Physician", "address": "AIIMS, Ansari Nagar"},
        {"name": "Dr. Anupam Sibal", "specialty": "General Physician", "address": "Indraprastha Apollo Hospitals, Sarita Vihar"},
        {"name": "Dr. Sandeep Budhiraja", "specialty": "General Physician", "address": "Max Healthcare, Saket"},
        {"name": "Dr. Vivek Nangia", "specialty": "General Physician", "address": "Fortis Flt. Lt. Rajan Dhall Hospital, Vasant Kunj"},
        # Endocrinologists
        {"name": "Dr. Meera Iyer", "specialty": "Endocrinologist", "address": "B-5, Max Healthcare, Saket"},
        {"name": "Dr. Ambrish Mithal", "specialty": "Endocrinologist", "address": "Max Healthcare, Saket"},
        {"name": "Dr. S.V. Madhu", "specialty": "Endocrinologist", "address": "GTB Hospital, Dilshad Garden"},
        # Oncologists
        {"name": "Dr. Arjun Khanna", "specialty": "Oncologist", "address": "C-9, Fortis Hospital, Vasant Kunj"},
        {"name": "Dr. Harit Chaturvedi", "specialty": "Oncologist", "address": "Max Institute of Cancer Care, Saket"},
        {"name": "Dr. Vinod Raina", "specialty": "Oncologist", "address": "Fortis Memorial Research Institute, Gurgaon"},
        # Cardiologists
        {"name": "Dr. Ashok Seth", "specialty": "Cardiologist", "address": "Fortis Escorts Heart Institute, Okhla"},
        {"name": "Dr. Subhash Chandra", "specialty": "Cardiologist", "address": "BLK Super Speciality Hospital, Pusa Road"},
        {"name": "Dr. Viveka Kumar", "specialty": "Cardiologist", "address": "Max Hospital, Saket"},
        # Neurologists
        {"name": "Dr. Manvir Bhatia", "specialty": "Neurologist", "address": "Neurology and Sleep Centre, Hauz Khas"},
        {"name": "Dr. Sumit Singh", "specialty": "Neurologist", "address": "Artemis Hospital, Gurgaon"},
        # Orthopedic Surgeons
        {"name": "Dr. Ashok Rajgopal", "specialty": "Orthopedic Surgeon", "address": "Medanta - The Medicity, Gurgaon"},
        {"name": "Dr. S.K.S. Marya", "specialty": "Orthopedic Surgeon", "address": "Max Smart Super Speciality Hospital, Saket"},
        # Gynecologists
        {"name": "Dr. Urvashi Prasad Jha", "specialty": "Gynecologist", "address": "Fortis La Femme, Vasant Vihar"},
        {"name": "Dr. Geeta Chadha", "specialty": "Gynecologist", "address": "Indraprastha Apollo Hospitals, Sarita Vihar"},
        # Urologists
        {"name": "Dr. N.P. Gupta", "specialty": "Urologist", "address": "Medanta - The Medicity, Gurgaon"},
        {"name": "Dr. Anant Kumar", "specialty": "Urologist", "address": "Max Hospital, Saket"},
        # Pediatricians
        {"name": "Dr. Krishan Chugh", "specialty": "Pediatrician", "address": "Fortis Memorial Research Institute, Gurgaon"},
        {"name": "Dr. Mamta Jajoo", "specialty": "Pediatrician", "address": "BLK Super Speciality Hospital, Pusa Road"},
        # Dermatologists
        {"name": "Dr. Deepali Bhardwaj", "specialty": "Dermatologist", "address": "The Skin & Hair Clinic, Defence Colony"},
    ],
    "bangalore": [
        # General Physicians
        {"name": "Dr. Kavya Reddy", "specialty": "General Physician", "address": "34, MG Road, Trinity Circle"},
        {"name": "Dr. H.S. Satish", "specialty": "General Physician", "address": "Fortis Hospital, Bannerghatta Road"},
        {"name": "Dr. Sudha Menon", "specialty": "General Physician", "address": "Manipal Hospital, Old Airport Road"},
        {"name": "Dr. Shankar Prasad", "specialty": "General Physician", "address": "Apollo Hospitals, Jayanagar"},
        {"name": "Dr. Murali Mohan", "specialty": "General Physician", "address": "Narayana Health City, Bommasandra"},
        # Pulmonologists
        {"name": "Dr. Nikhil Gowda", "specialty": "Pulmonologist", "address": "77, Manipal Hospital, Old Airport Road"},
        {"name": "Dr. Sandeep H.S", "specialty": "Pulmonologist", "address": "BGS Gleneagles Global Hospitals, Kengeri"},
        {"name": "Dr. Sachin Kumar", "specialty": "Pulmonologist", "address": "Sakra World Hospital, Marathahalli"},
        # Gynecologists
        {"name": "Dr. Sunita Pillai", "specialty": "Gynecologist", "address": "88, Cloudnine Hospital, Jayanagar"},
        {"name": "Dr. Hema Divakar", "specialty": "Gynecologist", "address": "Divakars Speciality Hospital, JP Nagar"},
        {"name": "Dr. Kamini Rao", "specialty": "Gynecologist", "address": "Milann - The Fertility Center, Kumarapark"},
        # Cardiologists
        {"name": "Dr. Devi Shetty", "specialty": "Cardiologist", "address": "Narayana Health City, Bommasandra"},
        {"name": "Dr. C.N. Manjunath", "specialty": "Cardiologist", "address": "Sri Jayadeva Institute of Cardiovascular Sciences"},
        {"name": "Dr. Vivek Jawali", "specialty": "Cardiologist", "address": "Fortis Hospital, Bannerghatta Road"},
        # Oncologists
        {"name": "Dr. Kodaganur S. Gopinath", "specialty": "Oncologist", "address": "Bangalore Institute of Oncology, Kalasipalyam"},
        {"name": "Dr. Sandeep Nayak", "specialty": "Oncologist", "address": "Fortis Hospital, Bannerghatta Road"},
        # Neurologists
        {"name": "Dr. N.K. Venkataramana", "specialty": "Neurologist", "address": "Brains Neuro Spine Centre, Jayanagar"},
        {"name": "Dr. Ravi Gopal Varma", "specialty": "Neurologist", "address": "Aster CMI Hospital, Hebbal"},
        # Orthopedic Surgeons
        {"name": "Dr. Thomas A. Chandy", "specialty": "Orthopedic Surgeon", "address": "HOSMAT Hospital, Magrath Road"},
        {"name": "Dr. B.R.J. Kannan", "specialty": "Orthopedic Surgeon", "address": "Sparsh Hospital, Infantry Road"},
        # Pediatricians
        {"name": "Dr. Karthik Nagesh", "specialty": "Pediatrician", "address": "Manipal Hospital, Old Airport Road"},
        {"name": "Dr. Rajath Athreya", "specialty": "Pediatrician", "address": "Sakra World Hospital, Marathahalli"},
        # Nephrologists
        {"name": "Dr. Sudarshan Ballal", "specialty": "Nephrologist", "address": "Manipal Hospital, Old Airport Road"},
        {"name": "Dr. Sankaran Sundar", "specialty": "Nephrologist", "address": "Columbia Asia Referral Hospital, Yeshwanthpur"},
        # Dermatologists
        {"name": "Dr. B. S. Chandrashekar", "specialty": "Dermatologist", "address": "Cutis Academy of Cutaneous Sciences, Vijayanagar"},
    ]
}

# --- HELPER FUNCTIONS ---
def get_medicine_suggestion(symptoms: str) -> str:
    prompt = f"""
You are a helpful healthcare assistant.

User symptoms:
{symptoms}

Give:
1. Possible condition
2. General advice
3. Over-the-counter medicine suggestions
4. When to see a doctor
5. Medical disclaimer
"""

    for model in OPENROUTER_MODELS:
        try:
            response = requests.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "http://localhost",
                    "X-Title": "AI Healthcare Chatbot"
                },
                json={
                    "model": model,
                    "messages": [
                        {
                            "role": "system",
                            "content": "You are a healthcare assistant. Always include a medical disclaimer."
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    "temperature": 0.4
                },
                timeout=60
            )

            data = response.json()

            if "choices" in data:
                return data["choices"][0]["message"]["content"]

        except Exception:
            continue  # try next model

    return "⚠️ All free AI models are currently unavailable. Please try again later."


def find_doctors_in_city(city):
    """Finds doctors in the hardcoded database for a given city."""
    city_lower = city.lower().strip()
    return doctors_db.get(city_lower)

# --- STREAMLIT APP UI (BASIC) ---

st.title("🩺 AI HealthCare Chatbot")
st.markdown("Your friendly AI assistant for preliminary health queries.")

st.warning(
    "**Disclaimer:** This chatbot is an AI assistant and not a substitute for a real doctor. "
    "Please consult with a qualified healthcare professional for any medical concerns or before making any health decisions."
)

tab1, tab2 = st.tabs(["Symptom Checker", "Find a Doctor"])

with tab1:
    st.header("Symptom Checker & AI Suggestion")
    st.markdown("Describe your symptoms below, and the AI will provide some general advice and over-the-counter suggestions.")
    
    symptoms_input = st.text_area(
        "Enter your symptoms here (e.g., 'I have a headache, fever, and a runny nose')", 
        height=150
    )
    
    if st.button("Get AI Suggestion"):
        if not symptoms_input.strip():
            st.error("Please enter your symptoms.")
        else:
            with st.spinner("Analyzing your symptoms..."):
                suggestion = get_medicine_suggestion(symptoms_input)
                st.markdown("---")
                st.subheader("AI-Powered Suggestion")
                st.markdown(suggestion)

with tab2:
    st.header("Find a Doctor Nearby")
    st.markdown("Select your city to find a list of available doctors.")
    
    # Create a list of cities with a placeholder
    city_list = ["-- Select a City --"] + [city.title() for city in doctors_db.keys()]
    
    city_input = st.selectbox(
        "Select your city",
        options=city_list,
        label_visibility="collapsed"
    )
    
    if st.button("Search for Doctors"):
        if city_input != "-- Select a City --":
            with st.spinner(f"Searching for doctors in {city_input}..."):
                doctors_list = find_doctors_in_city(city_input)
                st.markdown("---")
                st.subheader(f"Doctors in {city_input.title()}")
                if doctors_list:
                    for doctor in doctors_list:
                        st.markdown(f"**Dr. {doctor['name']}**")
                        st.markdown(f"&nbsp;&nbsp;&nbsp;*Specialty:* {doctor['specialty']}")
                        st.markdown(f"&nbsp;&nbsp;&nbsp;*Address:* {doctor['address']}")
                        st.markdown("---")
                else:
                    st.info(f"Sorry, we couldn't find any doctors for '{city_input}'.")
        else:
            st.error("Please select a city to search.")
