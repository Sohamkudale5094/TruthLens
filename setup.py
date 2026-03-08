"""
Setup script for Adaptive Internal Knowledge Assistant
"""
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="adaptive-internal-knowledge-assistant",
    version="0.1.0",
    author="Soham Kudale",
    author_email="soham.kudale@coditas.com",
    description="An intelligent document retrieval and question-answering system powered by LLM and RAG",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/adaptive-internal-knowledge-assistant",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.13",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.13,<4.0",
    install_requires=[
        "fastapi>=0.124.4,<0.125.0",
        "langgraph>=1.0.5,<2.0.0",
        "alembic>=1.17.2,<2.0.0",
        "uvicorn>=0.38.0,<0.39.0",
        "sqlalchemy>=2.0.45,<3.0.0",
        "psycopg2>=2.9.11,<3.0.0",
        "pgvector>=0.4.2,<0.5.0",
        "groq>=0.37.1,<0.38.0",
        "pydantic[email]>=2.12.5,<3.0.0",
        "python-dotenv>=1.2.1,<2.0.0",
        "pypdf>=6.4.2,<7.0.0",
        "sentence-transformers>=5.2.0,<6.0.0",
        "python-multipart>=0.0.21,<0.0.22",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-asyncio>=0.21.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
