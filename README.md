🍳 AI Recipe Assistant — Backend

<p align="center">
  <strong>Django REST API backend for an AI-powered recipe generation application.</strong>
</p>

<p align="center">
  Built with Django, Django REST Framework, PostgreSQL, Docker, and Google Gemini 3.5 Flash.
</p>

---

## 📌 Overview

This repository contains the **backend API** for the AI Recipe Assistant.

The backend is responsible for:

- User authentication and authorization
- Managing users, ingredients, and recipes
- Saving generated recipes
- Connecting the frontend to the database
- Sending recipe-generation prompts to **Gemini 3.5 Flash**
- Returning structured recipe data through REST APIs
- Persisting application data in **PostgreSQL**
- Providing a containerized development environment with **Docker**

The backend is designed to work with the React + Vite frontend of the AI Recipe Assistant project.

---

## ✨ Features

- 🤖 AI-powered recipe generation with **Gemini 3.5 Flash**
- 🥕 Generate recipes from user-provided ingredients
- 🔐 User authentication and protected API endpoints
- 👤 User profile management
- 🧺 Ingredient management
- 📖 Generated recipe management
- ❤️ Save and manage user recipes
- 🗄️ PostgreSQL database integration
- 🐳 Dockerized development environment
- 🔌 RESTful API architecture
- 🔒 Environment-variable based configuration

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python** | Backend programming language |
| **Django** | Backend web framework |
| **Django REST Framework** | REST API development |
| **PostgreSQL** | Relational database |
| **Docker** | Containerization |
| **Docker Compose** | Running backend services together |
| **Gemini 3.5 Flash** | AI recipe generation |
| **Git / GitHub** | Version control |

---

## 🏗️ Architecture

```text
React + Vite Frontend
        │
        │ HTTP Requests
        ▼
┌──────────────────────────────┐
│      Django REST API         │
│                              │
│  ├── Authentication          │
│  ├── Users                   │
│  ├── Ingredients             │
│  ├── Recipes                 │
│  └── AI Recipe Generation    │
└──────────────┬───────────────┘
               │
       ┌───────┴────────┐
       │                │
       ▼                ▼
 PostgreSQL       Gemini 3.5 Flash
  Database           API
