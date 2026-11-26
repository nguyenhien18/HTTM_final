// DiaLearn MAS | 05_provenance.cypher | namespace dialearn-v2
// Import files in manifest order. MERGE allows repeated import.

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K01"}),(s:DLSource {uid:"dialearn-v2:source:3a23328f22b6225c"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K01"}),(e:DLEntity {uid:"dialearn-v2:entity:tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K01"}),(e:DLEntity {uid:"dialearn-v2:entity:insulin"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K01"}),(e:DLEntity {uid:"dialearn-v2:entity:glucose"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K02"}),(s:DLSource {uid:"dialearn-v2:source:3a23328f22b6225c"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K02"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 1"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K02"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K02"}),(e:DLEntity {uid:"dialearn-v2:entity:thai ky"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K03"}),(s:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K03"}),(e:DLEntity {uid:"dialearn-v2:entity:xet nghiem"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K03"}),(e:DLEntity {uid:"dialearn-v2:entity:chan doan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K03"}),(e:DLEntity {uid:"dialearn-v2:entity:may do"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K04"}),(s:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K04"}),(e:DLEntity {uid:"dialearn-v2:entity:hba1c"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K04"}),(e:DLEntity {uid:"dialearn-v2:entity:a1c"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K04"}),(e:DLEntity {uid:"dialearn-v2:entity:ba thang"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K05"}),(s:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K05"}),(e:DLEntity {uid:"dialearn-v2:entity:luc doi"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K05"}),(e:DLEntity {uid:"dialearn-v2:entity:nhin an"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K05"}),(e:DLEntity {uid:"dialearn-v2:entity:fpg"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K06"}),(s:DLSource {uid:"dialearn-v2:source:494132908161b835"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K06"}),(e:DLEntity {uid:"dialearn-v2:entity:trieu chung"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K06"}),(e:DLEntity {uid:"dialearn-v2:entity:tieu nhieu"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K06"}),(e:DLEntity {uid:"dialearn-v2:entity:khat nhieu"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K06"}),(e:DLEntity {uid:"dialearn-v2:entity:nhin mo"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K07"}),(s:DLSource {uid:"dialearn-v2:source:494132908161b835"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K07"}),(e:DLEntity {uid:"dialearn-v2:entity:khong trieu chung"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K07"}),(e:DLEntity {uid:"dialearn-v2:entity:khong bieu hien"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K07"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K08"}),(s:DLSource {uid:"dialearn-v2:source:494132908161b835"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K08"}),(e:DLEntity {uid:"dialearn-v2:entity:nguyen nhan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K08"}),(e:DLEntity {uid:"dialearn-v2:entity:khang insulin"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K08"}),(e:DLEntity {uid:"dialearn-v2:entity:di truyen"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K09"}),(s:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K09"}),(e:DLEntity {uid:"dialearn-v2:entity:an uong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K09"}),(e:DLEntity {uid:"dialearn-v2:entity:khau phan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K09"}),(e:DLEntity {uid:"dialearn-v2:entity:dinh duong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K10"}),(s:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K10"}),(e:DLEntity {uid:"dialearn-v2:entity:van dong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K10"}),(e:DLEntity {uid:"dialearn-v2:entity:tap luyen"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K10"}),(e:DLEntity {uid:"dialearn-v2:entity:the duc"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K11"}),(s:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K11"}),(e:DLEntity {uid:"dialearn-v2:entity:ngu"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K11"}),(e:DLEntity {uid:"dialearn-v2:entity:giac ngu"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K11"}),(e:DLEntity {uid:"dialearn-v2:entity:sinh hoat"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K12"}),(s:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K12"}),(e:DLEntity {uid:"dialearn-v2:entity:nhom cham soc"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K12"}),(e:DLEntity {uid:"dialearn-v2:entity:bac si"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K12"}),(e:DLEntity {uid:"dialearn-v2:entity:quan ly"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K13"}),(s:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K13"}),(e:DLEntity {uid:"dialearn-v2:entity:theo doi"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K13"}),(e:DLEntity {uid:"dialearn-v2:entity:muc tieu"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K13"}),(e:DLEntity {uid:"dialearn-v2:entity:hba1c"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K14"}),(s:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K14"}),(e:DLEntity {uid:"dialearn-v2:entity:bien chung"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K14"}),(e:DLEntity {uid:"dialearn-v2:entity:ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K14"}),(e:DLEntity {uid:"dialearn-v2:entity:than"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K14"}),(e:DLEntity {uid:"dialearn-v2:entity:mat"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K15"}),(s:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K15"}),(e:DLEntity {uid:"dialearn-v2:entity:thuoc"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K15"}),(e:DLEntity {uid:"dialearn-v2:entity:dieu tri"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K15"}),(e:DLEntity {uid:"dialearn-v2:entity:insulin"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K16"}),(s:DLSource {uid:"dialearn-v2:source:16a94c5eeeb52231"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K16"}),(e:DLEntity {uid:"dialearn-v2:entity:deu dan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K16"}),(e:DLEntity {uid:"dialearn-v2:entity:bua an"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K16"}),(e:DLEntity {uid:"dialearn-v2:entity:can doi"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K17"}),(s:DLSource {uid:"dialearn-v2:source:3a23328f22b6225c"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K17"}),(e:DLEntity {uid:"dialearn-v2:entity:tieu duong thai ky"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K17"}),(e:DLEntity {uid:"dialearn-v2:entity:sau sinh"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K17"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K18"}),(s:DLSource {uid:"dialearn-v2:source:3a23328f22b6225c"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K18"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 1"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K18"}),(e:DLEntity {uid:"dialearn-v2:entity:tuyen tuy"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K18"}),(e:DLEntity {uid:"dialearn-v2:entity:mien dich"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K18"}),(e:DLEntity {uid:"dialearn-v2:entity:insulin"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K19"}),(s:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K19"}),(e:DLEntity {uid:"dialearn-v2:entity:ogtt"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K19"}),(e:DLEntity {uid:"dialearn-v2:entity:dung nap glucose"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K19"}),(e:DLEntity {uid:"dialearn-v2:entity:xet nghiem"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K20"}),(s:DLSource {uid:"dialearn-v2:source:79870b9c39f732f4"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K20"}),(e:DLEntity {uid:"dialearn-v2:entity:tu khang the"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K20"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 1"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K20"}),(e:DLEntity {uid:"dialearn-v2:entity:phan loai tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K21"}),(s:DLSource {uid:"dialearn-v2:source:494132908161b835"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K21"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 1"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K21"}),(e:DLEntity {uid:"dialearn-v2:entity:tre em"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K21"}),(e:DLEntity {uid:"dialearn-v2:entity:trieu chung"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K22"}),(s:DLSource {uid:"dialearn-v2:source:494132908161b835"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K22"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K22"}),(e:DLEntity {uid:"dialearn-v2:entity:khang insulin"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K22"}),(e:DLEntity {uid:"dialearn-v2:entity:tien su gia dinh"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K22"}),(e:DLEntity {uid:"dialearn-v2:entity:it van dong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K23"}),(s:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K23"}),(e:DLEntity {uid:"dialearn-v2:entity:phuong phap chia dia"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K23"}),(e:DLEntity {uid:"dialearn-v2:entity:khau phan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K23"}),(e:DLEntity {uid:"dialearn-v2:entity:chat xo"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K23"}),(e:DLEntity {uid:"dialearn-v2:entity:rau khong tinh bot"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K24"}),(s:DLSource {uid:"dialearn-v2:source:8ea265644a0bd085"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K24"}),(e:DLEntity {uid:"dialearn-v2:entity:do uong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K24"}),(e:DLEntity {uid:"dialearn-v2:entity:duong bo sung"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K24"}),(e:DLEntity {uid:"dialearn-v2:entity:nuoc"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K24"}),(e:DLEntity {uid:"dialearn-v2:entity:tra khong duong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K25"}),(s:DLSource {uid:"dialearn-v2:source:beeead25d2f3da4f"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K25"}),(e:DLEntity {uid:"dialearn-v2:entity:tim mach"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K25"}),(e:DLEntity {uid:"dialearn-v2:entity:dot quy"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K25"}),(e:DLEntity {uid:"dialearn-v2:entity:mach mau"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K25"}),(e:DLEntity {uid:"dialearn-v2:entity:cholesterol"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K26"}),(s:DLSource {uid:"dialearn-v2:source:beeead25d2f3da4f"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K26"}),(e:DLEntity {uid:"dialearn-v2:entity:rang mieng"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K26"}),(e:DLEntity {uid:"dialearn-v2:entity:benh nuou"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K26"}),(e:DLEntity {uid:"dialearn-v2:entity:kho mieng"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K26"}),(e:DLEntity {uid:"dialearn-v2:entity:nha khoa"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K27"}),(s:DLSource {uid:"dialearn-v2:source:3dcaee60d2efc505"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K27"}),(e:DLEntity {uid:"dialearn-v2:entity:bat dau van dong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K27"}),(e:DLEntity {uid:"dialearn-v2:entity:di bo"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K27"}),(e:DLEntity {uid:"dialearn-v2:entity:tang dan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K28"}),(s:DLSource {uid:"dialearn-v2:source:3dcaee60d2efc505"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K28"}),(e:DLEntity {uid:"dialearn-v2:entity:nhat ky"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K28"}),(e:DLEntity {uid:"dialearn-v2:entity:theo doi tien do"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K28"}),(e:DLEntity {uid:"dialearn-v2:entity:phong ngua"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K29"}),(s:DLSource {uid:"dialearn-v2:source:d665ea562314b751"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K29"}),(e:DLEntity {uid:"dialearn-v2:entity:ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K29"}),(e:DLEntity {uid:"dialearn-v2:entity:giam cam giac"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K29"}),(e:DLEntity {uid:"dialearn-v2:entity:ton thuong than kinh"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K29"}),(e:DLEntity {uid:"dialearn-v2:entity:vet thuong lau lanh"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K30"}),(s:DLSource {uid:"dialearn-v2:source:d665ea562314b751"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K30"}),(e:DLEntity {uid:"dialearn-v2:entity:kiem tra ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K30"}),(e:DLEntity {uid:"dialearn-v2:entity:ke ngon"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K30"}),(e:DLEntity {uid:"dialearn-v2:entity:phong rop"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K30"}),(e:DLEntity {uid:"dialearn-v2:entity:long ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K31"}),(s:DLSource {uid:"dialearn-v2:source:409af00917b2315e"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K31"}),(e:DLEntity {uid:"dialearn-v2:entity:benh than do tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K31"}),(e:DLEntity {uid:"dialearn-v2:entity:chuc nang loc"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K31"}),(e:DLEntity {uid:"dialearn-v2:entity:than"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K32"}),(s:DLSource {uid:"dialearn-v2:source:409af00917b2315e"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K32"}),(e:DLEntity {uid:"dialearn-v2:entity:albumin nieu"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K32"}),(e:DLEntity {uid:"dialearn-v2:entity:xet nghiem nuoc tieu"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K32"}),(e:DLEntity {uid:"dialearn-v2:entity:chuc nang than"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K32"}),(e:DLEntity {uid:"dialearn-v2:entity:benh than"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K33"}),(s:DLSource {uid:"dialearn-v2:source:96230fcd25266924"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K33"}),(e:DLEntity {uid:"dialearn-v2:entity:vong mac"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K33"}),(e:DLEntity {uid:"dialearn-v2:entity:thi luc"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K33"}),(e:DLEntity {uid:"dialearn-v2:entity:mach mau"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K33"}),(e:DLEntity {uid:"dialearn-v2:entity:mat"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K34"}),(s:DLSource {uid:"dialearn-v2:source:96230fcd25266924"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K34"}),(e:DLEntity {uid:"dialearn-v2:entity:kham mat"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K34"}),(e:DLEntity {uid:"dialearn-v2:entity:gian dong tu"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K34"}),(e:DLEntity {uid:"dialearn-v2:entity:vong mac"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K35"}),(s:DLSource {uid:"dialearn-v2:source:8ae113b8e991d38d"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K35"}),(e:DLEntity {uid:"dialearn-v2:entity:khang insulin"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K35"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K35"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K36"}),(s:DLSource {uid:"dialearn-v2:source:8ae113b8e991d38d"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K36"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K36"}),(e:DLEntity {uid:"dialearn-v2:entity:khang insulin"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K36"}),(e:DLEntity {uid:"dialearn-v2:entity:khong trieu chung"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K37"}),(s:DLSource {uid:"dialearn-v2:source:b17c1b698ea78a95"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K37"}),(e:DLEntity {uid:"dialearn-v2:entity:tien su gia dinh"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K37"}),(e:DLEntity {uid:"dialearn-v2:entity:yeu to nguy co"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K37"}),(e:DLEntity {uid:"dialearn-v2:entity:it van dong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K38"}),(s:DLSource {uid:"dialearn-v2:source:b17c1b698ea78a95"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K38"}),(e:DLEntity {uid:"dialearn-v2:entity:xet nghiem mau"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K38"}),(e:DLEntity {uid:"dialearn-v2:entity:phan biet tip 1 va tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K38"}),(e:DLEntity {uid:"dialearn-v2:entity:xac dinh benh"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K39"}),(s:DLSource {uid:"dialearn-v2:source:193dbe5caf58c3bc"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K39"}),(e:DLEntity {uid:"dialearn-v2:entity:bien chung dai han"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K39"}),(e:DLEntity {uid:"dialearn-v2:entity:mat"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K39"}),(e:DLEntity {uid:"dialearn-v2:entity:than"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K39"}),(e:DLEntity {uid:"dialearn-v2:entity:ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K39"}),(e:DLEntity {uid:"dialearn-v2:entity:mach mau"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K40"}),(s:DLSource {uid:"dialearn-v2:source:193dbe5caf58c3bc"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K40"}),(e:DLEntity {uid:"dialearn-v2:entity:lich theo doi"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K40"}),(e:DLEntity {uid:"dialearn-v2:entity:tai kham"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K40"}),(e:DLEntity {uid:"dialearn-v2:entity:phat hien som bien chung"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K41"}),(s:DLSource {uid:"dialearn-v2:source:718dcb5f64734eda"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K41"}),(e:DLEntity {uid:"dialearn-v2:entity:thay doi loi song"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K41"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K41"}),(e:DLEntity {uid:"dialearn-v2:entity:quan ly glucose"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K42"}),(s:DLSource {uid:"dialearn-v2:source:718dcb5f64734eda"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K42"}),(e:DLEntity {uid:"dialearn-v2:entity:tai kham"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K42"}),(e:DLEntity {uid:"dialearn-v2:entity:huyet ap"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K42"}),(e:DLEntity {uid:"dialearn-v2:entity:cholesterol"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K42"}),(e:DLEntity {uid:"dialearn-v2:entity:kiem tra ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K43"}),(s:DLSource {uid:"dialearn-v2:source:d0d64cc81634edd1"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K43"}),(e:DLEntity {uid:"dialearn-v2:entity:loai benh"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K43"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 1"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K43"}),(e:DLEntity {uid:"dialearn-v2:entity:tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K43"}),(e:DLEntity {uid:"dialearn-v2:entity:insulin"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K44"}),(s:DLSource {uid:"dialearn-v2:source:d0d64cc81634edd1"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K44"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K44"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K44"}),(e:DLEntity {uid:"dialearn-v2:entity:nguy co tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K45"}),(s:DLSource {uid:"dialearn-v2:source:6a5c26b44783f292"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K45"}),(e:DLEntity {uid:"dialearn-v2:entity:hba1c"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K45"}),(e:DLEntity {uid:"dialearn-v2:entity:hemoglobin"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K45"}),(e:DLEntity {uid:"dialearn-v2:entity:hong cau"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K45"}),(e:DLEntity {uid:"dialearn-v2:entity:glucose gan vao"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K46"}),(s:DLSource {uid:"dialearn-v2:source:6a5c26b44783f292"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K46"}),(e:DLEntity {uid:"dialearn-v2:entity:hba1c"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K46"}),(e:DLEntity {uid:"dialearn-v2:entity:bien the hemoglobin"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K46"}),(e:DLEntity {uid:"dialearn-v2:entity:truyen mau"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K46"}),(e:DLEntity {uid:"dialearn-v2:entity:hong cau"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K47"}),(s:DLSource {uid:"dialearn-v2:source:1fa1016bb380f771"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K47"}),(e:DLEntity {uid:"dialearn-v2:entity:than kinh ngoai bien"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K47"}),(e:DLEntity {uid:"dialearn-v2:entity:te chan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K47"}),(e:DLEntity {uid:"dialearn-v2:entity:cham chich"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K47"}),(e:DLEntity {uid:"dialearn-v2:entity:ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K48"}),(s:DLSource {uid:"dialearn-v2:source:1fa1016bb380f771"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K48"}),(e:DLEntity {uid:"dialearn-v2:entity:than kinh tu chu"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K48"}),(e:DLEntity {uid:"dialearn-v2:entity:tieu hoa"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K48"}),(e:DLEntity {uid:"dialearn-v2:entity:tim mach"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K49"}),(s:DLSource {uid:"dialearn-v2:source:c91dd249a32636ca"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K49"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K49"}),(e:DLEntity {uid:"dialearn-v2:entity:tien trien"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K49"}),(e:DLEntity {uid:"dialearn-v2:entity:nguy co tip 2"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K50"}),(s:DLSource {uid:"dialearn-v2:source:c91dd249a32636ca"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K50"}),(e:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K50"}),(e:DLEntity {uid:"dialearn-v2:entity:xet nghiem"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K50"}),(e:DLEntity {uid:"dialearn-v2:entity:hba1c"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K50"}),(e:DLEntity {uid:"dialearn-v2:entity:fpg"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K50"}),(e:DLEntity {uid:"dialearn-v2:entity:ogtt"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K51"}),(s:DLSource {uid:"dialearn-v2:source:dc52ce2b3a3f63ef"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K51"}),(e:DLEntity {uid:"dialearn-v2:entity:tan suat do"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K51"}),(e:DLEntity {uid:"dialearn-v2:entity:theo doi glucose"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K51"}),(e:DLEntity {uid:"dialearn-v2:entity:may do glucose"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K52"}),(s:DLSource {uid:"dialearn-v2:source:dc52ce2b3a3f63ef"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K52"}),(e:DLEntity {uid:"dialearn-v2:entity:microalbumin nieu"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K52"}),(e:DLEntity {uid:"dialearn-v2:entity:albumin nieu"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K52"}),(e:DLEntity {uid:"dialearn-v2:entity:ton thuong than"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K53"}),(s:DLSource {uid:"dialearn-v2:source:4493f618cd906a04"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K53"}),(e:DLEntity {uid:"dialearn-v2:entity:vong mac"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K53"}),(e:DLEntity {uid:"dialearn-v2:entity:duc thuy tinh the"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K53"}),(e:DLEntity {uid:"dialearn-v2:entity:tang nhan ap"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K53"}),(e:DLEntity {uid:"dialearn-v2:entity:thi luc"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K54"}),(s:DLSource {uid:"dialearn-v2:source:4493f618cd906a04"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K54"}),(e:DLEntity {uid:"dialearn-v2:entity:loet ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K54"}),(e:DLEntity {uid:"dialearn-v2:entity:vet loet lau lanh"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K54"}),(e:DLEntity {uid:"dialearn-v2:entity:ban chan"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K55"}),(s:DLSource {uid:"dialearn-v2:source:4493f618cd906a04"}) MERGE (d)-[:SOURCED_FROM]->(s);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K55"}),(e:DLEntity {uid:"dialearn-v2:entity:dpp"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K55"}),(e:DLEntity {uid:"dialearn-v2:entity:tieu duong prevention program"}) MERGE (d)-[:MENTIONS]->(e);

MATCH (d:DLDocument {uid:"dialearn-v2:doc:K55"}),(e:DLEntity {uid:"dialearn-v2:entity:phong ngua tip 2"}) MERGE (d)-[:MENTIONS]->(e);
