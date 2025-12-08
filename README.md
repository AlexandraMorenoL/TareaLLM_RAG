# Proyecto RAG – LangChain + OpenAI + Chroma (Vector Store Local)
**Autora:** Alexandra Moreno Latorre  
**Profesor:** Luis Daniel Benavides Navarro  

Este repositorio corresponde al **Repository 2: RAG Project** del laboratorio  
**“Introduction to Creating RAGs (Retrieval-Augmented Generators) with OpenAI”**.

El objetivo es construir un sistema **RAG (Retrieval-Augmented Generation)** usando:

- **OpenAI**: para embeddings y LLM (con la llave entregada en clase).
- **LangChain**: para orquestar el flujo de recuperación + generación.
- **Chroma**: como base de datos vectorial local (no requiere API Key).
- **Jupyter Notebook**: como entorno de trabajo principal, igual que en el taller.

> Nota: El enunciado menciona Pinecone como vector database.  
> En este caso, **no se dispone de una API Key de Pinecone**, así que se implementa un RAG completo usando **Chroma**, que también es un vector store oficial de LangChain y permite cumplir los objetivos del laboratorio (retrieval + embeddings + LLM + contexto).

---

## 1. Arquitectura del Proyecto

El sistema implementa un flujo típico de **Retrieval-Augmented Generation**:

1. **Fuente de datos**  
 
   ![alt text](image-2.png)

2. **Preprocesamiento (Chunking)**  


3. **Embeddings (OpenAI)**  

4. **Base vectorial (Chroma)**  

5. **Retriever + LLM (RAG)**  

---

## 2. Estructura del Repositorio

```text
TareaLLM_RAG/
 ├─ data/
 │   └─ sample.txt         # Texto base que se indexa en el RAG
 ├─ rag_notebook.ipynb     # Notebook principal con todo el flujo del RAG
 ├─ requirements.txt       # Dependencias del proyecto
 └─ README.md              # Este documento

```
###  data/sample.txt:
Contiene el contenido que el sistema usará como “base de conocimiento”.

### rag_notebook.ipynb:
Notebook donde se implementa todo el flujo:

* Configuración de entorno y API Key

* Carga de datos

* Chunking

* Creación de embeddings

* Construcción del vector store (Chroma)

* Construcción del RAG (retriever + prompt + LLM)

* Interfaz básica de preguntas por consola

## 3. Requisitos Previos

- Python 3.10+ (se probó con Python 3.11).

- Conexión a internet (para llamar a la API de OpenAI).

- Una API Key de OpenAI (la proporcionada en el curso/taller).


## 4. Configuración del Entorno
### 4.1. Clonar el repositorio
git clone https://github.com/AlexandraMorenoL/TareaLLM_RAG.git

cd TareaLLM_RAG


### 4.2. (Opción 1) Crear entorno virtual + instalar dependencias con requirements.txt

Esta es la forma estándar fuera de Jupyter.

``` bash 
python -m venv .venv
``` 

Activar el entorno:

En Windows (PowerShell / CMD):
``` bash
.venv\Scripts\activate
``` 

En macOS / Linux:
``` bash
source .venv/bin/activate
``` 

Instalar dependencias:
``` bash
pip install -r requirements.txt
``` 

El archivo requirements.txt incluye:
``` bash
langchain
langchain-openai
langchain-community
chromadb
python-dotenv
jupyter
ipykernel
``` 
### 4.3. (Opción 2) Instalar desde el propio notebook (%pip)

En caso de que falte algún paquete dentro del kernel de Jupyter, el notebook incluye una celda del estilo:
``` bash
%pip install python-dotenv langchain langchain-openai langchain-community chromadb
``` 

Esto instala las dependencias exactamente en el entorno que está usando el notebook, evitando problemas de rutas y kernels.

## 5. Configuración de Variables de Entorno

Es necesario indicar la API key de OpenAI al programa.
Se hace usando un archivo .env en la raíz del proyecto.

En la raíz de TareaLLM_RAG:
``` bash
OPENAI_API_KEY=TU_LLAVE_DE_OPENAI_AQUI(Llave asignada por el profesor)
``` 

Este archivo no debe subirse a GitHub (por seguridad) por eso se ignora con el arhivo .gitignore.

## 6. Ejecución del Notebook
### 6.1. Abrir Jupyter Notebook / VS Code
 VS Code:

Abrir la carpeta del proyecto TareaLLM_RAG en VS Code.

Abrir el archivo rag_notebook.ipynb.

Seleccionar el kernel de Python correcto (el del .venv o el Python de sistema donde se instalaron las dependencias).
### 6.2. Seleccionar el kernel adecuado

En VS Code / Jupyter:

Haz clic en el nombre del kernel (arriba a la derecha del notebook).

Selecciona el intérprete que tenga instalados los paquetes (por ejemplo, tu .venv o Python311 con langchain y compañía).

Ejecuta una celda de prueba para comprobar:

import sys
print(sys.executable)
print("kernel ok")

![alt text](image-3.png)

## 7. Flujo del Notebook paso a paso

A continuación se describe lo que hace cada sección/celda importante del notebook rag_notebook.ipynb.

### 7.1. Celda de imports y carga de variables de entorno

![alt text](image-4.png)

Importa todas las librerías necesarias.

Carga las variables definidas en .env.

Verifica que exista OPENAI_API_KEY.

### 7.2. Celda de carga de texto y chunking
![alt text](image-5.png)

Lee el contenido de data/sample.txt.

Muestra una parte del texto para ver que se cargó bien.

Divide el texto en trozos (chunks) solapados.

Crea una lista de Document a partir de esos chunks.

### 7.3. Celda de creación de embeddings y base vectorial (Chroma)
![alt text](image-6.png)

Usa el modelo de embeddings de OpenAI para transformar cada chunk en un vector.

Crea una colección local en Chroma llamada "rag_db" con esos vectores.

### 7.4. Celda de construcción del “RAG chain”
 Crear retriever desde la base vectorial

![alt text](image-7.png)

![alt text](image-8.png)

Crea un retriever a partir del vector store.

Configura un modelo de chat de OpenAI.

Define un prompt que recibe {context} y {question}.

Con LangChain Expression Language, se compone el chain como prompt | llm.

### 7.5. Celda de interacción: hacer preguntas al RAG


![alt text](image.png)


![alt text](image-1.png)

Solicita al usuario una pregunta relacionada con el contenido de sample.txt.

Usa el retriever para encontrar los chunks más relevantes.

Junta esos chunks en una única variable de contexto.

Ejecuta el rag_chain pasando el contexto y la pregunta.

Muestra la respuesta generada y un resumen de los documentos que se usaron como contexto.

## Conclusión 
La construcción de este proyecto permitió implementar un sistema completo de Retrieval-Augmented Generation (RAG) utilizando tecnologías modernas del ecosistema de OpenAI y LangChain. A pesar de no disponer de una API Key de Pinecone, se logró cumplir con todos los objetivos del laboratorio empleando Chroma como vector store local, el cual ofrece funcionalidad equivalente para la recuperación de embeddings y búsquedas por similitud.

El proceso incluyó la configuración del entorno, instalación de dependencias, gestión de variables de entorno, creación de embeddings, chunking del corpus, construcción del vector store y desarrollo del pipeline RAG con un LLM de OpenAI.

Durante la implementación se enfrentaron y solucionaron problemas reales como cambios de versión de LangChain, conflictos entre intérpretes de Python, paquetes faltantes y deprecaciones en la API. Esto permitió consolidar habilidades prácticas en depuración, gestión de entornos, y adaptación a librerías en evolución, que son esenciales en el desarrollo moderno con IA generativa.

Finalmente, el notebook resultante constituye un ejemplo completamente funcional y reproducible de un flujo RAG: un sistema capaz de recuperar información relevante desde un corpus embebido y generar respuestas fundamentadas en dicho contexto mediante un modelo de lenguaje avanzado. Este repositorio representa una base robusta para futuros proyectos más complejos de IA aplicada, chatbots contextuales o asistentes cognitivos.

## 🔒 Buenas prácticas

No compartas tu clave .env.

Reinicia el kernel si cambias de entorno o clave API.

Usa versiones recientes de openai y python-dotenv.


## 🧑‍💻 Créditos

Proyecto desarrollado por Alexandra Moreno Latorre
Curso: Arquitectura Empresarial
Profesor: Luis Daniel Benavides Navarro
Universidad Escuela Colombiana de Ingeniería Julio Garavito