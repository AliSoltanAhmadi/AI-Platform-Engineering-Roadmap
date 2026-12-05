from setuptools import setup
setup(
    name="ai-platform-learning",
    version="0.1.0",
    packages=["persist", "scoring", "llm", "content", "telemetry"],
    package_dir={"": "src"},
    entry_points={
        "console_scripts": [
            "learn=session:main",
            "ai-platform-learning=session:main",
        ],
    },
    python_requires=">=3.11",
)
