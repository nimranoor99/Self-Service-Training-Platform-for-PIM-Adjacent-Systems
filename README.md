# 📚 Self-Service Training Platform for PIM-Adjacent Systems

> A comprehensive training platform that enables Product Managers to independently manage data entries and generate reports through modular training sessions and step-by-step enablement guides.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![License](https://img.shields.io/badge/License-MIT-red.svg)](LICENSE)

---

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Key Metrics](#key-metrics)
- [Features](#features)
- [Quick Start](#quick-start)
- [Architecture](#architecture)
- [API Documentation](#api-documentation)
- [Dashboard Preview](#dashboard-preview)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Training Guide Categories](#training-guide-categories)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Project Overview

This self-service training platform enables **15+ Product Managers** to independently manage data entries and generate reports within **3 weeks** by:

- ✅ Designing modular training sessions
- ✅ Creating **25+ step-by-step enablement guides**
- ✅ Building a comprehensive knowledge base
- ✅ Reducing support tickets by **35%**
- ✅ Improving first-call resolution from **60% to 95%**

<img width="1897" height="890" alt="image" src="https://github.com/user-attachments/assets/194896fb-0d93-4435-a5a0-61533c1036c3" />
<img width="1883" height="802" alt="image" src="https://github.com/user-attachments/assets/d2729bf4-9b60-4398-9e7f-6e539951cbb3" />
<img width="1855" height="338" alt="image" src="https://github.com/user-attachments/assets/13f092b2-716d-4c02-93aa-bafbc040993a" />




### 💼 Business Impact

| Metric | Before | After | Improvement |
|--------|--------|-------|-------------|
| **Product Managers Enabled** | 0 | 15+ | **100% adoption** |
| **Time to Independence** | 3+ months | 3 weeks | **4x faster** |
| **Support Tickets** | High | 35% less | **35% reduction** |
| **First-Call Resolution** | 60% | 95% | **35% improvement** |
| **Training Guides** | 0 | 25+ | **Full coverage** |

---

## ✨ Features

### 1. Training Guide Management
- **25+ Step-by-Step Guides** - Covers all PIM system aspects
- **7 Categories** - Organized by topic and difficulty
- **Search Functionality** - Find guides quickly
- **Difficulty Levels** - Beginner, Intermediate, Advanced
- **View Tracking** - Measure guide popularity

### 2. Knowledge Base
- **Structured Content** - Organized learning paths
- **Tag System** - Easy content discovery
- **Category Filtering** - Browse by topic
- **Impact Metrics** - See ticket reduction per guide

### 3. Training Modules
- **Organized Learning** - Structured by category
- **Time Estimates** - Know duration upfront
- **Progress Tracking** - See completion status
- **Interactive Guides** - Click to view details

### 4. Analytics Dashboard
- **First-Call Resolution** - Track improvement from 60% to 95%
- **Guide Performance** - Top performing guides
- **Category Distribution** - Content coverage
- **Total Impact** - Tickets reduced

### 5. REST API
- `GET /api/guides` - Get all guides
- `GET /api/search?q=query` - Search guides
- `GET /api/guides/{id}` - Get guide by ID
- `GET /api/stats` - Get platform statistics

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/pim-training-platform.git
cd pim-training-platform

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install flask markdown python-docx PyPDF2 watchdog
``
