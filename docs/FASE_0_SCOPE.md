# Fase 0: Scope del MVP

## Idea principal

Construir una plataforma GraphRAG basada en Graphiti donde el usuario pueda crear KnowledgeBases, subir PDFs y crear chatbots que respondan preguntas usando el conocimiento extraído de esos documentos.

## MVP

El MVP permitirá:

- Crear una KnowledgeBase.
- Subir PDFs con texto seleccionable.
- Extraer texto del PDF.
- Procesar el texto como episodios de Graphiti.
- Aislar la información por KnowledgeBase usando `group_id`.
- Crear un Chatbot asociado a una KnowledgeBase.
- Hacer preguntas al Chatbot.
- Responder usando hechos, entidades y relaciones recuperadas desde Graphiti.

## Fuera del MVP

No se implementará al inicio:

- OCR.
- DOCX.
- HTML.
- Páginas web.
- Tablas complejas.
- Imágenes dentro de PDFs.
- Frontend avanzado.
- Permisos de usuario.
- Multi-KnowledgeBase por Chatbot.
- Vector store externo.

## Entidades de la aplicación

### KnowledgeBase

Representa un contenedor de conocimiento. Puede tener muchos documentos y muchos chatbots.

### Document

Representa un archivo subido por el usuario. Pertenece a una KnowledgeBase.

### Chatbot

Representa un asistente configurado para responder usando una KnowledgeBase.

### Conversation

Representa una conversación entre usuario y chatbot.

### Message

Representa un mensaje dentro de una conversación.

## Flujo de ingesta

PDF → extracción de texto → limpieza → división en partes → episodios de Graphiti → knowledge graph.

## Flujo de consulta

Pregunta → Chatbot → KnowledgeBase → búsqueda en Graphiti → contexto → LLM → respuesta.

## Decisión técnica inicial

- Backend: FastAPI.
- Metadata: SQLite al inicio.
- Grafo: Neo4j con Docker.
- GraphRAG: Graphiti.
- LLM: API externa.
- Archivos iniciales: PDF con texto seleccionable.

## Criterio de éxito

El prototipo será exitoso cuando pueda subir al menos un PDF a una KnowledgeBase, procesarlo con Graphiti y hacerle preguntas desde un Chatbot conectado a esa KnowledgeBase.
