
from langchain_ollama import ChatOllama
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.prompts import PromptTemplate

# IMPORTACIÓN DIRECTA (Esto salta los errores de compatibilidad que viste)
from langchain.agents.agent import AgentExecutor
from langchain.agents.format_scratchpad import format_log_to_str
from langchain.agents.output_parsers import ReActSingleInputOutputParser
from langchain.tools.render import render_text_description


class ResearchAgent:
    def __init__(self):
        # 1. Motor (Asegúrate de tener Ollama corriendo con llama3)
        self.llm = ChatOllama(model="llama3", temperature=0)
        
        # 2. Herramientas
        self.search_tool = DuckDuckGoSearchRun()
        self.tools = [self.search_tool]
        
        # 3. Prompt Prolijo
        self.template = """Eres un investigador prolijo. 
        Tienes acceso a las siguientes herramientas:
        {tools}
        
        Historial de conversación:
        {chat_history}

        Usa estrictamente este formato:
        Thought: ¿Qué debo hacer?
        Action: [{tool_names}]
        Action Input: el término de búsqueda
        Observation: resultado
        ... (puedes repetir Thought/Action/Observation)
        Thought: Ya tengo la respuesta final.
        Final Answer: la respuesta final al usuario.

        Pregunta: {input}
        Thought: {agent_scratchpad}"""
        
        self.prompt = PromptTemplate.from_template(self.template)
        
    def get_executor(self):
        # Creamos el agente usando LCEL (Pipe operators)
        # Esto evita el error de 'create_react_agent'
        prompt_with_tools = self.prompt.partial(
            tools=render_text_description(self.tools),
            tool_names=", ".join([t.name for t in self.tools]),
        )
        
        agent = (
            {
                "input": lambda x: x["input"],
                "chat_history": lambda x: x.get("chat_history", ""),
                "agent_scratchpad": lambda x: format_log_to_str(x["intermediate_steps"]),
            }
            | prompt_with_tools
            | self.llm
            | ReActSingleInputOutputParser()
        )
        
        return AgentExecutor(
            agent=agent, 
            tools=self.tools, 
            verbose=True, 
            handle_parsing_errors=True
        )