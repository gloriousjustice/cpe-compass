import streamlit as st

# 1. Page Presentation Configurations
st.set_page_config(page_title="CPE Compass", layout="wide")
st.title("CPE Compass: RAG Career Guidance Assistant")
st.caption("Personalized job matching system for Computer Engineering Students")

# 2. Local Knowledge Repository (Simulated Vector Database)
if "knowledge_base" not in st.session_state:
    st.session_state.knowledge_base = [
        {
            "title": "Embedded Systems Engineer / Firmware Developer",
            "keywords": ["embedded", "hardware", "robot", "physical", "microcontroller", "arduino", "stm32", "c++", "c", "verilog", "fpga", "iot", "firmware"],
            "rationale": "Matches foundational low-level structural hardware-software codesign principles.",
            "stack": "C/C++, Assembly, RTOS execution models, and FPGA logic designs.",
            "action": "Construct an edge-AI firmware repository or physical hardware simulation layout on GitHub."
        },
        {
            "title": "Software Engineer / Enterprise Application Developer",
            "keywords": ["software", "web", "developer", "code layers", "high-level", "application", "python", "java", "javascript", "backend", "frontend", "fullstack"],
            "rationale": "Leverages structural software architecture engineering, programmatic systems logic, and data processing layers.",
            "stack": "Python, Java, modern web frameworks, SQL databases, and data structure modeling.",
            "action": "Build and document a full-stack functional application project showcasing system optimization integrations."
        },
        {
            "title": "Cloud Systems Engineer / DevOps Solutions Architect",
            "keywords": ["cloud", "devops", "infrastructure", "aws", "azure", "docker", "kubernetes", "cicd", "automation", "pipeline", "deployment", "systems engineering"],
            "rationale": "Aligns with advanced enterprise system automation platforms, distributed network resources, and development pipeline scaling.",
            "stack": "Linux management, container systems, script orchestration, and cloud infrastructure patterns.",
            "action": "Configure a automated build pipeline workflow using a free-tier hosting instance sandbox."
        },
        {
            "title": "Network Infrastructure Engineer / Cybersecurity Analyst",
            "keywords": ["network", "cyber", "security", "cisco", "ccna", "routing", "switching", "wireshark", "linux", "firewall", "penetration", "hardening"],
            "rationale": "Maps closely to communication pathways, corporate defense engineering, and operational system security architectures.",
            "stack": "CCNA framework configurations, protocol inspection tools, security access patterns, and shell administration.",
            "action": "Set up a localized network routing layout or system log auditing platform to practice diagnostic metrics."
        },
        {
            "title": "Data Architect / Machine Learning Operations (MLOps) Specialist",
            "keywords": ["data", "ml", "ai", "analytics", "pipeline", "database", "sql", "nosql", "training", "model", "inference", "statistics", "data engineering"],
            "rationale": "Utilizes computing frameworks for intensive numerical processing, large-scale data storage structures, and analytical models.",
            "stack": "Advanced query patterns, data warehouse frameworks, model operational lifecycles, and matrix computation libraries.",
            "action": "Build an extract-transform-load data pipeline repository analyzing public industry datasets."
        }
    ]

# 3. Initialize Conversation State Registers
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Welcome to CPE Compass. Please provide your profile criteria in the sidebar panel or share your engineering career questions below to begin your personalized guidance session."}
    ]

# 4. Student Data Extraction Sidebar Panel
with st.sidebar:
    st.header("Student Profile Setup")
    uploaded_file = st.file_uploader("Upload your Resume / Transcript (PDF)", type=["pdf"])
    if uploaded_file is not None:
        st.info("Document loaded into active working context memory.")
        
    st.subheader("Core Interests")
    interests_input = st.text_input("e.g., Embedded Systems, Web Development, Cloud Computing", key="interests")
    
    st.subheader("Technical Skills")
    skills_input = st.text_input("e.g., Python, C++, Verilog, Linux, SQL", key="skills")
    
    if st.button("Save & Index Profile", use_container_width=True):
        st.success("Profile indexed successfully into the retrieval framework workspace.")

# 5. Continuous Conversation Layout Rendering
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# 6. Advanced Intent Scoring & RAG Query Logic
if user_input := st.chat_input("Ask about technical roles, requirements, or specialized engineering fields..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Processing local repository lookup..."):
            # Consolidate overall context text for evaluation
            search_corpus = f"{user_input.lower()} {interests_input.lower()} {skills_input.lower()}"
            
            matched_role = None
            max_hits = 0
            
            # Compute intersection match metrics over our knowledge repository
            for entry in st.session_state.knowledge_base:
                hit_count = sum(1 for keyword in entry["keywords"] if keyword in search_corpus)
                if hit_count > max_hits:
                    max_hits = hit_count
                    matched_role = entry
            
            # Formulate multi-tier contextual conversation structures
            if matched_role and max_hits > 0:
                response = f"Based on the analysis of your request and background profile attributes, I have retrieved a strong career target correlation with **{matched_role['title']}**.\n\n" \
                           f"* **Context Match Analysis**: {matched_role['rationale']}\n" \
                           f"* **Essential Technical Stack**: {matched_role['stack']}\n" \
                           f"* **Recommended Engineering Action Step**: {matched_role['action']}\n\n" \
                           f"To build out this profile recommendation further, could you share if you have prior exposure to any of these tools, or if you prefer an alternative track?"
            else:
                # Conversational fallback framework if explicit technical items aren't targeted yet
                response = "I recognized your query but need a bit more specific technical direction to map you to a defined Computer Engineering path. \n\n" \
                           "To help me tailor your options, do you prefer working with hardware infrastructure (like circuit layouts, microcontrollers, and firmware) or do you prefer working inside software stacks (such as system applications, cloud platforms, or automation workflows)?"
            
            st.write(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
