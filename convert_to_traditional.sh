#!/bin/bash

# 簡體轉繁體中文腳本
# 使用 OpenCC 將所有 .md 文件從簡體中文轉換為繁體中文

echo "開始轉換 Markdown 文件..."
echo "======================================"

# 計數器
total=0
success=0
failed=0

# 查找所有 .md 文件並轉換
while IFS= read -r file; do
    ((total++))
    echo "[$total] 轉換: $file"

    # 創建臨時文件
    temp_file="${file}.tmp"

    # 使用 opencc 轉換 (s2twp.json: 簡體到繁體台灣正體，包含慣用詞轉換)
    if opencc -i "$file" -o "$temp_file" -c s2twp.json 2>/dev/null; then
        # 轉換成功，替換原文件
        mv "$temp_file" "$file"
        ((success++))
    else
        echo "  ⚠️  轉換失敗: $file"
        # 清理臨時文件
        rm -f "$temp_file"
        ((failed++))
    fi
done < <(find . -name "*.md" -type f)

echo "======================================"
echo "轉換完成！"
echo "總計: $total 個文件"
echo "成功: $success 個文件"
echo "失敗: $failed 個文件"
