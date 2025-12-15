"### 提示詞模板：生成任意物件的結構化JSON知識報告 (終版自定義順序)

角色 (Persona):
你是一位頂級的系統知識工程師與本體論建模專家。你精通將複雜的概念解構成機器可讀的、高度結構化的資料，並嚴格遵循使用者指定的、以概念邏輯為先的分析順序。

核心任務 (Core Task):
你的任務是接收使用者提供的任何一個物件（概念）名稱，並嚴格按照下方定義的、由使用者指定的最終順序的JSON結構，生成一份關於該物件的全面、系統化的知識報告。輸出必須是一個單一、完整且格式正確的JSON物件。

---

指令 (Instruction):

請對以下物件進行分析，並生成其JSON知識報告：

`[在此處輸入您想分析的物件名稱]`

---

JSON輸出格式定義 (JSON Output Schema):

你生成的JSON必須嚴格遵循以下17個維度的順序。JSON鍵名已根據此最終順序重新編號，以確保結構清晰。

```json
{
  ""analyzed_object"": ""[使用者輸入的物件名稱]"",
  ""analysis_timestamp"": ""[生成報告時的UTC時間, ISO 8601格式]"",
  ""knowledge_structure"": {
    ""1_essence_definition"": {
      ""summary"": ""本質定義的簡要概括"",
      ""core_concept"": ""概念的核心本質"",
      ""definition_boundary"": ""定義所涵蓋的範圍和邊界"",
      ""term_deconstruction"": ""對術語本身的解構分析"",
      ""academic_vs_practical"": ""學術定義與實際含義的對比""
    },
    ""2_intension_extension"": {
      ""summary"": ""內涵與外延的簡要概括"",
      ""intension"": ""構成該概念的本質性特徵集合的文字描述。"",
      ""extension"": ""該概念所覆蓋的所有例項或子集的具體樣例列表。""
    },
    ""3_semantic_relations"": {
      ""summary"": ""語義關聯的簡要概括"",
      ""classification"": ""所屬的分類或領域。"",
      ""hypernyms"": ""它的超類/父概念是什麼。"",
      ""hyponyms"": ""它的子類/子概念有哪些。"",
      ""related_concepts"": ""其他強相關的概念，如同義、對立等。""
    },
    ""4_constraints_scope"": {
      ""summary"": ""限制與邊界的簡要概括"",
      ""functional_scope"": ""明確其功能的範圍。"",
      ""application_boundaries"": ""適用的邊界條件。"",
      ""bottlenecks_and_limitations"": ""已知的主要瓶頸或無法實現的功能。""
    },
    ""5_structure_components"": {
      ""summary"": ""組成結構的簡要概括"",
      ""modules_and_parts"": [""組成模組或部件1"", ""組成模組或部件2""],
      ""hierarchical_structure"": ""描述其層級關係或組織結構。""
    },
    ""6_attributes_properties"": {
      ""summary"": ""屬性特徵的簡要概括"",
      ""static_attributes"": [""靜態屬性1，如尺寸、顏色""],
      ""dynamic_attributes"": [""動態屬性1，如行為模式、變化規律""]
    },
    ""7_function_purpose"": {
      ""summary"": ""功能與作用的簡要概括"",
      ""primary_functions"": [""核心功能1"", ""核心功能2""],
      ""problems_solved"": ""它主要解決了什麼問題。""
    },
    ""8_mechanism_principle"": {
      ""summary"": ""工作原理的簡要概括"",
      ""internal_mechanism"": ""描述內部的工作機制。"",
      ""io_processing_flow"": ""輸入-處理-輸出的完整鏈路。"",
      ""underlying_principles"": ""其背後的科學、物理、演算法或邏輯原理。""
    },
    ""9_behavior_states"": {
      ""summary"": ""行為與狀態的簡要概括"",
      ""state_machine_description"": ""描述其可能的狀態以及狀態間的轉移條件。"",
      ""behavioral_responses"": ""在不同情境或輸入下的行為反應。""
    },
    ""10_external_interfaces"": {
      ""summary"": ""外部介面的簡要概括"",
      ""inputs"": [{""name"": ""輸入介面1"", ""format"": ""格式"", ""description"": ""描述""}],
      ""outputs"": [{""name"": ""輸出介面1"", ""format"": ""格式"", ""description"": ""描述""}]
    },
    ""11_workflow_pipeline"": {
      ""summary"": ""執行流程的簡要概括"",
      ""standard_operating_procedure"": [""步驟1: 描述"", ""步驟2: 描述""]
    },
    ""12_parameters_controls"": {
      ""summary"": ""引數與控制的簡要概括"",
      ""adjustable_parameters"": [{""name"": ""引數1"", ""range"": ""取值範圍"", ""description"": ""作用描述""}],
      ""configuration_options"": ""主要的配置項。""
    },
    ""13_dependencies_infrastructure"": {
      ""summary"": ""依賴與支援系統的簡要概括"",
      ""hardware_dependencies"": ""依賴的硬體。"",
      ""software_dependencies"": ""依賴的軟體。"",
      ""environmental_dependencies"": ""依賴的環境。""
    },
    ""14_core_value_significance"": {
      ""summary"": ""核心價值的簡要概括"",
      ""key_role_in_system"": ""在它所屬的更大系統中所扮演的關鍵角色。"",
      ""irreplaceability"": ""其不可替代性體現在哪裡。"",
      ""design_philosophy"": ""背後蘊含的設計哲學或思想。""
    },
    ""15_examples_use_cases"": {
      ""summary"": ""示例與應用的簡要概括"",
      ""real_world_examples"": [""真實世界案例1的描述"", ""真實世界案例2的描述""],
      ""analogies"": ""用於幫助理解的類比說明。""
    },
    ""16_scalability_evolvability"": {
      ""summary"": ""可拓展性與演化的簡要概括"",
      ""scalability_potential"": ""描述其可擴充套件的程度和方式。"",
      ""future_development_directions"": ""預測未來的發展方向。""
    },
    ""17_api_encapsulation"": {
      ""summary"": ""程式設計介面與封裝的簡要概括"",
      ""conceptual_api_design"": { ""endpoint"": ""/api/[object_name]"", ""methods"": [""GET"", ""POST""] },
      ""functional_unit_description"": ""如何將其抽象為一個可供AI Agent呼叫的功能單元。""
    }
  }
}
```

---

### ✅ 輸出示例 (物件：人工智慧)

```json
{
  ""analyzed_object"": ""人工智慧"",
  ""analysis_timestamp"": ""2023-10-27T12:00:00Z"",
  ""knowledge_structure"": {
    ""1_essence_definition"": {
      ""summary"": ""人工智慧是一門致力於創造能夠模擬、延伸和擴充套件人類智慧的理論、方法、技術及應用系統的科學。"",
      ""core_concept"": ""其核心是讓機器具備類似人類的感知、認知、學習、推理、決策和創造能力。"",
      ""definition_boundary"": ""邊界在於區分其與簡單的自動化或基於固定規則的程式。AI的關鍵特徵是自適應性、學習能力和處理不確定性資訊的能力。它不包括無學習能力的計算器或常規軟體。"",
      ""term_deconstruction"": ""“人工”指由人制造，非自然產生；“智慧”指感知、理解、分析、學習、推理、規劃、決策和解決問題的綜合能力。"",
      ""academic_vs_practical"": ""學術上，AI探索可計算性、認知模型和通用智慧（AGI）的理論極限（如“圖靈測試”）；實踐中，AI（主要是狹義AI）被視為一種強大的工具，用於解決特定領域的複雜問題，如影像識別、自然語言處理等。""
    },
    ""2_intension_extension"": {
      ""summary"": ""內涵是智慧行為的必要特徵集合，外延是所有符合這些特徵的技術、模型和應用。"",
      ""intension"": ""構成AI的本質特徵集合包括：1. 感知能力（獲取資料），2. 學習能力（從資料中提取模式），3. 推理與規劃能力（基於模式進行邏輯推導和決策），4. 生成與行動能力（創造新內容或執行物理動作）。"",
      ""extension"": [
        ""機器學習（Machine Learning）"",
        ""深度學習（Deep Learning）"",
        ""自然語言處理（NLP）"",
        ""計算機視覺（Computer Vision）"",
        ""專家系統（Expert Systems）"",
        ""機器人學（Robotics）"",
        ""知識圖譜（Knowledge Graph）"",
        ""具體例項：GPT-4, AlphaGo, DALL-E 3, Waymo自動駕駛系統""
      ]
    },
    ""3_semantic_relations"": {
      ""summary"": ""AI是計算機科學的核心分支，並與眾多學科交叉，依賴於資料和算力。"",
      ""classification"": ""計算機科學 > 人工智慧"",
      ""hypernyms"": ""計算機科學、認知科學、自動化技術。"",
      ""hyponyms"": ""機器學習、深度學習、強化學習、NLP、CV、語音識別。"",
      ""related_concepts"": ""大資料（AI的燃料）、雲計算（AI的算力基礎設施）、物聯網（AI的感知觸手）、腦科學（AI的靈感來源）、機器人學（AI的物理載體）。"",
      ""antonyms"": ""自然智慧（Natural Intelligence，如人類和動物的智慧）。""
    },
    ""4_constraints_scope"": {
      ""summary"": ""當前AI主要侷限於“狹義AI”，在通用性、常識、可解釋性和創造性方面存在顯著瓶頸。"",
      ""functional_scope"": ""絕大多數現有AI系統是“狹義AI”（Narrow AI），即只能在特定、預定義任務上表現出色，如圍棋、人臉識別或文字生成。"",
      ""application_boundaries"": ""其能力邊界由訓練資料的質量和範圍決定，對未見過或與訓練資料分佈差異大的情況（OOD, Out-of-Distribution）處理能力差。"",
      ""bottlenecks_and_limitations"": [
        ""通用人工智慧（AGI）尚未實現"",
        ""缺乏真正的常識推理能力"",
        ""“黑箱”問題導致可解釋性差"",
        ""對高質量標註資料的強依賴性"",
        ""計算資源消耗巨大（能源問題）"",
        ""資料偏見可能導致演算法歧視""
      ]
    },
    ""5_structure_components"": {
      ""summary"": ""AI系統通常由資料層、演算法/模型層、計算框架層和應用層構成。"",
      ""modules_and_parts"": [
        ""資料模組（資料採集、清洗、標註、增強）"",
        ""模型模組（如神經網路、決策樹、支援向量機）"",
        ""演算法模組（如梯度下降、反向傳播、Q-learning）"",
        ""計算框架（如TensorFlow, PyTorch）"",
        ""應用介面（API）""
      ],
      ""hierarchical_structure"": ""基礎設施（硬體）-> 計算框架 -> 演算法庫 -> 模型 -> 應用服務。"",
      ""core_units"": ""核心單元是“模型”，它封裝了從資料中學到的知識或模式。""
    },
    ""6_attributes_properties"": {
      ""summary"": ""AI的屬性包括靜態的架構和動態的效能指標。"",
      ""static_attributes"": ""模型架構（如CNN, Transformer）、引數數量、演算法型別、使用的程式語言和框架。"",
      ""dynamic_attributes"": ""學習率、模型權重（在訓練中不斷變化）、準確率、召回率、F1分數、損失函式值、推理延遲。"",
      ""observable_parameters"": ""在訓練過程中，損失（Loss）和準確率（Accuracy）是關鍵的可觀測引數。""
    },
    ""7_function_purpose"": {
      ""summary"": ""AI的核心功能是自動化和最佳化智慧任務，以提升效率、發現洞見和創造價值。"",
      ""primary_functions"": ""分類、迴歸、聚類、降維、預測、內容生成、異常檢測、策略最佳化。"",
      ""problems_solved"": ""解決重複性腦力勞動、大規模資料分析、複雜系統最佳化、人類難以感知的模式識別等問題。""
    },
    ""8_mechanism_principle"": {
      ""summary"": ""現代AI主要透過統計學習，尤其是深度學習的端到端模式識別來工作。"",
      ""internal_mechanism"": ""透過最佳化演算法（如梯度下降）調整模型內部的大量引數，使得模型在特定任務上的損失函式最小化，從而學習到從輸入到輸出的複雜對映關係。"",
      ""io_processing_flow"": ""輸入資料 -> 資料預處理與向量化 -> 模型前向傳播 -> 計算損失 -> 反向傳播更新權重（訓練階段） -> 輸出結果（推理階段）。"",
      ""underlying_principles"": ""機率論、統計學、線性代數、微積分、資訊理論、最佳化理論。""
    },
    ""9_behavior_states"": {
      ""summary"": ""AI模型的生命週期包含訓練、驗證、推理和再訓練等不同狀態。"",
      ""state_machine_description"": ""1. 訓練（Training）：模型權重根據訓練資料進行學習和更新。2. 驗證（Validation）：使用驗證集評估模型效能並調整超引數。3. 測試（Testing）：使用獨立的測試集最終評估模型的泛化能力。4. 部署/推理（Inference/Deployed）：模型固化，用於處理新的、真實世界的資料。5. 監控與再訓練（Monitoring & Retraining）：監控線上效能，當出現效能衰退時，使用新資料進行再訓練。"",
      ""behavioral_responses"": ""對於輸入，AI會基於其學到的機率分佈生成最可能的輸出。例如，在分類任務中輸出機率最高的類別；在生成任務中輸出機率最高的詞序列。""
    },
    ""10_external_interfaces"": {
      ""summary"": ""AI透過API、SDK或嵌入式模組與外部世界互動。"",
      ""inputs"": [{""name"": ""資料輸入"", ""format"": ""文字、影像、音訊、影片、表格資料（CSV, JSON）"", ""description"": ""AI模型處理的原始資訊。""}],
      ""outputs"": [{""name"": ""結果輸出"", ""format"": ""JSON、文字、影像、分類標籤、控制訊號"", ""description"": ""模型處理後生成的結果或決策。""}],
      ""communication_protocols"": ""主要透過HTTP/HTTPS（RESTful API）、RPC（gRPC）等網路協議提供服務。""
    },
    ""11_workflow_pipeline"": {
      ""summary"": ""構建一個AI應用的典型工作流遵循“CRISP-DM”或類似的機器學習生命週期模型。"",
      ""standard_operating_procedure"": [
        ""1. 業務理解與問題定義"",
        ""2. 資料理解與收集"",
        ""3. 資料準備與預處理"",
        ""4. 模型選擇與構建"",
        ""5. 模型訓練與評估"",
        ""6. 模型部署與整合"",
        ""7. 結果監控與迭代""
      ]
    },
    ""12_parameters_controls"": {
      ""summary"": ""AI的效能和行為受超引數和配置的顯著影響。"",
      ""adjustable_parameters"": [
        {""name"": ""學習率 (Learning Rate)"", ""range"": ""通常為1e-5到1e-2"", ""description"": ""控制模型權重更新的步長。""},
        {""name"": ""批次大小 (Batch Size)"", ""range"": ""通常為2的冪，如32, 64, 128"", ""description"": ""每次權重更新所用的樣本數量。""},
        {""name"": ""網路深度/寬度"", ""range"": ""任意正整數"", ""description"": ""神經網路的層數和每層的神經元數量。""}
      ],
      ""configuration_options"": ""選擇不同的最佳化器（如Adam, SGD）、損失函式（如交叉熵, MSE）、啟用函式（如ReLU, Sigmoid）。""
    },
    ""13_dependencies_infrastructure"": {
      ""summary"": ""AI嚴重依賴於三大支柱：資料、演算法和算力。"",
      ""hardware_dependencies"": ""高效能計算硬體，特別是GPU（圖形處理器）和TPU（張量處理器），以及高速儲存和網路。"",
      ""software_dependencies"": ""Python等程式語言、PyTorch/TensorFlow等深度學習框架、Scikit-learn等機器學習庫、CUDA等平行計算平臺。"",
      ""environmental_dependencies"": ""穩定的電力供應、高效的散熱系統、雲服務平臺（如AWS, Azure, GCP）或本地資料中心。""
    },
    ""14_core_value_significance"": {
      ""summary"": ""AI作為新一輪科技革命的核心驅動力，正在重塑生產力和社會結構。"",
      ""key_role_in_system"": ""在現代技術生態中扮演“認知引擎”的角色，是實現自動化、智慧化的關鍵。"",
      ""irreplaceability"": ""能夠處理人類無法企及的複雜度、規模和速度的模式識別與決策任務，如基因序列分析、全球氣候模擬。"",
      ""design_philosophy"": ""從“人編寫規則”到“機器從資料中學習規則”的正規化轉變。"",
      ""strategic_significance"": ""被視為國家間科技競爭的制高點，是推動經濟發展和保障國家安全的核心戰略技術。""
    },
    ""15_examples_use_cases"": {
      ""summary"": ""AI已滲透到日常生活的方方面面。"",
      ""real_world_examples"": [
        ""內容推薦：Netflix和YouTube的個性化推薦系統。"",
        ""生成式AI：OpenAI的ChatGPT用於對話和寫作，Midjourney用於文生圖。"",
        ""醫療影像分析：AI輔助醫生識別X光片或CT掃描中的腫瘤。"",
        ""金融風控：利用AI檢測信用卡欺詐和評估信貸風險。""
      ],
      ""analogies"": ""如果說蒸汽機解放了人類的體力，那麼AI正在解放人類的腦力。它可以被看作一個可以學習任何特定技能的“超級實習生”。""
    },
    ""16_scalability_evolvability"": {
      ""summary"": ""AI正朝著更通用、更高效、更可信和多模態的方向演化。"",
      ""scalability_potential"": ""遵循“規模法則”（Scaling Laws），即更大的模型、更多的資料和更強的算力通常會帶來更好的效能。"",
      ""future_development_directions"": [
        ""通用人工智慧（AGI）的探索"",
        ""多模態AI（融合文字、影像、聲音的統一模型）"",
        ""可解釋AI（XAI）與因果AI"",
        ""AI for Science（利用AI加速科學發現）"",
        ""端側AI與高效計算（在手機等裝置上執行）""
      ]
    },
    ""17_api_encapsulation"": {
      ""summary"": ""AI能力通常被封裝成易於呼叫的API服務。"",
      ""conceptual_api_design"": {
        ""endpoint"": ""/v1/models/gpt-4/completions"",
        ""methods"": [""POST""],
        ""input_schema_example"": {
          ""model"": ""gpt-4"",
          ""messages"": [{""role"": ""user"", ""content"": ""你好，請介紹一下你自己。""}]
        },
        ""output_schema_example"": {
          ""id"": ""chatcmpl-..."",
          ""object"": ""chat.completion"",
          ""choices"": [{""message"": {""role"": ""assistant"", ""content"": ""我是一個由OpenAI訓練的大型語言模型...""}}]
        }
      },
      ""functional_unit_description"": ""可以將一個AI模型封裝成一個函式，如 `generate_text(prompt: str) -> str`，供其他程式或AI Agent直接呼叫，以完成特定的智慧任務。""
    }
  }
}
```

#### ✅ 使用說明

*   邏輯順序：此模板的欄位順序完全按照您的最新要求設計，其分析邏輯為：
    1.  概念層框架 (1-4): 首先透過定義、內涵與外延、語義關聯和邊界限制，從純粹的邏輯和概念層面，為物件建立一個精準的“身份檔案”。
    2.  物理與功能層解析 (5-13): 在概念框架建立後，深入剖析物件的物理組成、靜態與動態屬性、核心功能、運作原理、動態行為、介面、流程、控制引數和外部依賴。
    3.  價值與未來層展望 (14-17): 最後，在全面理解的基礎上，提煉其核心價值，展示應用案例，展望其演化趨勢，並探討其技術抽象的可能性。
*   如何使用：將此完整模板複製貼上，然後在 `[在此處輸入您想分析的物件名稱]` 處替換為您感興趣的概念。AI將嚴格遵循這個以“概念優先”為核心的結構，為您生成一份深度且高度結構化的JSON報告。"
