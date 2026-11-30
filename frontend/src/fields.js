export const fields = ['age','gender','polyuria','polydipsia','weight_loss','weakness','polyphagia','thrush','blurred_vision','itching','irritability','delayed_healing','paresis','stiffness','alopecia','obesity'];
export const regressionFields = ['age','sex','bmi','bp','s1','s2','s3','s4','s5','s6'];
export const labels = {
  age:'Tuổi',gender:'Giới tính theo dữ liệu',polyuria:'Tiểu nhiều',polydipsia:'Khát nhiều',weight_loss:'Sụt cân đột ngột',
  weakness:'Mệt yếu',polyphagia:'Ăn nhiều',thrush:'Nhiễm nấm sinh dục',blurred_vision:'Nhìn mờ',itching:'Ngứa',
  irritability:'Dễ kích thích',delayed_healing:'Chậm lành',paresis:'Yếu / liệt một phần',stiffness:'Cứng cơ',alopecia:'Rụng tóc',obesity:'Béo phì',
  sex:'Giới tính mã 1/2',bmi:'BMI (kg/m²)',bp:'Huyết áp trung bình (mmHg)',s1:'TC (mg/dL)',s2:'LDL (mg/dL)',s3:'HDL (mg/dL)',s4:'Tỷ số TC/HDL',s5:'Log triglyceride',s6:'Glucose (mg/dL)'
};
export const bounds = {age:[18,100],sex:[1,2],bmi:[10,70],bp:[40,180],s1:[20,500],s2:[5,400],s3:[5,150],s4:[0.5,30],s5:[0,10],s6:[20,300]};
export const valueText = (key,value) => key === 'age' ? `${value} tuổi` : key === 'gender' ? (value ? 'Nam' : 'Nữ') : (value ? 'Có' : 'Không');
export const emptyProfile = keys => Object.fromEntries(keys.map(key => [key,'']));
export const numericProfile = values => Object.fromEntries(Object.entries(values).filter(([,value]) => value !== '').map(([key,value]) => [key,Number(value)]));
export const fmt = value => value == null ? '—' : Number(value).toFixed(4);
