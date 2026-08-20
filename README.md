\# 🎙️ Podcast IA



Sistema automatizado para la generación de podcasts sobre Inteligencia Artificial mediante agentes especializados, modelos de lenguaje, síntesis de voz y procesamiento de audio.



El proyecto genera un episodio completo a partir de noticias de IA obtenidas de diferentes fuentes, creando automáticamente el guion, las intervenciones de los personajes, las voces y el episodio final en formato MP3.



\---



\## 🚀 Características



\- 📡 Obtención automática de noticias sobre Inteligencia Artificial mediante RSS.

\- 📰 Filtrado y eliminación de noticias duplicadas.

\- 🤖 Arquitectura basada en agentes especializados.

\- ✍️ Generación automática de guiones.

\- 🎙️ Diferentes personajes con personalidad propia.

\- 🗣️ Síntesis de voz mediante Edge TTS.

\- 🎧 Generación independiente de cada intervención.

\- 🔊 Unión automática de las voces mediante FFmpeg.

\- ⏱️ Inserción de pausas entre intervenciones.

\- 📄 Guardado del guion junto al episodio generado.

\- 🧩 Arquitectura modular separando agentes, servicios, modelos y prompts.



\---



\## 🏗️ Arquitectura



El flujo principal del proyecto es:



```text

Fuentes RSS

&#x20;   │

&#x20;   ▼

NewsService

&#x20;   │

&#x20;   ▼

NewsRanker

&#x20;   │

&#x20;   ▼

ScriptDirector

&#x20;   │

&#x20;   ├── HostAgent

&#x20;   ├── ExpertAgent

&#x20;   ├── HumorAgent

&#x20;   └── SkepticAgent

&#x20;   │

&#x20;   ▼

Guion del episodio

&#x20;   │

&#x20;   ▼

DialogueService

&#x20;   │

&#x20;   ▼

Edge TTS

&#x20;   │

&#x20;   ▼

Audios individuales

&#x20;   │

&#x20;   ▼

AudioService + FFmpeg

&#x20;   │

&#x20;   ▼

Episodio final MP3

