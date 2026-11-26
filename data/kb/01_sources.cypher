// DiaLearn MAS | 01_sources.cypher | namespace dialearn-v2
// Import files in manifest order. MERGE allows repeated import.

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:3a23328f22b6225c"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="What Is Diabetes?",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetes Tests & Diagnosis",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:494132908161b835"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Symptoms & Causes of Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Healthy Living with Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="WHO Diagnosis and management for patients with diabetes (2017)",s.url="https://iris.who.int/handle/10665/254746",s.source_kind="book";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:beeead25d2f3da4f"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Preventing Diabetes Problems",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:3dcaee60d2efc505"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Your Game Plan to Prevent Type 2 Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-type-2-diabetes/game-plan",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:d665ea562314b751"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetes & Foot Problems",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/foot-problems",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:409af00917b2315e"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetic Kidney Disease",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-kidney-disease",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:96230fcd25266924"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetic Eye Disease",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-eye-disease",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:8ae113b8e991d38d"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Insulin Resistance & Prediabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:b17c1b698ea78a95"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Symptoms of type 2 diabetes and how it's diagnosed",s.url="https://www.nhs.uk/conditions/type-2-diabetes/symptoms/",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:193dbe5caf58c3bc"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Complications of type 2 diabetes",s.url="https://www.nhs.uk/conditions/type-2-diabetes/complications/",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:718dcb5f64734eda"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Treatment for type 2 diabetes",s.url="https://www.nhs.uk/conditions/type-2-diabetes/food-and-keeping-active/",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:d0d64cc81634edd1"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetes",s.url="https://www.nhs.uk/conditions/diabetes/",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:6a5c26b44783f292"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Tại sao cần kiểm soát chỉ số HbA1c ở bệnh nhân tiểu đường?",s.url="https://www.vinmec.com/vie/bai-viet/tai-sao-can-kiem-soat-chi-so-hba1c-o-benh-nhan-tieu-duong-vi",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:1fa1016bb380f771"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Cảnh giác biến chứng thần kinh ở bệnh nhân đái tháo đường",s.url="https://www.vinmec.com/vie/bai-viet/canh-giac-bien-chung-kinh-o-benh-nhan-dai-thao-duong-vi",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:c91dd249a32636ca"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Dấu hiệu và tiêu chuẩn chẩn đoán tiền tiểu đường",s.url="https://www.vinmec.com/vie/bai-viet/dau-hieu-va-tieu-chuan-chan-doan-tien-tieu-duong-vi",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:dc52ce2b3a3f63ef"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Những câu người bệnh tiểu đường nên hỏi bác sĩ khi đi khám",s.url="https://www.vinmec.com/vie/bai-viet/nhung-cau-nguoi-benh-tieu-duong-nen-hoi-bac-si-khi-di-kham-vi",s.source_kind="web";

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:4493f618cd906a04"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK Diabetes in America Handout",s.url="https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf",s.source_kind="book";
