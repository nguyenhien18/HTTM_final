import React, {useState} from 'react';
import {request} from './api';
import {ErrorNotice, FeatureField, Heading, Result} from './components';
import {emptyProfile, fields, numericProfile, regressionFields} from './fields';

export function PredictionForm({regression=false,onContinue}) {
  const keys=regression ? regressionFields : fields, prefix=regression ? 'reg-f' : 'f';
  const [values,setValues]=useState(()=>emptyProfile(keys)), [confirmed,setConfirmed]=useState(false), [population,setPopulation]=useState('adult');
  const [sample,setSample]=useState(null), [result,setResult]=useState(null), [error,setError]=useState(null), [busy,setBusy]=useState(false);
  function change(field,value) {setValues(previous=>({...previous,[field]:value}));setConfirmed(false);setResult(null);if(sample)setSample({...sample,modified:true});}
  async function loadSample() {
    if(busy)return;setBusy(true);setError(null);
    try {const row=(await request(`/api/examples/${regression ? 'regressor' : 'classifier'}`))[0];if(!row)throw Error('Chưa có mẫu công khai.');setValues(row.features);setSample({id:row.test_id,modified:false});setConfirmed(false);setResult(null);}
    catch(failure){setError(failure);}finally{setBusy(false);}
  }
  async function submit(event) {
    event.preventDefault();if(busy)return;setBusy(true);setError(null);setResult(null);
    try {
      if(!confirmed)throw Error('Hãy kiểm tra và xác nhận hồ sơ trước khi chạy.');
      if(!regression && population!=='adult')throw Error('Mô hình chưa được kiểm định cho đối tượng này. Bạn vẫn có thể hỏi kiến thức.');
      const features=numericProfile(values);
      if(regression && Object.keys(features).length!==keys.length)throw Error('Hãy nhập đủ thông tin và đúng đơn vị hồi quy.');
      if(!regression && Object.keys(features).length<16) {
        const session=await request('/api/sessions',{features});
        await request(`/api/sessions/${session.session_id}/messages`,{turn:1,message:'Bắt đầu khảo sát'});
        onContinue(session.session_id);return;
      }
      setResult(await request('/api/consult',{task:regression ? 'regressor' : 'classifier',features,confirmed:true,population,
        question:regression ? '' : 'Xét nghiệm chẩn đoán được thực hiện thế nào?'}));
    }catch(failure){setError(failure);}finally{setBusy(false);}
  }
  const formId=regression ? 'regression-form' : 'prediction-form';
  return <><section className="panel">
    <div className="section-heading"><div><h2>{regression ? 'Hồi quy chỉ số tiến triển' : 'Thông tin khảo sát'}</h2><p className="muted">{regression ? 'Dữ liệu Diabetes · dự đoán chỉ số sau một năm.' : 'Điền thông tin đã biết. Để trống nếu chưa rõ.'}</p></div><button type="button" id={regression ? 'load-regression-example' : 'load-example'} onClick={loadSample} disabled={busy}>Nạp mẫu công khai</button></div>
    <p id={regression ? 'regression-sample-label' : 'sample-label'} role="status" className="sample-label">{sample ? `Mẫu công khai #${sample.id}${sample.modified ? ' · đã chỉnh sửa' : ' · không phải hồ sơ của bạn'}` : 'Hồ sơ tự nhập · chưa nạp mẫu.'}</p>
    <form id={formId} onSubmit={submit}>
      <fieldset disabled={busy} className="form-fields"><legend>{regression ? 'Chỉ số đầu vào' : 'Thông tin chung'}</legend><div className="field-grid">{keys.filter(key=>regression || ['age','gender'].includes(key)).map(key=><FeatureField key={key} field={key} value={values[key]} prefix={prefix} regression={regression} onChange={value=>change(key,value)}/>)}</div></fieldset>
      {!regression && <fieldset disabled={busy} className="form-fields"><legend>Biểu hiện theo bộ khảo sát</legend><div className="field-grid">{keys.filter(key=>!['age','gender'].includes(key)).map(key=><FeatureField key={key} field={key} value={values[key]} onChange={value=>change(key,value)}/>)}</div></fieldset>}
      {regression ? <p className="note">BP là huyết áp trung bình (mmHg); s1–s3 lần lượt là TC, LDL, HDL (mg/dL); s4 là tỷ số TC/HDL, s5 là log triglyceride và s6 là glucose (mg/dL). Đầu ra không phải đường huyết hay phần trăm.</p> : <div className="field"><label htmlFor="population">Đối tượng áp dụng</label><select id="population" value={population} disabled={busy} onChange={event=>{setPopulation(event.target.value);setConfirmed(false);setResult(null);}}><option value="adult">Người trưởng thành, không trong thai kỳ</option><option value="pregnancy">Đang mang thai</option><option value="other">Trường hợp khác / chưa rõ</option></select></div>}
      <label className="checkbox-label"><input type="checkbox" id={regression ? 'confirm-regression' : 'confirm-features'} checked={confirmed} disabled={busy} onChange={event=>setConfirmed(event.target.checked)} required/>{regression ? 'Tôi đã kiểm tra dữ liệu và thang đo.' : 'Tôi đã kiểm tra hồ sơ và đối tượng áp dụng.'}</label>
      <ErrorNotice error={error}/><div className="form-actions"><p className="muted">{regression ? 'Đầu vào cần đầy đủ và đúng đơn vị.' : 'Đủ 16 thông tin dùng mô hình đầy đủ. Hồ sơ thiếu sẽ chuyển sang hội thoại.'}</p><button className="primary" disabled={busy} type="submit">{busy ? 'Đang xử lý…' : 'Chạy mô hình'}</button></div>
    </form>
  </section><div id={regression ? 'regression-output' : 'prediction-output'} aria-live="polite"><Result result={result}/></div></>;
}

export default function Predict({onContinue}) {return <><Heading title="Dự đoán khảo sát">Chạy mô hình với dữ liệu bạn đã kiểm tra. Kết quả không phải chẩn đoán.</Heading><PredictionForm onContinue={onContinue}/></>;}
