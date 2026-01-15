import requests
from pathlib import Path

def fetch_steam_html(url: str, output_file: str):
    """
    获取Steam页面的HTML内容并保存到文件
    
    Args:
        url: Steam页面URL
        output_file: 输出文件路径
    """
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        print(f"正在获取页面: {url}")
        response = requests.get(url, headers=headers, timeout=10, verify=False)
        response.encoding = 'utf-8'
        
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            output_path = Path(output_file)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(response.text)
            
            print(f"HTML内容已成功保存到: {output_path}")
            print(f"文件大小: {len(response.text)} 字符")
            return True
        else:
            print(f"获取页面失败，状态码: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"发生错误: {e}")
        return False

if __name__ == "__main__":
    steam_url = "https://store.steampowered.com/app/588650/Dead_Cells"
    output_file = "e:\\PythonProject\\WechatAgents\\SteamAgent\\crew\\tests\\dead_cells.html"
    
    success = fetch_steam_html(steam_url, output_file)
    
    if success:
        print("\n测试成功！")
    else:
        print("\n测试失败！")
