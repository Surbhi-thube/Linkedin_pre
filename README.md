# 🚀 LinkedIn Post Predictor

An AI-powered tool that analyzes your LinkedIn posts before you publish them, helping you maximize engagement and impact using Google's Gemini AI.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📋 Overview

LinkedIn Post Predictor uses advanced AI to analyze your draft posts and provide actionable insights to improve engagement. Get instant feedback on your content's potential impact, strengths, weaknesses, and receive personalized suggestions before hitting publish.

## ✨ Features

- **Impact Score Analysis**: Get a score out of 100 based on engagement potential
- **Strengths Identification**: Discover what makes your post effective
- **Improvement Suggestions**: Receive specific recommendations to enhance your content
- **Impact Score Improvement Tips**: Learn actionable techniques to boost engagement:
  - Storytelling techniques
  - Emotional hooks
  - Call-to-action improvements
  - Formatting and readability enhancements
- **Hashtag Recommendations**: Get 3-5 high-traffic, relevant hashtags
- **Example Posts**: Learn from high-performing post templates
- **Real-time Analysis**: Instant AI-powered feedback

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **AI Model**: Google Gemini AI (gemini-1.5-flash / gemini-3-flash-preview)
- **Language**: Python 3.8+

## 📦 Installation

### Prerequisites

- Python 3.8 or higher
- Google Gemini API key ([Get one here](https://aistudio.google.com/))

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "linkedin predictor"
   ```

2. **Install dependencies**
   ```bash
   pip install streamlit google-generativeai
   ```

3. **Configure API Key**
   
   Open `app.py` and replace the API key on line 6:
   ```python
   API_KEY = "YOUR_API_KEY_HERE"
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Access the app**
   
   Open your browser and navigate to `http://localhost:8501`

## 🚀 Usage

1. **Paste Your Draft**: Copy your LinkedIn post draft into the text area
2. **Click Analyze**: Hit the "Analyze My Post" button
3. **Review Insights**: Get comprehensive AI-powered analysis including:
   - Impact score
   - Strengths and weaknesses
   - Improvement suggestions
   - Tips to boost impact score
   - Hashtag recommendations
4. **Refine Your Post**: Apply the suggestions to maximize engagement
5. **Publish with Confidence**: Post your optimized content on LinkedIn

## 📊 What You Get

### Analysis Report Includes:

- **Impact Score**: Numerical rating (0-100) of your post's engagement potential
- **Strengths**: 2-3 strong points that make your post effective
- **Improvements**: 2-3 specific areas for enhancement
- **How to Improve Impact Score**: 3-4 actionable tips covering:
  - Storytelling techniques
  - Emotional hooks
  - Call-to-action improvements
  - Formatting and readability
- **Hashtag Suggestions**: 3-5 high-traffic, relevant hashtags

## 💡 Example High-Impact Post Formats

The sidebar includes three proven post templates:

1. **Personal Story**: Share authentic experiences and lessons learned
2. **Value-First Approach**: Provide actionable tips and insights
3. **Controversial Take**: Share unique perspectives that spark discussion

## 🔧 Configuration

### API Key Setup

Get your free Google Gemini API key:
1. Visit [Google AI Studio](https://aistudio.google.com/)
2. Sign in with your Google account
3. Generate an API key
4. Replace the `API_KEY` variable in `app.py`

### Model Selection

The app automatically selects the best available model:
- First tries: `gemini-3-flash-preview`
- Falls back to: `gemini-1.5-flash` (reliable free tier option)

## 🐛 Troubleshooting

### Common Issues

**"Please add your Gemini API Key"**
- Ensure you've replaced `YOUR_API_KEY_HERE` with your actual API key

**"The AI is busy or the key is incorrect"**
- Check your API key is valid
- Wait 1 minute and try again (rate limiting)
- Verify your internet connection

**Import Errors**
- Run: `pip install --upgrade streamlit google-generativeai`

## 📝 Project Structure

```
linkedin predictor/
├── app.py          # Main application file
└── README.md       # Project documentation
```

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Submit pull requests

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Powered by [Google Gemini AI](https://ai.google.dev/)

## 📧 Contact

For questions or feedback, please open an issue in the repository.

---

**Pro Tip**: Posts with questions, lists, or personal stories get 3x more engagement! 🚀
