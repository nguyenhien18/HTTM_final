// DiaLearn MAS | 00_schema.cypher | namespace dialearn-v2
// Import files in manifest order. MERGE allows repeated import.

CREATE CONSTRAINT dl_uid IF NOT EXISTS FOR (n:DLNode) REQUIRE n.uid IS UNIQUE;
