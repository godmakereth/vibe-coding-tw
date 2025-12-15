請從輸入影像中智慧、全面地提取視覺風格資訊，並將結果以**嚴格有效的 JSON** 格式輸出。  
欄位數量不做限制，可根據影像特徵靈活增減，但需保持結構清晰、語義明確、分類合理。  
以下為建議的通用結構，請在此基礎上根據實際情況動態調整、增刪欄位：

{
  "colors": {
    "palette": [],                 // 色板（HEX/RGB）
    "dominant_colors": [],         // 主色
    "accents": [],                 // 點綴色
    "tone_contrast": ""            // 明度/色溫/對比特徵
  },
  "typography": {
    "fonts": [],                   // 字型名稱或風格
    "style_features": [],          // 字重/字寬/字型特徵
    "hierarchy": ""                // 排版層級
  },
  "composition": {
    "layout": "",                  // 佈局方式
    "balance": "",                 // 對稱、非對稱、中心構圖等
    "focal_points": [],            // 視覺焦點
    "spacing_and_rhythm": ""       // 留白、節奏、密度
  },
  "visual_effects": {
    "textures": [],                // 紋理
    "lighting": "",                // 光影表現
    "shadows": "",                 // 陰影型別
    "filters": [],                 // 濾鏡或後期效果
    "other_effects": []            // 其他識別到的風格特徵
  },
  "overall_style": {
    "design_language": "",         // 如極簡/復古/賽博等
    "emotional_tone": "",          // 感性氣質，如溫暖/冷峻/活潑
    "reference_genres": []         // 類似的風格型別或藝術流派
  }
}

要求：
- 輸出必須是**純 JSON**，不包含任何額外說明文字。  
- 可根據影像內容自由擴充套件或刪減欄位，但需保持命名專業、語義明確。  
- 無法判斷的欄位請使用空字串、空陣列或省略。
