// DiaLearn MAS | 06_relations.cypher | namespace dialearn-v2
// Import files in manifest order. MERGE allows repeated import.

MATCH (a:DLEntity {uid:"dialearn-v2:entity:tieu duong"}),(b:DLEntity {uid:"dialearn-v2:entity:benh vong mac"}) MERGE (a)-[r:MAY_CAUSE_COMPLICATION {kb_id:"dialearn-v2",relation_id:"G01"}]->(b) SET r.keywords=["benh mat do tieu duong", "benh vong mac", "vong mac"];

MATCH (a:DLEntity {uid:"dialearn-v2:entity:tieu duong"}),(b:DLEntity {uid:"dialearn-v2:entity:benh than do tieu duong"}) MERGE (a)-[r:MAY_CAUSE_COMPLICATION {kb_id:"dialearn-v2",relation_id:"G02"}]->(b) SET r.keywords=["benh than", "benh than do tieu duong", "chuc nang loc", "ton thuong than"];

MATCH (a:DLEntity {uid:"dialearn-v2:entity:tieu duong"}),(b:DLEntity {uid:"dialearn-v2:entity:benh than kinh ngoai bien"}) MERGE (a)-[r:MAY_CAUSE_COMPLICATION {kb_id:"dialearn-v2",relation_id:"G03"}]->(b) SET r.keywords=["benh than kinh ngoai bien", "cham chich", "te chan", "than kinh ngoai bien"];

MATCH (a:DLEntity {uid:"dialearn-v2:entity:tieu duong"}),(b:DLEntity {uid:"dialearn-v2:entity:loet ban chan"}) MERGE (a)-[r:MAY_CAUSE_COMPLICATION {kb_id:"dialearn-v2",relation_id:"G04"}]->(b) SET r.keywords=["loet ban chan", "loet chan", "loet o ban chan"];

MATCH (a:DLEntity {uid:"dialearn-v2:entity:tieu duong"}),(b:DLEntity {uid:"dialearn-v2:entity:benh tim mach"}) MERGE (a)-[r:MAY_CAUSE_COMPLICATION {kb_id:"dialearn-v2",relation_id:"G05"}]->(b) SET r.keywords=["benh tim", "benh tim mach", "dot quy", "tim mach"];

MATCH (a:DLEntity {uid:"dialearn-v2:entity:benh than do tieu duong"}),(b:DLEntity {uid:"dialearn-v2:entity:xet nghiem albumin nieu"}) MERGE (a)-[r:ASSESSED_WITH {kb_id:"dialearn-v2",relation_id:"G06"}]->(b) SET r.keywords=["albumin nieu", "microalbumin nieu", "xet nghiem albumin nieu", "xet nghiem chuc nang than", "xet nghiem than"];

MATCH (a:DLEntity {uid:"dialearn-v2:entity:benh vong mac"}),(b:DLEntity {uid:"dialearn-v2:entity:kham mat gian dong tu"}) MERGE (a)-[r:ASSESSED_WITH {kb_id:"dialearn-v2",relation_id:"G07"}]->(b) SET r.keywords=["gian dong tu", "kham mat", "kham mat gian dong tu", "kiem tra vong mac"];
