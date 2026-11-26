// DiaLearn MAS | 02_entities.cypher | namespace dialearn-v2
// Import files in manifest order. MERGE allows repeated import.

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tieu duong",e.label="Tiểu đường";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:insulin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="insulin",e.label="insulin";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:glucose"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="glucose",e.label="glucose";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tip 1"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tip 1",e.label="típ 1";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tip 2",e.label="típ 2";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:thai ky"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="thai ky",e.label="thai kỳ";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:xet nghiem"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="xet nghiem",e.label="xét nghiệm";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:chan doan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="chan doan",e.label="chẩn đoán";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:may do"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="may do",e.label="máy đo";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:hba1c"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="hba1c",e.label="hba1c";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:a1c"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="a1c",e.label="a1c";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ba thang"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="ba thang",e.label="ba tháng";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:luc doi"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="luc doi",e.label="lúc đói";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nhin an"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="nhin an",e.label="nhịn ăn";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:fpg"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="fpg",e.label="fpg";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:trieu chung"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="trieu chung",e.label="triệu chứng";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu nhieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tieu nhieu",e.label="tiểu nhiều";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khat nhieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="khat nhieu",e.label="khát nhiều";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nhin mo"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="nhin mo",e.label="nhìn mờ";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khong trieu chung"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="khong trieu chung",e.label="không triệu chứng";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khong bieu hien"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="khong bieu hien",e.label="không biểu hiện";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nguyen nhan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="nguyen nhan",e.label="nguyên nhân";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khang insulin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="khang insulin",e.label="kháng insulin";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:di truyen"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="di truyen",e.label="di truyền";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:an uong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="an uong",e.label="ăn uống";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:khau phan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="khau phan",e.label="khẩu phần";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:dinh duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="dinh duong",e.label="dinh dưỡng";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:van dong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="van dong",e.label="vận động";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tap luyen"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tap luyen",e.label="tập luyện";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:the duc"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="the duc",e.label="thể dục";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ngu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="ngu",e.label="ngủ";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:giac ngu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="giac ngu",e.label="giấc ngủ";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:sinh hoat"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="sinh hoat",e.label="sinh hoạt";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nhom cham soc"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="nhom cham soc",e.label="nhóm chăm sóc";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:bac si"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="bac si",e.label="bác sĩ";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:quan ly"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="quan ly",e.label="quản lý";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:theo doi"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="theo doi",e.label="theo dõi";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:muc tieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="muc tieu",e.label="mục tiêu";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:bien chung"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="bien chung",e.label="biến chứng";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="ban chan",e.label="bàn chân";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:than"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="than",e.label="thận";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:mat"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="mat",e.label="mắt";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:thuoc"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="thuoc",e.label="thuốc";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:dieu tri"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="dieu tri",e.label="điều trị";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:deu dan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="deu dan",e.label="đều đặn";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:bua an"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="bua an",e.label="bữa ăn";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:can doi"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="can doi",e.label="cân đối";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu duong thai ky"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tieu duong thai ky",e.label="tiểu đường thai kỳ";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:sau sinh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="sau sinh",e.label="sau sinh";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tuyen tuy"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tuyen tuy",e.label="tuyến tụy";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:mien dich"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="mien dich",e.label="miễn dịch";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ogtt"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="ogtt",e.label="ogtt";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:dung nap glucose"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="dung nap glucose",e.label="dung nạp glucose";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tu khang the"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tu khang the",e.label="tự kháng thể";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phan loai tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="phan loai tieu duong",e.label="phân loại tiểu đường";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tre em"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tre em",e.label="trẻ em";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tien su gia dinh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tien su gia dinh",e.label="tiền sử gia đình";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:it van dong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="it van dong",e.label="ít vận động";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phuong phap chia dia"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="phuong phap chia dia",e.label="phương pháp chia đĩa";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:chat xo"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="chat xo",e.label="chất xơ";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:rau khong tinh bot"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="rau khong tinh bot",e.label="rau không tinh bột";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:do uong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="do uong",e.label="đồ uống";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:duong bo sung"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="duong bo sung",e.label="đường bổ sung";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nuoc"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="nuoc",e.label="nước";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tra khong duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tra khong duong",e.label="trà không đường";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tim mach"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tim mach",e.label="tim mạch";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:dot quy"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="dot quy",e.label="đột quỵ";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:mach mau"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="mach mau",e.label="mạch máu";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:cholesterol"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="cholesterol",e.label="cholesterol";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:rang mieng"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="rang mieng",e.label="răng miệng";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh nuou"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="benh nuou",e.label="bệnh nướu";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:kho mieng"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="kho mieng",e.label="khô miệng";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nha khoa"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="nha khoa",e.label="nha khoa";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:bat dau van dong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="bat dau van dong",e.label="bắt đầu vận động";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:di bo"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="di bo",e.label="đi bộ";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tang dan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tang dan",e.label="tăng dần";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nhat ky"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="nhat ky",e.label="nhật ký";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:theo doi tien do"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="theo doi tien do",e.label="theo dõi tiến độ";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phong ngua"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="phong ngua",e.label="phòng ngừa";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:giam cam giac"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="giam cam giac",e.label="giảm cảm giác";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ton thuong than kinh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="ton thuong than kinh",e.label="tổn thương thần kinh";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:vet thuong lau lanh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="vet thuong lau lanh",e.label="vết thương lâu lành";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:kiem tra ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="kiem tra ban chan",e.label="kiểm tra bàn chân";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ke ngon"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="ke ngon",e.label="kẽ ngón";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phong rop"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="phong rop",e.label="phồng rộp";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:long ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="long ban chan",e.label="lòng bàn chân";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh than do tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="benh than do tieu duong",e.label="Bệnh thận do tiểu đường";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:chuc nang loc"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="chuc nang loc",e.label="chức năng lọc";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:albumin nieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="albumin nieu",e.label="albumin niệu";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:xet nghiem nuoc tieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="xet nghiem nuoc tieu",e.label="xét nghiệm nước tiểu";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:chuc nang than"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="chuc nang than",e.label="chức năng thận";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh than"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="benh than",e.label="bệnh thận";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:vong mac"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="vong mac",e.label="võng mạc";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:thi luc"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="thi luc",e.label="thị lực";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:kham mat"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="kham mat",e.label="khám mắt";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:gian dong tu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="gian dong tu",e.label="giãn đồng tử";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tien tieu duong"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tien tieu duong",e.label="tiền tiểu đường";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:yeu to nguy co"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="yeu to nguy co",e.label="yếu tố nguy cơ";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:xet nghiem mau"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="xet nghiem mau",e.label="xét nghiệm máu";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phan biet tip 1 va tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="phan biet tip 1 va tip 2",e.label="phân biệt típ 1 và típ 2";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:xac dinh benh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="xac dinh benh",e.label="xác định bệnh";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:bien chung dai han"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="bien chung dai han",e.label="biến chứng dài hạn";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:lich theo doi"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="lich theo doi",e.label="lịch theo dõi";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tai kham"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tai kham",e.label="tái khám";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phat hien som bien chung"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="phat hien som bien chung",e.label="phát hiện sớm biến chứng";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:thay doi loi song"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="thay doi loi song",e.label="thay đổi lối sống";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:quan ly glucose"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="quan ly glucose",e.label="quản lý glucose";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:huyet ap"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="huyet ap",e.label="huyết áp";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:loai benh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="loai benh",e.label="loại bệnh";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:nguy co tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="nguy co tip 2",e.label="nguy cơ típ 2";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:hemoglobin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="hemoglobin",e.label="hemoglobin";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:hong cau"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="hong cau",e.label="hồng cầu";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:glucose gan vao"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="glucose gan vao",e.label="glucose gắn vào";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:bien the hemoglobin"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="bien the hemoglobin",e.label="biến thể hemoglobin";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:truyen mau"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="truyen mau",e.label="truyền máu";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:than kinh ngoai bien"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="than kinh ngoai bien",e.label="thần kinh ngoại biên";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:te chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="te chan",e.label="tê chân";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:cham chich"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="cham chich",e.label="châm chích";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:than kinh tu chu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="than kinh tu chu",e.label="thần kinh tự chủ";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu hoa"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tieu hoa",e.label="tiêu hóa";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tien trien"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tien trien",e.label="tiến triển";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tan suat do"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tan suat do",e.label="tần suất đo";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:theo doi glucose"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="theo doi glucose",e.label="theo dõi glucose";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:may do glucose"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="may do glucose",e.label="máy đo glucose";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:microalbumin nieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="microalbumin nieu",e.label="microalbumin niệu";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:ton thuong than"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="ton thuong than",e.label="tổn thương thận";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:duc thuy tinh the"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="duc thuy tinh the",e.label="đục thủy tinh thể";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tang nhan ap"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tang nhan ap",e.label="tăng nhãn áp";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:loet ban chan"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="loet ban chan",e.label="Loét bàn chân";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:vet loet lau lanh"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="vet loet lau lanh",e.label="vết loét lâu lành";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:dpp"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="dpp",e.label="dpp";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:tieu duong prevention program"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="tieu duong prevention program",e.label="diabetes prevention program";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:phong ngua tip 2"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="phong ngua tip 2",e.label="phòng ngừa típ 2";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh vong mac"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="benh vong mac",e.label="Bệnh võng mạc";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh than kinh ngoai bien"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="benh than kinh ngoai bien",e.label="Bệnh thần kinh ngoại biên";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:benh tim mach"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="benh tim mach",e.label="Bệnh tim mạch";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:xet nghiem albumin nieu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="xet nghiem albumin nieu",e.label="Xét nghiệm albumin niệu";

MERGE (e:DLNode:DLEntity {uid:"dialearn-v2:entity:kham mat gian dong tu"}) SET e.kb_id="dialearn-v2",e.kind="entity",e.name="kham mat gian dong tu",e.label="Khám mắt giãn đồng tử";
