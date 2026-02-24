# 🦖 Fossil Bot: Local-First AI with Versioned Memory

## 🚀 The Concept
Most AI agents (like ChatGPT or Claude) rely heavily on cloud databases and external APIs. This creates three distinct architectural risks:
1. **Data Sovereignty:** External servers process all user inputs.
2. **Offline Degradation:** Without internet access, the system fails completely.
3. **State Auditability:** It is difficult to precisely rollback an AI's memory to a specific previous state.

**Fossil Bot** is an experiment in building a fully autonomous, local-first AI agent that completely bypasses traditional databases. Instead, it utilizes **Git** as its persistence layer, meaning every interaction is "fossilized" (version-controlled) directly into the local file system. 

## 🛠 Tech Stack
- **Language:** Python 3.x
- **Frontend / Visualization:** Streamlit
- **LLM Engine:** Ollama (running Microsoft Phi-3 locally)
- **State Management:** Git CLI via Python `subprocess` orchestration

## 📸 How the Architecture Works
1. **Inference:** The user submits a prompt, which is routed to a locally hosted, quantized Large Language Model (Phi-3) entirely on the CPU/GPU.
2. **Execution:** The Python application parses the response and updates a local flat-file (`memory.txt`).
3. **Commitment:** The system programmatically orchestrates Git commands (`git add`, `git commit`) to hash and save the specific interaction state.
4. **Visualization:** Streamlit reads the `git log` in real-time to display the evolving commit history on the dashboard, providing a transparent "thought log" for the bot.

## 💡 Why This Approach?
Using Git rather than a SQL/NoSQL database provides inherent "time-travel" debugging. If the agent goes off-track or ingests bad data, the system state can be instantly restored using standard `git checkout` or `git revert` commands. It treats AI memory not as a static record, but as a branching, version-controlled codebase.
