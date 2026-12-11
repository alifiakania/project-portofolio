# Project Portfolio

This repository showcases three selected projects spanning **LLM fine-tuning & preference alignment** (undergraduate thesis), **LLM tool use / API integration**, and **desktop GUI application development**.

## Projects Overview

| Project | Category | Summary | Core Stack |
| :--- | :--- | :--- | :--- |
| **Scaffolding Alignment on Llama 3.1 8B Instruct** | Undergraduate Thesis / LLM | Fine-tuned Llama 3.1 8B Instruct on ~5k samples using SFT + LoRA and DPO to align responses with desired scaffolding behavior. | Python, PyTorch, LoRA, SFT, DPO |
| **Weather API & Gemini Function Calling** | LLM Tool Use / API | Integrated OpenWeatherMap API with the Google GenAI SDK via function calling to fetch real-time city weather data. | Python, `google-genai`, `requests`, OpenWeatherMap API |
| **Limit Calculator** | Coursework / Desktop App | Multi-page GUI desktop calculator for solving algebraic and trigonometric limits ($x \to 0$) via numerical approximation. | Python, `tkinter`, `Pillow`, `fractions` |

---

## Project Details

### 1. Undergraduate Thesis: Scaffolding Alignment on Llama 3.1 8B Instruct
* **Model & Data Preparation:** Developed and fine-tuned a **Llama 3.1 8B Instruct** model in Python after preparing and processing a dataset of ~5,000 training and evaluation samples.
* **Training Pipeline:** Applied **Supervised Fine-Tuning (SFT)** with **Parameter-Efficient Fine-Tuning (LoRA)** using PyTorch, followed by **Direct Preference Optimization (DPO)** to align model outputs with desired scaffolding behavior.
* **Evaluation & Analysis:** Monitored training and validation metrics to detect overfitting, guide checkpoint selection, and compare performance across training stages to evaluate the impact of fine-tuning and preference optimization.

### 2. Weather API & Gemini Function Calling Integration
* **Overview:** An experimental pipeline connecting the **OpenWeatherMap Current Weather API** with the **Google GenAI SDK (`google-genai`)** using function declarations/tool calling.
* **Workflow:**
  1. Declared a `get_weather(city)` tool schema inside `GenerateContentConfig`.
  2. Prompted the Gemini model with a natural-language weather query to trigger a structured function call.
  3. Executed the OpenWeatherMap API request (`units=metric`), extracted `name`, `main.temp`, and `weather[0].main`, and passed the tool response back into the conversation context to generate the final natural-language answer.
* **Environment Note:** Configured for Google Colab using `google.colab.userdata` (`WEATHER` and `GEMINI_API` secrets); replace with `os.environ` or `.env` variables when running locally.

### 3. Limit Calculator (Coursework)
* **Overview:** A multi-page desktop GUI application built with Tkinter for evaluating **Algebraic Limits** and **Trigonometric Limits** ($x \to 0$).
* **Key Features:**
  * Supports algebraic expressions at user-defined $x$ values and trigonometric expressions (`sin`, `cos`, `tan`, exponentiation `^`) as $x \to 0$.
  * Approximates left-hand and right-hand limits using a small delta ($\delta = 10^{-10}$), verifies convergence via `math.isclose`, and formats results as simplified fractions (`Fraction.limit_denominator()`).
* **Setup Note:** Update local asset paths (`logo.ico`, button images) to relative paths before running on a different machine.

---

## Repository Structure
├── thesis-llama3-scaffolding/   # Data prep (~5k samples), SFT+LoRA & DPO scripts, evaluation logs
├── weather-api-gemini/          # Gemini function-calling + OpenWeatherMap integration script/notebook
├── limit-calculator/            # Tkinter GUI limit calculator source code and UI assets
├── .gitignore
└── README.md
