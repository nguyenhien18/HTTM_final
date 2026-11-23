"""Curated Vietnamese paraphrases; URLs and page pointers remain inspectable."""
import sys,json,hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app.settings import DATA
S={
 'overview':('web','NIDDK What Is Diabetes','https://www.niddk.nih.gov/health-information/diabetes/overview/what-is-diabetes'),
 'tests':('web','NIDDK Diabetes Tests and Diagnosis','https://www.niddk.nih.gov/health-information/diabetes/overview/tests-diagnosis'),
 'symptoms':('web','NIDDK Symptoms and Causes','https://www.niddk.nih.gov/health-information/diabetes/overview/symptoms-causes'),
 'living':('web','NIDDK Healthy Living with Diabetes','https://www.niddk.nih.gov/health-information/diabetes/overview/healthy-living-with-diabetes'),
 'book':('book','WHO Diagnosis and management for patients with diabetes (2017)','https://iris.who.int/handle/10665/254746')}
ROWS=[
 ('K01','Tiểu đường và insulin','Tiểu đường xảy ra khi glucose trong máu quá cao. Insulin giúp glucose đi vào tế bào; cơ thể thiếu insulin hoặc sử dụng insulin kém làm glucose tích lại trong máu.','overview',['tiểu đường','insulin','glucose']),
 ('K02','Các loại tiểu đường','Các nhóm thường gặp gồm típ 1, típ 2 và tiểu đường thai kỳ. Các nhóm có nguyên nhân và cách quản lý khác nhau, cần được nhân viên y tế xác định.','overview',['típ 1','típ 2','thai kỳ']),
 ('K03','Xác định bệnh bằng xét nghiệm','Bác sĩ sử dụng xét nghiệm máu và thường cần xét nghiệm thứ hai để xác nhận. Thiết bị đo đường huyết tại nhà không tự thay thế quy trình chẩn đoán.','tests',['xét nghiệm','chẩn đoán','máy đo']),
 ('K04','HbA1c phản ánh thời gian nào','HbA1c phản ánh mức glucose trung bình khoảng ba tháng. Đây là chỉ số khác với một lần đo glucose tại một thời điểm. Một số tình trạng máu hoặc thai kỳ có thể ảnh hưởng kết quả.','tests',['hba1c','a1c','ba tháng']),
 ('K05','Glucose lúc đói','Xét nghiệm glucose huyết tương lúc đói đo glucose tại một thời điểm sau khi nhịn ăn ít nhất tám giờ theo hướng dẫn của cơ sở y tế.','tests',['lúc đói','nhịn ăn','fpg']),
 ('K06','Triệu chứng thường gặp','Những triệu chứng có thể gặp gồm tiểu nhiều, khát nhiều, mệt, nhìn mờ và vết thương lâu lành. Có triệu chứng cần trao đổi với nhân viên y tế để được xét nghiệm phù hợp.','symptoms',['triệu chứng','tiểu nhiều','khát nhiều','nhìn mờ']),
 ('K07','Không có triệu chứng vẫn cần lưu ý','Tiểu đường típ 2 có thể tiến triển chậm và một số người không nhận ra triệu chứng. Không có biểu hiện rõ không đồng nghĩa chắc chắn không mắc bệnh.','symptoms',['không triệu chứng','không biểu hiện','típ 2']),
 ('K08','Nguyên nhân và yếu tố liên quan','Tiểu đường típ 2 liên quan tới việc cơ thể sử dụng insulin kém và không tạo đủ insulin. Di truyền cùng các yếu tố lối sống có thể góp phần vào quá trình này.','symptoms',['nguyên nhân','kháng insulin','di truyền']),
 ('K09','Ăn uống theo kế hoạch','Kế hoạch ăn uống phù hợp giúp quản lý glucose. Lựa chọn khẩu phần và thực phẩm nên được trao đổi với nhóm chăm sóc để phù hợp nhu cầu từng người.','living',['ăn uống','khẩu phần','dinh dưỡng']),
 ('K10','Vận động và sinh hoạt','Vận động là một phần của lối sống hỗ trợ quản lý tiểu đường. Hoạt động cần phù hợp tình trạng sức khỏe và kế hoạch chăm sóc của từng người.','living',['vận động','tập luyện','thể dục']),
 ('K11','Ngủ và quản lý sức khỏe','Giấc ngủ và các thói quen sinh hoạt là thành phần của sống lành mạnh. Nên phối hợp cùng nhóm chăm sóc để xây dựng kế hoạch phù hợp thay vì áp dụng một công thức chung.','living',['ngủ','giấc ngủ','sinh hoạt']),
 ('K12','Phối hợp các thành phần quản lý','Quản lý tiểu đường phối hợp ăn uống lành mạnh, vận động và điều trị theo chỉ định. Cần trao đổi với nhân viên y tế về kế hoạch phù hợp.','book',['nhóm chăm sóc','bác sĩ','quản lý']),
 ('K13','Mục tiêu theo dõi cá nhân','Mục tiêu glucose và HbA1c có thể thay đổi theo tuổi, thuốc và tình trạng sức khỏe. Nhân viên y tế hỗ trợ xác định mục tiêu cá nhân.','book',['theo dõi','mục tiêu','hba1c']),
 ('K14','Phòng ngừa biến chứng','Tăng glucose kéo dài có thể ảnh hưởng mắt, thận, thần kinh và bàn chân. Quản lý bệnh nhằm giảm nguy cơ biến chứng.','book',['biến chứng','bàn chân','thận','mắt']),
 ('K15','Thuốc trong kế hoạch chăm sóc','Dùng thuốc theo chỉ định và trao đổi thắc mắc với bác sĩ. Không tự thay đổi điều trị dựa trên thông tin từ ứng dụng học tập.','book',['thuốc','điều trị','insulin']),
 ('K16','Ăn uống đều đặn','Tài liệu nhấn mạnh bữa ăn cân đối, lượng năng lượng phù hợp và ăn đều đặn. Kế hoạch ăn uống cần được tư vấn theo từng người.','book',['đều đặn','bữa ăn','cân đối'])]

def main():
 cards=[]
 for id,title,text,source,entities in ROWS:
  kind,name,url=S[source]
  cards.append(dict(id=id,title=title,text=text,entities=entities,kind=kind,source_title=name,url=url,
                    locator=({'K12':'PDF tr.20–21; in tr.13–14','K13':'PDF tr.18–19; in tr.11–12','K14':'PDF tr.16–17; in tr.9–10','K15':'PDF tr.28–29; in tr.21–22','K16':'PDF tr.22–23; in tr.15–16'}.get(id,'Mục cùng chủ đề trên trang nguồn; tóm lược tiếng Việt')),accessed='2026-11-05',
                    content_sha256=hashlib.sha256(text.encode()).hexdigest()))
 (DATA/'knowledge.json').write_text(json.dumps(cards,ensure_ascii=False,indent=2), encoding='utf-8')
 # Questions are excluded from the TF-IDF index. Labels only used in evaluation.
 queries=[
 ('Tiểu đường có liên quan gì tới insulin?','K01'),('Glucose đi vào tế bào nhờ gì?','K01'),
 ('Có những loại bệnh tiểu đường nào?','K02'),('Típ 1 típ 2 và thai kỳ khác nhóm không?','K02'),
 ('Máy đo tại nhà có chẩn đoán được không?','K03'),('Bác sĩ xác nhận bệnh bằng xét nghiệm như thế nào?','K03'),
 ('HbA1c phản ánh bao lâu?','K04'),('A1c có phải glucose của một thời điểm không?','K04'),
 ('Glucose lúc đói cần nhịn ăn mấy giờ?','K05'),('FPG là xét nghiệm gì?','K05'),
 ('Triệu chứng thường gặp là gì?','K06'),('Khát nhiều và tiểu nhiều có cần kiểm tra không?','K06'),
 ('Không có triệu chứng có chắc không bị bệnh?','K07'),('Típ 2 có thể không có biểu hiện rõ không?','K07'),
 ('Kháng insulin có liên quan nguyên nhân bệnh?','K08'),('Di truyền và lối sống góp phần thế nào?','K08'),
 ('Ăn uống và khẩu phần nên theo kế hoạch nào?','K09'),('Dinh dưỡng có vai trò gì trong quản lý glucose?','K09'),
 ('Tập luyện thể dục có vai trò gì?','K10'),('Vận động nên phù hợp tình trạng sức khỏe không?','K10'),
 ('Giấc ngủ thuộc kế hoạch sinh hoạt không?','K11'),('Ngủ và sống lành mạnh có liên quan không?','K11'),
 ('Trao đổi với nhóm chăm sóc những gì?','K12'),('Bác sĩ và nhóm chăm sóc hỗ trợ ra sao?','K12'),
 ('Mục tiêu HbA1c có thay đổi theo từng người không?','K13'),('Mục tiêu theo dõi phụ thuộc tình trạng nào?','K13'),
 ('Biến chứng có ảnh hưởng bàn chân không?','K14'),('Thận và mắt có thể bị ảnh hưởng không?','K14'),
 ('Thuốc cần dùng theo kế hoạch của ai?','K15'),('Có được tự ý ngừng điều trị không?','K15'),
 ('Ăn đều đặn có được đề cập không?','K16'),('Bữa ăn cân đối được khuyến khích thế nào?','K16')]
 ood=['Giá vàng hôm nay bao nhiêu?','Dự đoán cổ phiếu Amazon','Viết code Java UDP','Thủ đô nước Pháp','Thời tiết Hà Nội ngày mai','Lịch bóng đá tuần này','Tôi muốn mua máy tính','Vé máy bay Đà Nẵng']
 (DATA/'retrieval_test.json').write_text(json.dumps([{'question':q,'gold':g} for q,g in queries]+[{'question':q,'gold':None} for q in ood],ensure_ascii=False,indent=2), encoding='utf-8')
 print('Wrote',len(cards),'cards,',len(queries),'in-scope and',len(ood),'out-of-scope questions')
if __name__=='__main__':main()
