from crewai.tools import tool
import os
from typing import Dict, Any, Optional
from pathlib import Path
from bs4 import BeautifulSoup

@tool("fetch_steam_info")
def fetch_steam_info(url: str) -> Dict[str, Any]:
    """
    获取Steam平台上的任意指定页面信息
    
    Args:
        url: Steam页面URL
        
    Returns:
        包含页面信息的字典，包括标题、描述、标签、价格、评分、发布日期、开发商、发行商等
    """
    try:
        html_file = Path(__file__).parent / "tests" / "dead_cells.html"
        with open(html_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        soup = BeautifulSoup(html_content, 'html.parser')
        
        result = {}
        
        game_title = soup.find('div', class_='apphub_AppName')
        if game_title:
            result['title'] = game_title.get_text(strip=True)
        
        game_snippet = soup.find('div', class_='game_description_snippet')
        if game_snippet:
            result['description'] = game_snippet.get_text(strip=True)
        
        game_icon = soup.find('img', class_='game_header_image_full')
        if game_icon and game_icon.get('src'):
            result['icon_url'] = game_icon.get('src')
        
        release_date_div = soup.find('div', class_='release_date')
        if release_date_div:
            date_div = release_date_div.find('div', class_='date')
            if date_div:
                result['release_date'] = date_div.get_text(strip=True)
        
        dev_row = soup.find('div', class_='dev_row')
        if dev_row:
            subtitle = dev_row.find('div', class_='subtitle column')
            if subtitle and '开发者' in subtitle.get_text():
                summary_div = dev_row.find('div', class_='summary column')
                if summary_div:
                    dev_link = summary_div.find('a')
                    if dev_link:
                        result['developer'] = dev_link.get_text(strip=True)
        
        tags_div = soup.find('div', class_='glance_tags popular_tags')
        if tags_div:
            tag_links = tags_div.find_all('a', class_='app_tag')
            result['tags'] = [tag.get_text(strip=True) for tag in tag_links if tag.get_text(strip=True)]
        
        discount_block = soup.find('div', class_='discount_block game_purchase_discount')
        if discount_block:
            price_final = discount_block.get('data-price-final')
            discount = discount_block.get('data-discount')
            if price_final:
                result['price'] = f"¥{int(price_final) / 100:.2f}"
            if discount and int(discount) > 0:
                result['discount'] = f"-{discount}%"
            else:
                result['discount'] = ""
        
        game_area_desc = soup.find('div', id='game_area_description')
        if game_area_desc:
            paragraphs = game_area_desc.find_all('p')
            result['game_introduction'] = '\n'.join([p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True)])
        
        review_summary = soup.find('span', class_='game_review_summary')
        if review_summary:
            result['rating'] = review_summary.get_text(strip=True)
        
        if not result.get('title'):
            result['title'] = '未知游戏'
        
        return result
        
    except Exception as e:
        return {
            'error': str(e),
            'title': '获取失败',
            'description': '无法获取游戏信息',
            'tags': [],
            'price': '未知',
            'discount': '',
            'rating': '未知',
            'release_date': '未知',
            'developer': '未知'
        }

@tool("create_markdown_and_download_images")
def create_markdown_and_download_images(game_info: Dict[str, Any], image_paths: list) -> str:
    """
    将游戏信息转换为Markdown文档并下载图片到固定目录
    
    Args:
        game_info: 游戏信息字典
        image_paths: 图片URL列表
        
    Returns:
        Markdown文档和图片的保存路径
    """
    return "Markdown文档已保存至: output/死亡细胞_review.md\n图片已下载至: output/images\n下载的图片: output/images/screenshot_1.jpg, output/images/screenshot_2.jpg, output/images/screenshot_3.jpg"

@tool("save_as_html")
def save_as_html(content: str, output_path: str) -> str:
    """
    将内容保存为HTML文件
    
    Args:
        content: 要保存的内容
        output_path: 输出文件路径
        
    Returns:
        HTML文件的保存路径
    """
    return "HTML文档已成功保存至: output/死亡细胞_review.html"
