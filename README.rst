===================================================
Multi-Agent AI Automation System (AgenticAIAutoGen)
===================================================

A multi-agent AI project built with **Microsoft AutoGen** exploring autonomous collaboration, **Model Context Protocol (MCP)** tool integration, dynamic speaker selection (``SelectorGroupChat``), reusable Agent Factory patterns, and visual web navigation (``MultimodalWebSurfer``).

-----------------
Project Structure
-----------------

* ``basics1.py`` – ``basics6.py``: Core AutoGen agent concepts and workflows
* ``scenario1.py``: End-to-end multi-agent automation scenario
* ``selectorGroup.py``: Dynamic speaker selection using ``SelectorGroupChat``
* ``web_surfer.py``: Visual web browsing using ``MultimodalWebSurfer``
* ``framework/agentFactory.py``: Reusable, configuration-driven Agent Factory pattern
* ``framework/mcp_config.py``: MCP configuration for external tools
* ``framework/scenario2.py``: Framework-based multi-agent workflow

-----
Setup
-----

1. **Create and activate a virtual environment:**

   .. code-block:: bash

      python -m venv .venv
      .venv\Scripts\activate  # Windows

2. **Install dependencies:**

   .. code-block:: bash

      pip install -r requirements.txt

3. **Install Playwright browsers:**

   .. code-block:: bash

      playwright install