📞 Telecom Customer Service Chatbot

This project is a Telecom Customer Service Chatbot built with Rasa that helps users with common telecom issues such as network problems, SIM upgrades, otp issues, and more. The bot is capable of handling conversations, collecting user details, and providing guided solutions.

🛠️ Features
✔️ Handles basic telecom queries
✔️ Guides users for SIM upgrades and otp issues
✔️ Collects user details using Rasa Forms
✔️ Provides solutions for OTP, network, and internet issues
✔️ Includes slot validation for brand names
✔️ Fully customizable intents and actions
✔️ Extensible with custom actions using Python

📂 Project Structure

.
├── actions/                # Custom action files
├── data/                   # NLU training data, stories, rules, nlu
├── models/                 # Trained Rasa models
├── domain.yml              # Defines intents, entities, slots, responses, actions
├── config.yml              # Rasa pipeline and policies, pipe line
├── actions.py              # Python code for custom actions
├── requirements.txt        # Python dependencies
└── README.md               # Project overview


🚀 Getting Started

Prerequisites
1. Python 3.10.x recommended
2. Rasa 3.x
3. Virtual environment (venv)

Instructions to run the chatbot:
1. Use 'conda deactivate' if base is present
2. check the python version (3.10)
3. Then run 'uv run rasa shell'

✨ Future Enhancements
1. Add multilingual support
2. Integration with APIs for real-time support
3. Expand intents for advanced troubleshooting
4. Web or mobile frontend integration


