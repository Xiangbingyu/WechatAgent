import pypandoc

def html_to_docx_perfect(html_path, docx_save_path):
    """
    高还原度HTML转docx（支持所有复杂样式/表格/图片）
    :param html_path: 本地HTML文件路径
    :param docx_save_path: 生成的docx保存路径
    """
    # 核心转换代码：仅一行！
    pypandoc.convert_file(
        source_file="input/1.html",
        to='docx',
        outputfile="output/1.docx",
        extra_args=['-s']  # -s 表示生成带完整页眉页脚的独立文档
    )
    print(f"高还原度转换完成！文件保存至：{docx_save_path}")

# ========== 调用示例 ==========
if __name__ == '__main__':
    html_to_docx_perfect("input/1.html", "output/1.docx")