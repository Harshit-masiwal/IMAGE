# 🎉 AI Invitation Generator

A beautiful web application that generates personalized invitation cards using AI technology. Create elegant invitations for weddings, birthdays, graduations, and other special events with customizable themes and styles.

## ✨ Features

- **Personalized Invitations**: Generate custom invitation cards with names, dates, venues, and event details
- **Multiple Event Types**: Support for weddings, birthdays, graduations, anniversaries, and more
- **Style Customization**: Choose from various themes (Elegant Gold, Classic Blue, Rose Gold, etc.)
- **Professional Design**: Elegant gold borders, professional typography, and centered layouts
- **Instant Generation**: Fast creation without waiting for large AI model downloads (Demo Mode)
- **Download Ready**: High-quality PNG output suitable for printing and sharing

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/harshitmasiwal/ai-invitation-generator.git
   cd ai-invitation-generator
   ```

2. **Install dependencies**
   ```bash
   pip install fastapi uvicorn streamlit requests pillow pydantic
   ```

### Running the Application

1. **Start the Backend Server**
   ```bash
   uvicorn main_demo:app --host 0.0.0.0 --port 8000
   ```

2. **Start the Frontend Interface** (in a new terminal)
   ```bash
   streamlit run streamlit_backend.py
   ```

3. **Access the Application**
   - Open your browser and go to: `http://localhost:8501`
   - The backend API will be available at: `http://localhost:8000`

## 📝 How to Use

1. **Fill Event Details**: Enter event type, names, date, and time in the sidebar
2. **Customize Style**: Choose color themes and style preferences
3. **Add Venue Info**: Include venue name and address (optional)
4. **Generate**: Click "Generate Invitation" to create your card
5. **Download**: Save your invitation as a high-quality PNG file

## 🎨 Customization Options

### Event Types
- 💒 **Wedding**: Bride and groom names with elegant styling
- 🎂 **Birthday**: Celebrant name with festive themes
- 🎓 **Graduation**: Graduate name with formal presentation
- 💕 **Anniversary**: Couple names with romantic styling
- 🍼 **Baby Shower**: Expecting parents with soft themes
- 🎄 **Holiday Party**: Host details with seasonal styling

### Style Themes
- **Elegant Gold**: Classic gold borders with cream background
- **Classic Blue**: Professional blue theme
- **Rose Gold**: Romantic rose gold styling
- **Silver Elegance**: Modern silver accents
- **Vintage Green**: Classic vintage appearance

## 📁 Project Structure

```
ai-invitation-generator/
├── main_demo.py          # FastAPI backend (Demo mode)
├── streamlit_backend.py  # Streamlit web interface
└── README.md            # Project documentation
```

## 🔧 Technical Stack

- **Backend**: FastAPI with Python
- **Frontend**: Streamlit
- **Image Processing**: PIL (Python Imaging Library)
- **Styling**: CSS with custom color schemes

## 🎯 Demo Mode Features

- **Fast startup**: No model downloads required
- **Instant generation**: Creates invitations in seconds
- **PIL-based**: Uses Python Imaging Library for graphics
- **Perfect for**: Testing, demos, and quick deployments

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is open source and available under the MIT License.

## 📧 Contact

Created by Harshit Masiwal - feel free to reach out!

---

**Made with ❤️ for creating beautiful invitations**