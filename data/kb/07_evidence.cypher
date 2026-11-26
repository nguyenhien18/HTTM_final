// DiaLearn MAS | 07_evidence.cypher | namespace dialearn-v2
// Import files in manifest order. MERGE allows repeated import.

MATCH (b:DLEntity {uid:"dialearn-v2:entity:benh vong mac"}),(d:DLDocument {uid:"dialearn-v2:doc:K33"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G01"}]->(d);

MATCH (b:DLEntity {uid:"dialearn-v2:entity:benh vong mac"}),(d:DLDocument {uid:"dialearn-v2:doc:K53"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G01"}]->(d);

MATCH (b:DLEntity {uid:"dialearn-v2:entity:benh than do tieu duong"}),(d:DLDocument {uid:"dialearn-v2:doc:K31"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G02"}]->(d);

MATCH (b:DLEntity {uid:"dialearn-v2:entity:benh than kinh ngoai bien"}),(d:DLDocument {uid:"dialearn-v2:doc:K47"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G03"}]->(d);

MATCH (b:DLEntity {uid:"dialearn-v2:entity:loet ban chan"}),(d:DLDocument {uid:"dialearn-v2:doc:K54"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G04"}]->(d);

MATCH (b:DLEntity {uid:"dialearn-v2:entity:loet ban chan"}),(d:DLDocument {uid:"dialearn-v2:doc:K29"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G04"}]->(d);

MATCH (b:DLEntity {uid:"dialearn-v2:entity:benh tim mach"}),(d:DLDocument {uid:"dialearn-v2:doc:K25"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G05"}]->(d);

MATCH (b:DLEntity {uid:"dialearn-v2:entity:xet nghiem albumin nieu"}),(d:DLDocument {uid:"dialearn-v2:doc:K32"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G06"}]->(d);

MATCH (b:DLEntity {uid:"dialearn-v2:entity:kham mat gian dong tu"}),(d:DLDocument {uid:"dialearn-v2:doc:K34"}) MERGE (b)-[:SUPPORTED_BY {kb_id:"dialearn-v2",relation_id:"G07"}]->(d);
