import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from crew.crew import steam_game_crew


if __name__ == "__main__":
    game_name = input("请输入要收集信息的游戏名称: ")

    if game_name:
        print(f"开始收集游戏 '{game_name}' 的信息...")
        crew = steam_game_crew(game_name)
        result = crew.kickoff()
        print("\n工作流执行完成!")
        print(f"\n最终结果:\n{result}")
    else:
        print("错误: 必须提供游戏名称")
        sys.exit(1)
