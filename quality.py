import streamlit as st
import random
import time

# ==============================
# PAGE CONFIGURATION
# ==============================
st.set_page_config(
    page_title="Quality Dimensions Workshop",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==============================
# MODERN CSS
# ==============================
st.markdown("""
<style>
    * { margin:0; padding:0; box-sizing:border-box; font-family:'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
    body { background:#fafbff; color:#1e293b; line-height:1.6; }
    h1 { 
        font-size:2.8rem; 
        font-weight:800; 
        background:linear-gradient(135deg, #4f46e5, #7c3aed);
        -webkit-background-clip:text; 
        background-clip:text; 
        color:transparent; 
        text-align:center; 
        margin:1.8rem 0;
    }
    h2 { 
        font-size:1.9rem; 
        font-weight:700; 
        color:#3730a3; 
        margin:1.6rem 0 1.1rem; 
        padding-bottom:0.5rem; 
        border-bottom:2px solid #e0e7ff;
    }
    h3 { 
        font-size:1.5rem; 
        font-weight:600; 
        color:#4f46e5; 
        margin:1.3rem 0 0.8rem;
    }
    .modern-card {
        background:white; 
        border-radius:16px; 
        padding:1.6rem; 
        margin:1.4rem 0; 
        box-shadow:0 4px 20px rgba(79,70,229,0.08);
        border:1px solid #f0f4ff;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .modern-card:hover {
        transform: translateY(-2px);
        box-shadow:0 6px 25px rgba(79,70,229,0.15);
    }
    .stButton>button {
        background:linear-gradient(135deg, #4f46e5, #7c3aed); 
        color:white; 
        border:none; 
        border-radius:12px; 
        padding:0.8rem 1.8rem; 
        font-weight:600; 
        font-size:1.05rem;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(79,70,229,0.3);
    }
    .quiz-section {
        background:linear-gradient(135deg, #fef7ff, #faf5ff); 
        padding:2rem; 
        border-radius:16px; 
        margin:2rem 0; 
        border:2px solid #e9d5ff;
    }
    .quiz-question {
        background:#f8fafc; 
        padding:1.5rem; 
        border-radius:12px; 
        margin:1rem 0; 
        border-left:4px solid #4f46e5;
    }
    .activity-section {
        background:linear-gradient(135deg, #f0f9ff, #e0f2fe);
        padding:2rem;
        border-radius:16px;
        margin:2rem 0;
        border:2px solid #0ea5e9;
    }
    .dimension-card {
        background: linear-gradient(135deg, #f0fdf4, #dcfce7);
        border-left: 4px solid #10b981;
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 8px;
    }
    .example-box {
        background: #fffbeb;
        border-left: 4px solid #f59e0b;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 8px;
        font-style: italic;
    }
    .quality-line {
        background: linear-gradient(90deg, #ef4444, #f59e0b, #10b981);
        height: 8px;
        border-radius: 4px;
        margin: 1rem 0;
        position: relative;
    }
    .quality-marker {
        position: absolute;
        top: -8px;
        width: 24px;
        height: 24px;
        background: #4f46e5;
        border-radius: 50%;
        transform: translateX(-50%);
        transition: left 0.5s ease;
    }
    .timer-box {
        background: linear-gradient(135deg, #fffbeb, #fef3c7);
        border: 2px solid #d97706;
        border-radius: 12px;
        padding: 1rem;
        text-align: center;
        font-size: 2rem;
        font-weight: bold;
        margin: 1rem 0;
    }
    .score-display {
        background: linear-gradient(135deg, #ecfdf5, #d1fae5);
        border: 2px solid #10b981;
        border-radius: 12px;
        padding: 1rem;
        text-align: center;
        margin: 1rem 0;
    }
    .participant-card {
        background: white;
        border-radius: 12px;
        padding: 1rem;
        margin: 0.5rem 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        border-left: 4px solid #8b5cf6;
    }
    #MainMenu, footer, header { visibility:hidden !important; }
</style>
""", unsafe_allow_html=True)

# ==============================
# TITLE
# ==============================
st.title("✨ Quality Dimensions Interactive Workshop")
st.markdown("<div style='text-align:center; margin-bottom:2rem; color:#64748b;'>Master quality concepts through engaging activities, quizzes, and collaborative projects!</div>", unsafe_allow_html=True)

# ==============================
# SLIDES / TABS
# ==============================
slide_names = [
    "🎯 Introduction", 
    "📊 Dimensions of Quality", 
    "🎮 Quality Line Activity", 
    "🧠 Interactive Quiz", 
    "🚀 Build Your Project", 
    "🤝 Pair Activities", 
    "🏆 Summary & Takeaways"
]

tabs = st.tabs(slide_names)

# ==============================
# SLIDE 0: INTRODUCTION
# ==============================
with tabs[0]:
    st.markdown("""
    <div class="modern-card">
        <h2>Welcome to the Quality Dimensions Workshop! 🎉</h2>
        <p>This interactive workshop will transform how you think about quality in products and services. Get ready for an engaging learning experience!</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="modern-card">
            <h3>🎯 What You'll Learn</h3>
            <ul>
                <li>🔍 <strong>7 Key Dimensions</strong> of quality</li>
                <li>🎯 <strong>Practical evaluation</strong> techniques</li>
                <li>🤝 <strong>Collaborative analysis</strong> methods</li>
                <li>💡 <strong>Real-world application</strong> strategies</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="modern-card">
            <h3>🚀 Workshop Activities</h3>
            <ul>
                <li>📊 <strong>Quality Line</strong> - Visual evaluation game</li>
                <li>🧠 <strong>Interactive Quiz</strong> - Test your knowledge</li>
                <li>🚀 <strong>Project Building</strong> - Apply concepts</li>
                <li>🤝 <strong>Pair Activities</strong> - Collaborative learning</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Icebreaker Activity
    st.markdown("""
    <div class="activity-section">
        <h3>🎯 Quick Icebreaker</h3>
        <p><strong>Think of your favorite product:</strong> What makes it high quality? Share one feature!</p>
    </div>
    """, unsafe_allow_html=True)
    
    user_input = st.text_input("💬 Your favorite quality feature:", placeholder="e.g., Long battery life, Comfortable design...")
    if user_input:
        st.success(f"🎉 Great insight! '{user_input}' is an excellent quality feature!")

# ==============================
# SLIDE 1: DIMENSIONS OF QUALITY
# ==============================
with tabs[1]:
    st.markdown("""
    <div class="modern-card">
        <h2>📊 The 7 Dimensions of Quality</h2>
        <p>Quality isn't just one thing - it's a combination of multiple factors that determine overall excellence.</p>
    </div>
    """, unsafe_allow_html=True)
    
    dimensions = [
        {
            "name": "🎯 Performance",
            "description": "How well the product performs its primary function",
            "examples": ["Battery life of a phone", "Speed of a computer", "Fuel efficiency of a car"]
        },
        {
            "name": "🛡️ Reliability",
            "description": "Consistency of performance over time and under various conditions",
            "examples": ["A car that starts every time", "Software that rarely crashes", "Watch that keeps accurate time"]
        },
        {
            "name": "⏳ Durability",
            "description": "Lifespan and resistance to wear under normal use conditions",
            "examples": ["Backpack that lasts for years", "Shoes with long-lasting soles", "Furniture that withstands daily use"]
        },
        {
            "name": "✨ Features",
            "description": "Extra characteristics and functionalities that add value",
            "examples": ["Camera features on a phone", "Smart home integrations", "Additional software tools"]
        },
        {
            "name": "🎨 Aesthetics",
            "description": "Visual appeal, design, look, and feel of the product",
            "examples": ["Sleek smartphone design", "Comfortable ergonomic chair", "Beautiful website interface"]
        },
        {
            "name": "🔧 Serviceability",
            "description": "Ease of maintenance, repair, and customer support",
            "examples": ["Easy-to-replace phone battery", "Available spare parts", "Responsive customer service"]
        },
        {
            "name": "📏 Conformance",
            "description": "Compliance with standards, specifications, and regulations",
            "examples": ["Safety standards compliance", "Industry certifications", "Environmental regulations"]
        }
    ]
    
    # Display dimensions in an interactive way
    selected_dimension = st.selectbox(
        "🔍 Select a dimension to explore in detail:",
        [dim["name"] for dim in dimensions]
    )
    
    selected_data = next(dim for dim in dimensions if dim["name"] == selected_dimension)
    
    st.markdown(f"""
    <div class="dimension-card">
        <h3>{selected_data['name']}</h3>
        <p><strong>Definition:</strong> {selected_data['description']}</p>
        <p><strong>Real-world examples:</strong></p>
        <ul>
            <li>{'</li><li>'.join(selected_data['examples'])}</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick understanding check
    st.markdown("""
    <div class="quiz-question">
        <h4>💡 Quick Check</h4>
        <p><strong>Which dimension would you use to evaluate:</strong> "A laptop that has a beautiful design but gets very hot during use?"</p>
    </div>
    """, unsafe_allow_html=True)
    
    answer = st.radio("", ["Performance", "Aesthetics", "Reliability", "Durability"], key="quick_check")
    if answer == "Performance":
        st.success("✅ Correct! The heating issue relates to performance.")
    elif answer:
        st.info("💡 Think about what aspect is being affected by the heating issue.")

# ==============================
# SLIDE 2: QUALITY LINE ACTIVITY
# ==============================
with tabs[2]:
    st.markdown("""
    <div class="activity-section">
        <h2>🎮 Quality Line Activity</h2>
        <p>Step onto the imaginary quality line! Judge products based on their overall quality and see where you stand.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize session state
    if 'example_index' not in st.session_state:
        st.session_state.example_index = 0
    if 'user_position' not in st.session_state:
        st.session_state.user_position = 50
    if 'scores' not in st.session_state:
        st.session_state.scores = []
    
    examples = [
        {
            "text": "Well-designed phone but poor battery life",
            "analysis": "Aesthetics: High, Performance: Low"
        },
        {
            "text": "Cheap backpack but very durable",
            "analysis": "Cost: Low, Durability: High"
        },
        {
            "text": "Expensive laptop but slow performance",
            "analysis": "Cost: High, Performance: Low"
        },
        {
            "text": "Local T-shirt, soft material and good stitching",
            "analysis": "Aesthetics: High, Durability: Medium"
        },
        {
            "text": "Fast-food burger, tasty but unhealthy",
            "analysis": "Features: High, Conformance: Low (nutrition)"
        },
        {
            "text": "Luxury watch, precise but scratches easily",
            "analysis": "Performance: High, Durability: Low"
        },
        {
            "text": "Budget headphones, very noisy",
            "analysis": "Cost: Low, Performance: Low"
        },
        {
            "text": "High-end headphones, great sound and comfortable",
            "analysis": "Performance: High, Aesthetics: High"
        },
        {
            "text": "Plastic cup, cheap and leaks easily",
            "analysis": "Cost: Low, Performance: Low"
        },
        {
            "text": "Sustainable backpack, eco-friendly but slightly heavy",
            "analysis": "Conformance: High, Performance: Medium"
        }
    ]
    
    current_example = examples[st.session_state.example_index]
    
    st.markdown(f"""
    <div class="quiz-question">
        <h3>Current Product:</h3>
        <p style='font-size: 1.3rem; font-weight: bold;'>"{current_example['text']}"</p>
        <p><em>Where would you place this on the quality line?</em></p>
    </div>
    """, unsafe_allow_html=True)
    
    # Interactive quality line
    st.markdown("""
    <div style='text-align: center; margin: 2rem 0;'>
        <div style='display: flex; justify-content: space-between; margin-bottom: 0.5rem;'>
            <span>⬅️ Low Quality</span>
            <span>➖ Medium Quality</span>
            <span>➡️ High Quality</span>
        </div>
        <div class='quality-line'>
            <div class='quality-marker' style='left: {0}%;'></div>
        </div>
    </div>
    """.format(st.session_state.user_position), unsafe_allow_html=True)
    
    # Position controls
    col1, col2, col3, col4 = st.columns([1, 1, 1, 1])
    
    with col1:
        if st.button("⬅️ Low Quality", use_container_width=True):
            st.session_state.user_position = 10
            st.session_state.scores.append(1)
            st.session_state.example_index = (st.session_state.example_index + 1) % len(examples)
            st.rerun()
    
    with col2:
        if st.button("⬇️ Medium-Low", use_container_width=True):
            st.session_state.user_position = 30
            st.session_state.scores.append(2)
            st.session_state.example_index = (st.session_state.example_index + 1) % len(examples)
            st.rerun()
    
    with col3:
        if st.button("⬆️ Medium-High", use_container_width=True):
            st.session_state.user_position = 70
            st.session_state.scores.append(3)
            st.session_state.example_index = (st.session_state.example_index + 1) % len(examples)
            st.rerun()
    
    with col4:
        if st.button("➡️ High Quality", use_container_width=True):
            st.session_state.user_position = 90
            st.session_state.scores.append(4)
            st.session_state.example_index = (st.session_state.example_index + 1) % len(examples)
            st.rerun()
    
    # Analysis and progress
    if st.session_state.scores:
        avg_score = sum(st.session_state.scores) / len(st.session_state.scores)
        st.markdown(f"""
        <div class="score-display">
            <h4>📈 Your Quality Judgment Profile</h4>
            <p>Examples evaluated: <strong>{len(st.session_state.scores)}</strong></p>
            <p>Average rating: <strong>{avg_score:.1f}/4</strong></p>
            <progress value="{avg_score}" max="4" style="width: 100%; height: 20px;"></progress>
        </div>
        """, unsafe_allow_html=True)
    
    # Show analysis of current example
    with st.expander("🔍 See Quality Analysis"):
        st.write(f"**Quality Dimensions Breakdown:**")
        st.write(current_example['analysis'])
        st.write("💡 *Consider which dimensions are strong and which need improvement*")

# ==============================
# SLIDE 3: INTERACTIVE QUIZ
# ==============================
with tabs[3]:
    st.markdown("""
    <div class="quiz-section">
        <h2>🧠 Quality Dimensions Quiz</h2>
        <p>Test your understanding of quality concepts with this interactive quiz!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialize quiz state
    if 'quiz_score' not in st.session_state:
        st.session_state.quiz_score = 0
    if 'current_question' not in st.session_state:
        st.session_state.current_question = 0
    if 'quiz_completed' not in st.session_state:
        st.session_state.quiz_completed = False
    if 'user_answers' not in st.session_state:
        st.session_state.user_answers = [None] * 10
    
    quiz_questions = [
        {
            "question": "Which dimension evaluates how long a product lasts under normal use?",
            "options": ["Durability", "Aesthetics", "Performance", "Serviceability"],
            "correct": "Durability",
            "explanation": "Durability measures the product's lifespan and resistance to wear."
        },
        {
            "question": "What dimension measures compliance with standards and specifications?",
            "options": ["Conformance", "Features", "Reliability", "Durability"],
            "correct": "Conformance",
            "explanation": "Conformance ensures the product meets established standards and regulations."
        },
        {
            "question": "Soft fabric and good stitching in clothing primarily relates to which dimension?",
            "options": ["Performance", "Aesthetics", "Features", "Durability"],
            "correct": "Aesthetics",
            "explanation": "Aesthetics covers the visual appeal, feel, and design of the product."
        },
        {
            "question": "Which dimension measures consistency of performance over time?",
            "options": ["Reliability", "Performance", "Conformance", "Serviceability"],
            "correct": "Reliability",
            "explanation": "Reliability ensures the product performs consistently under various conditions."
        },
        {
            "question": "Extra characteristics that add value beyond basic function belong to:",
            "options": ["Features", "Durability", "Reliability", "Aesthetics"],
            "correct": "Features",
            "explanation": "Features are additional functionalities that enhance the product's value."
        },
        {
            "question": "Easy maintenance and repair fall under which quality dimension?",
            "options": ["Serviceability", "Conformance", "Performance", "Aesthetics"],
            "correct": "Serviceability",
            "explanation": "Serviceability covers how easy it is to maintain and repair the product."
        },
        {
            "question": "Battery life of a smartphone is primarily evaluated under:",
            "options": ["Performance", "Aesthetics", "Conformance", "Features"],
            "correct": "Performance",
            "explanation": "Performance measures how well the product performs its primary function."
        },
        {
            "question": "A cheap but very durable backpack excels in which dimension?",
            "options": ["Durability", "Features", "Reliability", "Serviceability"],
            "correct": "Durability",
            "explanation": "Durability focuses on the product's lifespan and resistance to wear."
        },
        {
            "question": "Beautiful design but poor functionality represents a conflict between:",
            "options": ["Aesthetics vs Performance", "Serviceability", "Conformance", "Features"],
            "correct": "Aesthetics vs Performance",
            "explanation": "This shows tension between visual appeal (Aesthetics) and functional capability (Performance)."
        },
        {
            "question": "Consistency in delivering expected results is called:",
            "options": ["Reliability", "Durability", "Features", "Conformance"],
            "correct": "Reliability",
            "explanation": "Reliability ensures the product consistently meets performance expectations."
        }
    ]
    
    if not st.session_state.quiz_completed:
        current_q = quiz_questions[st.session_state.current_question]
        
        st.markdown(f"""
        <div class="quiz-question">
            <h3>Question {st.session_state.current_question + 1}/10</h3>
            <p>{current_q['question']}</p>
        </div>
        """, unsafe_allow_html=True)
        
        user_answer = st.radio(
            "Select your answer:",
            current_q['options'],
            key=f"q{st.session_state.current_question}"
        )
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("✅ Submit Answer", use_container_width=True):
                st.session_state.user_answers[st.session_state.current_question] = user_answer
                
                if user_answer == current_q['correct']:
                    st.session_state.quiz_score += 1
                    st.success("🎉 Correct! Well done!")
                else:
                    st.error(f"❌ Not quite. The correct answer is: {current_q['correct']}")
                
                st.info(f"💡 {current_q['explanation']}")
                
                # Move to next question or complete quiz
                if st.session_state.current_question < len(quiz_questions) - 1:
                    st.session_state.current_question += 1
                    st.rerun()
                else:
                    st.session_state.quiz_completed = True
                    st.rerun()
        
        with col2:
            if st.session_state.current_question > 0:
                if st.button("⬅️ Previous Question", use_container_width=True):
                    st.session_state.current_question -= 1
                    st.rerun()
    
    else:
        # Quiz completed - show results
        score_percentage = (st.session_state.quiz_score / len(quiz_questions)) * 100
        
        st.markdown(f"""
        <div class="score-display">
            <h2>🎊 Quiz Completed! 🎊</h2>
            <p style='font-size: 2rem; font-weight: bold; color: #10b981;'>{st.session_state.quiz_score}/10</p>
            <p>Your score: <strong>{score_percentage:.0f}%</strong></p>
            <progress value="{st.session_state.quiz_score}" max="10" style="width: 100%; height: 20px;"></progress>
        </div>
        """, unsafe_allow_html=True)
        
        if score_percentage >= 80:
            st.balloons()
            st.success("🏆 Excellent! You've mastered the quality dimensions!")
        elif score_percentage >= 60:
            st.success("👍 Good job! You have a solid understanding of quality concepts.")
        else:
            st.info("💡 Keep learning! Review the dimensions and try again.")
        
        if st.button("🔄 Retake Quiz", use_container_width=True):
            st.session_state.quiz_score = 0
            st.session_state.current_question = 0
            st.session_state.quiz_completed = False
            st.session_state.user_answers = [None] * 10
            st.rerun()

# ==============================
# SLIDE 4: BUILD YOUR PROJECT ACTIVITY
# ==============================
with tabs[4]:
    st.markdown("""
    <div class="activity-section">
        <h2>🚀 Build Your Quality Project</h2>
        <p>Work in pairs to design and evaluate a product using the quality dimensions framework!</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="modern-card">
            <h3>🎯 Activity Instructions</h3>
            <ol>
                <li><strong>Form pairs</strong> with someone nearby</li>
                <li><strong>Choose a product</strong> to design or improve</li>
                <li><strong>Define 3-5 key features</strong> of your product</li>
                <li><strong>Evaluate each feature</strong> using quality dimensions</li>
                <li><strong>Rate quality level</strong> (High/Medium/Low)</li>
                <li><strong>Present your analysis</strong> to the group</li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="modern-card">
            <h3>📝 Project Template</h3>
            <p><strong>Product Name:</strong> ________________</p>
            <p><strong>Key Features & Quality Analysis:</strong></p>
            <ul>
                <li>Feature 1: Dimension → Quality Level</li>
                <li>Feature 2: Dimension → Quality Level</li>
                <li>Feature 3: Dimension → Quality Level</li>
            </ul>
            <p><strong>Overall Quality Assessment:</strong> _________</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Interactive project builder
    st.markdown("""
    <div class="modern-card">
        <h3>💡 Project Ideas</h3>
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
            <div class="participant-card">Smart Water Bottle</div>
            <div class="participant-card">Eco-Friendly Backpack</div>
            <div class="participant-card">Study App</div>
            <div class="participant-card">Sustainable Shoes</div>
            <div class="participant-card">Smart Home Device</div>
            <div class="participant-card">Online Learning Platform</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Timer for activity
    if 'timer_running' not in st.session_state:
        st.session_state.timer_running = False
    if 'time_left' not in st.session_state:
        st.session_state.time_left = 600  # 10 minutes
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("⏱️ Start 10min Timer", use_container_width=True) and not st.session_state.timer_running:
            st.session_state.timer_running = True
            st.session_state.time_left = 600
    
    with col2:
        if st.button("⏸️ Pause Timer", use_container_width=True):
            st.session_state.timer_running = False
    
    with col3:
        if st.button("🔄 Reset Timer", use_container_width=True):
            st.session_state.timer_running = False
            st.session_state.time_left = 600
    
    if st.session_state.timer_running and st.session_state.time_left > 0:
        minutes = st.session_state.time_left // 60
        seconds = st.session_state.time_left % 60
        st.markdown(f"""
        <div class="timer-box">
            ⏰ {minutes:02d}:{seconds:02d}
        </div>
        """, unsafe_allow_html=True)
        
        # Update timer
        time.sleep(1)
        st.session_state.time_left -= 1
        st.rerun()
    elif st.session_state.time_left <= 0:
        st.markdown("""
        <div class="timer-box" style="background: linear-gradient(135deg, #fef2f2, #fee2e2); border-color: #ef4444;">
            ⏰ Time's Up!
        </div>
        """, unsafe_allow_html=True)
        st.balloons()

# ==============================
# SLIDE 5: PAIR ACTIVITIES
# ==============================
with tabs[5]:
    st.markdown("""
    <div class="activity-section">
        <h2>🤝 Collaborative Pair Activities</h2>
        <p>Work together to deepen your understanding of quality dimensions through discussion and analysis.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Activity 1: Dimension Debate
    st.markdown("""
    <div class="modern-card">
        <h3>🎯 Activity 1: Dimension Debate</h3>
        <p><strong>Instructions:</strong></p>
        <ol>
            <li>Pair up with someone</li>
            <li>Choose one product category (e.g., smartphones, cars, backpacks)</li>
            <li>Each person argues for the <strong>most important dimension</strong> for that product</li>
            <li>Discuss why your chosen dimension matters most</li>
            <li>Reach a consensus or agree to disagree!</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)
    
    # Example for Activity 1
    st.markdown("""
    <div class="example-box">
        <strong>Example Debate:</strong><br>
        Person A: "For smartphones, Performance is most important - it needs to be fast!"<br>
        Person B: "But Aesthetics matters more - people care about how it looks and feels!"
    </div>
    """, unsafe_allow_html=True)
    
    # Activity 2: Quality Improvement
    st.markdown("""
    <div class="modern-card">
        <h3>🔧 Activity 2: Quality Improvement Challenge</h3>
        <p><strong>Instructions:</strong></p>
        <ol>
            <li>Select a common product with known flaws</li>
            <li>Identify which quality dimensions need improvement</li>
            <li>Brainstorm specific improvements for each dimension</li>
            <li>Present your enhanced product design</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)
    
    # Example for Activity 2
    st.markdown("""
    <div class="example-box">
        <strong>Example Product:</strong> Cheap Earbuds<br>
        <strong>Improvements:</strong><br>
        - <strong>Durability:</strong> Reinforce cable connections<br>
        - <strong>Performance:</strong> Better sound quality<br>
        - <strong>Aesthetics:</strong> More comfortable design
    </div>
    """, unsafe_allow_html=True)
    
    # Activity 3: Quality Scenarios
    st.markdown("""
    <div class="modern-card">
        <h3>💡 Activity 3: Quality Scenario Analysis</h3>
        <p><strong>Instructions:</strong></p>
        <ol>
            <li>Discuss the following scenarios with your partner</li>
            <li>Identify which quality dimensions are involved</li>
            <li>Propose solutions or improvements</li>
            <li>Share your insights with the group</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)
    
    # Example for Activity 3
    st.markdown("""
    <div class="example-box">
        <strong>Scenarios to Discuss:</strong><br>
        • A beautiful car that breaks down frequently<br>
        • A very fast computer that overheats easily<br>
        • An eco-friendly product that is difficult to use<br>
        • A cheap product that lasts surprisingly long<br>
        • An expensive product with poor customer service
    </div>
    """, unsafe_allow_html=True)

# ==============================
# SLIDE 6: SUMMARY & TAKEAWAYS
# ==============================
with tabs[6]:
    st.markdown("""
    <div class="modern-card">
        <h2>🏆 Workshop Summary & Key Takeaways</h2>
        <p>Congratulations on completing the Quality Dimensions Workshop! Here's what you've accomplished:</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="modern-card">
            <h3>🎯 Key Learnings</h3>
            <ul>
                <li>✅ <strong>7 Dimensions</strong> of quality</li>
                <li>✅ <strong>Practical evaluation</strong> skills</li>
                <li>✅ <strong>Critical thinking</strong> about products</li>
                <li>✅ <strong>Collaborative analysis</strong> techniques</li>
                <li>✅ <strong>Quality improvement</strong> strategies</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="modern-card">
            <h3>🚀 Real-World Application</h3>
            <ul>
                <li>🔍 Evaluate products before purchasing</li>
                <li>💡 Improve existing products/services</li>
                <li>🎯 Make informed quality decisions</li>
                <li>🤝 Collaborate effectively on quality projects</li>
                <li>📈 Continuously improve quality awareness</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    # Final interactive element
    st.markdown("""
    <div class="activity-section">
        <h3>🎊 Workshop Completion Certificate</h3>
        <p>You've successfully mastered quality dimensions! Add your name below to generate your completion certificate:</p>
    </div>
    """, unsafe_allow_html=True)
    
    participant_name = st.text_input("📝 Enter your name for your certificate:")
    
    if participant_name:
        st.markdown(f"""
        <div style="border: 3px solid #4f46e5; border-radius: 15px; padding: 2rem; text-align: center; background: white; margin: 2rem 0;">
            <h1 style="color: #4f46e5; margin-bottom: 1rem;">🎓 Certificate of Completion</h1>
            <p style="font-size: 1.2rem; margin-bottom: 1rem;">This certifies that</p>
            <h2 style="color: #7c3aed; font-size: 2rem; margin: 1rem 0;">{participant_name}</h2>
            <p style="font-size: 1.2rem; margin-bottom: 1rem;">has successfully completed the</p>
            <h3 style="color: #3730a3; margin: 1rem 0;">Quality Dimensions Interactive Workshop</h3>
            <p style="margin-top: 2rem; color: #64748b;">Date: {time.strftime('%B %d, %Y')}</p>
            <div style="margin-top: 2rem; font-size: 3rem;">✨</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.balloons()
        st.success("🎉 Congratulations! You're now a Quality Dimensions Expert!")
    
    # Feedback section
    with st.expander("💬 Share Your Workshop Feedback"):
        feedback = st.text_area("What did you enjoy most? Any suggestions for improvement?")
        rating = st.slider("Overall Workshop Rating", 1, 5, 5)
        
        if st.button("Submit Feedback"):
            st.success("📝 Thank you for your valuable feedback!")

# ==============================
# FOOTER
# ==============================
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #64748b; margin-top: 2rem;">
    <p><strong>✨ Quality Dimensions Interactive Workshop</strong></p>
    <p>Engaging Activities • Practical Learning • Collaborative Experience</p>
</div>
""", unsafe_allow_html=True)