# 📐 Figma AI Story Generator

### Turn Figma Screens into Structured Product Stories Automatically

Generate clean, structured user stories from a single Figma screen using
the Figma API and OpenAI --- exported as a ready-to-share HTML report.

------------------------------------------------------------------------

## 🧩 Problem Statement

-   Product managers spend hours manually converting Figma designs into
    structured Jira stories.
-   Raw Figma JSON is massive and noisy, making automation difficult.
-   Screens evolve frequently, but documentation lags behind.
-   Manual story writing leads to inconsistencies in structure,
    validations, and acceptance criteria.

There is no lightweight tool that bridges **Design → Product
Documentation** automatically.

------------------------------------------------------------------------

## 🎯 What This Application Does

This project introduces a minimal yet powerful pipeline that:

-   Fetches a **single screen (node)** from Figma
-   Extracts only relevant UI elements (text, components, structure)
-   Sends structured UI data to OpenAI
-   Generates a clean, standardized story format
-   Outputs a ready-to-view **HTML report**
-   Opens automatically in browser

------------------------------------------------------------------------

## 🧠 Core Principle

> Do not send raw design data to AI.\
> Extract semantic UI meaning first, then generate structured product
> thinking.

------------------------------------------------------------------------

<!-- ## 📥 Video Explainer

`<a href="https://youtu.be/LonMaPdc2R4" target="_blank">`{=html} `<img
    src="https://img.youtube.com/vi/LonMaPdc2R4/maxresdefault.jpg"
    alt="Figma AI Story Generator – Video Explainer"
    width="600"
  />`{=html} `</a>`{=html}

------------------------------------------------------------------------ -->

## 📥 Input

From `.env`:

-   `FIGMA_TOKEN`
-   `OPENAI_API_KEY`
-   `FIGMA_FILE_URL`

Example:

    FIGMA_FILE_URL=https://www.figma.com/design/XXXXXX/Project?node-id=1194-1746

Only that specific screen is fetched --- not the full file.

------------------------------------------------------------------------

## 🧾 Output Structure

The generated HTML report includes:

1.  Screen Name\
2.  Feature Summary\
3.  User Stories\
4.  Acceptance Criteria\
5.  Validation Rules\
6.  Edge Cases\
7.  Non-Functional Requirements

------------------------------------------------------------------------

## 🏗 System Flow

    Figma URL (.env)
            ↓
    Extract File Key + Node ID
            ↓
    Fetch Single Node via Figma API
            ↓
    Extract Relevant UI Elements
            ↓
    Send Structured Data to OpenAI
            ↓
    Generate Standardized Story Output
            ↓
    Write output.html
            ↓
    Auto Open in Browser

------------------------------------------------------------------------

## ⚙️ Requirements

-   Python 3.10+
-   Figma Personal Access Token
-   OpenAI API Key

Install dependencies:

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

## 🚀 How to Run

``` bash
python -m app.main
```

The file `output.html` will be generated and opened automatically in
your browser.

<!-- ------------------------------------------------------------------------

## 🔁 Future Enhancements

-   CloudWatch logging
-   Query timing metrics
-   OpenAI token usage tracking
-   Cost alerts
-   Error rate monitoring
-   Multi-screen batching
-   Jira auto story creation
-   CI/CD integration -->

------------------------------------------------------------------------

## 📂 .gitignore

    venv/
    .env
    __pycache__/
    *.pyc
    .DS_Store
    output.html

------------------------------------------------------------------------

## 📩 Contact

  Name               Details
  ------------------ -------------------------------
  **👨‍💻 Developer**   Sachin Arora
  **📧 Email**       sachnaror@gmail.com
  **📍 Location**    Noida, India
  **📂 GitHub**      https://github.com/sachinaror
  **🌐 Website**     https://about.me/sachin-arora
  **📱 Phone**       +91 9560330483

Happy coding! 🎯🔥

------------------------------------------------------------------------

## End Result

`<img width="600" height="400" alt="image" src="https://github.com/user-attachments/assets/65b05734-faaa-4ee4-a10a-b5de17822fe1" />`{=html}
