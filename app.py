import streamlit as st
import json

# ==========================================
# 1. PRESENTATION LAYER (UI CONFIGURATIONS)
# ==========================================
st.set_page_config(page_title="CPE Compass", layout="wide")

# Persistent State Management Engine
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "user_role" not in st.session_state:
    st.session_state.user_role = None  # Options: 'student' or 'admin'
if "messages" not in st.session_state:
    st.session_state.messages = []
if "feedback_log" not in st.session_state:
    st.session_state.feedback_log = []
if "current_assigned_path" not in st.session_state:
    st.session_state.current_assigned_path = None
if "rejected_paths" not in st.session_state:
    st.session_state.rejected_paths = []

# ==========================================
# 3. DATA ACCESS LAYER (SIMULATED VECTOR DB)
# ==========================================
# Acts as the underlying Vector Database & Career Resources Repository (Layer 3)
CPE_CAREER_VECTOR_DB = [
    {
        "id": "embedded",
        "title": "Embedded Systems Engineer / Firmware Developer",
        "keywords": ["embedded", "hardware", "robot", "microcontroller", "arduino", "stm32", "c++", "c", "verilog", "fpga", "iot"],
        "rationale": "Matches low-level structural hardware-software codesign principles outlined in your academic history.",
        "stack": "C/C++, Assembly, RTOS execution models, and FPGA logic designs.",
        "action": "Construct an edge-AI firmware repository or physical hardware simulation layout on GitHub."
    },
    {
        "id": "software",
        "title": "Software Engineer / Enterprise Application Developer",
        "keywords": ["software", "web", "developer", "code", "application", "python", "java", "javascript", "backend", "frontend", "fullstack"],
        "rationale": "Leverages structural software architecture engineering, programmatic systems logic, and data processing layers.",
        "stack": "Python, Java, modern web frameworks, SQL databases, and data structure modeling.",
        "action": "Build and document a full-stack functional application project showcasing system optimization integrations."
    },
    {
        "id": "cloud",
        "title": "Cloud Systems Engineer / DevOps Solutions Architect",
        "keywords": ["cloud", "devops", "infrastructure", "aws", "azure", "docker", "kubernetes", "cicd", "automation", "pipeline"],
        "rationale": "Aligns with advanced enterprise system automation platforms, distributed network resources, and development pipeline scaling.",
        "stack": "Linux management, container systems, script orchestration, and cloud infrastructure patterns.",
        "action": "Configure an automated build pipeline workflow using a free-tier hosting instance sandbox."
    },
    {
        "id": "network",
        "title": "Network Infrastructure Engineer / Cybersecurity Analyst",
        "keywords": ["network", "cyber", "security", "cisco", "ccna", "routing", "switching", "wireshark", "linux", "firewall"],
        "rationale": "Maps closely to communication pathways, corporate defense engineering, and operational system security architectures.",
        "stack": "CCNA framework configurations, protocol inspection tools, security access patterns, and shell administration.",
        "action": "Set up a localized network routing layout or system log auditing platform to practice diagnostic metrics."
    }
]

# ==========================================
# 2. LOGIC LAYER (BUSINESS INTERFACES)
# ==========================================
def parse_mock_pdf_credentials(uploaded_file):
    """Simulates PyPDFLoader / Credential Upload parsing matrix (REQ-02)"""
    if uploaded_file is not None:
        filename = uploaded_file.name.lower()
        if filename.endswith('.pdf'):
            return "Extracted structural credentials from PDF catalog successfully."
        elif filename.endswith('.docx'):
            return "Extracted document structures from DOCX catalog successfully."
        else:
            return "Extracted raster format text layers safely."
    return ""

def score_and_retrieve_matches(query, interests, skills, profile_text):
    """Simulates Career Matching Engine Vector RAG Retrieval Pipeline (REQ-04)"""
    search_corpus = f"{query.lower()} {interests.lower()} {skills.lower()} {profile_text.lower()}"
    matched_role = None
    max_hits = -1
    
    for entry in CPE_CAREER_VECTOR_DB:
        if entry["id"] in st.session_state.rejected_paths:
            continue
        hit_count = sum(1 for keyword in entry["keywords"] if keyword in search_corpus)
        if hit_count > max_hits:
            max_hits = hit_count
            matched_role = entry
            
    return matched_role, max_hits

# ==========================================
# AUTHENTICATION INTERFACE LAYER (REQ-01)
# ==========================================
if not st.session_state.authenticated:
    st.title("CPE Compass: Gateway Authorization Portal")
    st.caption("Secure Multi-Role Access System for Computer Engineering Career Diagnostics")
    
    tab1, tab2 = st.tabs(["Student Authentication", "Administrative Access"])
    
    with tab1:
        st.subheader("Student User Login")
        student_user = st.text_input("Username / Email Registration Field", value="student@cpe.edu")
        student_pass = st.text_input("Security Access Code", type="password", value="password")
        if st.button("Authenticate Student Account", use_container_width=True):
            st.session_state.authenticated = True
            st.session_state.user_role = "student"
            st.session_state.messages = [{"role": "assistant", "content": "Welcome to CPE Compass. Please provide your profile criteria in the sidebar panel or share your engineering career questions below to begin your personalized guidance session."}]
            st.rerun()
            
    with tab2:
        st.subheader("System Manager Login")
        admin_user = st.text_input("Administrative Account Key", value="admin@cpe.edu")
        admin_pass = st.text_input("Manager Password Matrix", type="password", value="admin123")
        if st.button("Authenticate Manager Token", use_container_width=True):
            st.session_state.authenticated = True
            st.session_state.user_role = "admin"
            st.rerun()

# ==========================================
# ADMINISTRATIVE CONTROL DESK (ADMIN ROLE)
# ==========================================
elif st.session_state.user_role == "admin":
    st.title("CPE Compass: Administrative Management Console")
    st.caption("System Performance, Audit Tracking, and Database Schema Control Center")
    
    if st.button("Log Out of Admin Panel"):
        st.session_state.authenticated = False
        st.rerun()
        
    layout_tab1, layout_tab2 = st.tabs(["System Analytics & Feedback Logs", "Knowledge Base Management"])
    
    with layout_tab1:
        st.subheader("Collected Recommendation Feedback Metrics")
        if not st.session_state.feedback_log:
            st.info("No system evaluation metrics logged in this session yet.")
        else:
            for item in st.session_state.feedback_log:
                st.text_area(f"Feedback Log Reference Card: {item['career']}", value=f"Rating Score: {item['type']}\nContext Notes: {item['notes']}", height=80)
                
    with layout_tab2:
        st.subheader("Active Database Content Profiles")
        st.json(CPE_CAREER_VECTOR_DB)

# ==========================================
# STUDENT CAREER GUIDANCE PORTAL (STUDENT)
# ==========================================
else:
    st.title("CPE Compass: RAG Career Guidance Assistant")
    st.caption("Active Personal Career Matching and Guidance Workspace for Computer Engineering Students")
    
    # Structural Sidebar Configuration for Data Gathering
    with st.sidebar:
        st.header("Student Profile Configuration Desk")
        if st.button("Terminate Session Auth Token", use_container_width=True):
            st.session_state.authenticated = False
            st.session_state.user_role = None
            st.rerun()
            
        st.divider()
        
        # Credential Upload Module (REQ-02)
        uploaded_file = st.file_uploader("Upload your Academic Resume / Transcript Documentation", type=["pdf", "docx"])
        parsed_doc_text = parse_mock_pdf_credentials(uploaded_file)
        if uploaded_file is not None:
            st.success("Document verification validated. Extracted contents indexed locally.")
            
        # Core Interest & Skill Input Fields (REQ-03)
        interests_input = st.text_input("Target Career Focus Fields (e.g., Embedded Systems, DevOps)", key="interests")
        skills_input = st.text_input("Acquired Engineering Skillsets (e.g., Python, Verilog, CCNA)", key="skills")
        
        if st.button("Save & Index Student Profile Matrix", use_container_width=True):
            st.session_state.rejected_paths = []
            st.session_state.current_assigned_path = None
            st.success("Student profile records re-indexed into local RAG engine memory spaces successfully.")

    # Render Conversation Log Thread
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    # Core Execution Engine Logic
    if user_input := st.chat_input("Query our local career framework regarding jobs, technologies, or profile optimization..."):
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Executing RAG Pipeline Search over Knowledge Base Arrays..."):
                query_lower = user_input.lower()
                response = ""
                # Conversational Memory Branch: User targets alternative matching paths
                if any(x in query_lower for x in ["alternative", "different", "other", "change"]):
                    if st.session_state.current_assigned_path:
                        st.session_state.rejected_paths.append(st.session_state.current_assigned_path)
                    
                    remaining_roles = [r for r in CPE_CAREER_VECTOR_DB if r["id"] not in st.session_state.rejected_paths]
                    
                    if remaining_roles:
                        next_role = remaining_roles[0]
                        st.session_state.current_assigned_path = next_role["id"]
                        
                        # Generates Response Suggestions and Transparency Details (REQ-04 & REQ-05)
                        response = f"Pivoting parameters based on your feedback thread. Let's analyze an alternative technical branch: {next_role['title']}.\n\n" \
                                   f"* Why it matches: {next_role['rationale']}\n" \
                                   f"* Required System Engineering Stack: {next_role['stack']}\n" \
                                   f"* Immediate Career Action Step: {next_role['action']}"
                    else:
                        st.session_state.rejected_paths = []
                        response = "We have carefully processed the entire scope of localized engineering pathways currently available. Let's start fresh. \n\n" \
                                   "Please share your favorite development language or hardware framework to seed the vector algorithm again."
                
                # Baseline RAG Search Pipeline Retrieval Route
                else:
                    matched_role, hits = score_and_retrieve_matches(query_lower, interests_input, skills_input, parsed_doc_text)
                    
                    if matched_role and hits > 0:
                        st.session_state.current_assigned_path = matched_role["id"]
                        response = f"Retrieval operations match completed. Our system matching metrics suggest a strong profile alignment with: {matched_role['title']}.\n\n" \
                                   f"* Why it matches: {matched_role['rationale']}\n" \
                                   f"* Required System Engineering Stack: {matched_role['stack']}\n" \
                                   f"* Immediate Career Action Step: {matched_role['action']}\n\n" \
                                   f"Does this specific path fit your professional targets, or should we evaluate an alternative track?"
                    else:
                        response = "Our RAG vector query was unable to extract definitive hardware or software parameters from that entry. \n\n" \
                                   "To help me generate accurate matches, do you prefer low-level systems (Microcontrollers, Firmware, Circuit Topologies) or high-level environments (Cloud Clusters, Automated Pipelines, Web Layers)?"

                st.write(response)
                st.session_state.messages.append({"role": "assistant", "content": response})

    # Feedback Processing Component (REQ-06)
    if st.session_state.current_assigned_path and st.session_state.messages:
        st.divider()
        st.subheader("Recommendation Diagnostic Feedback Platform")
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("Mark as Highly Relevant", use_container_width=True):
                st.session_state.feedback_log.append({"career": st.session_state.current_assigned_path, "type": "Positive", "notes": "Profile match validated by student user."})
                st.toast("Evaluation logged into management storage systems.")
        with col2:
            if st.button("Mark as Poor Match", use_container_width=True):
                st.session_state.feedback_log.append({"career": st.session_state.current_assigned_path, "type": "Negative", "notes": "User rejected the tracking constraints."})
                st.toast("Discrepancy logged for future training refinement loops.")
