#!/usr/bin/env python3
"""
Excel 簡體轉繁體中文腳本
使用 OpenCC 將 Excel 文件中的簡體中文轉換為繁體中文
"""

import subprocess
import sys
from pathlib import Path

try:
    from openpyxl import load_workbook
except ImportError:
    print("正在安裝 openpyxl...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "openpyxl"])
    from openpyxl import load_workbook


def convert_text_s2t(text):
    """使用 opencc 轉換文本從簡體到繁體"""
    if not text or not isinstance(text, str):
        return text

    try:
        # 使用 opencc 命令行工具
        result = subprocess.run(
            ['opencc', '-c', 's2twp.json'],
            input=text,
            capture_output=True,
            text=True,
            check=True
        )
        return result.stdout
    except subprocess.CalledProcessError as e:
        print(f"轉換失敗: {e}")
        return text


def convert_excel_file(filepath):
    """轉換 Excel 文件中的所有文本"""
    print(f"正在處理: {filepath}")

    # 載入工作簿
    wb = load_workbook(filepath)
    total_cells = 0
    converted_cells = 0

    # 遍歷所有工作表
    for sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        print(f"  處理工作表: {sheet_name}")

        # 遍歷所有單元格
        for row in sheet.iter_rows():
            for cell in row:
                total_cells += 1
                if cell.value and isinstance(cell.value, str):
                    # 檢查是否包含中文字符
                    if any('\u4e00' <= char <= '\u9fff' for char in cell.value):
                        original = cell.value
                        converted = convert_text_s2t(original)
                        if converted != original:
                            cell.value = converted
                            converted_cells += 1

    # 保存文件
    wb.save(filepath)
    print(f"  完成! 總單元格: {total_cells}, 已轉換: {converted_cells}")
    return converted_cells


def main():
    """主函數"""
    # 查找所有 Excel 文件
    excel_files = list(Path('.').rglob('*.xlsx'))

    if not excel_files:
        print("未找到 Excel 文件")
        return

    print(f"找到 {len(excel_files)} 個 Excel 文件")
    print("=" * 50)

    total_converted = 0
    for excel_file in excel_files:
        # 跳過臨時文件
        if excel_file.name.startswith('~$'):
            continue

        converted = convert_excel_file(excel_file)
        total_converted += converted

    print("=" * 50)
    print(f"轉換完成! 總共轉換了 {total_converted} 個單元格")


if __name__ == "__main__":
    main()
