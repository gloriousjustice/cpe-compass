# cpe-compass
# CPE Compass: A RAG-Driven AI Chatbot Assistant for Personalized Student Career Guidance

CPE Compass is an interactive AI-powered career guidance assistant built for 2nd-year to entry-level graduate Computer Engineering (CPE) students. The application addresses career uncertainty and professional mismatch by instantly aligning a student's technical skills, academic transcripts, and personal fields of interest with industry-relevant roles.

## Key System Architectures
* Context-Aware Memory Tracking: Tracks active user recommendations across multiple messages. When a student requests an "alternative track," the system remembers what was previously suggested and shifts paths dynamically.
* Knowledge Repository Retrieval: Simulates Retrieval-Augmented Generation (RAG) concepts by looking up keyword intersections across multiple core domains (Embedded Systems, Enterprise Software, Cloud Architecture/DevOps, Network Security).
* Profile Setup Sandbox: Side configuration panel allowing users to input specific programming frameworks, language keywords, and sample transcripts for multi-factor matching.

## Prerequisites
Before running the application, verify that your computer has the following tools installed:
* Python (Version 3.10 or higher)
* Git

## Local Installation and Execution

Follow these exact steps to download the workspace, configure dependencies, and run the chatbot dashboard locally for free.

### 1. Clone the Codebase
Open your command terminal or PowerShell window and run the following command string:
```bash
git clone https://github.com
cd cpe-compass
```

### 2. Install the Required Dashboard Framework
Initialize the necessary visual elements and UI dashboard components by installing Streamlit to your python environment:
```bash
pip install streamlit
```

### 3. Launch the Chatbot Application
Execute the core application code directly via the python module manager:
```bash
python -m streamlit run app.py
```

### 4. Access the Platform
Once executed, a local browser tab will automatically launch. If it does not, manually navigate to the following web port in your address bar:
```text
http://localhost:8501
```

## Supported Engineering Career Tracks
The internal knowledge schema maps student credentials across these specific target domains:
1. **Embedded Systems Engineer / Firmware Developer:** Tailored for hardware-software codesign, microcontrollers, and low-level firmware engineering.
2. **Software Engineer / Enterprise Application Developer:** Focused on systems logic, backend architectures, data structures, and web frameworks.
3. **Cloud Systems Engineer / DevOps Solutions Architect:** Configured for deployment pipelines, cloud structures, automation workflows, and container tools.
4. **Network Infrastructure Engineer / Cybersecurity Analyst:** Designed for network routing protocols, security monitoring, and hardware topology hardening.
