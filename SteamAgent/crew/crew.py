from crewai import Agent, Task, Crew
from crewai.project import CrewBase, agent, crew, task
from dotenv import load_dotenv
import os
import yaml
from pathlib import Path
from crew.tools import fetch_steam_info, create_markdown_and_download_images, save_as_html
from crew.models import sllm, wllm

load_dotenv()

@CrewBase
class SteamGameCrew:
    agents_config = "../prompts/agents.yaml"
    tasks_config = "../prompts/tasks.yaml"

    @agent
    def info_collector(self) -> Agent:
        config = self.agents_config["信息收集员"]
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            verbose=config["verbose"],
            allow_delegation=config["allow_delegation"],
            llm=sllm,
            tools=[fetch_steam_info]
            )

    @agent
    def info_organizer(self) -> Agent:
        config = self.agents_config["信息整理员"]
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            verbose=config["verbose"],
            allow_delegation=config["allow_delegation"],
            llm=sllm,
            tools=[create_markdown_and_download_images]
            )

    @agent
    def article_writer(self) -> Agent:
        config = self.agents_config["文章撰写员"]
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            verbose=config["verbose"],
            allow_delegation=config["allow_delegation"],
            llm=wllm,
            tools=[])

    @agent
    def html_formatter(self) -> Agent:
        config = self.agents_config["html格式输出员"]
        return Agent(
            role=config["role"],
            goal=config["goal"],
            backstory=config["backstory"],
            verbose=config["verbose"],
            allow_delegation=config["allow_delegation"],
            llm=sllm,
            tools=[save_as_html]
            )

    @task
    def collect_steam_game_info(self) -> Task:
        return Task(
            description=self.tasks_config["收集Steam游戏信息"]["description"],
            expected_output=self.tasks_config["收集Steam游戏信息"]["expected_output"],
            agent=self.info_collector(),
            tools=[fetch_steam_info]
            )

    @task
    def organize_game_info(self) -> Task:
        return Task(
            description=self.tasks_config["整理游戏信息"]["description"],
            expected_output=self.tasks_config["整理游戏信息"]["expected_output"],
            agent=self.info_organizer(),
            tools=[create_markdown_and_download_images]
            )

    @task
    def write_game_review(self) -> Task:
        return Task(
            description=self.tasks_config["撰写游戏评测"]["description"],
            expected_output=self.tasks_config["撰写游戏评测"]["expected_output"],
            agent=self.article_writer(),
            tools=[]
            )

    @task
    def convert_to_html(self) -> Task:
        return Task(
            description=self.tasks_config["转换为HTML文档"]["description"],
            expected_output=self.tasks_config["转换为HTML文档"]["expected_output"],
            agent=self.html_formatter(),
            tools=[save_as_html]
            )

    @crew
    def crew(self, game_name: str) -> Crew:
        collect_task = self.collect_steam_game_info()
        collect_task.description = f"{collect_task.description}\n\n游戏名称: {game_name}"
        
        organize_task = self.organize_game_info()
        organize_task.context = [collect_task]
        
        review_task = self.write_game_review()
        review_task.context = [organize_task]
        
        html_task = self.convert_to_html()
        html_task.context = [review_task]
        
        return Crew(
            agents=[self.info_collector(), self.info_organizer(), self.article_writer(), self.html_formatter()],
            tasks=[collect_task, organize_task, review_task, html_task],
            verbose=True,
            process="sequential"
            )


def steam_game_crew(game_name: str) -> Crew:
    return SteamGameCrew().crew(game_name)
