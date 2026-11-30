import React, {Component, useEffect, useState} from 'react';
import {createRoot} from 'react-dom/client';
import {request} from './api';
import Chat from './Chat';
import Predict from './Predict';
import Knowledge from './Knowledge';
import Experiments from './Experiments';
import './styles.css';

class ErrorBoundary extends Component {
  state={failed:false};
  static getDerivedStateFromError(){return {failed:true};}
  render(){return this.state.failed ? <main className="app-error"><h1>Chưa hiển thị được giao diện</h1><p>Hãy tải lại trang. Phiên còn hạn vẫn được giữ trên máy chủ.</p><button onClick={()=>location.reload()}>Tải lại</button></main> : this.props.children;}
}
function App() {
  const [tab,setTab]=useState('conversation'),[health,setHealth]=useState(null),[healthError,setHealthError]=useState(false);
  const [metrics,setMetrics]=useState(null),[metricsError,setMetricsError]=useState(null),[samples,setSamples]=useState([]),[externalSession,setExternalSession]=useState(null);
  useEffect(()=>{request('/api/health').then(setHealth).catch(()=>setHealthError(true));request('/api/metrics').then(setMetrics).catch(setMetricsError);request('/api/examples/classifier').then(setSamples).catch(()=>{});},[]);
  function continueChat(id){setExternalSession(id);setTab('conversation');}
  return <><a className="skip-link" href="#main-content">Đến nội dung chính</a><header className="site-header"><div className="header-inner"><a className="brand" href="/">DiaLearn<span>Trợ lý học tập</span></a><div className="header-status"><span className="mode-label">{healthError ? 'Chưa kết nối' : health?.execution_mode || 'Đang kết nối…'}</span><span className="muted">Project 01</span></div></div><nav aria-label="Chức năng">{[['conversation','Hội thoại'],['predict','Dự đoán'],['knowledge','Kiến thức'],['results','Thực nghiệm']].map(([id,label])=><button key={id} type="button" data-tab={id} aria-current={tab===id ? 'page' : undefined} onClick={()=>setTab(id)}>{label}</button>)}</nav></header>
    <main id="main-content"><section id="conversation" hidden={tab!=='conversation'} className={tab==='conversation' ? 'view active' : 'view'}><Chat externalSession={externalSession} onExternalOpened={()=>setExternalSession(null)}/></section><section id="predict" hidden={tab!=='predict'} className="view"><Predict onContinue={continueChat}/></section><section id="knowledge" hidden={tab!=='knowledge'} className="view"><Knowledge health={health}/></section><section id="results" hidden={tab!=='results'} className="view"><Experiments metrics={metrics} error={metricsError} samples={samples} health={health}/></section></main>
    <footer><span>Nguyễn Văn Hiển · B23DCCN290</span><span>Phục vụ học tập. Không thay thế tư vấn hoặc chẩn đoán y tế.</span></footer></>;
}
createRoot(document.getElementById('root')).render(<ErrorBoundary><App/></ErrorBoundary>);
