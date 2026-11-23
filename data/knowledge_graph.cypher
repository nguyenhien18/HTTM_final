// DiaLearn 2.2: web/PDF sources, typed links and evidence paths.

// Upserts only. Runtime loader performs atomic namespace-scoped synchronization.

CREATE CONSTRAINT dl_uid IF NOT EXISTS FOR (n:DLNode) REQUIRE n.uid IS UNIQUE;

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:3a23328f22b6225c"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK What Is Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K01"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K01",d.label="Tiểu đường và insulin",d.text="Tiểu đường xảy ra khi glucose trong máu quá cao. Insulin giúp glucose đi vào tế bào; cơ thể thiếu insulin hoặc sử dụng insulin kém làm glucose tích lại trong máu.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes",d.body="{\"id\": \"K01\", \"title\": \"Tiểu đường và insulin\", \"text\": \"Tiểu đường xảy ra khi glucose trong máu quá cao. Insulin giúp glucose đi vào tế bào; cơ thể thiếu insulin hoặc sử dụng insulin kém làm glucose tích lại trong máu.\", \"entities\": [\"tiểu đường\", \"insulin\", \"glucose\"], \"kind\": \"web\", \"source_title\": \"NIDDK What Is Diabetes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes\", \"locator\": \"Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"445c543b24e42de4ffe1463387977af7cd96f897978a4b12471f31770b97bbf8\"}",d.locator="Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K01"}),(s:DLSource {uid:"dialearn-v2:source:3a23328f22b6225c"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiểu đường",e.name="tieu duong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K01"}),(e:DLEntity {uid:"dialearn-v2:entity:tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:insulin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="insulin",e.name="insulin";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K01"}),(e:DLEntity {uid:"dialearn-v2:entity:insulin"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:glucose"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="glucose",e.name="glucose";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K01"}),(e:DLEntity {uid:"dialearn-v2:entity:glucose"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:3a23328f22b6225c"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK What Is Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K02"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K02",d.label="Các loại tiểu đường",d.text="Các nhóm thường gặp gồm típ 1, típ 2 và tiểu đường thai kỳ. Các nhóm có nguyên nhân và cách quản lý khác nhau, cần được nhân viên y tế xác định.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes",d.body="{\"id\": \"K02\", \"title\": \"Các loại tiểu đường\", \"text\": \"Các nhóm thường gặp gồm típ 1, típ 2 và tiểu đường thai kỳ. Các nhóm có nguyên nhân và cách quản lý khác nhau, cần được nhân viên y tế xác định.\", \"entities\": [\"típ 1\", \"típ 2\", \"thai kỳ\"], \"kind\": \"web\", \"source_title\": \"NIDDK What Is Diabetes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes\", \"locator\": \"Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"15c0977b9257e70ee55b4ac00e1dc73ee633adf2d6decb24b7a06ba83730c4d7\"}",d.locator="Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K02"}),(s:DLSource {uid:"dialearn-v2:source:3a23328f22b6225c"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tip 1"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="típ 1",e.name="tip 1";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K02"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 1"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="típ 2",e.name="tip 2";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K02"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:thai ky"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="thai kỳ",e.name="thai ky";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K02"}),(e:DLEntity {uid:"dialearn-v2:entity:thai ky"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK Diabetes Tests and Diagnosis",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K03"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K03",d.label="Xác định bệnh bằng xét nghiệm",d.text="Bác sĩ sử dụng xét nghiệm máu và thường cần xét nghiệm thứ hai để xác nhận. Thiết bị đo đường huyết tại nhà không tự thay thế quy trình chẩn đoán.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis",d.body="{\"id\": \"K03\", \"title\": \"Xác định bệnh bằng xét nghiệm\", \"text\": \"Bác sĩ sử dụng xét nghiệm máu và thường cần xét nghiệm thứ hai để xác nhận. Thiết bị đo đường huyết tại nhà không tự thay thế quy trình chẩn đoán.\", \"entities\": [\"xét nghiệm\", \"chẩn đoán\", \"máy đo\"], \"kind\": \"web\", \"source_title\": \"NIDDK Diabetes Tests and Diagnosis\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis\", \"locator\": \"Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"ace86ddf22aba47f103f9b8d1e434c59b6ee60ec7e2ae533a8e9312827b610e4\"}",d.locator="Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K03"}),(s:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:xet nghiem"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="xét nghiệm",e.name="xet nghiem";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K03"}),(e:DLEntity {uid:"dialearn-v2:entity:xet nghiem"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:chan doan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="chẩn đoán",e.name="chan doan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K03"}),(e:DLEntity {uid:"dialearn-v2:entity:chan doan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:may do"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="máy đo",e.name="may do";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K03"}),(e:DLEntity {uid:"dialearn-v2:entity:may do"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK Diabetes Tests and Diagnosis",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K04"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K04",d.label="HbA1c phản ánh thời gian nào",d.text="HbA1c phản ánh mức glucose trung bình khoảng ba tháng. Đây là chỉ số khác với một lần đo glucose tại một thời điểm. Một số tình trạng máu hoặc thai kỳ có thể ảnh hưởng kết quả.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis",d.body="{\"id\": \"K04\", \"title\": \"HbA1c phản ánh thời gian nào\", \"text\": \"HbA1c phản ánh mức glucose trung bình khoảng ba tháng. Đây là chỉ số khác với một lần đo glucose tại một thời điểm. Một số tình trạng máu hoặc thai kỳ có thể ảnh hưởng kết quả.\", \"entities\": [\"hba1c\", \"a1c\", \"ba tháng\"], \"kind\": \"web\", \"source_title\": \"NIDDK Diabetes Tests and Diagnosis\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis\", \"locator\": \"Mục: A1C test\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"fc8bd51706a10b59f6439411334832f65bda748b81002f0265e0d4dee0c3dd62\", \"source_id\": \"niddk-tests\", \"publisher\": \"NIDDK\", \"section\": \"A1C test\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis#a1c\", \"source_sha256\": \"a00cc55db8ae140939baccb2df2a45033d8ffc7ff5b9d5218423cabd717ceb1c\", \"passage_sha256\": \"c0de8b0dc5be5f43e7b92ac0c2e0d4225c86b7b1476c87a41212f8be74fc1102\", \"source_checked\": \"2026-11-20\", \"quote_excerpt\": \"provides your average levels of blood glucose over the last 3 months.\", \"quote_lang\": \"en\"}",d.locator="Mục: A1C test",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis#a1c",d.passage_sha256="c0de8b0dc5be5f43e7b92ac0c2e0d4225c86b7b1476c87a41212f8be74fc1102";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K04"}),(s:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:hba1c"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="hba1c",e.name="hba1c";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K04"}),(e:DLEntity {uid:"dialearn-v2:entity:hba1c"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:a1c"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="a1c",e.name="a1c";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K04"}),(e:DLEntity {uid:"dialearn-v2:entity:a1c"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ba thang"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="ba tháng",e.name="ba thang";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K04"}),(e:DLEntity {uid:"dialearn-v2:entity:ba thang"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK Diabetes Tests and Diagnosis",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K05"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K05",d.label="Glucose lúc đói",d.text="Xét nghiệm glucose huyết tương lúc đói đo glucose tại một thời điểm sau khi nhịn ăn ít nhất tám giờ theo hướng dẫn của cơ sở y tế.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis",d.body="{\"id\": \"K05\", \"title\": \"Glucose lúc đói\", \"text\": \"Xét nghiệm glucose huyết tương lúc đói đo glucose tại một thời điểm sau khi nhịn ăn ít nhất tám giờ theo hướng dẫn của cơ sở y tế.\", \"entities\": [\"lúc đói\", \"nhịn ăn\", \"fpg\"], \"kind\": \"web\", \"source_title\": \"NIDDK Diabetes Tests and Diagnosis\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis\", \"locator\": \"Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"45694befb15b8575d639f0e47399cbbc8cda37da175fd2e2dd9a3d2da97ca059\"}",d.locator="Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K05"}),(s:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:luc doi"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="lúc đói",e.name="luc doi";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K05"}),(e:DLEntity {uid:"dialearn-v2:entity:luc doi"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nhin an"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="nhịn ăn",e.name="nhin an";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K05"}),(e:DLEntity {uid:"dialearn-v2:entity:nhin an"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:fpg"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="fpg",e.name="fpg";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K05"}),(e:DLEntity {uid:"dialearn-v2:entity:fpg"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:494132908161b835"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK Symptoms and Causes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K06"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K06",d.label="Triệu chứng thường gặp",d.text="Những triệu chứng có thể gặp gồm tiểu nhiều, khát nhiều, mệt, nhìn mờ và vết thương lâu lành. Có triệu chứng cần trao đổi với nhân viên y tế để được xét nghiệm phù hợp.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes",d.body="{\"id\": \"K06\", \"title\": \"Triệu chứng thường gặp\", \"text\": \"Những triệu chứng có thể gặp gồm tiểu nhiều, khát nhiều, mệt, nhìn mờ và vết thương lâu lành. Có triệu chứng cần trao đổi với nhân viên y tế để được xét nghiệm phù hợp.\", \"entities\": [\"triệu chứng\", \"tiểu nhiều\", \"khát nhiều\", \"nhìn mờ\"], \"kind\": \"web\", \"source_title\": \"NIDDK Symptoms and Causes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes\", \"locator\": \"Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"d032bdd1df754083851cfa9c30f04eaf63346f873976e6967fc2b82e2f85df65\"}",d.locator="Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K06"}),(s:DLSource {uid:"dialearn-v2:source:494132908161b835"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:trieu chung"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="triệu chứng",e.name="trieu chung";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K06"}),(e:DLEntity {uid:"dialearn-v2:entity:trieu chung"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu nhieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiểu nhiều",e.name="tieu nhieu";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K06"}),(e:DLEntity {uid:"dialearn-v2:entity:tieu nhieu"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khat nhieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="khát nhiều",e.name="khat nhieu";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K06"}),(e:DLEntity {uid:"dialearn-v2:entity:khat nhieu"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nhin mo"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="nhìn mờ",e.name="nhin mo";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K06"}),(e:DLEntity {uid:"dialearn-v2:entity:nhin mo"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:494132908161b835"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK Symptoms and Causes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K07"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K07",d.label="Không có triệu chứng vẫn cần lưu ý",d.text="Tiểu đường típ 2 có thể tiến triển chậm và một số người không nhận ra triệu chứng. Không có biểu hiện rõ không đồng nghĩa chắc chắn không mắc bệnh.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes",d.body="{\"id\": \"K07\", \"title\": \"Không có triệu chứng vẫn cần lưu ý\", \"text\": \"Tiểu đường típ 2 có thể tiến triển chậm và một số người không nhận ra triệu chứng. Không có biểu hiện rõ không đồng nghĩa chắc chắn không mắc bệnh.\", \"entities\": [\"không triệu chứng\", \"không biểu hiện\", \"típ 2\"], \"kind\": \"web\", \"source_title\": \"NIDDK Symptoms and Causes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes\", \"locator\": \"Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"e17971c54cb05ad71ccec62d491b2a4086a6f4f302640725c50de43f5546bdd1\"}",d.locator="Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K07"}),(s:DLSource {uid:"dialearn-v2:source:494132908161b835"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khong trieu chung"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="không triệu chứng",e.name="khong trieu chung";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K07"}),(e:DLEntity {uid:"dialearn-v2:entity:khong trieu chung"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khong bieu hien"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="không biểu hiện",e.name="khong bieu hien";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K07"}),(e:DLEntity {uid:"dialearn-v2:entity:khong bieu hien"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="típ 2",e.name="tip 2";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K07"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:494132908161b835"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK Symptoms and Causes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K08"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K08",d.label="Nguyên nhân và yếu tố liên quan",d.text="Tiểu đường típ 2 liên quan tới việc cơ thể sử dụng insulin kém và không tạo đủ insulin. Di truyền cùng các yếu tố lối sống có thể góp phần vào quá trình này.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes",d.body="{\"id\": \"K08\", \"title\": \"Nguyên nhân và yếu tố liên quan\", \"text\": \"Tiểu đường típ 2 liên quan tới việc cơ thể sử dụng insulin kém và không tạo đủ insulin. Di truyền cùng các yếu tố lối sống có thể góp phần vào quá trình này.\", \"entities\": [\"nguyên nhân\", \"kháng insulin\", \"di truyền\"], \"kind\": \"web\", \"source_title\": \"NIDDK Symptoms and Causes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes\", \"locator\": \"Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"c05588564c131dda980a01ac17311bb74a564e6b676de179db933cac74c01434\"}",d.locator="Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K08"}),(s:DLSource {uid:"dialearn-v2:source:494132908161b835"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nguyen nhan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="nguyên nhân",e.name="nguyen nhan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K08"}),(e:DLEntity {uid:"dialearn-v2:entity:nguyen nhan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khang insulin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="kháng insulin",e.name="khang insulin";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K08"}),(e:DLEntity {uid:"dialearn-v2:entity:khang insulin"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:di truyen"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="di truyền",e.name="di truyen";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K08"}),(e:DLEntity {uid:"dialearn-v2:entity:di truyen"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK Healthy Living with Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K09"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K09",d.label="Ăn uống theo kế hoạch",d.text="Kế hoạch ăn uống phù hợp giúp quản lý glucose. Lựa chọn khẩu phần và thực phẩm nên được trao đổi với nhóm chăm sóc để phù hợp nhu cầu từng người.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes",d.body="{\"id\": \"K09\", \"title\": \"Ăn uống theo kế hoạch\", \"text\": \"Kế hoạch ăn uống phù hợp giúp quản lý glucose. Lựa chọn khẩu phần và thực phẩm nên được trao đổi với nhóm chăm sóc để phù hợp nhu cầu từng người.\", \"entities\": [\"ăn uống\", \"khẩu phần\", \"dinh dưỡng\"], \"kind\": \"web\", \"source_title\": \"NIDDK Healthy Living with Diabetes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes\", \"locator\": \"Mục: How can I plan what to eat or drink when I have diabetes?\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"9ab578cc87c356ccf28f261d2364ac263b258e93fbf2ff752df992ee4bbe100c\", \"source_id\": \"niddk-living\", \"publisher\": \"NIDDK\", \"section\": \"How can I plan what to eat or drink when I have diabetes?\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes#eatdrink\", \"source_sha256\": \"d021d752e98f90d5aea37884ee829309232bc1da1c26778d68a6d5860362919b\", \"passage_sha256\": \"0cc37579d1d654791d38e9e4ad4d13b567785c2fa24429377247102df74008fb\", \"source_checked\": \"2026-11-20\"}",d.locator="Mục: How can I plan what to eat or drink when I have diabetes?",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes#eatdrink",d.passage_sha256="0cc37579d1d654791d38e9e4ad4d13b567785c2fa24429377247102df74008fb";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K09"}),(s:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:an uong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="ăn uống",e.name="an uong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K09"}),(e:DLEntity {uid:"dialearn-v2:entity:an uong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khau phan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="khẩu phần",e.name="khau phan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K09"}),(e:DLEntity {uid:"dialearn-v2:entity:khau phan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:dinh duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="dinh dưỡng",e.name="dinh duong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K09"}),(e:DLEntity {uid:"dialearn-v2:entity:dinh duong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK Healthy Living with Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K10"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K10",d.label="Vận động và sinh hoạt",d.text="Vận động là một phần của lối sống hỗ trợ quản lý tiểu đường. Hoạt động cần phù hợp tình trạng sức khỏe và kế hoạch chăm sóc của từng người.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes",d.body="{\"id\": \"K10\", \"title\": \"Vận động và sinh hoạt\", \"text\": \"Vận động là một phần của lối sống hỗ trợ quản lý tiểu đường. Hoạt động cần phù hợp tình trạng sức khỏe và kế hoạch chăm sóc của từng người.\", \"entities\": [\"vận động\", \"tập luyện\", \"thể dục\"], \"kind\": \"web\", \"source_title\": \"NIDDK Healthy Living with Diabetes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes\", \"locator\": \"Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"d2472cc23973d0f90931d0086f9dc5142d5d58b3c7e5191cd10b8fd4733a51bc\"}",d.locator="Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K10"}),(s:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:van dong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="vận động",e.name="van dong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K10"}),(e:DLEntity {uid:"dialearn-v2:entity:van dong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tap luyen"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tập luyện",e.name="tap luyen";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K10"}),(e:DLEntity {uid:"dialearn-v2:entity:tap luyen"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:the duc"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="thể dục",e.name="the duc";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K10"}),(e:DLEntity {uid:"dialearn-v2:entity:the duc"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK Healthy Living with Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K11"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K11",d.label="Ngủ và quản lý sức khỏe",d.text="Giấc ngủ và các thói quen sinh hoạt là thành phần của sống lành mạnh. Nên phối hợp cùng nhóm chăm sóc để xây dựng kế hoạch phù hợp thay vì áp dụng một công thức chung.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes",d.body="{\"id\": \"K11\", \"title\": \"Ngủ và quản lý sức khỏe\", \"text\": \"Giấc ngủ và các thói quen sinh hoạt là thành phần của sống lành mạnh. Nên phối hợp cùng nhóm chăm sóc để xây dựng kế hoạch phù hợp thay vì áp dụng một công thức chung.\", \"entities\": [\"ngủ\", \"giấc ngủ\", \"sinh hoạt\"], \"kind\": \"web\", \"source_title\": \"NIDDK Healthy Living with Diabetes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes\", \"locator\": \"Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"b0da8f973ab6c1ea69f0294d2aea85d5730650e8f0cdcfce6fcd42bec084c109\"}",d.locator="Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K11"}),(s:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ngu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="ngủ",e.name="ngu";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K11"}),(e:DLEntity {uid:"dialearn-v2:entity:ngu"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:giac ngu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="giấc ngủ",e.name="giac ngu";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K11"}),(e:DLEntity {uid:"dialearn-v2:entity:giac ngu"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:sinh hoat"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="sinh hoạt",e.name="sinh hoat";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K11"}),(e:DLEntity {uid:"dialearn-v2:entity:sinh hoat"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="WHO Diagnosis and management for patients with diabetes (2017)",s.url="https://iris.who.int/handle/10665/254746",s.source_kind="book";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K12"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K12",d.label="Phối hợp các thành phần quản lý",d.text="Quản lý tiểu đường phối hợp ăn uống lành mạnh, vận động và điều trị theo chỉ định. Cần trao đổi với nhân viên y tế về kế hoạch phù hợp.",d.url="https://iris.who.int/handle/10665/254746",d.body="{\"id\": \"K12\", \"title\": \"Phối hợp các thành phần quản lý\", \"text\": \"Quản lý tiểu đường phối hợp ăn uống lành mạnh, vận động và điều trị theo chỉ định. Cần trao đổi với nhân viên y tế về kế hoạch phù hợp.\", \"entities\": [\"nhóm chăm sóc\", \"bác sĩ\", \"quản lý\"], \"kind\": \"book\", \"source_title\": \"WHO Diagnosis and management for patients with diabetes (2017)\", \"url\": \"https://iris.who.int/handle/10665/254746\", \"locator\": \"PDF tr.20–21; in tr.13–14\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"66d9975a7a8d3234acb92ee2470f892cb7962d75cea572917fa90ca69a3ddb2e\"}",d.locator="PDF tr.20–21; in tr.13–14",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K12"}),(s:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nhom cham soc"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="nhóm chăm sóc",e.name="nhom cham soc";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K12"}),(e:DLEntity {uid:"dialearn-v2:entity:nhom cham soc"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:bac si"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="bác sĩ",e.name="bac si";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K12"}),(e:DLEntity {uid:"dialearn-v2:entity:bac si"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:quan ly"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="quản lý",e.name="quan ly";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K12"}),(e:DLEntity {uid:"dialearn-v2:entity:quan ly"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="WHO Diagnosis and management for patients with diabetes (2017)",s.url="https://iris.who.int/handle/10665/254746",s.source_kind="book";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K13"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K13",d.label="Mục tiêu theo dõi cá nhân",d.text="Mục tiêu glucose và HbA1c có thể thay đổi theo tuổi, thuốc và tình trạng sức khỏe. Nhân viên y tế hỗ trợ xác định mục tiêu cá nhân.",d.url="https://iris.who.int/handle/10665/254746",d.body="{\"id\": \"K13\", \"title\": \"Mục tiêu theo dõi cá nhân\", \"text\": \"Mục tiêu glucose và HbA1c có thể thay đổi theo tuổi, thuốc và tình trạng sức khỏe. Nhân viên y tế hỗ trợ xác định mục tiêu cá nhân.\", \"entities\": [\"theo dõi\", \"mục tiêu\", \"hba1c\"], \"kind\": \"book\", \"source_title\": \"WHO Diagnosis and management for patients with diabetes (2017)\", \"url\": \"https://iris.who.int/handle/10665/254746\", \"locator\": \"PDF tr.18–19; in tr.11–12\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"523027b93a560e12bc650eb714d4b5887343fbb6f6ca44c5747e1af032ea5cb1\"}",d.locator="PDF tr.18–19; in tr.11–12",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K13"}),(s:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:theo doi"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="theo dõi",e.name="theo doi";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K13"}),(e:DLEntity {uid:"dialearn-v2:entity:theo doi"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:muc tieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="mục tiêu",e.name="muc tieu";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K13"}),(e:DLEntity {uid:"dialearn-v2:entity:muc tieu"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:hba1c"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="hba1c",e.name="hba1c";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K13"}),(e:DLEntity {uid:"dialearn-v2:entity:hba1c"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="WHO Diagnosis and management for patients with diabetes (2017)",s.url="https://iris.who.int/handle/10665/254746",s.source_kind="book";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K14"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K14",d.label="Phòng ngừa biến chứng",d.text="Tăng glucose kéo dài có thể ảnh hưởng mắt, thận, thần kinh và bàn chân. Quản lý bệnh nhằm giảm nguy cơ biến chứng.",d.url="https://iris.who.int/handle/10665/254746",d.body="{\"id\": \"K14\", \"title\": \"Phòng ngừa biến chứng\", \"text\": \"Tăng glucose kéo dài có thể ảnh hưởng mắt, thận, thần kinh và bàn chân. Quản lý bệnh nhằm giảm nguy cơ biến chứng.\", \"entities\": [\"biến chứng\", \"bàn chân\", \"thận\", \"mắt\"], \"kind\": \"book\", \"source_title\": \"WHO Diagnosis and management for patients with diabetes (2017)\", \"url\": \"https://iris.who.int/handle/10665/254746\", \"locator\": \"PDF tr.16–17; in tr.9–10\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"df73cd8b94b5c6f9ca110ba9467fa1fcef21d3b409f87421b6e5967784de2824\"}",d.locator="PDF tr.16–17; in tr.9–10",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K14"}),(s:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:bien chung"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="biến chứng",e.name="bien chung";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K14"}),(e:DLEntity {uid:"dialearn-v2:entity:bien chung"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="bàn chân",e.name="ban chan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K14"}),(e:DLEntity {uid:"dialearn-v2:entity:ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:than"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="thận",e.name="than";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K14"}),(e:DLEntity {uid:"dialearn-v2:entity:than"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:mat"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="mắt",e.name="mat";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K14"}),(e:DLEntity {uid:"dialearn-v2:entity:mat"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="WHO Diagnosis and management for patients with diabetes (2017)",s.url="https://iris.who.int/handle/10665/254746",s.source_kind="book";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K15"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K15",d.label="Thuốc trong kế hoạch chăm sóc",d.text="Dùng thuốc theo chỉ định và trao đổi thắc mắc với bác sĩ. Không tự thay đổi điều trị dựa trên thông tin từ ứng dụng học tập.",d.url="https://iris.who.int/handle/10665/254746",d.body="{\"id\": \"K15\", \"title\": \"Thuốc trong kế hoạch chăm sóc\", \"text\": \"Dùng thuốc theo chỉ định và trao đổi thắc mắc với bác sĩ. Không tự thay đổi điều trị dựa trên thông tin từ ứng dụng học tập.\", \"entities\": [\"thuốc\", \"điều trị\", \"insulin\"], \"kind\": \"book\", \"source_title\": \"WHO Diagnosis and management for patients with diabetes (2017)\", \"url\": \"https://iris.who.int/handle/10665/254746\", \"locator\": \"PDF tr.28–29; in tr.21–22\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"30fd3436a7eb5caea1482747da71735d217aa34467ef84c392aac6672653c61b\"}",d.locator="PDF tr.28–29; in tr.21–22",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K15"}),(s:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:thuoc"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="thuốc",e.name="thuoc";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K15"}),(e:DLEntity {uid:"dialearn-v2:entity:thuoc"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:dieu tri"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="điều trị",e.name="dieu tri";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K15"}),(e:DLEntity {uid:"dialearn-v2:entity:dieu tri"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:insulin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="insulin",e.name="insulin";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K15"}),(e:DLEntity {uid:"dialearn-v2:entity:insulin"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="WHO Diagnosis and management for patients with diabetes (2017)",s.url="https://iris.who.int/handle/10665/254746",s.source_kind="book";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K16"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K16",d.label="Ăn uống đều đặn",d.text="Tài liệu nhấn mạnh bữa ăn cân đối, lượng năng lượng phù hợp và ăn đều đặn. Kế hoạch ăn uống cần được tư vấn theo từng người.",d.url="https://iris.who.int/handle/10665/254746",d.body="{\"id\": \"K16\", \"title\": \"Ăn uống đều đặn\", \"text\": \"Tài liệu nhấn mạnh bữa ăn cân đối, lượng năng lượng phù hợp và ăn đều đặn. Kế hoạch ăn uống cần được tư vấn theo từng người.\", \"entities\": [\"đều đặn\", \"bữa ăn\", \"cân đối\"], \"kind\": \"book\", \"source_title\": \"WHO Diagnosis and management for patients with diabetes (2017)\", \"url\": \"https://iris.who.int/handle/10665/254746\", \"locator\": \"PDF tr.22–23; in tr.15–16\", \"accessed\": \"2026-11-05\", \"content_sha256\": \"d7700d87c8475d50892d75a139038c538f98f441625926ffa72c7efea66c4e3a\"}",d.locator="PDF tr.22–23; in tr.15–16",d.source_link=null,d.passage_sha256=null;

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K16"}),(s:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:deu dan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="đều đặn",e.name="deu dan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K16"}),(e:DLEntity {uid:"dialearn-v2:entity:deu dan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:bua an"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="bữa ăn",e.name="bua an";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K16"}),(e:DLEntity {uid:"dialearn-v2:entity:bua an"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:can doi"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="cân đối",e.name="can doi";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K16"}),(e:DLEntity {uid:"dialearn-v2:entity:can doi"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:3a23328f22b6225c"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="What Is Diabetes?",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K17"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K17",d.label="Tiểu đường thai kỳ là gì?",d.text="Tiểu đường thai kỳ xuất hiện trong thai kỳ. Dạng này thường hết sau sinh, nhưng người từng mắc có nguy cơ tiểu đường típ 2 cao hơn về sau.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes",d.body="{\"source_id\": \"niddk-overview\", \"publisher\": \"NIDDK\", \"section\": \"Gestational diabetes\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes#:~:text=Gestational%20diabetes\", \"source_sha256\": \"6165ed246c557153bfcd7e945dcc53e3dfa24154616379685b9e756989c7dce0\", \"passage_sha256\": \"88eb5c1f0edc244e8c9e34d4a39e88c5d857adf244e20468ed937c678b5c101d\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Gestational diabetes\", \"id\": \"K17\", \"title\": \"Tiểu đường thai kỳ là gì?\", \"text\": \"Tiểu đường thai kỳ xuất hiện trong thai kỳ. Dạng này thường hết sau sinh, nhưng người từng mắc có nguy cơ tiểu đường típ 2 cao hơn về sau.\", \"entities\": [\"tiểu đường thai kỳ\", \"sau sinh\", \"típ 2\"], \"topics\": [\"overview\"], \"kind\": \"web\", \"source_title\": \"What Is Diabetes?\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"1b2a650ab0395deaba88e09a632ace649750e8c4ab25bd22fca7f14387241577\"}",d.locator="Mục: Gestational diabetes",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes#:~:text=Gestational%20diabetes",d.passage_sha256="88eb5c1f0edc244e8c9e34d4a39e88c5d857adf244e20468ed937c678b5c101d";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K17"}),(s:DLSource {uid:"dialearn-v2:source:3a23328f22b6225c"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu duong thai ky"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiểu đường thai kỳ",e.name="tieu duong thai ky";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K17"}),(e:DLEntity {uid:"dialearn-v2:entity:tieu duong thai ky"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:sau sinh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="sau sinh",e.name="sau sinh";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K17"}),(e:DLEntity {uid:"dialearn-v2:entity:sau sinh"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="típ 2",e.name="tip 2";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K17"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:3a23328f22b6225c"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="What Is Diabetes?",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K18"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K18",d.label="Vai trò insulin trong tiểu đường típ 1",d.text="Trong tiểu đường típ 1, hệ miễn dịch tấn công các tế bào tạo insulin của tuyến tụy. Cơ thể tạo rất ít hoặc không tạo insulin.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes",d.body="{\"source_id\": \"niddk-overview\", \"publisher\": \"NIDDK\", \"section\": \"Type 1 diabetes\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes#:~:text=Type%201%20diabetes\", \"source_sha256\": \"6165ed246c557153bfcd7e945dcc53e3dfa24154616379685b9e756989c7dce0\", \"passage_sha256\": \"4aaa4cc6bb7cf10aab7e26cb7d682737e9415e5cd24fde72a5f78f8f7abb8c0d\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Type 1 diabetes\", \"id\": \"K18\", \"title\": \"Vai trò insulin trong tiểu đường típ 1\", \"text\": \"Trong tiểu đường típ 1, hệ miễn dịch tấn công các tế bào tạo insulin của tuyến tụy. Cơ thể tạo rất ít hoặc không tạo insulin.\", \"entities\": [\"típ 1\", \"tuyến tụy\", \"miễn dịch\", \"insulin\"], \"topics\": [\"overview\", \"medication\"], \"kind\": \"web\", \"source_title\": \"What Is Diabetes?\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"a941a70ec1e92176871e2bd572b84c116dea7f06ad6b5f655f52c0163a40c201\"}",d.locator="Mục: Type 1 diabetes",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes#:~:text=Type%201%20diabetes",d.passage_sha256="4aaa4cc6bb7cf10aab7e26cb7d682737e9415e5cd24fde72a5f78f8f7abb8c0d";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K18"}),(s:DLSource {uid:"dialearn-v2:source:3a23328f22b6225c"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tip 1"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="típ 1",e.name="tip 1";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K18"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 1"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tuyen tuy"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tuyến tụy",e.name="tuyen tuy";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K18"}),(e:DLEntity {uid:"dialearn-v2:entity:tuyen tuy"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:mien dich"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="miễn dịch",e.name="mien dich";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K18"}),(e:DLEntity {uid:"dialearn-v2:entity:mien dich"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:insulin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="insulin",e.name="insulin";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K18"}),(e:DLEntity {uid:"dialearn-v2:entity:insulin"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetes Tests & Diagnosis",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K19"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K19",d.label="Nghiệm pháp dung nạp glucose OGTT",d.text="Nghiệm pháp dung nạp glucose đường uống (OGTT) giúp phát hiện tiền tiểu đường, tiểu đường típ 2 và tiểu đường thai kỳ. Nhân viên y tế đo glucose trước và sau khi người được xét nghiệm uống dung dịch glucose theo quy trình.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis",d.body="{\"source_id\": \"niddk-tests\", \"publisher\": \"NIDDK\", \"section\": \"Oral glucose tolerance test\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis#tolerance\", \"source_sha256\": \"a00cc55db8ae140939baccb2df2a45033d8ffc7ff5b9d5218423cabd717ceb1c\", \"passage_sha256\": \"4b782949a9176064b14cd63af54cc621aa645d41ce11b81a0f654584d38c339b\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Oral glucose tolerance test\", \"id\": \"K19\", \"title\": \"Nghiệm pháp dung nạp glucose OGTT\", \"text\": \"Nghiệm pháp dung nạp glucose đường uống (OGTT) giúp phát hiện tiền tiểu đường, tiểu đường típ 2 và tiểu đường thai kỳ. Nhân viên y tế đo glucose trước và sau khi người được xét nghiệm uống dung dịch glucose theo quy trình.\", \"entities\": [\"ogtt\", \"dung nạp glucose\", \"xét nghiệm\"], \"topics\": [\"tests\"], \"kind\": \"web\", \"source_title\": \"Diabetes Tests & Diagnosis\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"cbc5689b95613d14346a0041a86a3ad38a7578f477c99f1f693ccd60186bc6df\"}",d.locator="Mục: Oral glucose tolerance test",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis#tolerance",d.passage_sha256="4b782949a9176064b14cd63af54cc621aa645d41ce11b81a0f654584d38c339b";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K19"}),(s:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ogtt"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="ogtt",e.name="ogtt";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K19"}),(e:DLEntity {uid:"dialearn-v2:entity:ogtt"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:dung nap glucose"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="dung nạp glucose",e.name="dung nap glucose";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K19"}),(e:DLEntity {uid:"dialearn-v2:entity:dung nap glucose"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:xet nghiem"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="xét nghiệm",e.name="xet nghiem";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K19"}),(e:DLEntity {uid:"dialearn-v2:entity:xet nghiem"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetes Tests & Diagnosis",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K20"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K20",d.label="Xét nghiệm tự kháng thể khi phân biệt típ 1",d.text="Khi cần phân biệt tiểu đường típ 1, bác sĩ có thể tìm tự kháng thể trong mẫu máu. Tự kháng thể là protein của hệ miễn dịch có thể tấn công nhầm mô hoặc tế bào khỏe mạnh.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis",d.body="{\"source_id\": \"niddk-tests\", \"publisher\": \"NIDDK\", \"section\": \"Autoantibodies\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis#autoantibodies\", \"source_sha256\": \"a00cc55db8ae140939baccb2df2a45033d8ffc7ff5b9d5218423cabd717ceb1c\", \"passage_sha256\": \"9545f1abe57652be9ebc08ff4622f9553d001f72cfb1d1bdaa9142cf164a4e5a\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Autoantibodies\", \"id\": \"K20\", \"title\": \"Xét nghiệm tự kháng thể khi phân biệt típ 1\", \"text\": \"Khi cần phân biệt tiểu đường típ 1, bác sĩ có thể tìm tự kháng thể trong mẫu máu. Tự kháng thể là protein của hệ miễn dịch có thể tấn công nhầm mô hoặc tế bào khỏe mạnh.\", \"entities\": [\"tự kháng thể\", \"típ 1\", \"phân loại tiểu đường\"], \"topics\": [\"tests\", \"overview\"], \"kind\": \"web\", \"source_title\": \"Diabetes Tests & Diagnosis\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"1bd957c64ba6a559c7d6687789d65f8156efc3937d1399dffce099856cee378a\"}",d.locator="Mục: Autoantibodies",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis#autoantibodies",d.passage_sha256="9545f1abe57652be9ebc08ff4622f9553d001f72cfb1d1bdaa9142cf164a4e5a";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K20"}),(s:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tu khang the"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tự kháng thể",e.name="tu khang the";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K20"}),(e:DLEntity {uid:"dialearn-v2:entity:tu khang the"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tip 1"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="típ 1",e.name="tip 1";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K20"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 1"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phan loai tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="phân loại tiểu đường",e.name="phan loai tieu duong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K20"}),(e:DLEntity {uid:"dialearn-v2:entity:phan loai tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:494132908161b835"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Symptoms & Causes of Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K21"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K21",d.label="Diễn tiến triệu chứng tiểu đường típ 1",d.text="Triệu chứng tiểu đường típ 1 có thể xuất hiện nhanh, đặc biệt ở trẻ em. Người lớn cũng có thể mắc và đôi khi triệu chứng tiến triển chậm hơn.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes",d.body="{\"source_id\": \"niddk-symptoms\", \"publisher\": \"NIDDK\", \"section\": \"Type 1 diabetes symptoms\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes#:~:text=Type%201%20diabetes%20symptoms\", \"source_sha256\": \"f8f2d13fc426114466754c5a12523150760091af97b3cc92a8587cd6b6d76d95\", \"passage_sha256\": \"bbc5650216d77f94a00f6b1d824f7c9b90ea520f174ac4dad613f61b8c04c317\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Type 1 diabetes symptoms\", \"id\": \"K21\", \"title\": \"Diễn tiến triệu chứng tiểu đường típ 1\", \"text\": \"Triệu chứng tiểu đường típ 1 có thể xuất hiện nhanh, đặc biệt ở trẻ em. Người lớn cũng có thể mắc và đôi khi triệu chứng tiến triển chậm hơn.\", \"entities\": [\"típ 1\", \"trẻ em\", \"triệu chứng\"], \"topics\": [\"symptoms\"], \"kind\": \"web\", \"source_title\": \"Symptoms & Causes of Diabetes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"9d9051a5e0fe1f74a98734b6457896143be4548469d381124e625b241792221d\"}",d.locator="Mục: Type 1 diabetes symptoms",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes#:~:text=Type%201%20diabetes%20symptoms",d.passage_sha256="bbc5650216d77f94a00f6b1d824f7c9b90ea520f174ac4dad613f61b8c04c317";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K21"}),(s:DLSource {uid:"dialearn-v2:source:494132908161b835"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tip 1"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="típ 1",e.name="tip 1";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K21"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 1"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tre em"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="trẻ em",e.name="tre em";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K21"}),(e:DLEntity {uid:"dialearn-v2:entity:tre em"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:trieu chung"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="triệu chứng",e.name="trieu chung";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K21"}),(e:DLEntity {uid:"dialearn-v2:entity:trieu chung"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:494132908161b835"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Symptoms & Causes of Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K22"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K22",d.label="Các yếu tố liên quan tiểu đường típ 2",d.text="Tiểu đường típ 2 liên quan đến kháng insulin, khi tế bào đáp ứng kém với insulin. Một số yếu tố như tiền sử gia đình và ít vận động có thể góp phần làm tăng nguy cơ.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes",d.body="{\"source_id\": \"niddk-symptoms\", \"publisher\": \"NIDDK\", \"section\": \"What causes type 2 diabetes?\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes#causesType2\", \"source_sha256\": \"f8f2d13fc426114466754c5a12523150760091af97b3cc92a8587cd6b6d76d95\", \"passage_sha256\": \"78ece7b58f868aa67a4bf046ff4bd09e223d29c12189fdc9758c74d4d915b2a9\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: What causes type 2 diabetes?\", \"id\": \"K22\", \"title\": \"Các yếu tố liên quan tiểu đường típ 2\", \"text\": \"Tiểu đường típ 2 liên quan đến kháng insulin, khi tế bào đáp ứng kém với insulin. Một số yếu tố như tiền sử gia đình và ít vận động có thể góp phần làm tăng nguy cơ.\", \"entities\": [\"típ 2\", \"kháng insulin\", \"tiền sử gia đình\", \"ít vận động\"], \"topics\": [\"overview\"], \"kind\": \"web\", \"source_title\": \"Symptoms & Causes of Diabetes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"45f77496a8c1b190b171b9f2ed4627748fafece5218955367ed28b14ff198da1\"}",d.locator="Mục: What causes type 2 diabetes?",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes#causesType2",d.passage_sha256="78ece7b58f868aa67a4bf046ff4bd09e223d29c12189fdc9758c74d4d915b2a9";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K22"}),(s:DLSource {uid:"dialearn-v2:source:494132908161b835"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="típ 2",e.name="tip 2";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K22"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khang insulin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="kháng insulin",e.name="khang insulin";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K22"}),(e:DLEntity {uid:"dialearn-v2:entity:khang insulin"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tien su gia dinh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiền sử gia đình",e.name="tien su gia dinh";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K22"}),(e:DLEntity {uid:"dialearn-v2:entity:tien su gia dinh"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:it van dong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="ít vận động",e.name="it van dong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K22"}),(e:DLEntity {uid:"dialearn-v2:entity:it van dong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Healthy Living with Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K23"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K23",d.label="Phương pháp chia đĩa khi lên thực đơn",d.text="Phương pháp chia đĩa là cách ước lượng khẩu phần bằng mắt. Ví dụ minh họa gồm nửa đĩa rau không chứa nhiều tinh bột, một phần tư thực phẩm giàu đạm và một phần tư thực phẩm giàu carbohydrate có chất xơ.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes",d.body="{\"source_id\": \"niddk-living\", \"publisher\": \"NIDDK\", \"section\": \"Plate method\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes#:~:text=Plate%20method\", \"source_sha256\": \"d021d752e98f90d5aea37884ee829309232bc1da1c26778d68a6d5860362919b\", \"passage_sha256\": \"16d71383738e844d6447eaf84b392bee757327dcc680145d72d7ce68c8e947f4\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Plate method\", \"id\": \"K23\", \"title\": \"Phương pháp chia đĩa khi lên thực đơn\", \"text\": \"Phương pháp chia đĩa là cách ước lượng khẩu phần bằng mắt. Ví dụ minh họa gồm nửa đĩa rau không chứa nhiều tinh bột, một phần tư thực phẩm giàu đạm và một phần tư thực phẩm giàu carbohydrate có chất xơ.\", \"entities\": [\"phương pháp chia đĩa\", \"khẩu phần\", \"chất xơ\", \"rau không tinh bột\"], \"topics\": [\"nutrition\"], \"kind\": \"web\", \"source_title\": \"Healthy Living with Diabetes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"ae61ee893c21a07744eb0e27d731459d2ef6758736a4fcd5d8f09b28038e6175\"}",d.locator="Mục: Plate method",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes#:~:text=Plate%20method",d.passage_sha256="16d71383738e844d6447eaf84b392bee757327dcc680145d72d7ce68c8e947f4";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K23"}),(s:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phuong phap chia dia"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="phương pháp chia đĩa",e.name="phuong phap chia dia";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K23"}),(e:DLEntity {uid:"dialearn-v2:entity:phuong phap chia dia"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khau phan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="khẩu phần",e.name="khau phan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K23"}),(e:DLEntity {uid:"dialearn-v2:entity:khau phan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:chat xo"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="chất xơ",e.name="chat xo";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K23"}),(e:DLEntity {uid:"dialearn-v2:entity:chat xo"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:rau khong tinh bot"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="rau không tinh bột",e.name="rau khong tinh bot";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K23"}),(e:DLEntity {uid:"dialearn-v2:entity:rau khong tinh bot"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Healthy Living with Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K24"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K24",d.label="Đồ uống ít đường bổ sung",d.text="Khi lập kế hoạch ăn uống, có thể chọn đồ uống ít hoặc không có đường bổ sung, chẳng hạn nước hoặc trà không đường. Kế hoạch ăn uống nên phù hợp với nhu cầu và hoàn cảnh từng người.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes",d.body="{\"source_id\": \"niddk-living\", \"publisher\": \"NIDDK\", \"section\": \"Choose healthy foods and drinks\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes#:~:text=Choose%20healthy%20foods%20and%20drinks\", \"source_sha256\": \"d021d752e98f90d5aea37884ee829309232bc1da1c26778d68a6d5860362919b\", \"passage_sha256\": \"3d35a192cf666578d159288e8f3d15e07f2923b32ff46e8fc1f86de11ed4dd94\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Choose healthy foods and drinks\", \"id\": \"K24\", \"title\": \"Đồ uống ít đường bổ sung\", \"text\": \"Khi lập kế hoạch ăn uống, có thể chọn đồ uống ít hoặc không có đường bổ sung, chẳng hạn nước hoặc trà không đường. Kế hoạch ăn uống nên phù hợp với nhu cầu và hoàn cảnh từng người.\", \"entities\": [\"đồ uống\", \"đường bổ sung\", \"nước\", \"trà không đường\"], \"topics\": [\"nutrition\"], \"kind\": \"web\", \"source_title\": \"Healthy Living with Diabetes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"25cc1bf7099763cf4e8966390b81736118f4df57811b5d515203851a24257381\"}",d.locator="Mục: Choose healthy foods and drinks",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes#:~:text=Choose%20healthy%20foods%20and%20drinks",d.passage_sha256="3d35a192cf666578d159288e8f3d15e07f2923b32ff46e8fc1f86de11ed4dd94";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K24"}),(s:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:do uong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="đồ uống",e.name="do uong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K24"}),(e:DLEntity {uid:"dialearn-v2:entity:do uong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:duong bo sung"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="đường bổ sung",e.name="duong bo sung";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K24"}),(e:DLEntity {uid:"dialearn-v2:entity:duong bo sung"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nuoc"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="nước",e.name="nuoc";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K24"}),(e:DLEntity {uid:"dialearn-v2:entity:nuoc"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tra khong duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="trà không đường",e.name="tra khong duong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K24"}),(e:DLEntity {uid:"dialearn-v2:entity:tra khong duong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:beeead25d2f3da4f"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Preventing Diabetes Problems",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K25"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K25",d.label="Liên hệ giữa tiểu đường, tim mạch và đột quỵ",d.text="Tiểu đường có thể làm tổn thương mạch máu và góp phần làm tăng nguy cơ bệnh tim và đột quỵ. Kiểm soát glucose, huyết áp và cholesterol theo kế hoạch chăm sóc giúp giảm nguy cơ.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems",d.body="{\"source_id\": \"niddk-problems\", \"publisher\": \"NIDDK\", \"section\": \"Heart Disease & Stroke\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems#:~:text=Heart%20Disease%20%26%20Stroke\", \"source_sha256\": \"f9d34e220d33acef9cc9a3e78921a335c0de4ae9acd5aac6aaeeb65ed393c9ce\", \"passage_sha256\": \"a89b7f9607e999c86b25387cf5a5217b6acb0b5b39d6fb77ce6224d2108eb58a\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Heart Disease & Stroke\", \"quote_excerpt\": \"Diabetes can damage blood vessels and lead to heart disease and stroke.\", \"quote_lang\": \"en\", \"id\": \"K25\", \"title\": \"Liên hệ giữa tiểu đường, tim mạch và đột quỵ\", \"text\": \"Tiểu đường có thể làm tổn thương mạch máu và góp phần làm tăng nguy cơ bệnh tim và đột quỵ. Kiểm soát glucose, huyết áp và cholesterol theo kế hoạch chăm sóc giúp giảm nguy cơ.\", \"entities\": [\"tim mạch\", \"đột quỵ\", \"mạch máu\", \"cholesterol\"], \"topics\": [\"complications\"], \"kind\": \"web\", \"source_title\": \"Preventing Diabetes Problems\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"c80c424748b7e9acd5525ee2e62926c3600cffc3182564e8b220f3224e3f0a1b\"}",d.locator="Mục: Heart Disease & Stroke",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems#:~:text=Heart%20Disease%20%26%20Stroke",d.passage_sha256="a89b7f9607e999c86b25387cf5a5217b6acb0b5b39d6fb77ce6224d2108eb58a";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K25"}),(s:DLSource {uid:"dialearn-v2:source:beeead25d2f3da4f"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tim mach"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tim mạch",e.name="tim mach";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K25"}),(e:DLEntity {uid:"dialearn-v2:entity:tim mach"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:dot quy"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="đột quỵ",e.name="dot quy";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K25"}),(e:DLEntity {uid:"dialearn-v2:entity:dot quy"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:mach mau"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="mạch máu",e.name="mach mau";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K25"}),(e:DLEntity {uid:"dialearn-v2:entity:mach mau"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:cholesterol"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="cholesterol",e.name="cholesterol";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K25"}),(e:DLEntity {uid:"dialearn-v2:entity:cholesterol"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:beeead25d2f3da4f"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Preventing Diabetes Problems",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K26"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K26",d.label="Sức khỏe răng miệng khi có tiểu đường",d.text="Tiểu đường có liên quan đến các vấn đề răng miệng như bệnh nướu, khô miệng và nhiễm trùng. Vệ sinh răng miệng và khám nha khoa định kỳ là một phần của chăm sóc sức khỏe.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems",d.body="{\"source_id\": \"niddk-problems\", \"publisher\": \"NIDDK\", \"section\": \"Gum Disease & Other Dental Problems\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems#:~:text=Gum%20Disease%20%26%20Other%20Dental%20Problems\", \"source_sha256\": \"f9d34e220d33acef9cc9a3e78921a335c0de4ae9acd5aac6aaeeb65ed393c9ce\", \"passage_sha256\": \"9fef77f9e93906e577703b5f94a0f277c8e918aece8ae809355ef3573211fe61\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Gum Disease & Other Dental Problems\", \"id\": \"K26\", \"title\": \"Sức khỏe răng miệng khi có tiểu đường\", \"text\": \"Tiểu đường có liên quan đến các vấn đề răng miệng như bệnh nướu, khô miệng và nhiễm trùng. Vệ sinh răng miệng và khám nha khoa định kỳ là một phần của chăm sóc sức khỏe.\", \"entities\": [\"răng miệng\", \"bệnh nướu\", \"khô miệng\", \"nha khoa\"], \"topics\": [\"complications\"], \"kind\": \"web\", \"source_title\": \"Preventing Diabetes Problems\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"76e033549a80327d5b6161bdf732d99a85dc5f8ffee94722fcf2ddae048a9f7d\"}",d.locator="Mục: Gum Disease & Other Dental Problems",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems#:~:text=Gum%20Disease%20%26%20Other%20Dental%20Problems",d.passage_sha256="9fef77f9e93906e577703b5f94a0f277c8e918aece8ae809355ef3573211fe61";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K26"}),(s:DLSource {uid:"dialearn-v2:source:beeead25d2f3da4f"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:rang mieng"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="răng miệng",e.name="rang mieng";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K26"}),(e:DLEntity {uid:"dialearn-v2:entity:rang mieng"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh nuou"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="bệnh nướu",e.name="benh nuou";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K26"}),(e:DLEntity {uid:"dialearn-v2:entity:benh nuou"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:kho mieng"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="khô miệng",e.name="kho mieng";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K26"}),(e:DLEntity {uid:"dialearn-v2:entity:kho mieng"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nha khoa"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="nha khoa",e.name="nha khoa";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K26"}),(e:DLEntity {uid:"dialearn-v2:entity:nha khoa"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:3dcaee60d2efc505"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Your Game Plan to Prevent Type 2 Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-type-2-diabetes/game-plan",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K27"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K27",d.label="Bắt đầu vận động từ mức phù hợp",d.text="Để thay đổi thói quen vận động, có thể bắt đầu chậm bằng hoạt động phù hợp như đi bộ ngắn rồi tăng dần. Nhóm chăm sóc có thể giúp chọn loại hoạt động phù hợp.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-type-2-diabetes/game-plan",d.body="{\"source_id\": \"niddk-prevention\", \"publisher\": \"NIDDK\", \"section\": \"Move more\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-type-2-diabetes/game-plan#move\", \"source_sha256\": \"24ea1a04420c87c9fbdb883e14562f074c80fb252e52c61a7c42bf4df224cd61\", \"passage_sha256\": \"76ba7dec8b0d6b3112ac3862ba828689055e93f777ecf419bf33d591cc242c35\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Move more\", \"id\": \"K27\", \"title\": \"Bắt đầu vận động từ mức phù hợp\", \"text\": \"Để thay đổi thói quen vận động, có thể bắt đầu chậm bằng hoạt động phù hợp như đi bộ ngắn rồi tăng dần. Nhóm chăm sóc có thể giúp chọn loại hoạt động phù hợp.\", \"entities\": [\"bắt đầu vận động\", \"đi bộ\", \"tăng dần\"], \"topics\": [\"lifestyle\"], \"kind\": \"web\", \"source_title\": \"Your Game Plan to Prevent Type 2 Diabetes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-type-2-diabetes/game-plan\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"3c04e3cd699a2cc635f7c2411b07280aa296f0ca819b77f3bc5b9264a7d2f1ba\"}",d.locator="Mục: Move more",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-type-2-diabetes/game-plan#move",d.passage_sha256="76ba7dec8b0d6b3112ac3862ba828689055e93f777ecf419bf33d591cc242c35";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K27"}),(s:DLSource {uid:"dialearn-v2:source:3dcaee60d2efc505"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:bat dau van dong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="bắt đầu vận động",e.name="bat dau van dong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K27"}),(e:DLEntity {uid:"dialearn-v2:entity:bat dau van dong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:di bo"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="đi bộ",e.name="di bo";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K27"}),(e:DLEntity {uid:"dialearn-v2:entity:di bo"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tang dan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tăng dần",e.name="tang dan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K27"}),(e:DLEntity {uid:"dialearn-v2:entity:tang dan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:3dcaee60d2efc505"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Your Game Plan to Prevent Type 2 Diabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-type-2-diabetes/game-plan",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K28"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K28",d.label="Ghi lại tiến độ thay đổi lối sống",d.text="Ghi lại bữa ăn, vận động và tiến độ có thể giúp nhận ra thói quen nào đang thay đổi và phần nào cần điều chỉnh khi phòng ngừa tiểu đường típ 2.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-type-2-diabetes/game-plan",d.body="{\"source_id\": \"niddk-prevention\", \"publisher\": \"NIDDK\", \"section\": \"Track your progress\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-type-2-diabetes/game-plan#progress\", \"source_sha256\": \"24ea1a04420c87c9fbdb883e14562f074c80fb252e52c61a7c42bf4df224cd61\", \"passage_sha256\": \"c24b688f9a304f7c509ddeeeb532229bfd59fa8bb183c657ce5473dafc42bf78\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Track your progress\", \"id\": \"K28\", \"title\": \"Ghi lại tiến độ thay đổi lối sống\", \"text\": \"Ghi lại bữa ăn, vận động và tiến độ có thể giúp nhận ra thói quen nào đang thay đổi và phần nào cần điều chỉnh khi phòng ngừa tiểu đường típ 2.\", \"entities\": [\"nhật ký\", \"theo dõi tiến độ\", \"phòng ngừa\"], \"topics\": [\"lifestyle\"], \"kind\": \"web\", \"source_title\": \"Your Game Plan to Prevent Type 2 Diabetes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-type-2-diabetes/game-plan\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"8c827c3b912dbe258db8702180af6296a6531fb16b14f85e8c49335ddc0e5a42\"}",d.locator="Mục: Track your progress",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-type-2-diabetes/game-plan#progress",d.passage_sha256="c24b688f9a304f7c509ddeeeb532229bfd59fa8bb183c657ce5473dafc42bf78";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K28"}),(s:DLSource {uid:"dialearn-v2:source:3dcaee60d2efc505"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nhat ky"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="nhật ký",e.name="nhat ky";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K28"}),(e:DLEntity {uid:"dialearn-v2:entity:nhat ky"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:theo doi tien do"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="theo dõi tiến độ",e.name="theo doi tien do";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K28"}),(e:DLEntity {uid:"dialearn-v2:entity:theo doi tien do"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phong ngua"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="phòng ngừa",e.name="phong ngua";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K28"}),(e:DLEntity {uid:"dialearn-v2:entity:phong ngua"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:d665ea562314b751"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetes & Foot Problems",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/foot-problems",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K29"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K29",d.label="Vì sao bàn chân có thể bị tổn thương?",d.text="Tổn thương thần kinh do tiểu đường có thể làm giảm cảm giác ở bàn chân, khiến vết phồng hoặc vết thương nhỏ khó nhận ra. Lưu thông máu giảm cũng có thể làm vết thương lâu lành.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/foot-problems",d.body="{\"source_id\": \"niddk-feet\", \"publisher\": \"NIDDK\", \"section\": \"How can diabetes affect my feet?\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/foot-problems#how-fp\", \"source_sha256\": \"94ce1941e695555e1604158efd0a32e9a7161d102747833be2406c289ee408eb\", \"passage_sha256\": \"0da07e1e8a467ed157254c4b67baa9e8b58d921a45a6b2791c44c73f73438b41\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: How can diabetes affect my feet?\", \"quote_excerpt\": \"can make you lose feeling in your feet.\", \"quote_lang\": \"en\", \"id\": \"K29\", \"title\": \"Vì sao bàn chân có thể bị tổn thương?\", \"text\": \"Tổn thương thần kinh do tiểu đường có thể làm giảm cảm giác ở bàn chân, khiến vết phồng hoặc vết thương nhỏ khó nhận ra. Lưu thông máu giảm cũng có thể làm vết thương lâu lành.\", \"entities\": [\"bàn chân\", \"giảm cảm giác\", \"tổn thương thần kinh\", \"vết thương lâu lành\"], \"topics\": [\"complications\"], \"kind\": \"web\", \"source_title\": \"Diabetes & Foot Problems\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/foot-problems\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"a3f0f1b7bdde775ef9bc4e8be31690f4e09b827c47690b3838e01b956e48a877\"}",d.locator="Mục: How can diabetes affect my feet?",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/foot-problems#how-fp",d.passage_sha256="0da07e1e8a467ed157254c4b67baa9e8b58d921a45a6b2791c44c73f73438b41";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K29"}),(s:DLSource {uid:"dialearn-v2:source:d665ea562314b751"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="bàn chân",e.name="ban chan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K29"}),(e:DLEntity {uid:"dialearn-v2:entity:ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:giam cam giac"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="giảm cảm giác",e.name="giam cam giac";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K29"}),(e:DLEntity {uid:"dialearn-v2:entity:giam cam giac"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ton thuong than kinh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tổn thương thần kinh",e.name="ton thuong than kinh";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K29"}),(e:DLEntity {uid:"dialearn-v2:entity:ton thuong than kinh"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:vet thuong lau lanh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="vết thương lâu lành",e.name="vet thuong lau lanh";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K29"}),(e:DLEntity {uid:"dialearn-v2:entity:vet thuong lau lanh"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:d665ea562314b751"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetes & Foot Problems",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/foot-problems",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K30"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K30",d.label="Kiểm tra bàn chân để phát hiện vết thương",d.text="Kiểm tra bàn chân và kẽ ngón giúp phát hiện sớm vết đỏ, vết cắt, phồng rộp hoặc sưng. Có thể dùng gương hoặc nhờ người khác quan sát nếu khó nhìn phần lòng bàn chân.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/foot-problems",d.body="{\"source_id\": \"niddk-feet\", \"publisher\": \"NIDDK\", \"section\": \"Check your feet every day\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/foot-problems#check\", \"source_sha256\": \"94ce1941e695555e1604158efd0a32e9a7161d102747833be2406c289ee408eb\", \"passage_sha256\": \"b0f08555c24a68bff3e72eb226fb73c5bd58088b043aec618cfd68cbc6f58ee6\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Check your feet every day\", \"id\": \"K30\", \"title\": \"Kiểm tra bàn chân để phát hiện vết thương\", \"text\": \"Kiểm tra bàn chân và kẽ ngón giúp phát hiện sớm vết đỏ, vết cắt, phồng rộp hoặc sưng. Có thể dùng gương hoặc nhờ người khác quan sát nếu khó nhìn phần lòng bàn chân.\", \"entities\": [\"kiểm tra bàn chân\", \"kẽ ngón\", \"phồng rộp\", \"lòng bàn chân\"], \"topics\": [\"complications\"], \"kind\": \"web\", \"source_title\": \"Diabetes & Foot Problems\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/foot-problems\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"8230b4ae86e71975856d6f80a974b97db070806a0f3bd5b1d6f9a49219de1c76\"}",d.locator="Mục: Check your feet every day",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/foot-problems#check",d.passage_sha256="b0f08555c24a68bff3e72eb226fb73c5bd58088b043aec618cfd68cbc6f58ee6";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K30"}),(s:DLSource {uid:"dialearn-v2:source:d665ea562314b751"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:kiem tra ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="kiểm tra bàn chân",e.name="kiem tra ban chan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K30"}),(e:DLEntity {uid:"dialearn-v2:entity:kiem tra ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ke ngon"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="kẽ ngón",e.name="ke ngon";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K30"}),(e:DLEntity {uid:"dialearn-v2:entity:ke ngon"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phong rop"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="phồng rộp",e.name="phong rop";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K30"}),(e:DLEntity {uid:"dialearn-v2:entity:phong rop"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:long ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="lòng bàn chân",e.name="long ban chan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K30"}),(e:DLEntity {uid:"dialearn-v2:entity:long ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:409af00917b2315e"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetic Kidney Disease",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-kidney-disease",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K31"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K31",d.label="Bệnh thận do tiểu đường và chức năng lọc",d.text="Bệnh thận do tiểu đường có thể tiến triển chậm. Khi chức năng lọc của thận suy giảm, chất thải và nước dư thừa khó được loại khỏi máu như bình thường.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-kidney-disease",d.body="{\"source_id\": \"niddk-kidney\", \"publisher\": \"NIDDK\", \"section\": \"What is diabetic kidney disease?\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-kidney-disease#what\", \"source_sha256\": \"28f096c02aa5864d36a18f510e2eed7f2fe006b537bba9462471a8869c4b8c49\", \"passage_sha256\": \"00db9f7c76a495c1a23e536384355f7ec4b47bb949c52a17b9521f53c5c77276\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: What is diabetic kidney disease?\", \"quote_excerpt\": \"Diabetic kidney disease is a type of kidney disease caused by diabetes.\", \"quote_lang\": \"en\", \"id\": \"K31\", \"title\": \"Bệnh thận do tiểu đường và chức năng lọc\", \"text\": \"Bệnh thận do tiểu đường có thể tiến triển chậm. Khi chức năng lọc của thận suy giảm, chất thải và nước dư thừa khó được loại khỏi máu như bình thường.\", \"entities\": [\"bệnh thận do tiểu đường\", \"chức năng lọc\", \"thận\"], \"topics\": [\"complications\"], \"kind\": \"web\", \"source_title\": \"Diabetic Kidney Disease\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-kidney-disease\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"640da15c20c0723e1cb921047548a806707d436fdbaf3a4a67fe3f236958df93\"}",d.locator="Mục: What is diabetic kidney disease?",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-kidney-disease#what",d.passage_sha256="00db9f7c76a495c1a23e536384355f7ec4b47bb949c52a17b9521f53c5c77276";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K31"}),(s:DLSource {uid:"dialearn-v2:source:409af00917b2315e"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh than do tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="bệnh thận do tiểu đường",e.name="benh than do tieu duong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K31"}),(e:DLEntity {uid:"dialearn-v2:entity:benh than do tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:chuc nang loc"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="chức năng lọc",e.name="chuc nang loc";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K31"}),(e:DLEntity {uid:"dialearn-v2:entity:chuc nang loc"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:than"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="thận",e.name="than";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K31"}),(e:DLEntity {uid:"dialearn-v2:entity:than"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:409af00917b2315e"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetic Kidney Disease",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-kidney-disease",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K32"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K32",d.label="Xét nghiệm albumin niệu và chức năng thận",d.text="Bệnh thận do tiểu đường có thể chưa gây triệu chứng. Nhân viên y tế dùng xét nghiệm nước tiểu để tìm albumin và xét nghiệm máu để đánh giá khả năng lọc của thận.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-kidney-disease",d.body="{\"source_id\": \"niddk-kidney\", \"publisher\": \"NIDDK\", \"section\": \"How can I tell if I have diabetic kidney disease?\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-kidney-disease#tell\", \"source_sha256\": \"28f096c02aa5864d36a18f510e2eed7f2fe006b537bba9462471a8869c4b8c49\", \"passage_sha256\": \"b695a302221c39990ce39bcb48c8dce9492e0fa951a6a8b1a60f16989407de4e\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: How can I tell if I have diabetic kidney disease?\", \"quote_excerpt\": \"use blood and urine tests to check for diabetic kidney disease.\", \"quote_lang\": \"en\", \"id\": \"K32\", \"title\": \"Xét nghiệm albumin niệu và chức năng thận\", \"text\": \"Bệnh thận do tiểu đường có thể chưa gây triệu chứng. Nhân viên y tế dùng xét nghiệm nước tiểu để tìm albumin và xét nghiệm máu để đánh giá khả năng lọc của thận.\", \"entities\": [\"albumin niệu\", \"xét nghiệm nước tiểu\", \"chức năng thận\", \"bệnh thận\"], \"topics\": [\"tests\", \"complications\"], \"kind\": \"web\", \"source_title\": \"Diabetic Kidney Disease\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-kidney-disease\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"22e0fba038fe5410ec5490583b6f2124855866abf47f6432a7cc29aed5948ead\"}",d.locator="Mục: How can I tell if I have diabetic kidney disease?",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-kidney-disease#tell",d.passage_sha256="b695a302221c39990ce39bcb48c8dce9492e0fa951a6a8b1a60f16989407de4e";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K32"}),(s:DLSource {uid:"dialearn-v2:source:409af00917b2315e"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:albumin nieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="albumin niệu",e.name="albumin nieu";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K32"}),(e:DLEntity {uid:"dialearn-v2:entity:albumin nieu"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:xet nghiem nuoc tieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="xét nghiệm nước tiểu",e.name="xet nghiem nuoc tieu";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K32"}),(e:DLEntity {uid:"dialearn-v2:entity:xet nghiem nuoc tieu"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:chuc nang than"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="chức năng thận",e.name="chuc nang than";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K32"}),(e:DLEntity {uid:"dialearn-v2:entity:chuc nang than"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh than"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="bệnh thận",e.name="benh than";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K32"}),(e:DLEntity {uid:"dialearn-v2:entity:benh than"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:96230fcd25266924"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetic Eye Disease",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-eye-disease",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K33"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K33",d.label="Bệnh võng mạc do tiểu đường",d.text="Tiểu đường có thể làm hỏng các mạch máu nuôi võng mạc. Đây là một cơ chế gây bệnh võng mạc do tiểu đường và có thể ảnh hưởng thị lực.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-eye-disease",d.body="{\"source_id\": \"niddk-eye\", \"publisher\": \"NIDDK\", \"section\": \"Diabetic retinopathy\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-eye-disease#retinopathy\", \"source_sha256\": \"5971fecc373c1d0354b0b1b5496dcac878df60d76ba4ab7d0fdbf1880cb6ffc3\", \"passage_sha256\": \"f6b80814b8fba3dcb34ca34493f6c989145bbea3d980429ce7b14733aa843183\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Diabetic retinopathy\", \"quote_excerpt\": \"Damaged blood vessels can harm the retina\", \"quote_lang\": \"en\", \"id\": \"K33\", \"title\": \"Bệnh võng mạc do tiểu đường\", \"text\": \"Tiểu đường có thể làm hỏng các mạch máu nuôi võng mạc. Đây là một cơ chế gây bệnh võng mạc do tiểu đường và có thể ảnh hưởng thị lực.\", \"entities\": [\"võng mạc\", \"thị lực\", \"mạch máu\", \"mắt\"], \"topics\": [\"complications\"], \"kind\": \"web\", \"source_title\": \"Diabetic Eye Disease\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-eye-disease\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"964e068f195205112dff80bd0b5eaab92039135acecde2aa6f88436dd11782f5\"}",d.locator="Mục: Diabetic retinopathy",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-eye-disease#retinopathy",d.passage_sha256="f6b80814b8fba3dcb34ca34493f6c989145bbea3d980429ce7b14733aa843183";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K33"}),(s:DLSource {uid:"dialearn-v2:source:96230fcd25266924"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:vong mac"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="võng mạc",e.name="vong mac";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K33"}),(e:DLEntity {uid:"dialearn-v2:entity:vong mac"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:thi luc"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="thị lực",e.name="thi luc";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K33"}),(e:DLEntity {uid:"dialearn-v2:entity:thi luc"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:mach mau"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="mạch máu",e.name="mach mau";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K33"}),(e:DLEntity {uid:"dialearn-v2:entity:mach mau"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:mat"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="mắt",e.name="mat";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K33"}),(e:DLEntity {uid:"dialearn-v2:entity:mat"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:96230fcd25266924"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetic Eye Disease",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-eye-disease",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K34"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K34",d.label="Khám mắt giãn đồng tử để đánh giá võng mạc",d.text="Khi khám mắt giãn đồng tử, chuyên gia dùng thuốc nhỏ làm đồng tử rộng hơn để quan sát vùng phía sau mắt. Kế hoạch theo dõi mắt phụ thuộc vào loại tiểu đường và tình trạng của từng người.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-eye-disease",d.body="{\"source_id\": \"niddk-eye\", \"publisher\": \"NIDDK\", \"section\": \"How do doctors diagnose eye problems from diabetes?\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-eye-disease#diagnose\", \"source_sha256\": \"5971fecc373c1d0354b0b1b5496dcac878df60d76ba4ab7d0fdbf1880cb6ffc3\", \"passage_sha256\": \"1fa292fc5b1cc1f7a77d10140e2b589d5f1715a5b9598fc61294b0f83084772b\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: How do doctors diagnose eye problems from diabetes?\", \"quote_excerpt\": \"Having a full, dilated eye exam is the best way to check for eye problems from diabetes.\", \"quote_lang\": \"en\", \"id\": \"K34\", \"title\": \"Khám mắt giãn đồng tử để đánh giá võng mạc\", \"text\": \"Khi khám mắt giãn đồng tử, chuyên gia dùng thuốc nhỏ làm đồng tử rộng hơn để quan sát vùng phía sau mắt. Kế hoạch theo dõi mắt phụ thuộc vào loại tiểu đường và tình trạng của từng người.\", \"entities\": [\"khám mắt\", \"giãn đồng tử\", \"võng mạc\"], \"topics\": [\"tests\", \"complications\"], \"kind\": \"web\", \"source_title\": \"Diabetic Eye Disease\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-eye-disease\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"6d176dd88deb9503573012bacdb5f0f7ef99387c4f4823bd82bed05a661753de\"}",d.locator="Mục: How do doctors diagnose eye problems from diabetes?",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/preventing-problems/diabetic-eye-disease#diagnose",d.passage_sha256="1fa292fc5b1cc1f7a77d10140e2b589d5f1715a5b9598fc61294b0f83084772b";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K34"}),(s:DLSource {uid:"dialearn-v2:source:96230fcd25266924"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:kham mat"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="khám mắt",e.name="kham mat";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K34"}),(e:DLEntity {uid:"dialearn-v2:entity:kham mat"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:gian dong tu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="giãn đồng tử",e.name="gian dong tu";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K34"}),(e:DLEntity {uid:"dialearn-v2:entity:gian dong tu"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:vong mac"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="võng mạc",e.name="vong mac";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K34"}),(e:DLEntity {uid:"dialearn-v2:entity:vong mac"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:8ae113b8e991d38d"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Insulin Resistance & Prediabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K35"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K35",d.label="Kháng insulin và tiền tiểu đường khác nhau thế nào?",d.text="Kháng insulin là tình trạng tế bào đáp ứng kém với insulin. Tiền tiểu đường chỉ tình trạng glucose cao hơn bình thường nhưng chưa ở mức dùng để xác định tiểu đường.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance",d.body="{\"source_id\": \"niddk-prediabetes\", \"publisher\": \"NIDDK\", \"section\": \"What are insulin resistance and prediabetes?\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance#insulin\", \"source_sha256\": \"04a0d65868fe4f896d6b97af306f78bbdc4267eb1cd4c66ad12b05f8241e34c1\", \"passage_sha256\": \"99a4905a814df526b0f137d3cce12830a2a930a931c284d4ad3eb8b319020c23\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: What are insulin resistance and prediabetes?\", \"id\": \"K35\", \"title\": \"Kháng insulin và tiền tiểu đường khác nhau thế nào?\", \"text\": \"Kháng insulin là tình trạng tế bào đáp ứng kém với insulin. Tiền tiểu đường chỉ tình trạng glucose cao hơn bình thường nhưng chưa ở mức dùng để xác định tiểu đường.\", \"entities\": [\"kháng insulin\", \"tiền tiểu đường\", \"tiền đái tháo đường\"], \"topics\": [\"overview\"], \"kind\": \"web\", \"source_title\": \"Insulin Resistance & Prediabetes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"0b20e089f4b776f0ab537da973eb137fc89bc057bef083060e7a5a2913dd2b9f\"}",d.locator="Mục: What are insulin resistance and prediabetes?",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance#insulin",d.passage_sha256="99a4905a814df526b0f137d3cce12830a2a930a931c284d4ad3eb8b319020c23";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K35"}),(s:DLSource {uid:"dialearn-v2:source:8ae113b8e991d38d"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khang insulin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="kháng insulin",e.name="khang insulin";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K35"}),(e:DLEntity {uid:"dialearn-v2:entity:khang insulin"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiền tiểu đường",e.name="tien tieu duong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K35"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiền đái tháo đường",e.name="tien tieu duong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K35"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:8ae113b8e991d38d"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Insulin Resistance & Prediabetes",s.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K36"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K36",d.label="Tiền tiểu đường có thể không có triệu chứng",d.text="Kháng insulin và tiền tiểu đường thường không có triệu chứng. Việc trao đổi với nhân viên y tế và kiểm tra phù hợp có ý nghĩa hơn việc chỉ dựa vào cảm giác khỏe hay mệt.",d.url="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance",d.body="{\"source_id\": \"niddk-prediabetes\", \"publisher\": \"NIDDK\", \"section\": \"What are the symptoms of insulin resistance and prediabetes?\", \"source_link\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance#symptoms\", \"source_sha256\": \"04a0d65868fe4f896d6b97af306f78bbdc4267eb1cd4c66ad12b05f8241e34c1\", \"passage_sha256\": \"045f0bb860b478f08ea8d4e14df2bc455c502d9e0e5aae220d92dad95328f583\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: What are the symptoms of insulin resistance and prediabetes?\", \"id\": \"K36\", \"title\": \"Tiền tiểu đường có thể không có triệu chứng\", \"text\": \"Kháng insulin và tiền tiểu đường thường không có triệu chứng. Việc trao đổi với nhân viên y tế và kiểm tra phù hợp có ý nghĩa hơn việc chỉ dựa vào cảm giác khỏe hay mệt.\", \"entities\": [\"tiền tiểu đường\", \"kháng insulin\", \"không triệu chứng\"], \"topics\": [\"symptoms\", \"overview\"], \"kind\": \"web\", \"source_title\": \"Insulin Resistance & Prediabetes\", \"url\": \"https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"570b908363001c72984ff17350ac6a3a7c19f44b9ec30e582cc1ef18d640ca89\"}",d.locator="Mục: What are the symptoms of insulin resistance and prediabetes?",d.source_link="https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes/prediabetes-insulin-resistance#symptoms",d.passage_sha256="045f0bb860b478f08ea8d4e14df2bc455c502d9e0e5aae220d92dad95328f583";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K36"}),(s:DLSource {uid:"dialearn-v2:source:8ae113b8e991d38d"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiền tiểu đường",e.name="tien tieu duong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K36"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khang insulin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="kháng insulin",e.name="khang insulin";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K36"}),(e:DLEntity {uid:"dialearn-v2:entity:khang insulin"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khong trieu chung"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="không triệu chứng",e.name="khong trieu chung";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K36"}),(e:DLEntity {uid:"dialearn-v2:entity:khong trieu chung"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:b17c1b698ea78a95"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Symptoms of type 2 diabetes and how it's diagnosed",s.url="https://www.nhs.uk/conditions/type-2-diabetes/symptoms/",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K37"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K37",d.label="Tiền sử gia đình và nguy cơ típ 2",d.text="Tiền sử tiểu đường típ 2 ở cha mẹ hoặc anh chị em và ít vận động là các yếu tố có thể liên quan đến nguy cơ típ 2. Có yếu tố nguy cơ chưa xác định được tình trạng của một người.",d.url="https://www.nhs.uk/conditions/type-2-diabetes/symptoms/",d.body="{\"source_id\": \"nhs-symptoms\", \"publisher\": \"NHS\", \"section\": \"Who is more likely to get type 2 diabetes\", \"source_link\": \"https://www.nhs.uk/conditions/type-2-diabetes/symptoms/#causes\", \"source_sha256\": \"10e9185612a5cac40004a8568131869937cdf2d1fa4da34d7af795f6ebf0813b\", \"passage_sha256\": \"e7844050459fab32d2e98769b96fd2a8070540afa80789c55be2cc91f72795d2\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Who is more likely to get type 2 diabetes\", \"id\": \"K37\", \"title\": \"Tiền sử gia đình và nguy cơ típ 2\", \"text\": \"Tiền sử tiểu đường típ 2 ở cha mẹ hoặc anh chị em và ít vận động là các yếu tố có thể liên quan đến nguy cơ típ 2. Có yếu tố nguy cơ chưa xác định được tình trạng của một người.\", \"entities\": [\"tiền sử gia đình\", \"yếu tố nguy cơ\", \"ít vận động\"], \"topics\": [\"overview\"], \"kind\": \"web\", \"source_title\": \"Symptoms of type 2 diabetes and how it's diagnosed\", \"url\": \"https://www.nhs.uk/conditions/type-2-diabetes/symptoms/\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"ca2d892f33c0b3c31427a2a761659c891b046e9e189a1c350397327ce4c97c51\"}",d.locator="Mục: Who is more likely to get type 2 diabetes",d.source_link="https://www.nhs.uk/conditions/type-2-diabetes/symptoms/#causes",d.passage_sha256="e7844050459fab32d2e98769b96fd2a8070540afa80789c55be2cc91f72795d2";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K37"}),(s:DLSource {uid:"dialearn-v2:source:b17c1b698ea78a95"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tien su gia dinh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiền sử gia đình",e.name="tien su gia dinh";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K37"}),(e:DLEntity {uid:"dialearn-v2:entity:tien su gia dinh"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:yeu to nguy co"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="yếu tố nguy cơ",e.name="yeu to nguy co";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K37"}),(e:DLEntity {uid:"dialearn-v2:entity:yeu to nguy co"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:it van dong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="ít vận động",e.name="it van dong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K37"}),(e:DLEntity {uid:"dialearn-v2:entity:it van dong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:b17c1b698ea78a95"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Symptoms of type 2 diabetes and how it's diagnosed",s.url="https://www.nhs.uk/conditions/type-2-diabetes/symptoms/",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K38"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K38",d.label="Vai trò xét nghiệm máu khi xác định típ 2",d.text="Xét nghiệm máu giúp nhân viên y tế đánh giá glucose và xác định tiểu đường. Có thể cần kiểm tra thêm để phân biệt tiểu đường típ 1 và típ 2.",d.url="https://www.nhs.uk/conditions/type-2-diabetes/symptoms/",d.body="{\"source_id\": \"nhs-symptoms\", \"publisher\": \"NHS\", \"section\": \"How type 2 diabetes is diagnosed\", \"source_link\": \"https://www.nhs.uk/conditions/type-2-diabetes/symptoms/#diagnosis\", \"source_sha256\": \"10e9185612a5cac40004a8568131869937cdf2d1fa4da34d7af795f6ebf0813b\", \"passage_sha256\": \"190e5bdaf14ec979615cc316f391dab57d5ecc4405b0d4360fcc77aeff8b6c36\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: How type 2 diabetes is diagnosed\", \"id\": \"K38\", \"title\": \"Vai trò xét nghiệm máu khi xác định típ 2\", \"text\": \"Xét nghiệm máu giúp nhân viên y tế đánh giá glucose và xác định tiểu đường. Có thể cần kiểm tra thêm để phân biệt tiểu đường típ 1 và típ 2.\", \"entities\": [\"xét nghiệm máu\", \"phân biệt típ 1 và típ 2\", \"xác định bệnh\"], \"topics\": [\"tests\"], \"kind\": \"web\", \"source_title\": \"Symptoms of type 2 diabetes and how it's diagnosed\", \"url\": \"https://www.nhs.uk/conditions/type-2-diabetes/symptoms/\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"6c2899b1c812c7c415287183dd60d665230b75d7836497d9819b4087ec68692f\"}",d.locator="Mục: How type 2 diabetes is diagnosed",d.source_link="https://www.nhs.uk/conditions/type-2-diabetes/symptoms/#diagnosis",d.passage_sha256="190e5bdaf14ec979615cc316f391dab57d5ecc4405b0d4360fcc77aeff8b6c36";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K38"}),(s:DLSource {uid:"dialearn-v2:source:b17c1b698ea78a95"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:xet nghiem mau"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="xét nghiệm máu",e.name="xet nghiem mau";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K38"}),(e:DLEntity {uid:"dialearn-v2:entity:xet nghiem mau"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phan biet tip 1 va tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="phân biệt típ 1 và típ 2",e.name="phan biet tip 1 va tip 2";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K38"}),(e:DLEntity {uid:"dialearn-v2:entity:phan biet tip 1 va tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:xac dinh benh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="xác định bệnh",e.name="xac dinh benh";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K38"}),(e:DLEntity {uid:"dialearn-v2:entity:xac dinh benh"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:193dbe5caf58c3bc"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Complications of type 2 diabetes",s.url="https://www.nhs.uk/conditions/type-2-diabetes/complications/",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K39"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K39",d.label="Biến chứng dài hạn có thể ảnh hưởng nhiều cơ quan",d.text="Các biến chứng dài hạn của tiểu đường típ 2 có thể ảnh hưởng mạch máu, bàn chân, mắt, thận và nướu. Theo dõi để phát hiện biến chứng là một phần của quản lý bệnh.",d.url="https://www.nhs.uk/conditions/type-2-diabetes/complications/",d.body="{\"source_id\": \"nhs-complications\", \"publisher\": \"NHS\", \"section\": \"Long-term complications of type 2 diabetes\", \"source_link\": \"https://www.nhs.uk/conditions/type-2-diabetes/complications/#complications\", \"source_sha256\": \"82d7a70fa9efad8dc7d737c34ddf533a5e54b2f2420085bc006fce2bf5641631\", \"passage_sha256\": \"b24c19a0558a5be8bb144475fff281088ccc62fc2577280b34a66f51d54f658a\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Long-term complications of type 2 diabetes\", \"id\": \"K39\", \"title\": \"Biến chứng dài hạn có thể ảnh hưởng nhiều cơ quan\", \"text\": \"Các biến chứng dài hạn của tiểu đường típ 2 có thể ảnh hưởng mạch máu, bàn chân, mắt, thận và nướu. Theo dõi để phát hiện biến chứng là một phần của quản lý bệnh.\", \"entities\": [\"biến chứng dài hạn\", \"mắt\", \"thận\", \"bàn chân\", \"mạch máu\"], \"topics\": [\"complications\"], \"kind\": \"web\", \"source_title\": \"Complications of type 2 diabetes\", \"url\": \"https://www.nhs.uk/conditions/type-2-diabetes/complications/\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"c3fb6b63118cc887d96d04e35e985b7759a57bedfb2ae2db3f6cffab7ca5cdf7\"}",d.locator="Mục: Long-term complications of type 2 diabetes",d.source_link="https://www.nhs.uk/conditions/type-2-diabetes/complications/#complications",d.passage_sha256="b24c19a0558a5be8bb144475fff281088ccc62fc2577280b34a66f51d54f658a";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K39"}),(s:DLSource {uid:"dialearn-v2:source:193dbe5caf58c3bc"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:bien chung dai han"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="biến chứng dài hạn",e.name="bien chung dai han";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K39"}),(e:DLEntity {uid:"dialearn-v2:entity:bien chung dai han"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:mat"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="mắt",e.name="mat";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K39"}),(e:DLEntity {uid:"dialearn-v2:entity:mat"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:than"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="thận",e.name="than";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K39"}),(e:DLEntity {uid:"dialearn-v2:entity:than"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="bàn chân",e.name="ban chan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K39"}),(e:DLEntity {uid:"dialearn-v2:entity:ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:mach mau"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="mạch máu",e.name="mach mau";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K39"}),(e:DLEntity {uid:"dialearn-v2:entity:mach mau"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:193dbe5caf58c3bc"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Complications of type 2 diabetes",s.url="https://www.nhs.uk/conditions/type-2-diabetes/complications/",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K40"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K40",d.label="Vì sao cần giữ lịch theo dõi?",d.text="Đi khám và làm xét nghiệm theo lịch giúp phát hiện và xử lý sớm các biến chứng của tiểu đường típ 2.",d.url="https://www.nhs.uk/conditions/type-2-diabetes/complications/",d.body="{\"source_id\": \"nhs-complications\", \"publisher\": \"NHS\", \"section\": \"Important\", \"source_link\": \"https://www.nhs.uk/conditions/type-2-diabetes/complications/#:~:text=Important\", \"source_sha256\": \"82d7a70fa9efad8dc7d737c34ddf533a5e54b2f2420085bc006fce2bf5641631\", \"passage_sha256\": \"e542295279ee6a29d288951b85c64da7d2aaeb331d6eb1a2170cf0f66a777bb6\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Important\", \"id\": \"K40\", \"title\": \"Vì sao cần giữ lịch theo dõi?\", \"text\": \"Đi khám và làm xét nghiệm theo lịch giúp phát hiện và xử lý sớm các biến chứng của tiểu đường típ 2.\", \"entities\": [\"lịch theo dõi\", \"tái khám\", \"phát hiện sớm biến chứng\"], \"topics\": [\"tests\", \"complications\"], \"kind\": \"web\", \"source_title\": \"Complications of type 2 diabetes\", \"url\": \"https://www.nhs.uk/conditions/type-2-diabetes/complications/\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"7b07b733db3bb94072efb887d28a5b7d80adceff2054cb0ac60bb744fb0dfec1\"}",d.locator="Mục: Important",d.source_link="https://www.nhs.uk/conditions/type-2-diabetes/complications/#:~:text=Important",d.passage_sha256="e542295279ee6a29d288951b85c64da7d2aaeb331d6eb1a2170cf0f66a777bb6";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K40"}),(s:DLSource {uid:"dialearn-v2:source:193dbe5caf58c3bc"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:lich theo doi"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="lịch theo dõi",e.name="lich theo doi";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K40"}),(e:DLEntity {uid:"dialearn-v2:entity:lich theo doi"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tai kham"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tái khám",e.name="tai kham";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K40"}),(e:DLEntity {uid:"dialearn-v2:entity:tai kham"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phat hien som bien chung"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="phát hiện sớm biến chứng",e.name="phat hien som bien chung";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K40"}),(e:DLEntity {uid:"dialearn-v2:entity:phat hien som bien chung"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:718dcb5f64734eda"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Treatment for type 2 diabetes",s.url="https://www.nhs.uk/conditions/type-2-diabetes/food-and-keeping-active/",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K41"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K41",d.label="Thay đổi lối sống hỗ trợ quản lý típ 2",d.text="Thay đổi lối sống có thể giúp quản lý glucose trong tiểu đường típ 2. Nên trao đổi với nhóm chăm sóc để chọn những thay đổi có thể duy trì phù hợp với hoàn cảnh.",d.url="https://www.nhs.uk/conditions/type-2-diabetes/food-and-keeping-active/",d.body="{\"source_id\": \"nhs-lifestyle\", \"publisher\": \"NHS\", \"section\": \"Lifestyle changes to help with type 2 diabetes\", \"source_link\": \"https://www.nhs.uk/conditions/type-2-diabetes/food-and-keeping-active/#self-care\", \"source_sha256\": \"7465c167bcbdeed9f989a7815d61fceca03b87733c065c0382a3858d0fa6fc81\", \"passage_sha256\": \"da6aac71bcc979fd8366b28e53ae0cf18bd3ab1b445705facb68ec00eca4aaf1\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Lifestyle changes to help with type 2 diabetes\", \"id\": \"K41\", \"title\": \"Thay đổi lối sống hỗ trợ quản lý típ 2\", \"text\": \"Thay đổi lối sống có thể giúp quản lý glucose trong tiểu đường típ 2. Nên trao đổi với nhóm chăm sóc để chọn những thay đổi có thể duy trì phù hợp với hoàn cảnh.\", \"entities\": [\"thay đổi lối sống\", \"típ 2\", \"quản lý glucose\"], \"topics\": [\"lifestyle\"], \"kind\": \"web\", \"source_title\": \"Treatment for type 2 diabetes\", \"url\": \"https://www.nhs.uk/conditions/type-2-diabetes/food-and-keeping-active/\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"b7b1f2ffb92ca107b9a308834a35dc27d92d6d937594b9ecea388104e00020cb\"}",d.locator="Mục: Lifestyle changes to help with type 2 diabetes",d.source_link="https://www.nhs.uk/conditions/type-2-diabetes/food-and-keeping-active/#self-care",d.passage_sha256="da6aac71bcc979fd8366b28e53ae0cf18bd3ab1b445705facb68ec00eca4aaf1";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K41"}),(s:DLSource {uid:"dialearn-v2:source:718dcb5f64734eda"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:thay doi loi song"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="thay đổi lối sống",e.name="thay doi loi song";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K41"}),(e:DLEntity {uid:"dialearn-v2:entity:thay doi loi song"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="típ 2",e.name="tip 2";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K41"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:quan ly glucose"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="quản lý glucose",e.name="quan ly glucose";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K41"}),(e:DLEntity {uid:"dialearn-v2:entity:quan ly glucose"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:718dcb5f64734eda"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Treatment for type 2 diabetes",s.url="https://www.nhs.uk/conditions/type-2-diabetes/food-and-keeping-active/",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K42"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K42",d.label="Những nội dung thường được kiểm tra khi tái khám",d.text="Khi theo dõi tiểu đường típ 2, nhân viên y tế có thể đánh giá glucose trung bình, cân nặng, huyết áp, cholesterol, chức năng thận và kiểm tra bàn chân. Lịch kiểm tra phụ thuộc kế hoạch chăm sóc.",d.url="https://www.nhs.uk/conditions/type-2-diabetes/food-and-keeping-active/",d.body="{\"source_id\": \"nhs-lifestyle\", \"publisher\": \"NHS\", \"section\": \"Appointments and tests\", \"source_link\": \"https://www.nhs.uk/conditions/type-2-diabetes/food-and-keeping-active/#:~:text=Appointments%20and%20tests\", \"source_sha256\": \"7465c167bcbdeed9f989a7815d61fceca03b87733c065c0382a3858d0fa6fc81\", \"passage_sha256\": \"04deed49eb5b8c83720725264d470047afac25a78059876a4ce660247adda455\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Appointments and tests\", \"id\": \"K42\", \"title\": \"Những nội dung thường được kiểm tra khi tái khám\", \"text\": \"Khi theo dõi tiểu đường típ 2, nhân viên y tế có thể đánh giá glucose trung bình, cân nặng, huyết áp, cholesterol, chức năng thận và kiểm tra bàn chân. Lịch kiểm tra phụ thuộc kế hoạch chăm sóc.\", \"entities\": [\"tái khám\", \"huyết áp\", \"cholesterol\", \"kiểm tra bàn chân\"], \"topics\": [\"tests\", \"complications\"], \"kind\": \"web\", \"source_title\": \"Treatment for type 2 diabetes\", \"url\": \"https://www.nhs.uk/conditions/type-2-diabetes/food-and-keeping-active/\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"c9337512c5e9be56ae913afb5de68b64e7796af1668d93c05dbcf64dee74b80d\"}",d.locator="Mục: Appointments and tests",d.source_link="https://www.nhs.uk/conditions/type-2-diabetes/food-and-keeping-active/#:~:text=Appointments%20and%20tests",d.passage_sha256="04deed49eb5b8c83720725264d470047afac25a78059876a4ce660247adda455";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K42"}),(s:DLSource {uid:"dialearn-v2:source:718dcb5f64734eda"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tai kham"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tái khám",e.name="tai kham";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K42"}),(e:DLEntity {uid:"dialearn-v2:entity:tai kham"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:huyet ap"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="huyết áp",e.name="huyet ap";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K42"}),(e:DLEntity {uid:"dialearn-v2:entity:huyet ap"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:cholesterol"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="cholesterol",e.name="cholesterol";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K42"}),(e:DLEntity {uid:"dialearn-v2:entity:cholesterol"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:kiem tra ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="kiểm tra bàn chân",e.name="kiem tra ban chan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K42"}),(e:DLEntity {uid:"dialearn-v2:entity:kiem tra ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:d0d64cc81634edd1"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetes",s.url="https://www.nhs.uk/conditions/diabetes/",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K43"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K43",d.label="Phân biệt các nhóm tiểu đường thường gặp",d.text="Các loại tiểu đường khác nhau về cơ chế. Típ 1 liên quan đến hệ miễn dịch làm tổn thương tế bào tạo insulin; típ 2 liên quan đến đáp ứng kém với insulin hoặc sản xuất insulin không đủ.",d.url="https://www.nhs.uk/conditions/diabetes/",d.body="{\"source_id\": \"nhs-overview\", \"publisher\": \"NHS\", \"section\": \"Types of diabetes\", \"source_link\": \"https://www.nhs.uk/conditions/diabetes/#types\", \"source_sha256\": \"e3bc75584f480ce7352acbcfcb2cbb6bd6a5788c85a5ca83f13b7b3773dac640\", \"passage_sha256\": \"64128db57e7f4505344bbeb31e69a81c02b64c241ed34d886e0bcb41946bde36\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Types of diabetes\", \"id\": \"K43\", \"title\": \"Phân biệt các nhóm tiểu đường thường gặp\", \"text\": \"Các loại tiểu đường khác nhau về cơ chế. Típ 1 liên quan đến hệ miễn dịch làm tổn thương tế bào tạo insulin; típ 2 liên quan đến đáp ứng kém với insulin hoặc sản xuất insulin không đủ.\", \"entities\": [\"loại bệnh\", \"típ 1\", \"típ 2\", \"insulin\"], \"topics\": [\"overview\"], \"kind\": \"web\", \"source_title\": \"Diabetes\", \"url\": \"https://www.nhs.uk/conditions/diabetes/\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"f38166afcf8f210253fdf9da2c9d0ff226bfc95d35e6eb35897248f3c42c15dc\"}",d.locator="Mục: Types of diabetes",d.source_link="https://www.nhs.uk/conditions/diabetes/#types",d.passage_sha256="64128db57e7f4505344bbeb31e69a81c02b64c241ed34d886e0bcb41946bde36";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K43"}),(s:DLSource {uid:"dialearn-v2:source:d0d64cc81634edd1"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:loai benh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="loại bệnh",e.name="loai benh";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K43"}),(e:DLEntity {uid:"dialearn-v2:entity:loai benh"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tip 1"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="típ 1",e.name="tip 1";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K43"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 1"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="típ 2",e.name="tip 2";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K43"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:insulin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="insulin",e.name="insulin";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K43"}),(e:DLEntity {uid:"dialearn-v2:entity:insulin"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:d0d64cc81634edd1"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Diabetes",s.url="https://www.nhs.uk/conditions/diabetes/",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K44"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K44",d.label="Giải thích tên gọi tiền tiểu đường",d.text="Tiền tiểu đường có nghĩa là glucose cao hơn bình thường nhưng còn dưới mức chẩn đoán tiểu đường. Người ở nhóm này có nguy cơ típ 2 cao hơn và có thể hỏi nhóm chăm sóc về thay đổi lối sống.",d.url="https://www.nhs.uk/conditions/diabetes/",d.body="{\"source_id\": \"nhs-overview\", \"publisher\": \"NHS\", \"section\": \"Pre-diabetes (non-diabetic hyperglycaemia)\", \"source_link\": \"https://www.nhs.uk/conditions/diabetes/#:~:text=Pre%2Ddiabetes%20%28non%2Ddiabetic%20hyperglycaemia%29\", \"source_sha256\": \"e3bc75584f480ce7352acbcfcb2cbb6bd6a5788c85a5ca83f13b7b3773dac640\", \"passage_sha256\": \"51db060f84aae7c95241dcca5f415c7bf1f69575c0ce88347a891140e3af1a52\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: Pre-diabetes (non-diabetic hyperglycaemia)\", \"id\": \"K44\", \"title\": \"Giải thích tên gọi tiền tiểu đường\", \"text\": \"Tiền tiểu đường có nghĩa là glucose cao hơn bình thường nhưng còn dưới mức chẩn đoán tiểu đường. Người ở nhóm này có nguy cơ típ 2 cao hơn và có thể hỏi nhóm chăm sóc về thay đổi lối sống.\", \"entities\": [\"tiền tiểu đường\", \"tiền đái tháo đường\", \"nguy cơ típ 2\"], \"topics\": [\"overview\"], \"kind\": \"web\", \"source_title\": \"Diabetes\", \"url\": \"https://www.nhs.uk/conditions/diabetes/\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"44bf9a8add990c96f937c238f5d4f990fa16573329e180d213a1f7adf40caecc\"}",d.locator="Mục: Pre-diabetes (non-diabetic hyperglycaemia)",d.source_link="https://www.nhs.uk/conditions/diabetes/#:~:text=Pre%2Ddiabetes%20%28non%2Ddiabetic%20hyperglycaemia%29",d.passage_sha256="51db060f84aae7c95241dcca5f415c7bf1f69575c0ce88347a891140e3af1a52";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K44"}),(s:DLSource {uid:"dialearn-v2:source:d0d64cc81634edd1"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiền tiểu đường",e.name="tien tieu duong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K44"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiền đái tháo đường",e.name="tien tieu duong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K44"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nguy co tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="nguy cơ típ 2",e.name="nguy co tip 2";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K44"}),(e:DLEntity {uid:"dialearn-v2:entity:nguy co tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:6a5c26b44783f292"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Tại sao cần kiểm soát chỉ số HbA1c ở bệnh nhân tiểu đường?",s.url="https://www.vinmec.com/vie/bai-viet/tai-sao-can-kiem-soat-chi-so-hba1c-o-benh-nhan-tieu-duong-vi",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K45"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K45",d.label="HbA1c hình thành từ glucose và hemoglobin",d.text="HbA1c là một dạng hemoglobin có glucose gắn vào. Xét nghiệm dựa vào phần hemoglobin này để phản ánh glucose trong thời gian trước đó.",d.url="https://www.vinmec.com/vie/bai-viet/tai-sao-can-kiem-soat-chi-so-hba1c-o-benh-nhan-tieu-duong-vi",d.body="{\"source_id\": \"vinmec-a1c\", \"publisher\": \"Vinmec\", \"section\": \"1. HbA1c là gì?\", \"source_link\": \"https://www.vinmec.com/vie/bai-viet/tai-sao-can-kiem-soat-chi-so-hba1c-o-benh-nhan-tieu-duong-vi#main-article\", \"source_sha256\": \"589bdb77474d5d82b9f451143ab4d04f6dd345f68c7f414b1c7492e178a3af67\", \"passage_sha256\": \"5ded96b19b4a1b09dbaa02751a05109b99d9cffbb92bea1453f0d879e00c0302\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: 1. HbA1c là gì?\", \"id\": \"K45\", \"title\": \"HbA1c hình thành từ glucose và hemoglobin\", \"text\": \"HbA1c là một dạng hemoglobin có glucose gắn vào. Xét nghiệm dựa vào phần hemoglobin này để phản ánh glucose trong thời gian trước đó.\", \"entities\": [\"hba1c\", \"hemoglobin\", \"hồng cầu\", \"glucose gắn vào\"], \"topics\": [\"tests\"], \"kind\": \"web\", \"source_title\": \"Tại sao cần kiểm soát chỉ số HbA1c ở bệnh nhân tiểu đường?\", \"url\": \"https://www.vinmec.com/vie/bai-viet/tai-sao-can-kiem-soat-chi-so-hba1c-o-benh-nhan-tieu-duong-vi\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"8d0cf854ca78c9e2c791e4e9affe65ad3fd0e27ba60d0a939882543e473a243f\"}",d.locator="Mục: 1. HbA1c là gì?",d.source_link="https://www.vinmec.com/vie/bai-viet/tai-sao-can-kiem-soat-chi-so-hba1c-o-benh-nhan-tieu-duong-vi#main-article",d.passage_sha256="5ded96b19b4a1b09dbaa02751a05109b99d9cffbb92bea1453f0d879e00c0302";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K45"}),(s:DLSource {uid:"dialearn-v2:source:6a5c26b44783f292"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:hba1c"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="hba1c",e.name="hba1c";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K45"}),(e:DLEntity {uid:"dialearn-v2:entity:hba1c"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:hemoglobin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="hemoglobin",e.name="hemoglobin";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K45"}),(e:DLEntity {uid:"dialearn-v2:entity:hemoglobin"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:hong cau"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="hồng cầu",e.name="hong cau";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K45"}),(e:DLEntity {uid:"dialearn-v2:entity:hong cau"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:glucose gan vao"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="glucose gắn vào",e.name="glucose gan vao";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K45"}),(e:DLEntity {uid:"dialearn-v2:entity:glucose gan vao"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:6a5c26b44783f292"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Tại sao cần kiểm soát chỉ số HbA1c ở bệnh nhân tiểu đường?",s.url="https://www.vinmec.com/vie/bai-viet/tai-sao-can-kiem-soat-chi-so-hba1c-o-benh-nhan-tieu-duong-vi",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K46"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K46",d.label="Yếu tố có thể ảnh hưởng kết quả HbA1c",d.text="Một số biến thể hemoglobin, tình trạng ảnh hưởng tuổi thọ hồng cầu hoặc truyền máu có thể làm kết quả HbA1c khó diễn giải. Bác sĩ có thể cân nhắc kết quả cùng xét nghiệm khác.",d.url="https://www.vinmec.com/vie/bai-viet/tai-sao-can-kiem-soat-chi-so-hba1c-o-benh-nhan-tieu-duong-vi",d.body="{\"source_id\": \"vinmec-a1c\", \"publisher\": \"Vinmec\", \"section\": \"4. Lưu ý về xét nghiệm HbA1c\", \"source_link\": \"https://www.vinmec.com/vie/bai-viet/tai-sao-can-kiem-soat-chi-so-hba1c-o-benh-nhan-tieu-duong-vi#main-article\", \"source_sha256\": \"589bdb77474d5d82b9f451143ab4d04f6dd345f68c7f414b1c7492e178a3af67\", \"passage_sha256\": \"69f0b181f087733e98ad79d10a923ad9e3f6d21c27718941b758fca68e19d5ff\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: 4. Lưu ý về xét nghiệm HbA1c\", \"id\": \"K46\", \"title\": \"Yếu tố có thể ảnh hưởng kết quả HbA1c\", \"text\": \"Một số biến thể hemoglobin, tình trạng ảnh hưởng tuổi thọ hồng cầu hoặc truyền máu có thể làm kết quả HbA1c khó diễn giải. Bác sĩ có thể cân nhắc kết quả cùng xét nghiệm khác.\", \"entities\": [\"hba1c\", \"biến thể hemoglobin\", \"truyền máu\", \"hồng cầu\"], \"topics\": [\"tests\"], \"kind\": \"web\", \"source_title\": \"Tại sao cần kiểm soát chỉ số HbA1c ở bệnh nhân tiểu đường?\", \"url\": \"https://www.vinmec.com/vie/bai-viet/tai-sao-can-kiem-soat-chi-so-hba1c-o-benh-nhan-tieu-duong-vi\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"ef77500931ec3e3043d7781049f5bb8eedf3719bdd3faec554e40d0d71048e26\"}",d.locator="Mục: 4. Lưu ý về xét nghiệm HbA1c",d.source_link="https://www.vinmec.com/vie/bai-viet/tai-sao-can-kiem-soat-chi-so-hba1c-o-benh-nhan-tieu-duong-vi#main-article",d.passage_sha256="69f0b181f087733e98ad79d10a923ad9e3f6d21c27718941b758fca68e19d5ff";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K46"}),(s:DLSource {uid:"dialearn-v2:source:6a5c26b44783f292"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:hba1c"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="hba1c",e.name="hba1c";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K46"}),(e:DLEntity {uid:"dialearn-v2:entity:hba1c"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:bien the hemoglobin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="biến thể hemoglobin",e.name="bien the hemoglobin";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K46"}),(e:DLEntity {uid:"dialearn-v2:entity:bien the hemoglobin"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:truyen mau"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="truyền máu",e.name="truyen mau";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K46"}),(e:DLEntity {uid:"dialearn-v2:entity:truyen mau"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:hong cau"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="hồng cầu",e.name="hong cau";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K46"}),(e:DLEntity {uid:"dialearn-v2:entity:hong cau"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:1fa1016bb380f771"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Cảnh giác biến chứng thần kinh ở bệnh nhân đái tháo đường",s.url="https://www.vinmec.com/vie/bai-viet/canh-giac-bien-chung-kinh-o-benh-nhan-dai-thao-duong-vi",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K47"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K47",d.label="Biểu hiện thần kinh ngoại biên ở bàn chân",d.text="Biến chứng thần kinh ngoại biên có thể gây tê, giảm cảm giác đau hoặc nóng lạnh, châm chích hay bỏng rát, thường thấy ở bàn chân.",d.url="https://www.vinmec.com/vie/bai-viet/canh-giac-bien-chung-kinh-o-benh-nhan-dai-thao-duong-vi",d.body="{\"source_id\": \"vinmec-neuropathy\", \"publisher\": \"Vinmec\", \"section\": \"3.1. Biến chứng thần kinh ngoại biên\", \"source_link\": \"https://www.vinmec.com/vie/bai-viet/canh-giac-bien-chung-kinh-o-benh-nhan-dai-thao-duong-vi#main-article\", \"source_sha256\": \"95d0245d2c62e575fd44015ea633862aebf1c62a159d88e81aecda3d5fda648b\", \"passage_sha256\": \"a7bd6ff1d57a6cc014feefd2b0635d467345c46437e6046a55a66c5bedf80c26\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: 3.1. Biến chứng thần kinh ngoại biên\", \"quote_excerpt\": \"Tê, giảm nhận biết cảm giác đau, nóng lạnh, đặc biệt ở bàn chân.\", \"quote_lang\": \"vi\", \"id\": \"K47\", \"title\": \"Biểu hiện thần kinh ngoại biên ở bàn chân\", \"text\": \"Biến chứng thần kinh ngoại biên có thể gây tê, giảm cảm giác đau hoặc nóng lạnh, châm chích hay bỏng rát, thường thấy ở bàn chân.\", \"entities\": [\"thần kinh ngoại biên\", \"tê chân\", \"châm chích\", \"bàn chân\"], \"topics\": [\"complications\", \"symptoms\"], \"kind\": \"web\", \"source_title\": \"Cảnh giác biến chứng thần kinh ở bệnh nhân đái tháo đường\", \"url\": \"https://www.vinmec.com/vie/bai-viet/canh-giac-bien-chung-kinh-o-benh-nhan-dai-thao-duong-vi\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"7e0f9f362cbf6b2a8f6e7c1180069772db6739992e94fb8d73eed59df375ac57\"}",d.locator="Mục: 3.1. Biến chứng thần kinh ngoại biên",d.source_link="https://www.vinmec.com/vie/bai-viet/canh-giac-bien-chung-kinh-o-benh-nhan-dai-thao-duong-vi#main-article",d.passage_sha256="a7bd6ff1d57a6cc014feefd2b0635d467345c46437e6046a55a66c5bedf80c26";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K47"}),(s:DLSource {uid:"dialearn-v2:source:1fa1016bb380f771"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:than kinh ngoai bien"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="thần kinh ngoại biên",e.name="than kinh ngoai bien";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K47"}),(e:DLEntity {uid:"dialearn-v2:entity:than kinh ngoai bien"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:te chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tê chân",e.name="te chan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K47"}),(e:DLEntity {uid:"dialearn-v2:entity:te chan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:cham chich"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="châm chích",e.name="cham chich";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K47"}),(e:DLEntity {uid:"dialearn-v2:entity:cham chich"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="bàn chân",e.name="ban chan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K47"}),(e:DLEntity {uid:"dialearn-v2:entity:ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:1fa1016bb380f771"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Cảnh giác biến chứng thần kinh ở bệnh nhân đái tháo đường",s.url="https://www.vinmec.com/vie/bai-viet/canh-giac-bien-chung-kinh-o-benh-nhan-dai-thao-duong-vi",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K48"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K48",d.label="Thần kinh tự chủ điều khiển những chức năng nào?",d.text="Tổn thương thần kinh tự chủ do tiểu đường có thể ảnh hưởng các cơ quan hoạt động tự động, chẳng hạn hệ tiêu hóa và tim mạch. Biểu hiện thay đổi tùy cơ quan.",d.url="https://www.vinmec.com/vie/bai-viet/canh-giac-bien-chung-kinh-o-benh-nhan-dai-thao-duong-vi",d.body="{\"source_id\": \"vinmec-neuropathy\", \"publisher\": \"Vinmec\", \"section\": \"3.2. Biến chứng thần kinh tự chủ\", \"source_link\": \"https://www.vinmec.com/vie/bai-viet/canh-giac-bien-chung-kinh-o-benh-nhan-dai-thao-duong-vi#main-article\", \"source_sha256\": \"95d0245d2c62e575fd44015ea633862aebf1c62a159d88e81aecda3d5fda648b\", \"passage_sha256\": \"2b7775a4c2ca03248dbb206b876f38f8d7a04f450862f72facc1b2558b21a3e1\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: 3.2. Biến chứng thần kinh tự chủ\", \"id\": \"K48\", \"title\": \"Thần kinh tự chủ điều khiển những chức năng nào?\", \"text\": \"Tổn thương thần kinh tự chủ do tiểu đường có thể ảnh hưởng các cơ quan hoạt động tự động, chẳng hạn hệ tiêu hóa và tim mạch. Biểu hiện thay đổi tùy cơ quan.\", \"entities\": [\"thần kinh tự chủ\", \"tiêu hóa\", \"tim mạch\"], \"topics\": [\"complications\"], \"kind\": \"web\", \"source_title\": \"Cảnh giác biến chứng thần kinh ở bệnh nhân đái tháo đường\", \"url\": \"https://www.vinmec.com/vie/bai-viet/canh-giac-bien-chung-kinh-o-benh-nhan-dai-thao-duong-vi\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"f883ea77f956d013dcc90b5aad40f078094ff64a770506f88b2f4decc71c128a\"}",d.locator="Mục: 3.2. Biến chứng thần kinh tự chủ",d.source_link="https://www.vinmec.com/vie/bai-viet/canh-giac-bien-chung-kinh-o-benh-nhan-dai-thao-duong-vi#main-article",d.passage_sha256="2b7775a4c2ca03248dbb206b876f38f8d7a04f450862f72facc1b2558b21a3e1";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K48"}),(s:DLSource {uid:"dialearn-v2:source:1fa1016bb380f771"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:than kinh tu chu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="thần kinh tự chủ",e.name="than kinh tu chu";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K48"}),(e:DLEntity {uid:"dialearn-v2:entity:than kinh tu chu"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu hoa"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiêu hóa",e.name="tieu hoa";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K48"}),(e:DLEntity {uid:"dialearn-v2:entity:tieu hoa"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tim mach"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tim mạch",e.name="tim mach";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K48"}),(e:DLEntity {uid:"dialearn-v2:entity:tim mach"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:c91dd249a32636ca"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Dấu hiệu và tiêu chuẩn chẩn đoán tiền tiểu đường",s.url="https://www.vinmec.com/vie/bai-viet/dau-hieu-va-tieu-chuan-chan-doan-tien-tieu-duong-vi",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K49"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K49",d.label="Tiền tiểu đường và nguy cơ tiến triển",d.text="Tiền tiểu đường là mức glucose cao hơn bình thường nhưng chưa đạt mức chẩn đoán tiểu đường típ 2. Theo dõi cùng nhân viên y tế giúp hiểu nguy cơ tiến triển.",d.url="https://www.vinmec.com/vie/bai-viet/dau-hieu-va-tieu-chuan-chan-doan-tien-tieu-duong-vi",d.body="{\"source_id\": \"vinmec-prediabetes\", \"publisher\": \"Vinmec\", \"section\": \"1. Tổng quan về tiền tiểu đường\", \"source_link\": \"https://www.vinmec.com/vie/bai-viet/dau-hieu-va-tieu-chuan-chan-doan-tien-tieu-duong-vi#main-article\", \"source_sha256\": \"06fd81b078810c4a8c564dc1943382c624d5190772171bda8df2caad2b873c5a\", \"passage_sha256\": \"a7e9d68b1ba033f93b8bc75da36311950c79fe1391482ca65b0cfd3311568f58\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: 1. Tổng quan về tiền tiểu đường\", \"id\": \"K49\", \"title\": \"Tiền tiểu đường và nguy cơ tiến triển\", \"text\": \"Tiền tiểu đường là mức glucose cao hơn bình thường nhưng chưa đạt mức chẩn đoán tiểu đường típ 2. Theo dõi cùng nhân viên y tế giúp hiểu nguy cơ tiến triển.\", \"entities\": [\"tiền tiểu đường\", \"tiến triển\", \"nguy cơ típ 2\"], \"topics\": [\"overview\"], \"kind\": \"web\", \"source_title\": \"Dấu hiệu và tiêu chuẩn chẩn đoán tiền tiểu đường\", \"url\": \"https://www.vinmec.com/vie/bai-viet/dau-hieu-va-tieu-chuan-chan-doan-tien-tieu-duong-vi\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"ac2e7a6ca15a40047e011da17f7bb74d011b090b8cd48af92f6056f8c1555e4f\"}",d.locator="Mục: 1. Tổng quan về tiền tiểu đường",d.source_link="https://www.vinmec.com/vie/bai-viet/dau-hieu-va-tieu-chuan-chan-doan-tien-tieu-duong-vi#main-article",d.passage_sha256="a7e9d68b1ba033f93b8bc75da36311950c79fe1391482ca65b0cfd3311568f58";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K49"}),(s:DLSource {uid:"dialearn-v2:source:c91dd249a32636ca"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiền tiểu đường",e.name="tien tieu duong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K49"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tien trien"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiến triển",e.name="tien trien";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K49"}),(e:DLEntity {uid:"dialearn-v2:entity:tien trien"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nguy co tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="nguy cơ típ 2",e.name="nguy co tip 2";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K49"}),(e:DLEntity {uid:"dialearn-v2:entity:nguy co tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:c91dd249a32636ca"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Dấu hiệu và tiêu chuẩn chẩn đoán tiền tiểu đường",s.url="https://www.vinmec.com/vie/bai-viet/dau-hieu-va-tieu-chuan-chan-doan-tien-tieu-duong-vi",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K50"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K50",d.label="Nhóm xét nghiệm đánh giá tiền tiểu đường",d.text="Nhân viên y tế có thể dùng HbA1c, xét nghiệm glucose huyết tương lúc đói hoặc nghiệm pháp dung nạp glucose để đánh giá tiền tiểu đường.",d.url="https://www.vinmec.com/vie/bai-viet/dau-hieu-va-tieu-chuan-chan-doan-tien-tieu-duong-vi",d.body="{\"source_id\": \"vinmec-prediabetes\", \"publisher\": \"Vinmec\", \"section\": \"3. Chẩn đoán tiền tiểu đường\", \"source_link\": \"https://www.vinmec.com/vie/bai-viet/dau-hieu-va-tieu-chuan-chan-doan-tien-tieu-duong-vi#main-article\", \"source_sha256\": \"06fd81b078810c4a8c564dc1943382c624d5190772171bda8df2caad2b873c5a\", \"passage_sha256\": \"f9754f194d78300b0ecf76d3a0cc1062b611e44ab92e4519cd00a3f32c8beb80\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: 3. Chẩn đoán tiền tiểu đường\", \"id\": \"K50\", \"title\": \"Nhóm xét nghiệm đánh giá tiền tiểu đường\", \"text\": \"Nhân viên y tế có thể dùng HbA1c, xét nghiệm glucose huyết tương lúc đói hoặc nghiệm pháp dung nạp glucose để đánh giá tiền tiểu đường.\", \"entities\": [\"tiền tiểu đường\", \"xét nghiệm\", \"hba1c\", \"fpg\", \"ogtt\"], \"topics\": [\"tests\", \"overview\"], \"kind\": \"web\", \"source_title\": \"Dấu hiệu và tiêu chuẩn chẩn đoán tiền tiểu đường\", \"url\": \"https://www.vinmec.com/vie/bai-viet/dau-hieu-va-tieu-chuan-chan-doan-tien-tieu-duong-vi\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"241e3def8f388b285f70af86d5f97235ac9f8291bea7eae034d7698f16d71b25\"}",d.locator="Mục: 3. Chẩn đoán tiền tiểu đường",d.source_link="https://www.vinmec.com/vie/bai-viet/dau-hieu-va-tieu-chuan-chan-doan-tien-tieu-duong-vi#main-article",d.passage_sha256="f9754f194d78300b0ecf76d3a0cc1062b611e44ab92e4519cd00a3f32c8beb80";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K50"}),(s:DLSource {uid:"dialearn-v2:source:c91dd249a32636ca"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tiền tiểu đường",e.name="tien tieu duong";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K50"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:xet nghiem"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="xét nghiệm",e.name="xet nghiem";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K50"}),(e:DLEntity {uid:"dialearn-v2:entity:xet nghiem"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:hba1c"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="hba1c",e.name="hba1c";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K50"}),(e:DLEntity {uid:"dialearn-v2:entity:hba1c"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:fpg"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="fpg",e.name="fpg";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K50"}),(e:DLEntity {uid:"dialearn-v2:entity:fpg"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ogtt"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="ogtt",e.name="ogtt";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K50"}),(e:DLEntity {uid:"dialearn-v2:entity:ogtt"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:dc52ce2b3a3f63ef"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Những câu người bệnh tiểu đường nên hỏi bác sĩ khi đi khám",s.url="https://www.vinmec.com/vie/bai-viet/nhung-cau-nguoi-benh-tieu-duong-nen-hoi-bac-si-khi-di-kham-vi",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K51"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K51",d.label="Tần suất theo dõi glucose cá nhân",d.text="Tần suất đo glucose có thể khác nhau tùy loại tiểu đường, giai đoạn và kế hoạch điều trị. Người dùng nên hỏi nhân viên y tế về lịch đo phù hợp.",d.url="https://www.vinmec.com/vie/bai-viet/nhung-cau-nguoi-benh-tieu-duong-nen-hoi-bac-si-khi-di-kham-vi",d.body="{\"source_id\": \"vinmec-checkups\", \"publisher\": \"Vinmec\", \"section\": \"5. Tần suất thử đường máu là bao nhiêu?\", \"source_link\": \"https://www.vinmec.com/vie/bai-viet/nhung-cau-nguoi-benh-tieu-duong-nen-hoi-bac-si-khi-di-kham-vi#main-article\", \"source_sha256\": \"ca59fa2b8910b03e0f55fb4d75fba6a34f9b91b6a3bd3f82b8290bc3edc6b8fd\", \"passage_sha256\": \"3a1e21a8cba51f55ea3a11d6ead5ba8c31f0849d90faae3b3422be0c7527dab7\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: 5. Tần suất thử đường máu là bao nhiêu?\", \"id\": \"K51\", \"title\": \"Tần suất theo dõi glucose cá nhân\", \"text\": \"Tần suất đo glucose có thể khác nhau tùy loại tiểu đường, giai đoạn và kế hoạch điều trị. Người dùng nên hỏi nhân viên y tế về lịch đo phù hợp.\", \"entities\": [\"tần suất đo\", \"theo dõi glucose\", \"máy đo glucose\"], \"topics\": [\"tests\"], \"kind\": \"web\", \"source_title\": \"Những câu người bệnh tiểu đường nên hỏi bác sĩ khi đi khám\", \"url\": \"https://www.vinmec.com/vie/bai-viet/nhung-cau-nguoi-benh-tieu-duong-nen-hoi-bac-si-khi-di-kham-vi\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"30d071a1282ad19ea4ba84a809d67779ac8672abd3ba818ea903ac50f004279c\"}",d.locator="Mục: 5. Tần suất thử đường máu là bao nhiêu?",d.source_link="https://www.vinmec.com/vie/bai-viet/nhung-cau-nguoi-benh-tieu-duong-nen-hoi-bac-si-khi-di-kham-vi#main-article",d.passage_sha256="3a1e21a8cba51f55ea3a11d6ead5ba8c31f0849d90faae3b3422be0c7527dab7";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K51"}),(s:DLSource {uid:"dialearn-v2:source:dc52ce2b3a3f63ef"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tan suat do"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tần suất đo",e.name="tan suat do";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K51"}),(e:DLEntity {uid:"dialearn-v2:entity:tan suat do"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:theo doi glucose"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="theo dõi glucose",e.name="theo doi glucose";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K51"}),(e:DLEntity {uid:"dialearn-v2:entity:theo doi glucose"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:may do glucose"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="máy đo glucose",e.name="may do glucose";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K51"}),(e:DLEntity {uid:"dialearn-v2:entity:may do glucose"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:dc52ce2b3a3f63ef"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="Những câu người bệnh tiểu đường nên hỏi bác sĩ khi đi khám",s.url="https://www.vinmec.com/vie/bai-viet/nhung-cau-nguoi-benh-tieu-duong-nen-hoi-bac-si-khi-di-kham-vi",s.source_kind="web";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K52"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K52",d.label="Microalbumin niệu có ý nghĩa gì?",d.text="Xét nghiệm microalbumin niệu đo lượng albumin trong nước tiểu và có thể giúp đánh giá nguy cơ tổn thương thận. Cần giải thích kết quả cùng các dữ liệu kiểm tra khác.",d.url="https://www.vinmec.com/vie/bai-viet/nhung-cau-nguoi-benh-tieu-duong-nen-hoi-bac-si-khi-di-kham-vi",d.body="{\"source_id\": \"vinmec-checkups\", \"publisher\": \"Vinmec\", \"section\": \"6. Xét nghiệm microalbumin niệu\", \"source_link\": \"https://www.vinmec.com/vie/bai-viet/nhung-cau-nguoi-benh-tieu-duong-nen-hoi-bac-si-khi-di-kham-vi#main-article\", \"source_sha256\": \"ca59fa2b8910b03e0f55fb4d75fba6a34f9b91b6a3bd3f82b8290bc3edc6b8fd\", \"passage_sha256\": \"1f54c99dfd902a805e77b7a2b2aa7c7e60404113c9d87b194cad308f88502a9c\", \"source_checked\": \"2026-11-20\", \"locator\": \"Mục: 6. Xét nghiệm microalbumin niệu\", \"id\": \"K52\", \"title\": \"Microalbumin niệu có ý nghĩa gì?\", \"text\": \"Xét nghiệm microalbumin niệu đo lượng albumin trong nước tiểu và có thể giúp đánh giá nguy cơ tổn thương thận. Cần giải thích kết quả cùng các dữ liệu kiểm tra khác.\", \"entities\": [\"microalbumin niệu\", \"albumin niệu\", \"tổn thương thận\"], \"topics\": [\"tests\", \"complications\"], \"kind\": \"web\", \"source_title\": \"Những câu người bệnh tiểu đường nên hỏi bác sĩ khi đi khám\", \"url\": \"https://www.vinmec.com/vie/bai-viet/nhung-cau-nguoi-benh-tieu-duong-nen-hoi-bac-si-khi-di-kham-vi\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"c3acb82336699a663e955cfe2173aadda2707abc2c87d3e4ca6c2cd5515d82ca\"}",d.locator="Mục: 6. Xét nghiệm microalbumin niệu",d.source_link="https://www.vinmec.com/vie/bai-viet/nhung-cau-nguoi-benh-tieu-duong-nen-hoi-bac-si-khi-di-kham-vi#main-article",d.passage_sha256="1f54c99dfd902a805e77b7a2b2aa7c7e60404113c9d87b194cad308f88502a9c";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K52"}),(s:DLSource {uid:"dialearn-v2:source:dc52ce2b3a3f63ef"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:microalbumin nieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="microalbumin niệu",e.name="microalbumin nieu";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K52"}),(e:DLEntity {uid:"dialearn-v2:entity:microalbumin nieu"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:albumin nieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="albumin niệu",e.name="albumin nieu";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K52"}),(e:DLEntity {uid:"dialearn-v2:entity:albumin nieu"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ton thuong than"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tổn thương thận",e.name="ton thuong than";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K52"}),(e:DLEntity {uid:"dialearn-v2:entity:ton thuong than"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:4493f618cd906a04"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK Diabetes in America Handout",s.url="https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf",s.source_kind="book";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K53"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K53",d.label="Tài liệu Diabetes in America về biến chứng mắt",d.text="Tài liệu Diabetes in America ghi nhận tiểu đường liên quan đến bệnh võng mạc, đục thủy tinh thể và tăng nhãn áp. Các tình trạng này có thể ảnh hưởng thị lực.",d.url="https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf",d.body="{\"source_id\": \"niddk-pdf\", \"publisher\": \"NIDDK\", \"section\": \"EYES\", \"source_link\": \"https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf#page=1\", \"source_sha256\": \"d58b543e5f4eb28bec20b182c197514a1dde85794e92d850d0049067ddf122b3\", \"passage_sha256\": \"169a5a30e793e610f5be036449aeb92f4004dbdb6ae212fff784b1538a95de80\", \"source_checked\": \"2026-11-20\", \"locator\": \"PDF tr.1 · EYES\", \"pdf_page\": 1, \"quote_excerpt\": \"such as retinopathy, cataracts, and glaucoma\", \"quote_lang\": \"en\", \"id\": \"K53\", \"title\": \"Tài liệu Diabetes in America về biến chứng mắt\", \"text\": \"Tài liệu Diabetes in America ghi nhận tiểu đường liên quan đến bệnh võng mạc, đục thủy tinh thể và tăng nhãn áp. Các tình trạng này có thể ảnh hưởng thị lực.\", \"entities\": [\"võng mạc\", \"đục thủy tinh thể\", \"tăng nhãn áp\", \"thị lực\"], \"topics\": [\"complications\"], \"kind\": \"book\", \"source_title\": \"NIDDK Diabetes in America Handout\", \"url\": \"https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"2e244487a20ac4467b93377805a9df91ab7eda1c09e4210a9fe5f7cc071fc3e6\"}",d.locator="PDF tr.1 · EYES",d.source_link="https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf#page=1",d.passage_sha256="169a5a30e793e610f5be036449aeb92f4004dbdb6ae212fff784b1538a95de80";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K53"}),(s:DLSource {uid:"dialearn-v2:source:4493f618cd906a04"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:vong mac"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="võng mạc",e.name="vong mac";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K53"}),(e:DLEntity {uid:"dialearn-v2:entity:vong mac"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:duc thuy tinh the"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="đục thủy tinh thể",e.name="duc thuy tinh the";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K53"}),(e:DLEntity {uid:"dialearn-v2:entity:duc thuy tinh the"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tang nhan ap"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="tăng nhãn áp",e.name="tang nhan ap";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K53"}),(e:DLEntity {uid:"dialearn-v2:entity:tang nhan ap"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:thi luc"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="thị lực",e.name="thi luc";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K53"}),(e:DLEntity {uid:"dialearn-v2:entity:thi luc"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:4493f618cd906a04"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK Diabetes in America Handout",s.url="https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf",s.source_kind="book";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K54"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K54",d.label="Tài liệu Diabetes in America về loét bàn chân",d.text="Loét bàn chân là một biến chứng được đề cập trong tài liệu Diabetes in America. Vết loét có thể mất nhiều thời gian để lành và có thể gây hậu quả nghiêm trọng.",d.url="https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf",d.body="{\"source_id\": \"niddk-pdf\", \"publisher\": \"NIDDK\", \"section\": \"FEET\", \"source_link\": \"https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf#page=1\", \"source_sha256\": \"d58b543e5f4eb28bec20b182c197514a1dde85794e92d850d0049067ddf122b3\", \"passage_sha256\": \"d6efc68012e4c49ea2f7041cf1e146fb562cf6ac20c8b4b1cf9df692e941d91e\", \"source_checked\": \"2026-11-20\", \"locator\": \"PDF tr.1 · FEET\", \"pdf_page\": 1, \"quote_excerpt\": \"Diabetic foot ulcers are common in people with diabetes.\", \"quote_lang\": \"en\", \"id\": \"K54\", \"title\": \"Tài liệu Diabetes in America về loét bàn chân\", \"text\": \"Loét bàn chân là một biến chứng được đề cập trong tài liệu Diabetes in America. Vết loét có thể mất nhiều thời gian để lành và có thể gây hậu quả nghiêm trọng.\", \"entities\": [\"loét bàn chân\", \"vết loét lâu lành\", \"bàn chân\"], \"topics\": [\"complications\"], \"kind\": \"book\", \"source_title\": \"NIDDK Diabetes in America Handout\", \"url\": \"https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"9375559c39274aaceb3ed42084c4132bf8b830b03cd4b4d439bedbb70d86a39e\"}",d.locator="PDF tr.1 · FEET",d.source_link="https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf#page=1",d.passage_sha256="d6efc68012e4c49ea2f7041cf1e146fb562cf6ac20c8b4b1cf9df692e941d91e";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K54"}),(s:DLSource {uid:"dialearn-v2:source:4493f618cd906a04"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:loet ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="loét bàn chân",e.name="loet ban chan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K54"}),(e:DLEntity {uid:"dialearn-v2:entity:loet ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:vet loet lau lanh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="vết loét lâu lành",e.name="vet loet lau lanh";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K54"}),(e:DLEntity {uid:"dialearn-v2:entity:vet loet lau lanh"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="bàn chân",e.name="ban chan";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K54"}),(e:DLEntity {uid:"dialearn-v2:entity:ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (s:DLNode:DLSource {uid:"dialearn-v2:source:4493f618cd906a04"}) SET s.kb_id="dialearn-v2",s.kind="source",s.label="NIDDK Diabetes in America Handout",s.url="https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf",s.source_kind="book";

MERGE (d:DLNode:DLDocument {uid:"dialearn-v2:doc:K55"}) SET d.kb_id="dialearn-v2",d.kind="document",d.card_id="K55",d.label="Nghiên cứu DPP về phòng ngừa tiểu đường típ 2",d.text="Nghiên cứu Diabetes Prevention Program (DPP) được tài liệu tóm lược cho thấy thay đổi lối sống và giảm cân ở người nguy cơ cao có thể giúp trì hoãn hoặc phòng ngừa tiểu đường típ 2.",d.url="https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf",d.body="{\"source_id\": \"niddk-pdf\", \"publisher\": \"NIDDK\", \"section\": \"The Good News About Diabetes in America\", \"source_link\": \"https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf#page=2\", \"source_sha256\": \"d58b543e5f4eb28bec20b182c197514a1dde85794e92d850d0049067ddf122b3\", \"passage_sha256\": \"31bf043a94ea0c7adb400aaa13db7ed43e06433ecae2cb5263db067fd1a26d5e\", \"source_checked\": \"2026-11-20\", \"locator\": \"PDF tr.2 · The Good News About Diabetes in America\", \"pdf_page\": 2, \"quote_excerpt\": \"Type 2 diabetes can be prevented or delayed.\", \"quote_lang\": \"en\", \"id\": \"K55\", \"title\": \"Nghiên cứu DPP về phòng ngừa tiểu đường típ 2\", \"text\": \"Nghiên cứu Diabetes Prevention Program (DPP) được tài liệu tóm lược cho thấy thay đổi lối sống và giảm cân ở người nguy cơ cao có thể giúp trì hoãn hoặc phòng ngừa tiểu đường típ 2.\", \"entities\": [\"dpp\", \"diabetes prevention program\", \"phòng ngừa típ 2\"], \"topics\": [\"lifestyle\", \"overview\"], \"kind\": \"book\", \"source_title\": \"NIDDK Diabetes in America Handout\", \"url\": \"https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf\", \"accessed\": \"2026-11-20\", \"extraction\": \"verified_section_vietnamese_summary\", \"content_sha256\": \"4de80319b0ff2c06747a04e8f65bf59a956314c398e1d13f16cf73e424fe8d04\"}",d.locator="PDF tr.2 · The Good News About Diabetes in America",d.source_link="https://www.niddk.nih.gov/-/media/Files/Strategic-Plans/Diabetes-in-America-3rd-Edition/DIA_fact-sheet_508.pdf#page=2",d.passage_sha256="31bf043a94ea0c7adb400aaa13db7ed43e06433ecae2cb5263db067fd1a26d5e";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K55"}),(s:DLSource {uid:"dialearn-v2:source:4493f618cd906a04"}) MERGE (d)-[:SOURCED_FROM]->(s);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:dpp"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="dpp",e.name="dpp";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K55"}),(e:DLEntity {uid:"dialearn-v2:entity:dpp"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu duong prevention program"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="diabetes prevention program",e.name="tieu duong prevention program";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K55"}),(e:DLEntity {uid:"dialearn-v2:entity:tieu duong prevention program"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phong ngua tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.label="phòng ngừa típ 2",e.name="phong ngua tip 2";

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K55"}),(e:DLEntity {uid:"dialearn-v2:entity:phong ngua tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tieu duong",e.label="Tiểu đường";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh vong mac"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="benh vong mac",e.label="Bệnh võng mạc";

MATCH (a:DLEntity {uid:"dialearn-v2:entity:tieu duong"}),(b:DLEntity {uid:"dialearn-v2:entity:benh vong mac"}) MERGE (a)-[r:MAY_CAUSE_COMPLICATION {kb_id:"dialearn-v2",relation_id:"G01"}]->(b) SET r.keywords=["benh mat do tieu duong", "benh vong mac", "vong mac"];

MATCH (b:DLEntity {uid:"dialearn-v2:entity:benh vong mac"}),(d:DLDocument {uid:"dialearn-v2:doc:K33"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G01"}]->(d);

MATCH (b:DLEntity {uid:"dialearn-v2:entity:benh vong mac"}),(d:DLDocument {uid:"dialearn-v2:doc:K53"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G01"}]->(d);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tieu duong",e.label="Tiểu đường";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh than do tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="benh than do tieu duong",e.label="Bệnh thận do tiểu đường";

MATCH (a:DLEntity {uid:"dialearn-v2:entity:tieu duong"}),(b:DLEntity {uid:"dialearn-v2:entity:benh than do tieu duong"}) MERGE (a)-[r:MAY_CAUSE_COMPLICATION {kb_id:"dialearn-v2",relation_id:"G02"}]->(b) SET r.keywords=["benh than", "benh than do tieu duong", "chuc nang loc", "ton thuong than"];

MATCH (b:DLEntity {uid:"dialearn-v2:entity:benh than do tieu duong"}),(d:DLDocument {uid:"dialearn-v2:doc:K31"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G02"}]->(d);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tieu duong",e.label="Tiểu đường";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh than kinh ngoai bien"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="benh than kinh ngoai bien",e.label="Bệnh thần kinh ngoại biên";

MATCH (a:DLEntity {uid:"dialearn-v2:entity:tieu duong"}),(b:DLEntity {uid:"dialearn-v2:entity:benh than kinh ngoai bien"}) MERGE (a)-[r:MAY_CAUSE_COMPLICATION {kb_id:"dialearn-v2",relation_id:"G03"}]->(b) SET r.keywords=["benh than kinh ngoai bien", "cham chich", "te chan", "than kinh ngoai bien"];

MATCH (b:DLEntity {uid:"dialearn-v2:entity:benh than kinh ngoai bien"}),(d:DLDocument {uid:"dialearn-v2:doc:K47"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G03"}]->(d);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tieu duong",e.label="Tiểu đường";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:loet ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="loet ban chan",e.label="Loét bàn chân";

MATCH (a:DLEntity {uid:"dialearn-v2:entity:tieu duong"}),(b:DLEntity {uid:"dialearn-v2:entity:loet ban chan"}) MERGE (a)-[r:MAY_CAUSE_COMPLICATION {kb_id:"dialearn-v2",relation_id:"G04"}]->(b) SET r.keywords=["loet ban chan", "loet chan", "loet o ban chan"];

MATCH (b:DLEntity {uid:"dialearn-v2:entity:loet ban chan"}),(d:DLDocument {uid:"dialearn-v2:doc:K54"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G04"}]->(d);

MATCH (b:DLEntity {uid:"dialearn-v2:entity:loet ban chan"}),(d:DLDocument {uid:"dialearn-v2:doc:K29"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G04"}]->(d);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tieu duong",e.label="Tiểu đường";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh tim mach"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="benh tim mach",e.label="Bệnh tim mạch";

MATCH (a:DLEntity {uid:"dialearn-v2:entity:tieu duong"}),(b:DLEntity {uid:"dialearn-v2:entity:benh tim mach"}) MERGE (a)-[r:MAY_CAUSE_COMPLICATION {kb_id:"dialearn-v2",relation_id:"G05"}]->(b) SET r.keywords=["benh tim", "benh tim mach", "dot quy", "tim mach"];

MATCH (b:DLEntity {uid:"dialearn-v2:entity:benh tim mach"}),(d:DLDocument {uid:"dialearn-v2:doc:K25"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G05"}]->(d);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh than do tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="benh than do tieu duong",e.label="Bệnh thận do tiểu đường";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:xet nghiem albumin nieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="xet nghiem albumin nieu",e.label="Xét nghiệm albumin niệu";

MATCH (a:DLEntity {uid:"dialearn-v2:entity:benh than do tieu duong"}),(b:DLEntity {uid:"dialearn-v2:entity:xet nghiem albumin nieu"}) MERGE (a)-[r:ASSESSED_WITH {kb_id:"dialearn-v2",relation_id:"G06"}]->(b) SET r.keywords=["albumin nieu", "microalbumin nieu", "xet nghiem albumin nieu", "xet nghiem chuc nang than", "xet nghiem than"];

MATCH (b:DLEntity {uid:"dialearn-v2:entity:xet nghiem albumin nieu"}),(d:DLDocument {uid:"dialearn-v2:doc:K32"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G06"}]->(d);

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh vong mac"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="benh vong mac",e.label="Bệnh võng mạc";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:kham mat gian dong tu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="kham mat gian dong tu",e.label="Khám mắt giãn đồng tử";

MATCH (a:DLEntity {uid:"dialearn-v2:entity:benh vong mac"}),(b:DLEntity {uid:"dialearn-v2:entity:kham mat gian dong tu"}) MERGE (a)-[r:ASSESSED_WITH {kb_id:"dialearn-v2",relation_id:"G07"}]->(b) SET r.keywords=["gian dong tu", "kham mat", "kham mat gian dong tu", "kiem tra vong mac"];

MATCH (b:DLEntity {uid:"dialearn-v2:entity:kham mat gian dong tu"}),(d:DLDocument {uid:"dialearn-v2:doc:K34"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G07"}]->(d);

MATCH (d:DLDocument {kb_id:"dialearn-v2"})-[r:MENTIONS|SOURCED_FROM]->(n) RETURN d,r,n;

MATCH p=(a:DLEntity {kb_id:"dialearn-v2"})-[r:MAY_CAUSE_COMPLICATION|ASSESSED_WITH]->(b:DLEntity)-[e:SUPPORTED_BY]->(d:DLDocument)-[:SOURCED_FROM]->(s:DLSource) WHERE r.relation_id=e.relation_id RETURN p;
