import streamlit as st
import random

st.set_page_config(page_title="Dubai Culture Compass", page_icon="🕌", layout="wide", initial_sidebar_state="expanded")

custom_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700&family=Noto+Sans+Arabic:wght@300;400;600;700&family=Poppins:wght@300;400;500;600;700&display=swap');
:root { --gold: #D4AF37; --gold-light: #F4E4BC; --gold-dark: #B8860B; --deep-blue: #0A1628; --midnight: #0D1B2A; --sand: #C9B896; --sand-light: #E8DCC8; --accent-teal: #2E8B8B; --rose-gold: #B76E79; --emerald: #2E8B57; }
.main { background: linear-gradient(135deg, #0A1628 0%, #1B2838 50%, #0D1B2A 100%); }
h1 { font-family: 'Cinzel', serif !important; color: var(--gold) !important; text-shadow: 0 0 30px rgba(212,175,55,0.3); }
h2 { font-family: 'Cinzel', serif !important; color: var(--gold-light) !important; border-bottom: 2px solid var(--gold); padding-bottom: 10px; }
h3 { font-family: 'Poppins', sans-serif !important; color: var(--sand) !important; }
p, li, span { font-family: 'Poppins', sans-serif !important; }
.hero-container { background: linear-gradient(135deg, rgba(10,22,40,0.95) 0%, rgba(27,40,56,0.9) 50%, rgba(13,27,42,0.95) 100%); border-radius: 20px; padding: 60px 40px; text-align: center; margin-bottom: 40px; border: 1px solid rgba(212,175,55,0.2); box-shadow: 0 20px 60px rgba(0,0,0,0.5), inset 0 0 60px rgba(212,175,55,0.05); position: relative; overflow: hidden; }
.hero-container::before { content: ''; position: absolute; top: -50%; left: -50%; width: 200%; height: 200%; background: radial-gradient(circle, rgba(212,175,55,0.03) 0%, transparent 70%); animation: rotate 30s linear infinite; }
@keyframes rotate { from { transform: rotate(0deg); } to { transform: rotate(360deg); } }
.hero-title { font-size: 3.5rem !important; font-weight: 700 !important; letter-spacing: 4px !important; margin-bottom: 15px !important; position: relative; z-index: 1; }
.hero-subtitle { font-size: 1.3rem !important; color: var(--sand) !important; font-weight: 300 !important; letter-spacing: 2px !important; position: relative; z-index: 1; }
.hero-arabic { font-family: 'Noto Sans Arabic', sans-serif !important; font-size: 2rem !important; color: var(--gold) !important; margin-top: 10px !important; opacity: 0.8; position: relative; z-index: 1; }
.etiquette-card { background: linear-gradient(145deg, rgba(27,40,56,0.9), rgba(13,27,42,0.95)); border-radius: 16px; padding: 25px; margin: 15px 0; border-left: 4px solid var(--gold); box-shadow: 0 8px 32px rgba(0,0,0,0.3); transition: all 0.4s ease; position: relative; overflow: hidden; }
.etiquette-card:hover { transform: translateY(-5px); box-shadow: 0 15px 40px rgba(212,175,55,0.15); border-left: 4px solid var(--accent-teal); }
.card-header { display: flex; align-items: center; gap: 12px; margin-bottom: 15px; }
.card-icon { font-size: 2rem; }
.card-title { font-size: 1.3rem !important; font-weight: 600 !important; color: var(--gold-light) !important; margin: 0 !important; }
.do-card { background: linear-gradient(145deg, rgba(46,139,87,0.15), rgba(27,40,56,0.9)); border-radius: 12px; padding: 20px; margin: 10px 0; border-left: 4px solid var(--emerald); }
.dont-card { background: linear-gradient(145deg, rgba(183,110,121,0.15), rgba(27,40,56,0.9)); border-radius: 12px; padding: 20px; margin: 10px 0; border-left: 4px solid var(--rose-gold); }
.quiz-option { background: linear-gradient(145deg, rgba(27,40,56,0.9), rgba(13,27,42,0.95)); border: 1px solid rgba(212,175,55,0.2); border-radius: 12px; padding: 15px 20px; margin: 8px 0; cursor: pointer; transition: all 0.3s ease; color: var(--sand-light); }
.quiz-option:hover { border-color: var(--gold); background: linear-gradient(145deg, rgba(212,175,55,0.1), rgba(27,40,56,0.9)); transform: translateX(5px); }
.tip-box { background: linear-gradient(135deg, rgba(212,175,55,0.1), rgba(46,139,139,0.1)); border: 1px solid rgba(212,175,55,0.3); border-radius: 12px; padding: 20px; margin: 15px 0; position: relative; }
.tip-box::before { content: '💡'; position: absolute; top: -12px; left: 20px; background: var(--deep-blue); padding: 0 10px; font-size: 1.2rem; }
.warning-box { background: linear-gradient(135deg, rgba(183,110,121,0.15), rgba(27,40,56,0.9)); border: 1px solid var(--rose-gold); border-radius: 12px; padding: 20px; margin: 15px 0; }
.warning-box strong { color: var(--rose-gold); }
.success-box { background: linear-gradient(135deg, rgba(46,139,87,0.15), rgba(27,40,56,0.9)); border: 1px solid var(--emerald); border-radius: 12px; padding: 20px; margin: 15px 0; }
.metric-card { background: linear-gradient(145deg, rgba(27,40,56,0.9), rgba(13,27,42,0.95)); border-radius: 16px; padding: 25px; text-align: center; border: 1px solid rgba(212,175,55,0.2); box-shadow: 0 8px 32px rgba(0,0,0,0.3); }
.metric-value { font-size: 2.5rem; font-weight: 700; background: linear-gradient(135deg, var(--gold), var(--accent-teal)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; }
.metric-label { color: var(--sand); font-size: 0.9rem; margin-top: 5px; }
.scenario-card { background: linear-gradient(145deg, rgba(46,139,139,0.1), rgba(27,40,56,0.9)); border-radius: 16px; padding: 30px; margin: 20px 0; border: 1px solid rgba(46,139,139,0.3); position: relative; }
.scenario-number { position: absolute; top: -15px; right: 20px; background: linear-gradient(135deg, var(--accent-teal), #1E6B6B); color: white; width: 40px; height: 40px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 1.2rem; }
.badge { display: inline-block; background: linear-gradient(135deg, var(--gold), var(--gold-dark)); color: var(--deep-blue); padding: 4px 12px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; margin-right: 8px; margin-bottom: 5px; }
.badge-blue { background: linear-gradient(135deg, var(--accent-teal), #1E6B6B); color: white; }
.badge-red { background: linear-gradient(135deg, var(--rose-gold), #8B4A52); color: white; }
.stTabs [data-baseweb="tab-list"] { gap: 8px; background: rgba(27,40,56,0.5); padding: 10px; border-radius: 12px; }
.stTabs [data-baseweb="tab"] { background: transparent; border-radius: 8px; color: var(--sand); font-weight: 500; padding: 10px 20px; }
.stButton>button { background: linear-gradient(135deg, var(--gold), var(--gold-dark)); color: var(--deep-blue); border: none; border-radius: 12px; padding: 12px 30px; font-weight: 600; font-size: 1rem; transition: all 0.3s ease; box-shadow: 0 4px 15px rgba(212,175,55,0.3); }
.stButton>button:hover { transform: translateY(-2px); box-shadow: 0 8px 25px rgba(212,175,55,0.4); }
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-track { background: var(--deep-blue); }
::-webkit-scrollbar-thumb { background: var(--gold); border-radius: 4px; }
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

# ============================================================
# DATA
# ============================================================

etiquette_data = {
    "Social Etiquette": {
        "icon": "🤝",
        "color": "#D4AF37",
        "description": "The foundation of all interactions in Dubai",
        "sections": [
            {
                "title": "Greetings & Introductions",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>👋</span>
                        <h3 class='card-title'>Greetings & Introductions</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Verbal Greetings:</strong> Use "Good morning/afternoon/evening" or "As-salamu alaykum" (peace be upon you). The response is "Wa alaykum as-salam."<br><br>
                    <strong style='color: #D4AF37;'>Handshakes:</strong> Standard among same gender. For opposite gender, <span style='color: #B76E79;'>wait for them to extend their hand first</span>. Many Emiratis prefer a nod and smile instead.<br><br>
                    <strong style='color: #D4AF37;'>Titles:</strong> Always use formal titles (Mr., Mrs., Dr., Sheikh, Sheikha) unless explicitly invited to use first names.<br><br>
                    <strong style='color: #D4AF37;'>Personal Space:</strong> Conversations may occur at closer distances than Western norms. Avoid stepping back abruptly.<br><br>
                    <strong style='color: #D4AF37;'>The Right Hand:</strong> Use your right hand for giving/receiving items, eating, and greeting. The left hand is traditionally considered unclean.
                    </p>
                    <div class='tip-box'>
                        <p style='color: #E8DCC8; margin-top: 10px;'><strong>Pro Tip:</strong> When greeting an elder, slightly bow your head while shaking hands as a sign of respect.</p>
                    </div>
                </div>
                """
            },
            {
                "title": "Body Language & Gestures",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🙌</span>
                        <h3 class='card-title'>Body Language & Gestures</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Foot Position:</strong> Never point the sole of your foot at anyone—this is deeply insulting in Arab culture.<br><br>
                    <strong style='color: #D4AF37;'>Finger Pointing:</strong> Avoid pointing fingers at people. Use an open hand gesture instead.<br><br>
                    <strong style='color: #D4AF37;'>Thumbs Up:</strong> Generally acceptable, but use cautiously in formal settings.<br><br>
                    <strong style='color: #D4AF37;'>Eye Contact:</strong> Maintain respectful eye contact. Looking away excessively may be seen as disrespectful.
                    </p>
                    <div class='warning-box'>
                        <p style='color: #E8DCC8;'><strong>⚠️ Critical:</strong> The "middle finger" gesture and similar rude hand signs are criminal offenses in the UAE and can lead to arrest, fines, or deportation.</p>
                    </div>
                </div>
                """
            },
            {
                "title": "Hospitality & Home Visits",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🏠</span>
                        <h3 class='card-title'>Hospitality & Home Visits</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>The Majlis:</strong> The traditional sitting area for receiving guests. Sit respectfully and accept all offered refreshments.<br><br>
                    <strong style='color: #D4AF37;'>Arabic Coffee (Gahwa):</strong> Accept at least one cup. To indicate you don't want more, gently shake your empty cup side-to-side.<br><br>
                    <strong style='color: #D4AF37;'>Dates:</strong> Often served with coffee. Accept and eat with your right hand.<br><br>
                    <strong style='color: #D4AF37;'>Shoes:</strong> Remove shoes before entering unless the host explicitly says otherwise.<br><br>
                    <strong style='color: #D4AF37;'>Gifts:</strong> Bring pastries, sweets, or flowers. Avoid alcohol unless you know the host consumes it.
                    </p>
                    <div class='success-box'>
                        <p style='color: #E8DCC8;'><strong>✅ Remember:</strong> An invitation to an Emirati home is a high honor. Dress formally and arrive on time or slightly late (5-10 minutes).</p>
                    </div>
                </div>
                """
            }
        ]
    },
    "Dress Code": {
        "icon": "👔",
        "color": "#2E8B8B",
        "description": "Modesty is the golden rule across all settings",
        "sections": [
            {
                "title": "Public Spaces & Malls",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🛍️</span>
                        <h3 class='card-title'>Public Spaces & Malls</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Shoulders & Knees:</strong> Must be covered at all times in malls, supermarkets, and public areas.<br><br>
                    <strong style='color: #D4AF37;'>Prohibited Items:</strong> Crop tops, very short shorts, mini-skirts, transparent clothing, and clothing with offensive slogans.<br><br>
                    <strong style='color: #D4AF37;'>Swimwear:</strong> Only in designated beach/pool areas. Cover up when walking through public spaces.<br><br>
                    <strong style='color: #D4AF37;'>Cross-dressing:</strong> Strictly forbidden and can result in legal consequences.
                    </p>
                    <div class='warning-box'>
                        <p style='color: #E8DCC8;'><strong>⚠️ Enforcement:</strong> Mall security actively enforces dress codes. You may be asked to leave or cover up.</p>
                    </div>
                </div>
                """
            },
            {
                "title": "Workplace Attire",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>💼</span>
                        <h3 class='card-title'>Workplace Attire</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Business Formal:</strong> Suits and ties for men; formal business attire for women. Lean conservative.<br><br>
                    <strong style='color: #D4AF37;'>Business Casual:</strong> Smart casual is acceptable, but avoid shorts, flip-flops, and overly casual wear.<br><br>
                    <strong style='color: #D4AF37;'>Government Offices:</strong> Strict modesty required. Long sleeves and full-length pants/skirts mandatory.<br><br>
                    <strong style='color: #D4AF37;'>Ramadan Adjustments:</strong> During Ramadan, dress even more conservatively as a sign of respect.
                    </p>
                </div>
                """
            },
            {
                "title": "Religious Sites",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🕌</span>
                        <h3 class='card-title'>Religious Sites (Mosques)</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Women:</strong> Must cover hair (hijab), arms, and legs. Some mosques provide abayas for visitors.<br><br>
                    <strong style='color: #D4AF37;'>Men:</strong> Must wear long pants and cover shoulders. Shorts are not permitted.<br><br>
                    <strong style='color: #D4AF37;'>Footwear:</strong> Remove shoes before entering prayer areas.<br><br>
                    <strong style='color: #D4AF37;'>Behavior:</strong> Speak softly, do not walk in front of people praying.
                    </p>
                    <div class='tip-box'>
                        <p style='color: #E8DCC8; margin-top: 10px;'><strong>Note:</strong> The Jumeirah Mosque offers guided tours where proper attire is provided if needed.</p>
                    </div>
                </div>
                """
            }
        ]
    },
    "Ramadan Etiquette": {
        "icon": "🌙",
        "color": "#B76E79",
        "description": "The holiest month requires special observance",
        "sections": [
            {
                "title": "Daytime Fasting Rules",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>☀️</span>
                        <h3 class='card-title'>Daytime Fasting Rules</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>No Eating/Drinking:</strong> Do not eat, drink, smoke, or chew gum in public during daylight hours.<br><br>
                    <strong style='color: #D4AF37;'>Designated Areas:</strong> Hotels and some restaurants operate behind screens for non-fasting visitors.<br><br>
                    <strong style='color: #D4AF37;'>Fines:</strong> Violating public eating/drinking rules can result in fines (AED 500-2,000).<br><br>
                    <strong style='color: #D4AF37;'>Children:</strong> Young children are exempt, but parents should be discreet.
                    </p>
                    <div class='warning-box'>
                        <p style='color: #E8DCC8;'><strong>⚠️ Legal Consequence:</strong> Public consumption during fasting hours is not just rude—it's a legal offense under UAE law.</p>
                    </div>
                </div>
                """
            },
            {
                "title": "Business During Ramadan",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>📊</span>
                        <h3 class='card-title'>Business During Ramadan</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Shortened Hours:</strong> Government offices typically operate 9 AM - 2 PM.<br><br>
                    <strong style='color: #D4AF37;'>No Working Lunches:</strong> Do not schedule business lunches during daylight.<br><br>
                    <strong style='color: #D4AF37;'>Greetings:</strong> "Ramadan Kareem" or "Ramadan Mubarak" are appropriate and appreciated.<br><br>
                    <strong style='color: #D4AF37;'>Patience:</strong> Response times may be slower. Be patient with fasting colleagues.
                    </p>
                    <div class='success-box'>
                        <p style='color: #E8DCC8;'><strong>✅ Best Practice:</strong> Schedule important meetings in the morning when fasting colleagues are most alert.</p>
                    </div>
                </div>
                """
            },
            {
                "title": "Iftar & Evening Traditions",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🍽️</span>
                        <h3 class='card-title'>Iftar & Evening Traditions</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Iftar Invitations:</strong> Being invited to iftar is a high honor. Always accept if possible.<br><br>
                    <strong style='color: #D4AF37;'>Arrival Time:</strong> Arrive 10-15 minutes before sunset. Do not eat before the host signals.<br><br>
                    <strong style='color: #D4AF37;'>Breaking Fast:</strong> Traditionally started with dates and water, following the Sunnah.<br><br>
                    <strong style='color: #D4AF37;'>Evening Activities:</strong> After iftar, the city comes alive. Malls and restaurants are bustling until late night.
                    </p>
                    <div class='tip-box'>
                        <p style='color: #E8DCC8; margin-top: 10px;'><strong>Tip:</strong> Many hotels offer lavish iftar buffets open to all—an excellent cultural experience.</p>
                    </div>
                </div>
                """
            }
        ]
    },
    "Public Behavior": {
        "icon": "🚶",
        "color": "#2E8B57",
        "description": "Family-oriented spaces demand composed conduct",
        "sections": [
            {
                "title": "Public Displays of Affection",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>💕</span>
                        <h3 class='card-title'>Public Displays of Affection</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Holding Hands:</strong> Acceptable for married couples. Unmarried couples should avoid this in conservative areas.<br><br>
                    <strong style='color: #D4AF37;'>Kissing:</strong> Strictly prohibited in public. This includes cheek kisses.<br><br>
                    <strong style='color: #D4AF37;'>Hugging:</strong> Brief, formal hugs between same-gender friends may be acceptable. Cross-gender hugging in public is inappropriate.<br><br>
                    <strong style='color: #D4AF37;'>Consequences:</strong> PDA violations can result in fines, arrest, and deportation.
                    </p>
                    <div class='warning-box'>
                        <p style='color: #E8DCC8;'><strong>⚠️ Serious Offense:</strong> A kiss in public can lead to imprisonment and deportation.</p>
                    </div>
                </div>
                """
            },
            {
                "title": "Language & Temper",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🗣️</span>
                        <h3 class='card-title'>Language & Temper Control</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Swearing:</strong> Using profanity in public, in writing, or online is a criminal offense.<br><br>
                    <strong style='color: #D4AF37;'>Rude Gestures:</strong> The "middle finger," thumbs-down, and other offensive hand signs are illegal.<br><br>
                    <strong style='color: #D4AF37;'>Online Behavior:</strong> Sending offensive messages, even in private chats, can be prosecuted.<br><br>
                    <strong style='color: #D4AF37;'>Public Arguments:</strong> Loud disputes or causing scenes can result in police intervention.
                    </p>
                    <div class='success-box'>
                        <p style='color: #E8DCC8;'><strong>✅ Golden Rule:</strong> If you feel frustrated, walk away. Calm, composed behavior is the highest social currency in Dubai.</p>
                    </div>
                </div>
                """
            },
            {
                "title": "Alcohol & Intoxication",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🍷</span>
                        <h3 class='card-title'>Alcohol & Public Intoxication</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Licensed Venues Only:</strong> Alcohol may only be consumed in licensed hotels, bars, restaurants, and clubs.<br><br>
                    <strong style='color: #D4AF37;'>Public Spaces:</strong> Drinking in parks, beaches, streets, or any public area is illegal.<br><br>
                    <strong style='color: #D4AF37;'>Public Intoxication:</strong> Being visibly drunk in public is a criminal offense, even if consumed legally.<br><br>
                    <strong style='color: #D4AF37;'>DUI:</strong> Zero tolerance. ANY alcohol in your system while driving is a serious criminal offense.
                    </p>
                    <div class='warning-box'>
                        <p style='color: #E8DCC8;'><strong>⚠️ Critical:</strong> As of January 2026, a 30% tax on alcoholic beverages has been reinstated in Dubai.</p>
                    </div>
                </div>
                """
            }
        ]
    },
    "Business Etiquette": {
        "icon": "💼",
        "color": "#D4AF37",
        "description": "Relationship-driven commerce in the Gulf",
        "sections": [
            {
                "title": "Work Culture & Schedule",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>📅</span>
                        <h3 class='card-title'>Work Culture & Schedule</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Work Week:</strong> Sunday to Thursday is standard. Friday and Saturday are the weekend.<br><br>
                    <strong style='color: #D4AF37;'>Government Hours:</strong> Typically 7:30 AM - 2:30 PM (Sunday-Thursday).<br><br>
                    <strong style='color: #D4AF37;'>Private Sector:</strong> Varies, often 9 AM - 6 PM with a lunch break.<br><br>
                    <strong style='color: #D4AF37;'>Friday:</strong> Most businesses are closed or operate limited hours. Friday prayers (Jumu'ah) are mandatory for Muslim men.
                    </p>
                </div>
                """
            },
            {
                "title": "Building Relationships",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🤝</span>
                        <h3 class='card-title'>Building Business Relationships</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Relationship First:</strong> Business is built on personal trust before commercial negotiation. Expect significant social conversation.<br><br>
                    <strong style='color: #D4AF37;'>Small Talk:</strong> Inquire about family (generally), health, and well-being. Avoid controversial topics.<br><br>
                    <strong style='color: #D4AF37;'>Punctuality:</strong> Be on time, though meetings may start with informal hospitality.<br><br>
                    <strong style='color: #D4AF37;'>Decision Making:</strong> Decisions may take longer. Patience is essential. The senior person typically makes the final call.
                    </p>
                    <div class='tip-box'>
                        <p style='color: #E8DCC8; margin-top: 10px;'><strong>Pro Tip:</strong> Never rush to "get down to business." Building the personal relationship IS the business.</p>
                    </div>
                </div>
                """
            },
            {
                "title": "Negotiations & Contracts",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>📜</span>
                        <h3 class='card-title'>Negotiations & Contracts</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Indirect Communication:</strong> Direct confrontation is frowned upon. Use diplomatic, indirect language.<br><br>
                    <strong style='color: #D4AF37;'>Face-Saving:</strong> Never put your counterpart in a position where they lose face.<br><br>
                    <strong style='color: #D4AF37;'>Written Agreements:</strong> Always document everything in writing for legal protection.<br><br>
                    <strong style='color: #D4AF37;'>Wasta (Connections):</strong> Personal connections and referrals are highly valued. Networking is essential.
                    </p>
                </div>
                """
            }
        ]
    },
    "Political Sensitivities": {
        "icon": "🏛️",
        "color": "#B76E79",
        "description": "The most critical area for foreign nationals",
        "sections": [
            {
                "title": "Speech & Expression",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🤐</span>
                        <h3 class='card-title'>Speech & Expression Restrictions</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>No Criticism of Rulers:</strong> Never criticize the ruling family, local government, or political system.<br><br>
                    <strong style='color: #D4AF37;'>No Criticism of Islam:</strong> Criticizing, mocking, or disrespecting Islam is a serious criminal offense.<br><br>
                    <strong style='color: #D4AF37;'>No Public Protests:</strong> Political gatherings or demonstrations are not permitted for foreign nationals.<br><br>
                    <strong style='color: #D4AF37;'>Social Media:</strong> Online behavior is monitored. Posting defamatory content about the UAE can lead to arrest.
                    </p>
                    <div class='warning-box'>
                        <p style='color: #E8DCC8;'><strong>⚠️ SEVERE CONSEQUENCES:</strong> Violations can result in imprisonment, heavy fines, and permanent deportation.</p>
                    </div>
                </div>
                """
            },
            {
                "title": "Photography Restrictions",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>📷</span>
                        <h3 class='card-title'>Photography Restrictions</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>People:</strong> Always ask permission before photographing anyone, especially Emirati women and children.<br><br>
                    <strong style='color: #D4AF37;'>Government Buildings:</strong> NEVER photograph government buildings, military installations, police stations, or airports.<br><br>
                    <strong style='color: #D4AF37;'>Drones:</strong> Drone usage requires permits from the General Civil Aviation Authority.<br><br>
                    <strong style='color: #D4AF37;'>Social Media:</strong> Do not post photos that expose others to ridicule or shame.
                    </p>
                    <div class='warning-box'>
                        <p style='color: #E8DCC8;'><strong>⚠️ Legal Risk:</strong> Photographing restricted subjects can lead to detention and criminal charges.</p>
                    </div>
                </div>
                """
            },
            {
                "title": "Legal Compliance",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>⚖️</span>
                        <h3 class='card-title'>Legal Compliance Essentials</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Drugs:</strong> Zero tolerance. Trace amounts in luggage or bloodstream can lead to imprisonment.<br><br>
                    <strong style='color: #D4AF37;'>Prescription Medications:</strong> Certain medications (codeine, tramadol) require pre-authorization and documentation.<br><br>
                    <strong style='color: #D4AF37;'>Debt:</strong> Bouncing checks or failing to pay debts can result in travel bans and imprisonment.<br><br>
                    <strong style='color: #D4AF37;'>Defamation:</strong> Even truthful statements that damage someone's reputation can be prosecuted.
                    </p>
                </div>
                """
            }
        ]
    },
    "Traditional & Cultural": {
        "icon": "🎭",
        "color": "#2E8B8B",
        "description": "Embracing the rich heritage of the Emirates",
        "sections": [
            {
                "title": "The Majlis Tradition",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🪑</span>
                        <h3 class='card-title'>The Majlis Tradition</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>What is a Majlis?</strong> A traditional sitting area for receiving guests, central to Emirati social life.<br><br>
                    <strong style='color: #D4AF37;'>Seating:</strong> Guests sit on cushions or low sofas. Wait for the host to indicate your seat.<br><br>
                    <strong style='color: #D4AF37;'>Gender Separation:</strong> Traditional majlises may be gender-segregated. Follow the host's lead.<br><br>
                    <strong style='color: #D4AF37;'>Duration:</strong> Visits can last hours. Don't rush to leave—it's part of the hospitality culture.
                    </p>
                </div>
                """
            },
            {
                "title": "Souks & Bargaining",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🏺</span>
                        <h3 class='card-title'>Souks & The Art of Bargaining</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Bargaining is Expected:</strong> In traditional souks, haggling is a social ritual, not an argument.<br><br>
                    <strong style='color: #D4AF37;'>Starting Offer:</strong> Begin at roughly 40-50% of the quoted price.<br><br>
                    <strong style='color: #D4AF37;'>Friendly Tone:</strong> Maintain a warm, humorous tone. Building rapport is part of the process.<br><br>
                    <strong style='color: #D4AF37;'>Final Price:</strong> Once you agree on a price, you are expected to buy. Backing out is dishonorable.<br><br>
                    <strong style='color: #D4AF37;'>Tea Ritual:</strong> Sellers may offer tea during negotiations. Accepting builds goodwill.
                    </p>
                    <div class='tip-box'>
                        <p style='color: #E8DCC8; margin-top: 10px;'><strong>Fun Fact:</strong> The Gold Souk has over 300 retailers and approximately 10 tons of gold present at any time!</p>
                    </div>
                </div>
                """
            },
            {
                "title": "Festivals & Celebrations",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🎉</span>
                        <h3 class='card-title'>Festivals & National Celebrations</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Eid al-Fitr:</strong> Marks the end of Ramadan. Greet with "Eid Mubarak." Expect lavish celebrations.<br><br>
                    <strong style='color: #D4AF37;'>Eid al-Adha:</strong> The "Festival of Sacrifice." A solemn and important religious occasion.<br><br>
                    <strong style='color: #D4AF37;'>UAE National Day (Dec 2):</strong> Celebrations include parades and fireworks. Wearing UAE flag colors is encouraged.<br><br>
                    <strong style='color: #D4AF37;'>Islamic New Year:</strong> A quieter, reflective holiday. Businesses may have reduced hours.
                    </p>
                </div>
                """
            }
        ]
    },
    "Dining Etiquette": {
        "icon": "🍽️",
        "color": "#D4AF37",
        "description": "Table manners for every occasion",
        "sections": [
            {
                "title": "Traditional Dining Rules",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🍴</span>
                        <h3 class='card-title'>Traditional Dining Rules</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Right Hand Rule:</strong> Always eat with your right hand. The left hand is considered unclean.<br><br>
                    <strong style='color: #D4AF37;'>Wait for the Host:</strong> Do not begin eating until the host has started.<br><br>
                    <strong style='color: #D4AF37;'>Communal Dishes:</strong> Food is often shared from communal platters. Use serving utensils provided.<br><br>
                    <strong style='color: #D4AF37;'>Finishing Your Plate:</strong> Leaving a small amount shows you were satisfied. Cleaning the plate may suggest you weren't given enough.<br><br>
                    <strong style='color: #D4AF37;'>Phone Etiquette:</strong> Keep your phone away during the meal.
                    </p>
                </div>
                """
            },
            {
                "title": "Tipping & Payment",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>💰</span>
                        <h3 class='card-title'>Tipping & Payment Customs</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Restaurants:</strong> 10-15% tip is standard. Some include service charge—check the bill.<br><br>
                    <strong style='color: #D4AF37;'>Cafes & Lounges:</strong> AED 5-10 is appropriate.<br><br>
                    <strong style='color: #D4AF37;'>Taxis:</strong> Round up to the nearest dirham or add AED 5-10.<br><br>
                    <strong style='color: #D4AF37;'>Hotels:</strong> AED 10-20 for bellhops; AED 5-10 per night for housekeeping.<br><br>
                    <strong style='color: #D4AF37;'>Valet:</strong> AED 10-20 when retrieving your vehicle.
                    </p>
                </div>
                """
            }
        ]
    },
    "Transportation": {
        "icon": "🚗",
        "color": "#2E8B57",
        "description": "Getting around Dubai the right way",
        "sections": [
            {
                "title": "Dubai Metro Rules",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🚇</span>
                        <h3 class='card-title'>Dubai Metro Rules</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>No Eating/Drinking:</strong> Strictly prohibited. Fines: AED 100+.<br><br>
                    <strong style='color: #D4AF37;'>No Chewing Gum:</strong> Also prohibited and fined.<br><br>
                    <strong style='color: #D4AF37;'>No Smoking:</strong> AED 200+ fine.<br><br>
                    <strong style='color: #D4AF37;'>Women & Children Cabin:</strong> Pink-signed cabins are reserved. Men should not enter.<br><br>
                    <strong style='color: #D4AF37;'>Gold Class:</strong> Separate cabin for Gold Nol card holders. Standard ticket holders will be fined.
                    </p>
                </div>
                """
            },
            {
                "title": "Driving & Taxis",
                "content": """
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span class='card-icon'>🚕</span>
                        <h3 class='card-title'>Driving & Taxi Etiquette</h3>
                    </div>
                    <p style='color: #E8DCC8; line-height: 1.8;'>
                    <strong style='color: #D4AF37;'>Seatbelts:</strong> Mandatory for ALL passengers. Fines apply.<br><br>
                    <strong style='color: #D4AF37;'>Speed Limits:</strong> Strictly enforced via radar. Buffer of 20 km/h above posted limits.<br><br>
                    <strong style='color: #D4AF37;'>Driving License:</strong> Tourists from approved countries can use home license. Others need an International Driving Permit.<br><br>
                    <strong style='color: #D4AF37;'>Taxi Etiquette:</strong> Use official services. Meters must be visible and running.<br><br>
                    <strong style='color: #D4AF37;'>Women Passengers:</strong> Solo female travelers may prefer the back seat as a sign of cultural respect.
                    </p>
                </div>
                """
            }
        ]
    }
}

quiz_questions = [
    {
        "question": "You meet an Emirati businesswoman for the first time. She extends her hand. What do you do?",
        "options": ["Shake her hand firmly with a smile", "Bow instead of shaking hands", "Ignore the gesture and nod only", "Shake with your left hand"],
        "correct": 0,
        "explanation": "If an Emirati woman extends her hand, it is perfectly acceptable and respectful to shake it. The key rule is to wait for her to initiate."
    },
    {
        "question": "During Ramadan, you're in a shopping mall at 2 PM and feel thirsty. What should you do?",
        "options": ["Drink water discreetly in a corner", "Find a designated enclosed eating area or wait until sunset", "Step outside the mall to drink", "Ask a security guard where you can drink"],
        "correct": 1,
        "explanation": "During Ramadan, eating or drinking in public during daylight hours is illegal. Use designated enclosed areas in malls or wait until iftar."
    },
    {
        "question": "You're invited to an Emirati home for dinner. You finish your Arabic coffee. How do you signal you don't want more?",
        "options": ["Say 'No thank you' firmly", "Place the cup upside down", "Gently shake the empty cup side-to-side", "Push the cup away from you"],
        "correct": 2,
        "explanation": "Gently shaking your empty cup side-to-side is the traditional signal that you've had enough. Saying 'no' outright can be seen as impolite."
    },
    {
        "question": "You're at the Gold Souk and a vendor quotes AED 5,000 for a necklace. What's your first counter-offer?",
        "options": ["AED 4,500 (10% off)", "AED 2,500 (50% off)", "AED 1,000 (80% off)", "Accept the price immediately"],
        "correct": 1,
        "explanation": "In Dubai souks, start bargaining at 40-50% of the quoted price. The seller expects this and has built room for negotiation."
    },
    {
        "question": "You want to take a photo of a beautiful government building. Is this allowed?",
        "options": ["Yes, as long as you don't use flash", "Yes, but only from outside the perimeter", "No, photographing government buildings is prohibited", "Yes, if you have a tourist visa"],
        "correct": 2,
        "explanation": "Photographing government buildings, military installations, police stations, and airports is strictly prohibited and can lead to detention."
    },
    {
        "question": "You're at a business meeting with Emirati executives. When should you start discussing the deal?",
        "options": ["Immediately after handshakes", "After 5-10 minutes of small talk", "After building personal rapport over coffee and conversation", "Only when they bring it up first"],
        "correct": 2,
        "explanation": "Business in Dubai is relationship-driven. Significant social conversation precedes commercial discussion. Rushing to 'business' can damage the relationship."
    },
    {
        "question": "You're on the Dubai Metro and feel hungry. You have a sandwich in your bag. What do you do?",
        "options": ["Eat it quietly so no one notices", "Wait until you exit the station", "Eat it in the Gold Class cabin", "Ask a fellow passenger if it's okay"],
        "correct": 1,
        "explanation": "Eating and drinking on the Dubai Metro is strictly prohibited with fines of AED 100+. You must wait until you exit the station."
    },
    {
        "question": "An Emirati colleague invites you to iftar during Ramadan. You should:",
        "options": ["Decline politely as you're not Muslim", "Accept and bring a bottle of wine as a gift", "Accept and arrive 10-15 minutes before sunset", "Accept but eat before arriving so you're not hungry"],
        "correct": 2,
        "explanation": "An iftar invitation is a high honor. Accept if possible, arrive slightly before sunset, and wait for the host to signal the start of the meal."
    },
    {
        "question": "You're dining at a traditional Emirati restaurant. Which hand should you use to eat?",
        "options": ["Either hand is fine", "Your left hand", "Your right hand", "Use utensils regardless of what's served"],
        "correct": 2,
        "explanation": "Always use your right hand for eating in traditional settings. The left hand is considered unclean in Islamic culture."
    },
    {
        "question": "You witness a minor traffic accident. You want to post about it on social media with a photo. Should you?",
        "options": ["Yes, it's newsworthy", "Yes, but blur the license plates", "No, avoid posting about accidents or emergencies on social media", "Yes, but only on private stories"],
        "correct": 2,
        "explanation": "Posting about accidents or emergencies on social media can spread misinformation and may violate privacy laws."
    }
]

scenarios = [
    {
        "title": "The Business Meeting",
        "situation": "You've just arrived at a meeting with a senior Emirati business leader. He offers you Arabic coffee and dates. You don't drink coffee.",
        "options": [
            "Politely decline the coffee and ask for water instead",
            "Accept the coffee, take a small sip, and leave the rest",
            "Accept the coffee and dates with your right hand, take a small sip, and gently shake the cup when done",
            "Explain that you don't drink coffee for health reasons"
        ],
        "correct": 2,
        "explanation": "Accepting offered hospitality is crucial. Take a small sip of coffee (you don't have to finish), eat a date with your right hand, and shake the cup gently when done. Refusing outright is impolite."
    },
    {
        "title": "The Mall Encounter",
        "situation": "You're at Dubai Mall wearing a tank top and shorts. A security guard approaches you.",
        "options": [
            "Argue that Dubai is a modern city and you can wear what you want",
            "Apologize and ask where you can buy appropriate clothing",
            "Ignore the guard and continue shopping",
            "Tell the guard you'll leave the mall"
        ],
        "correct": 1,
        "explanation": "The correct response is to apologize and comply. Dubai Mall has a dress code requiring shoulders and knees to be covered. Arguing or ignoring security will escalate the situation."
    },
    {
        "title": "The Social Media Post",
        "situation": "You had a frustrating experience at a government office and want to vent on Twitter about the inefficiency.",
        "options": [
            "Post your honest opinion—freedom of speech",
            "Post but keep it vague without naming the office",
            "Discuss it privately with a trusted friend instead",
            "Post a sarcastic meme about government services"
        ],
        "correct": 2,
        "explanation": "Criticizing government services publicly, even vaguely or sarcastically, can lead to legal consequences. Discuss frustrations privately with trusted individuals only."
    },
    {
        "title": "The Iftar Invitation",
        "situation": "Your Emirati neighbor invites your family to iftar. You have young children who get hungry early.",
        "options": [
            "Feed the children before arriving so they don't fuss",
            "Bring snacks for the children to eat discreetly",
            "Explain the situation and decline the invitation",
            "Accept, arrive on time, and manage the children patiently until the host signals the meal start"
        ],
        "correct": 3,
        "explanation": "Accept the honor of the invitation. Arrive on time, manage children patiently, and wait for the host to signal the start of iftar. Do not eat before the host."
    },
    {
        "title": "The Souk Negotiation",
        "situation": "You're at the Spice Souk. After 20 minutes of friendly bargaining, you and the seller agree on AED 300 for a spice set. You then find a similar set for AED 250 at another stall.",
        "options": [
            "Go back to the first seller and ask for a lower price",
            "Buy from the second seller since it's cheaper",
            "Honor your agreement with the first seller and complete the purchase",
            "Tell the first seller about the cheaper price to renegotiate"
        ],
        "correct": 2,
        "explanation": "In Emirati culture, a verbal agreement is binding. Backing out after agreeing on a price is considered dishonorable and damages trust."
    }
]

# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:
    st.markdown("<h1 style='text-align: center; font-size: 1.5rem;'>🕌 Dubai Culture Compass</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #C9B896; font-size: 0.9rem;'>Your Complete Guide to Emirati Etiquette</p>", unsafe_allow_html=True)
    st.markdown("<hr style='border-color: rgba(212,175,55,0.3);'>", unsafe_allow_html=True)

    page = st.radio(
        "Navigate",
        ["🏠 Home", "📚 Etiquette Guide", "🧠 Knowledge Quiz", "🎭 Scenarios", "📊 Quick Reference", "🔍 Search"],
        label_visibility="collapsed"
    )

    st.markdown("<hr style='border-color: rgba(212,175,55,0.3);'>", unsafe_allow_html=True)

    # Progress tracker
    if 'quiz_score' not in st.session_state:
        st.session_state.quiz_score = 0
    if 'quiz_total' not in st.session_state:
        st.session_state.quiz_total = 0
    if 'scenario_score' not in st.session_state:
        st.session_state.scenario_score = 0
    if 'scenario_total' not in st.session_state:
        st.session_state.scenario_total = 0

    st.markdown("<h3 style='color: #D4AF37; font-size: 1rem;'>📈 Your Progress</h3>", unsafe_allow_html=True)

    total_q = st.session_state.quiz_total + st.session_state.scenario_total
    total_correct = st.session_state.quiz_score + st.session_state.scenario_score

    if total_q > 0:
        progress_pct = (total_correct / total_q) * 100
        st.progress(progress_pct / 100)
        st.markdown(f"<p style='color: #C9B896; font-size: 0.85rem;'>Score: {total_correct}/{total_q} ({progress_pct:.0f}%)</p>", unsafe_allow_html=True)
    else:
        st.progress(0)
        st.markdown("<p style='color: #C9B896; font-size: 0.85rem;'>Start quizzes to track progress</p>", unsafe_allow_html=True)

    st.markdown("<hr style='border-color: rgba(212,175,55,0.3);'>", unsafe_allow_html=True)
    st.markdown("<p style='color: #C9B896; font-size: 0.75rem; text-align: center;'>Built with ❤️ for cultural understanding</p>", unsafe_allow_html=True)

# ============================================================
# HOME PAGE
# ============================================================

if page == "🏠 Home":
    st.markdown("""
    <div class='hero-container'>
        <h1 class='hero-title'>🕌 DUBAI CULTURE COMPASS</h1>
        <p class='hero-subtitle'>Your Comprehensive Guide to Navigating Emirati Society with Grace & Respect</p>
        <p class='hero-arabic'>مرحباً بكم في دبي</p>
        <p style='color: #C9B896; font-size: 0.9rem; margin-top: 20px; position: relative; z-index: 1;'>Welcome to Dubai</p>
    </div>
    """, unsafe_allow_html=True)

    # Stats row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-value'>9</div>
            <div class='metric-label'>Etiquette Categories</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-value'>50+</div>
            <div class='metric-label'>Detailed Topics</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-value'>10</div>
            <div class='metric-label'>Quiz Questions</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-value'>5</div>
            <div class='metric-label'>Real Scenarios</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Featured sections
    st.markdown("<h2 style='text-align: center;'>Explore the Guide</h2>", unsafe_allow_html=True)

    cols = st.columns(3)
    features = [
        ("🤝", "Social Etiquette", "Greetings, body language, hospitality", "#D4AF37"),
        ("🌙", "Ramadan Rules", "Fasting, iftar, business conduct", "#B76E79"),
        ("🏛️", "Political Awareness", "Speech, photography, legal compliance", "#B76E79"),
        ("💼", "Business Culture", "Work week, relationships, negotiations", "#D4AF37"),
        ("👔", "Dress Code", "Public spaces, workplace, religious sites", "#2E8B8B"),
        ("🚇", "Transportation", "Metro rules, driving, taxis", "#2E8B57"),
    ]

    for i, (icon, title, desc, color) in enumerate(features):
        with cols[i % 3]:
            st.markdown(f"""
            <div class='etiquette-card' style='border-left-color: {color};'>
                <div class='card-header'>
                    <span style='font-size: 2rem;'>{icon}</span>
                    <h3 style='color: #F4E4BC; margin: 0; font-size: 1.1rem;'>{title}</h3>
                </div>
                <p style='color: #C9B896; font-size: 0.9rem;'>{desc}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Quick do's and don'ts
    st.markdown("<h2 style='text-align: center;'>Quick Do's & Don'ts</h2>", unsafe_allow_html=True)

    col_do, col_dont = st.columns(2)
    with col_do:
        st.markdown("""
        <div class='do-card'>
            <h3 style='color: #2E8B57; margin-bottom: 15px;'>✅ DO</h3>
            <ul style='color: #E8DCC8; line-height: 2;'>
                <li>Dress modestly in public (shoulders & knees covered)</li>
                <li>Use your right hand for eating and greeting</li>
                <li>Accept Arabic coffee and dates when offered</li>
                <li>Build personal relationships before business</li>
                <li>Respect prayer times and religious practices</li>
                <li>Ask permission before photographing people</li>
                <li>Remain calm and composed in all situations</li>
                <li>Greet with "As-salamu alaykum" when appropriate</li>
                <li>Remove shoes when entering homes</li>
                <li>Use licensed taxis and official transport</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col_dont:
        st.markdown("""
        <div class='dont-card'>
            <h3 style='color: #B76E79; margin-bottom: 15px;'>❌ DON'T</h3>
            <ul style='color: #E8DCC8; line-height: 2;'>
                <li>Public displays of affection (kissing, hugging)</li>
                <li>Eat/drink/smoke in public during Ramadan daylight</li>
                <li>Use profanity or rude gestures (criminal offense)</li>
                <li>Criticize the government, ruling family, or Islam</li>
                <li>Photograph government buildings or military sites</li>
                <li>Be visibly intoxicated in public</li>
                <li>Point the sole of your foot at anyone</li>
                <li>Force physical contact with opposite gender</li>
                <li>Back out of a bargain after agreeing on price</li>
                <li>Discuss politics with strangers or online</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

# ============================================================
# ETIQUETTE GUIDE
# ============================================================

elif page == "📚 Etiquette Guide":
    st.markdown("<h1 style='text-align: center;'>📚 Complete Etiquette Guide</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #C9B896;'>Deep dive into every aspect of Dubai etiquette</p>", unsafe_allow_html=True)

    # Category selector
    categories = list(etiquette_data.keys())
    selected_category = st.selectbox(
        "Select a Category",
        categories,
        format_func=lambda x: f"{etiquette_data[x]['icon']} {x}"
    )

    cat_data = etiquette_data[selected_category]

    st.markdown(f"""
    <div style='text-align: center; margin: 20px 0;'>
        <span style='font-size: 3rem;'>{cat_data['icon']}</span>
        <p style='color: #C9B896; font-size: 1.1rem;'>{cat_data['description']}</p>
    </div>
    """, unsafe_allow_html=True)

    # Display sections
    for section in cat_data["sections"]:
        st.markdown(section["content"], unsafe_allow_html=True)

    # Related tips
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<h3 style='color: #D4AF37;'>🔗 Related Categories</h3>", unsafe_allow_html=True)

    related = [c for c in categories if c != selected_category][:3]
    cols = st.columns(3)
    for i, rel_cat in enumerate(related):
        with cols[i]:
            rel_data = etiquette_data[rel_cat]
            st.markdown(f"""
            <div class='etiquette-card' style='border-left-color: {rel_data['color']};'>
                <div class='card-header'>
                    <span style='font-size: 1.5rem;'>{rel_data['icon']}</span>
                    <h3 style='color: #F4E4BC; margin: 0; font-size: 0.9rem;'>{rel_cat}</h3>
                </div>
                <p style='color: #C9B896; font-size: 0.8rem;'>{rel_data['description']}</p>
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# KNOWLEDGE QUIZ
# ============================================================

elif page == "🧠 Knowledge Quiz":
    st.markdown("<h1 style='text-align: center;'>🧠 Knowledge Quiz</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #C9B896;'>Test your understanding of Dubai etiquette</p>", unsafe_allow_html=True)

    if 'quiz_current' not in st.session_state:
        st.session_state.quiz_current = 0
    if 'quiz_answers' not in st.session_state:
        st.session_state.quiz_answers = {}
    if 'quiz_submitted' not in st.session_state:
        st.session_state.quiz_submitted = False

    # Quiz controls
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.button("🔄 Reset Quiz"):
            st.session_state.quiz_current = 0
            st.session_state.quiz_answers = {}
            st.session_state.quiz_submitted = False
            st.rerun()
    with col3:
        if st.session_state.quiz_current > 0 and not st.session_state.quiz_submitted:
            if st.button("⬅️ Previous"):
                st.session_state.quiz_current -= 1
                st.rerun()

    current_q = st.session_state.quiz_current

    if current_q < len(quiz_questions):
        q = quiz_questions[current_q]

        # Progress
        progress = (current_q / len(quiz_questions)) * 100
        st.progress(progress / 100)
        st.markdown(f"<p style='color: #C9B896; text-align: center;'>Question {current_q + 1} of {len(quiz_questions)}</p>", unsafe_allow_html=True)

        # Question card
        st.markdown(f"""
        <div class='scenario-card'>
            <div class='scenario-number'>{current_q + 1}</div>
            <h3 style='color: #F4E4BC; margin-bottom: 20px;'>{q['question']}</h3>
        </div>
        """, unsafe_allow_html=True)

        # Options
        for i, option in enumerate(q['options']):
            if st.button(f"{chr(65+i)}. {option}", key=f"quiz_opt_{current_q}_{i}", use_container_width=True):
                st.session_state.quiz_answers[current_q] = i
                if current_q < len(quiz_questions) - 1:
                    st.session_state.quiz_current += 1
                else:
                    st.session_state.quiz_submitted = True
                st.rerun()

        # Show selected answer
        if current_q in st.session_state.quiz_answers:
            selected = st.session_state.quiz_answers[current_q]
            is_correct = selected == q['correct']

            if is_correct:
                st.markdown(f"""
                <div class='success-box'>
                    <p style='color: #E8DCC8;'><strong>✅ Correct!</strong> {q['explanation']}</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class='warning-box'>
                    <p style='color: #E8DCC8;'><strong>❌ Not quite.</strong> {q['explanation']}</p>
                </div>
                """, unsafe_allow_html=True)

            if current_q < len(quiz_questions) - 1:
                if st.button("Next Question ➡️", use_container_width=True):
                    st.session_state.quiz_current += 1
                    st.rerun()
    else:
        # Quiz complete
        correct_count = sum(1 for i, q in enumerate(quiz_questions) 
                          if i in st.session_state.quiz_answers and 
                          st.session_state.quiz_answers[i] == q['correct'])

        st.session_state.quiz_score = correct_count
        st.session_state.quiz_total = len(quiz_questions)

        st.markdown(f"""
        <div class='hero-container'>
            <h2 style='color: #D4AF37;'>🎉 Quiz Complete!</h2>
            <p style='color: #E8DCC8; font-size: 1.5rem;'>You scored <strong style='color: #D4AF37;'>{correct_count}/{len(quiz_questions)}</strong></p>
            <p style='color: #C9B896;'>{"Excellent! You're ready for Dubai! 🌟" if correct_count >= 8 else "Good effort! Review the guide to improve. 📚" if correct_count >= 5 else "Keep studying! Dubai's culture is rich and rewarding. 💪"}</p>
        </div>
        """, unsafe_allow_html=True)

        # Review answers
        st.markdown("<h3 style='color: #D4AF37;'>📋 Review Your Answers</h3>", unsafe_allow_html=True)
        for i, q in enumerate(quiz_questions):
            user_ans = st.session_state.quiz_answers.get(i, -1)
            is_correct = user_ans == q['correct']
            status = "✅" if is_correct else "❌"
            st.markdown(f"""
            <div class='etiquette-card' style='border-left-color: {"#2E8B57" if is_correct else "#B76E79"};'>
                <p style='color: #E8DCC8;'><strong>{status} Q{i+1}:</strong> {q['question']}</p>
                <p style='color: #C9B896; font-size: 0.9rem;'>Your answer: {q['options'][user_ans] if user_ans >= 0 else 'Not answered'}</p>
                <p style='color: #C9B896; font-size: 0.9rem;'>Correct answer: {q['options'][q['correct']]}</p>
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# SCENARIOS
# ============================================================

elif page == "🎭 Scenarios":
    st.markdown("<h1 style='text-align: center;'>🎭 Real-Life Scenarios</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #C9B896;'>Navigate tricky situations like a pro</p>", unsafe_allow_html=True)

    if 'scenario_current' not in st.session_state:
        st.session_state.scenario_current = 0
    if 'scenario_answers' not in st.session_state:
        st.session_state.scenario_answers = {}
    if 'scenario_submitted' not in st.session_state:
        st.session_state.scenario_submitted = False

    # Controls
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.button("🔄 Reset Scenarios"):
            st.session_state.scenario_current = 0
            st.session_state.scenario_answers = {}
            st.session_state.scenario_submitted = False
            st.rerun()
    with col3:
        if st.session_state.scenario_current > 0 and not st.session_state.scenario_submitted:
            if st.button("⬅️ Previous"):
                st.session_state.scenario_current -= 1
                st.rerun()

    current_s = st.session_state.scenario_current

    if current_s < len(scenarios):
        s = scenarios[current_s]

        # Progress
        progress = (current_s / len(scenarios)) * 100
        st.progress(progress / 100)
        st.markdown(f"<p style='color: #C9B896; text-align: center;'>Scenario {current_s + 1} of {len(scenarios)}</p>", unsafe_allow_html=True)

        # Scenario card
        st.markdown(f"""
        <div class='scenario-card'>
            <div class='scenario-number'>{current_s + 1}</div>
            <h3 style='color: #F4E4BC; margin-bottom: 10px;'>📖 {s['title']}</h3>
            <p style='color: #E8DCC8; font-size: 1.1rem; line-height: 1.8;'>{s['situation']}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<p style='color: #D4AF37; font-weight: 600;'>What do you do?</p>", unsafe_allow_html=True)

        # Options
        for i, option in enumerate(s['options']):
            if st.button(f"{chr(65+i)}. {option}", key=f"scen_opt_{current_s}_{i}", use_container_width=True):
                st.session_state.scenario_answers[current_s] = i
                if current_s < len(scenarios) - 1:
                    st.session_state.scenario_current += 1
                else:
                    st.session_state.scenario_submitted = True
                st.rerun()

        # Show selected answer
        if current_s in st.session_state.scenario_answers:
            selected = st.session_state.scenario_answers[current_s]
            is_correct = selected == s['correct']

            if is_correct:
                st.markdown(f"""
                <div class='success-box'>
                    <p style='color: #E8DCC8;'><strong>✅ Perfect choice!</strong> {s['explanation']}</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class='warning-box'>
                    <p style='color: #E8DCC8;'><strong>❌ Not the best approach.</strong> {s['explanation']}</p>
                </div>
                """, unsafe_allow_html=True)

            if current_s < len(scenarios) - 1:
                if st.button("Next Scenario ➡️", use_container_width=True):
                    st.session_state.scenario_current += 1
                    st.rerun()
    else:
        # All scenarios complete
        correct_count = sum(1 for i, s in enumerate(scenarios) 
                          if i in st.session_state.scenario_answers and 
                          st.session_state.scenario_answers[i] == s['correct'])

        st.session_state.scenario_score = correct_count
        st.session_state.scenario_total = len(scenarios)

        st.markdown(f"""
        <div class='hero-container'>
            <h2 style='color: #D4AF37;'>🎭 All Scenarios Complete!</h2>
            <p style='color: #E8DCC8; font-size: 1.5rem;'>You navigated <strong style='color: #D4AF37;'>{correct_count}/{len(scenarios)}</strong> scenarios correctly</p>
            <p style='color: #C9B896;'>{"Outstanding cultural awareness! 🏆" if correct_count >= 4 else "Good instincts! Keep learning. 📖" if correct_count >= 2 else "These scenarios help build real-world skills. Keep practicing! 💪"}</p>
        </div>
        """, unsafe_allow_html=True)

        # Review
        st.markdown("<h3 style='color: #D4AF37;'>📋 Scenario Review</h3>", unsafe_allow_html=True)
        for i, s in enumerate(scenarios):
            user_ans = st.session_state.scenario_answers.get(i, -1)
            is_correct = user_ans == s['correct']
            status = "✅" if is_correct else "❌"
            st.markdown(f"""
            <div class='etiquette-card' style='border-left-color: {"#2E8B57" if is_correct else "#B76E79"};'>
                <p style='color: #E8DCC8;'><strong>{status} Scenario {i+1}:</strong> {s['title']}</p>
                <p style='color: #C9B896; font-size: 0.9rem;'>Your choice: {s['options'][user_ans] if user_ans >= 0 else 'Not answered'}</p>
                <p style='color: #C9B896; font-size: 0.9rem;'>Best choice: {s['options'][s['correct']]}</p>
            </div>
            """, unsafe_allow_html=True)

# ============================================================
# QUICK REFERENCE
# ============================================================

elif page == "📊 Quick Reference":
    st.markdown("<h1 style='text-align: center;'>📊 Quick Reference Guide</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #C9B896;'>Essential information at a glance</p>", unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs(["🚨 Critical Rules", "💰 Fines & Penalties", "📞 Emergency Numbers", "🗓️ Calendar"])

    with tab1:
        st.markdown("<h3 style='color: #B76E79;'>Rules That Can Get You Arrested</h3>", unsafe_allow_html=True)
        st.markdown("""
        <div class='warning-box'>
            <ul style='color: #E8DCC8; line-height: 2;'>
                <li><strong>Public intoxication</strong> - Even if alcohol was consumed legally</li>
                <li><strong>Drug possession</strong> - Zero tolerance, including trace amounts</li>
                <li><strong>Swearing or rude gestures</strong> - In person, online, or in messages</li>
                <li><strong>Criticizing Islam or the government</strong> - Including on social media</li>
                <li><strong>Public displays of affection</strong> - Kissing, hugging, or more</li>
                <li><strong>Photographing government buildings</strong> - Military, police, airports</li>
                <li><strong>Driving under the influence</strong> - ANY alcohol in system</li>
                <li><strong>Public eating during Ramadan</strong> - Daylight hours</li>
                <li><strong>Cross-dressing</strong> - Strictly prohibited</li>
                <li><strong>Sharing controversial content online</strong> - Even in private chats</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<h3 style='color: #2E8B57;'>Rules That Show Deep Respect</h3>", unsafe_allow_html=True)
        st.markdown("""
        <div class='success-box'>
            <ul style='color: #E8DCC8; line-height: 2;'>
                <li><strong>Dress modestly</strong> - Shoulders and knees covered in public</li>
                <li><strong>Use right hand</strong> - For eating, greeting, giving/receiving</li>
                <li><strong>Accept hospitality</strong> - Coffee, dates, and invitations</li>
                <li><strong>Wait for opposite gender</strong> - To initiate physical contact</li>
                <li><strong>Remove shoes</strong> - When entering homes</li>
                <li><strong>Respect prayer times</strong> - Lower volume near mosques</li>
                <li><strong>Ask before photographing</strong> - Especially women and children</li>
                <li><strong>Greet with "As-salamu alaykum"</strong> - When appropriate</li>
                <li><strong>Build relationships first</strong> - In business settings</li>
                <li><strong>Remain calm</strong> - In all situations, especially conflicts</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with tab2:
        st.markdown("<h3 style='color: #D4AF37;'>Common Fines & Penalties</h3>", unsafe_allow_html=True)

        fines_data = [
            ("Metro eating/drinking", "AED 100+"),
            ("Metro smoking", "AED 200+"),
            ("Metro chewing gum", "AED 100+"),
            ("Public eating during Ramadan", "AED 500-2,000"),
            ("Swearing in public", "AED 250,000+ / jail"),
            ("Rude gestures", "AED 3,000+ / deportation"),
            ("Public intoxication", "AED 2,000+ / jail / deportation"),
            ("DUI (any alcohol)", "AED 20,000+ / jail / license suspension"),
            ("Speeding (exceeding buffer)", "AED 300-3,000"),
            ("No seatbelt", "AED 400 + 4 black points"),
            ("Using phone while driving", "AED 800 + 4 black points"),
            ("Illegal drone operation", "AED 50,000+"),
            ("Photographing restricted areas", "Detention / prosecution"),
            ("Drug possession", "Imprisonment / deportation"),
        ]

        for offense, penalty in fines_data:
            st.markdown(f"""
            <div class='etiquette-card' style='border-left-color: #B76E79;'>
                <div style='display: flex; justify-content: space-between; align-items: center;'>
                    <span style='color: #E8DCC8;'>{offense}</span>
                    <span class='badge badge-red'>{penalty}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with tab3:
        st.markdown("<h3 style='color: #2E8B8B;'>Emergency & Important Numbers</h3>", unsafe_allow_html=True)

        emergency_data = [
            ("🚔 Police", "999"),
            ("🚑 Ambulance", "998"),
            ("🔥 Fire Department", "997"),
            ("🆘 Coast Guard", "996"),
            ("⚡ Electricity Emergency", "991"),
            ("💧 Water Emergency", "922"),
            ("🚗 Roadside Assistance (Dubai Police)", "800 4357"),
            ("📞 Tourist Security", "800 4888"),
            ("🏥 Health Authority (DHA)", "800 342"),
            ("✈️ Dubai Airport", "04 295 1111"),
        ]

        for service, number in emergency_data:
            st.markdown(f"""
            <div class='etiquette-card' style='border-left-color: #2E8B8B;'>
                <div style='display: flex; justify-content: space-between; align-items: center;'>
                    <span style='color: #E8DCC8; font-size: 1.1rem;'>{service}</span>
                    <span style='color: #D4AF37; font-size: 1.3rem; font-weight: 700;'>{number}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

    with tab4:
        st.markdown("<h3 style='color: #D4AF37;'>UAE Public Holidays 2026</h3>", unsafe_allow_html=True)

        holidays = [
            ("New Year's Day", "January 1, 2026", "🎆"),
            ("Eid al-Fitr", "Expected March 20-23, 2026", "🌙"),
            ("Arafat Day", "Expected June 26, 2026", "🕋"),
            ("Eid al-Adha", "Expected June 27-30, 2026", "🐑"),
            ("Islamic New Year", "Expected July 17, 2026", "📅"),
            ("Prophet's Birthday", "Expected October 5, 2026", "🎂"),
            ("UAE National Day", "December 2-3, 2026", "🇦🇪"),
        ]

        for holiday, date, icon in holidays:
            st.markdown(f"""
            <div class='etiquette-card'>
                <div style='display: flex; align-items: center; gap: 15px;'>
                    <span style='font-size: 2rem;'>{icon}</span>
                    <div>
                        <p style='color: #F4E4BC; font-weight: 600; margin: 0;'>{holiday}</p>
                        <p style='color: #C9B896; margin: 0;'>{date}</p>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<div class='tip-box'><p style='color: #E8DCC8; margin-top: 10px;'><strong>Note:</strong> Islamic holidays follow the lunar calendar and dates are approximate until officially announced.</p></div>", unsafe_allow_html=True)

# ============================================================
# SEARCH
# ============================================================

elif page == "🔍 Search":
    st.markdown("<h1 style='text-align: center;'>🔍 Search the Guide</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #C9B896;'>Find specific etiquette rules instantly</p>", unsafe_allow_html=True)

    search_term = st.text_input("Enter a keyword (e.g., 'handshake', 'Ramadan', 'photo', 'alcohol')", placeholder="Type to search...")

    if search_term:
        search_term = search_term.lower()
        results = []

        for cat_name, cat_data in etiquette_data.items():
            for section in cat_data["sections"]:
                if search_term in section["title"].lower() or search_term in section["content"].lower():
                    results.append((cat_name, cat_data["icon"], section["title"], section["content"]))

        # Also search quiz questions
        for q in quiz_questions:
            if search_term in q["question"].lower() or any(search_term in opt.lower() for opt in q["options"]):
                results.append(("Quiz Question", "🧠", q["question"], f"<p style='color: #C9B896;'>Correct answer: {q['options'][q['correct']]}</p><p style='color: #C9B896;'>{q['explanation']}</p>"))

        if results:
            st.markdown(f"<p style='color: #D4AF37;'>Found {len(results)} result(s):</p>", unsafe_allow_html=True)
            for cat_name, icon, title, content in results:
                st.markdown(f"""
                <div class='etiquette-card'>
                    <div class='card-header'>
                        <span style='font-size: 1.5rem;'>{icon}</span>
                        <div>
                            <p style='color: #C9B896; font-size: 0.8rem; margin: 0;'>{cat_name}</p>
                            <h3 style='color: #F4E4BC; margin: 0; font-size: 1.1rem;'>{title}</h3>
                        </div>
                    </div>
                    {content}
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class='warning-box'>
                <p style='color: #E8DCC8;'><strong>No results found.</strong> Try searching for: handshake, Ramadan, dress, photo, alcohol, business, greeting, mosque, iftar, or metro.</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        # Show popular searches
        st.markdown("<h3 style='color: #D4AF37;'>Popular Searches</h3>", unsafe_allow_html=True)
        popular = ["handshake", "Ramadan", "dress code", "photography", "alcohol", "business meeting", "tipping", "metro"]
        cols = st.columns(4)
        for i, term in enumerate(popular):
            with cols[i % 4]:
                if st.button(f"🔍 {term.title()}", key=f"search_{term}", use_container_width=True):
                    st.session_state.search_term = term
                    st.rerun()