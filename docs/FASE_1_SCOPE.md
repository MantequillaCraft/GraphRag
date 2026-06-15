# Fase 1: Diseño conceptual del GraphRAG

## Objetivo

Diseñar el flujo conceptual del sistema antes de escribir código.

El sistema debe permitir crear KnowledgeBases, subir documentos PDF, procesarlos como episodios de Graphiti y consultar ese conocimiento desde chatbots asociados a una KnowledgeBase.

La idea principal es construir una plataforma tipo KnowledgeBase donde cada base de conocimiento pueda tener varios documentos y varios chatbots conectados a ella.

---

## Resumen del MVP

El MVP permitirá:

- Crear una KnowledgeBase.
- Subir PDFs con texto seleccionable.
- Extraer texto de esos PDFs.
- Limpiar y dividir el contenido.
- Enviar el contenido a Graphiti como episodios.
- Aislar la información por KnowledgeBase usando `group_id`.
- Crear un Chatbot asociado a una KnowledgeBase.
- Hacer preguntas al Chatbot.
- Responder usando hechos, entidades y relaciones recuperadas desde Graphiti.

---

## Flujo general del sistema

```text
PDF
→ extracción de texto
→ limpieza y normalización
→ división en partes
→ creación de episodios
→ Graphiti
→ extracción de entidades y relaciones
→ Knowledge Graph
→ búsqueda GraphRAG
→ contexto para LLM
→ respuesta final
```

---

## Modelo conceptual del producto

```text
KnowledgeBase
  ├── Document
  ├── Document
  └── Document

KnowledgeBase
  ├── Chatbot
  │     └── Conversation
  │             ├── Message
  │             └── Message
  └── Chatbot
        └── Conversation
                ├── Message
                └── Message
```

Relación principal:

```text
KnowledgeBase tiene muchos Documents
KnowledgeBase tiene muchos Chatbots
Chatbot tiene muchas Conversations
Conversation tiene muchos Messages
Document genera Episodes en Graphiti
```

---

## Entidades principales de la aplicación

### KnowledgeBase

Representa un contenedor de conocimiento.

Una KnowledgeBase puede tener múltiples documentos y múltiples chatbots asociados.

Ejemplo:

```text
KnowledgeBase: Historia de México
Documents: independencia.pdf, revolucion.pdf, constitucion.pdf
Chatbots: Tutor de historia, Resumidor de documentos
```

---

### Document

Representa un archivo subido por el usuario.

Cada documento pertenece a una KnowledgeBase.

Metadata sugerida:

```text
id
knowledge_base_id
filename
file_type
status
created_at
processed_at
source_path
```

Estados sugeridos:

```text
uploaded
processing
processed
failed
```

---

### Chatbot

Representa un asistente configurado para responder usando una KnowledgeBase.

Al inicio, para mantener el MVP simple:

```text
1 Chatbot → 1 KnowledgeBase
```

Más adelante podría evolucionar a:

```text
1 Chatbot → muchas KnowledgeBases
```

Metadata sugerida:

```text
id
knowledge_base_id
name
system_prompt
created_at
```

---

### Conversation

Representa una conversación entre un usuario y un chatbot.

Metadata sugerida:

```text
id
chatbot_id
created_at
updated_at
```

---

### Message

Representa un mensaje dentro de una conversación.

Metadata sugerida:

```text
id
conversation_id
role
content
created_at
```

Roles iniciales:

```text
user
assistant
system
```

---

## Flujo de ingesta

Cuando el usuario sube un PDF:

```text
1. Se crea un registro Document asociado a una KnowledgeBase.
2. El PDF se guarda localmente o en storage.
3. El documento queda con status = uploaded.
4. El sistema extrae el texto del PDF.
5. El texto se limpia y normaliza.
6. El texto se divide en partes procesables.
7. Cada parte se convierte en un episodio de Graphiti.
8. Cada episodio se manda a Graphiti usando group_id = knowledge_base_id.
9. Graphiti extrae entidades, relaciones y hechos.
10. El documento cambia su status a processed.
```

Flujo textual:

```text
PDF
→ Document metadata
→ Text extraction
→ Text cleaning
→ Text splitting
→ Graphiti episode
→ Entity extraction
→ Relationship extraction
→ Knowledge Graph
```

---

## Flujo de consulta

Cuando el usuario pregunta al chatbot:

```text
1. El usuario envía una pregunta.
2. El sistema identifica el Chatbot.
3. El Chatbot identifica su KnowledgeBase.
4. El sistema busca en Graphiti usando el group_id de esa KnowledgeBase.
5. Graphiti devuelve facts, entidades y relaciones relevantes.
6. El sistema construye un contexto para el LLM.
7. El LLM responde usando ese contexto.
8. El mensaje del usuario y la respuesta se guardan en la conversación.
```

Flujo textual:

```text
Pregunta
→ Chatbot
→ KnowledgeBase
→ Graphiti search
→ facts/entities/relationships
→ contexto
→ LLM
→ respuesta
→ guardar mensajes
```

---

## Responsabilidades de la base de datos de la aplicación

La base de datos tradicional guardará metadata y estado del producto.

Entidades guardadas por la app:

```text
KnowledgeBase
Document
Chatbot
Conversation
Message
```

Ejemplos de datos que guarda:

```text
Nombre de la KnowledgeBase
Descripción de la KnowledgeBase
Nombre del archivo
Tipo de archivo
Estado del documento
Chatbots asociados
Conversaciones
Mensajes
Fechas de creación
```

La base de datos de la aplicación no debe intentar reemplazar a Graphiti.

---

## Responsabilidades de Graphiti

Graphiti se encargará del conocimiento semántico y relacional.

Graphiti manejará:

```text
Episodios
Entidades
Relaciones
Facts
Búsqueda en grafo
Contexto temporal
```

Graphiti no debe usarse como base de datos principal de la app.

La app guarda el producto.

Graphiti guarda el conocimiento.

---

## Aislamiento por KnowledgeBase

Cada KnowledgeBase tendrá su propio `group_id` en Graphiti.

Ejemplo:

```text
knowledge_base.id = "kb_123"
graphiti.group_id = "kb_123"
```

Esto permite que los documentos de una KnowledgeBase no se mezclen con los documentos de otra.

Ejemplo:

```text
KnowledgeBase A: documentos de historia
KnowledgeBase B: documentos de medicina
```

Si cada una usa un `group_id` distinto, las búsquedas del chatbot de historia no deberían traer información de la KnowledgeBase de medicina.

---

## Decisiones técnicas iniciales

### Backend

FastAPI.

Razón:

- Es simple.
- Ya lo conoces.
- Funciona bien para APIs.
- Es buena base para prototipos con Python.

---

### Base de datos de metadata

SQLite para el prototipo.

Razón:

- Es simple.
- No requiere levantar otro servicio.
- Suficiente para probar el flujo.

Después se puede migrar a PostgreSQL.

---

### Graph database

Neo4j con Docker.

Razón:

- Es compatible con Graphiti.
- Es visualmente útil para inspeccionar el grafo.
- Es buena opción para aprender Knowledge Graphs.

---

### Motor GraphRAG

Graphiti.

Razón:

- Será el núcleo del sistema.
- Permitirá manejar episodios, entidades, relaciones y búsqueda basada en grafo.
- Evita que el proyecto sea solo un RAG tradicional con chunks.

---

### LLM

API externa.

Opciones posibles:

```text
OpenAI
Azure OpenAI
Gemini
```

Para el prototipo se debe elegir el proveedor más simple de configurar y con costo razonable.

---

### Tipos de archivo soportados al inicio

Solo PDF con texto seleccionable.

No entra en el MVP inicial:

```text
OCR
DOCX
HTML
Páginas web
Tablas complejas
Imágenes dentro de PDFs
```

---

## Ontología inicial

Como la KnowledgeBase puede contener documentos de cualquier tema, la ontología inicial debe ser genérica.

Tipos iniciales:

```text
Document
Topic
Concept
```

Relaciones iniciales:

```text
Mentions
RelatedTo
Describes
```

Más adelante se podrán agregar entidades como:

```text
Person
Organization
Location
Event
DateReference
```

Regla importante:

No diseñar una ontología demasiado específica al inicio, porque la KnowledgeBase debe aceptar documentos de dominios variados.

Primero se usarán tipos genéricos.

Después se puede permitir una ontología personalizada por KnowledgeBase si el proyecto lo necesita.

---

## Qué hace que esto sea GraphRAG

Este sistema no se basa principalmente en buscar chunks parecidos.

Un RAG tradicional funciona así:

```text
Pregunta
→ búsqueda vectorial de chunks
→ contexto
→ LLM
```

Este sistema funciona así:

```text
Pregunta
→ búsqueda en Graphiti
→ facts, entidades y relaciones
→ contexto relacional
→ LLM
```

Puede usar embeddings como apoyo, pero el centro del sistema es el grafo de conocimiento.

El objetivo no es solo recuperar texto parecido.

El objetivo es recuperar conocimiento estructurado:

```text
Qué entidades existen
Cómo se relacionan
Qué hechos se conocen
Qué documentos mencionan esos hechos
Qué contexto es relevante para responder
```

---

## Fuera de esta fase

No se implementará todavía:

```text
Código FastAPI
Endpoints
Base de datos
Carga real de PDFs
Conexión real a Graphiti
Frontend
Autenticación
OCR
```

---

## Decisiones pendientes

- Elegir proveedor LLM inicial.
- Decidir si los archivos PDF se guardarán localmente o solo se extraerá su texto.
- Decidir si SQLite será suficiente para el prototipo.
- Decidir qué librería usar para extraer texto de PDFs.
- Decidir tamaño aproximado de cada episodio enviado a Graphiti.

---

## Criterios de aceptación

Esta fase queda terminada cuando se pueda explicar:

```text
Cómo entra un PDF al sistema.
Cómo se convierte en episodios.
Qué guarda la app.
Qué guarda Graphiti.
Cómo se separan las KnowledgeBases.
Cómo un Chatbot consulta una KnowledgeBase.
Por qué esto es GraphRAG y no RAG tradicional.
```

---

## Siguiente fase

Después de esta fase sigue:

```text
Fase 2: Scaffold del proyecto
```

En esa fase se empezará a crear:

```text
Estructura de carpetas
FastAPI app
Healthcheck
Configuración con .env
Docker básico si aplica
Separación inicial por capas
```

