Aquí tienes el contenido del README.md actualizado sin ninguna mención a pytest:

Markdown
# 🎙️ Podcast IA

Sistema automatizado para la generación de podcasts sobre Inteligencia Artificial mediante agentes especializados, modelos de lenguaje, síntesis de voz y procesamiento de audio.

El proyecto genera un episodio completo a partir de noticias de IA obtenidas de diferentes fuentes, creando automáticamente el guion, las intervenciones de los personajes, las voces y el episodio final en formato MP3.

---

## 🚀 Características

- 📡 **Fuentes automatizadas:** Obtención automática de noticias sobre Inteligencia Artificial mediante RSS.
- 📰 **Procesamiento de datos:** Filtrado inteligente y eliminación de noticias duplicadas.
- 🤖 **Arquitectura Multi-Agente:** Personajes con personalidad propia para generar debate natural.
- ✍️ **Generación de guiones:** Creación estructurada de diálogos e intervenciones.
- 🗣️ **Síntesis de voz (TTS):** Generación de voz mediante Edge TTS con asignación de tonos por personaje.
- 🎧 **Audio Pipeline:** Generación independiente de cada intervención y unión automática mediante FFmpeg.
- ⏱️ **Post-procesamiento:** Inserción de pausas dinámicas entre intervenciones.
- 📄 **Auditoría:** Guardado del guion técnico junto al episodio final MP3.
- 🧩 **Diseño modular:** Separación limpia de agentes, servicios, modelos y utilidades.

---

## 🏗️ Arquitectura del Sistema

```text
  Fuentes RSS
       │
       ▼
  NewsService ──► NewsRanker
                      │
                      ▼
               ScriptDirector
                      │
   ┌──────────┬───────┴───────┬──────────┐
   ▼          ▼               ▼          ▼
HostAgent  ExpertAgent    HumorAgent  SkepticAgent
   │          │               │          │
   └──────────┴───────┬───────┴──────────┘
                      │
                      ▼
              Guion del Episodio
                      │
                      ▼
               DialogueService
                      │
                      ▼
                   Edge TTS
                      │
                      ▼
              Audios Individuales
                      │
                      ▼
            AudioService + FFmpeg
                      │
                      ▼
              Episodio Final MP3
🛠️ Requisitos Previos
Python 3.10+

FFmpeg instalado en el sistema y añadido a las variables de entorno (requerido para la concatenación de audio).

📦 Instalación y Configuración
Clonar el repositorio:

Bash
git clone [https://github.com/raypedev/PodcastIA.git](https://github.com/raypedev/PodcastIA.git)
cd PodcastIA
Crear y activar el entorno virtual:

Bash
python -m venv .venv

# En Windows (PowerShell):
.venv\Scripts\activate

# En Linux/macOS:
source .venv/bin/activate
Instalar dependencias:

Bash
pip install -r requirements.txt
Variables de entorno:
Copia el archivo .env.example a .env y configura tus API Keys necesarias:

Bash
cp .env.example .env
💻 Uso
Para ejecutar el pipeline completo y generar un nuevo episodio:

Bash
python main.py
📂 Estructura del Proyecto
Plaintext
PodcastIA/
│
├── src/                      # Código fuente principal
│   ├── agents/               # Agentes de IA (Host, Expert, Skeptic, Humor, Director)
│   ├── services/             # Servicios de RSS, síntesis de audio, diálogo y noticias
│   └── main.py               # Punto de entrada de la aplicación
│
├── tests/                    # Pruebas unitarias y de integración
├── .env.example              # Plantilla de configuración de entorno
├── .gitignore                # Exclusiones de Git optimizadas
├── requirements.txt          # Dependencias del proyecto
└── README.md                 # Documentación técnica del proyecto
👤 Autor
Desarrollado por raypedev