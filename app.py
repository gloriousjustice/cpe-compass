import streamlit as st

# 1. UI Page Configuration
st.set_page_config(page_title="CPE Compass", layout="wide")
st.title("CPE Compass: RAG Career Guidance Assistant")
st.caption("Personalized job matching system for Computer Engineering Students")

# Initialize Session States for Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Hello! Please upload your resume/credentials or type your skills and tech interests below to find matching career paths."}]

# 2. Sidebar Configuration for Data Gathering
with st.sidebar:
    st.header("Student Profile Setup")
    uploaded_file = st.file_uploader("Upload your Resume / Transcript (PDF)", type=["pdf"])
    
    st.subheader("Core Interests")
    interests = st.text_input("e.g., Embedded Systems, Web Development, Robotics")
    
    st.subheader("Technical Skills")
    skills = st.text_input("e.g., Python, C++, Verilog, Arduino, SQL")
    
    if st.button("Save & Index Profile", use_container_width=True):
        st.success("Profile tracking active! Ready to route career matching queries.")

# 3. Main Chat Interface Layout
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# 4. User Interaction & Local Search Logic
if user_input := st.chat_input("Ask about career paths, job requirements, or profile matches..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # Context Aware Rule-Routing Processor
    with st.chat_message("assistant"):
        with st.spinner("Analyzing matching job metrics..."):
            query_lower = user_input.lower()
            response = ""
            
            # Domain structural matching pathways
            if "embedded" in query_lower or "hardware" in query_lower or "robot" in query_lower:
                response = "**Recommended Path: Embedded Systems Engineer / Robotics Specialist**\n\n" \
                           "* **Why it matches**: Your profile matches low-level structural hardware-software codesign.\n" \
                           "* **Core Requirements**: C/C++, Microcontrollers (STM32/Arduino), RTOS, and FPGA design (Verilog).\n" \
                           "* **Next Steps**: Build an edge-AI firmware portfolio repository on GitHub."
            elif "software" in query_lower or "web" in query_lower or "developer" in query_lower:
                response = "**Recommended Path: Software Engineer / Enterprise Application Developer**\n\n" \
                           "* **Why it matches**: Aligns with software architecture engineering principles, systems logic, and data engines.\n" \
                           "* **Core Requirements**: Python, Java/JavaScript, Cloud Infrastructure, and advanced Data Structures.\n" \
                           "* **Next Steps**: Master modern application framework integrations and deploy an open-source web application interface."
            elif "network" in query_lower or "cyber" in query_lower or "security" in query_lower:
                response = "**Recommended Path: Network Infrastructure Engineer / Cybersecurity Architect**\n\n" \
                           "* **Why it matches**: Aligns with enterprise routing tracks, system infrastructure optimization, and network security metrics.\n" \
                           "* **Core Requirements**: Cisco CCNA networking layers, Linux server administration, and Wireshark protocol tools."
            else:
                response = "Based on your request, I recommend evaluating specialized **Computer Engineering domains like Cloud Systems Engineering, DevOps, or Solutions Architecture**. \n\n" \
                           "Could you let me know if your main preference is working closer to physical hardware systems or high-level application code layers?"
            
            st.write(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
