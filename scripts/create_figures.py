import json,sys
from pathlib import Path
import numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,FancyArrowPatch
r=Path(__file__).resolve().parents[1];d=r/'docs';m=json.loads((r/'results/model_metrics.json').read_text(encoding='utf-8'));plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11})
def diagram(name,nodes,edges,size=(11,7)):
 fig,ax=plt.subplots(figsize=size);ax.set(xlim=(0,10),ylim=(0,10));ax.axis('off')
 for id,(x,y,w,h,t) in nodes.items():
  ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0.08',fc='#f4f7f9',ec='#253f52',lw=1.5));ax.text(x,y,t,ha='center',va='center',fontsize=10)
 for a,b in edges:
  x,y,w,h,_=nodes[a];xx,yy,ww,hh,_=nodes[b];dx=xx-x;dy=yy-y
  if abs(dy)>=abs(dx):p=(x,y+np.sign(dy)*h/2);q=(xx,yy-np.sign(dy)*hh/2)
  else:p=(x+np.sign(dx)*w/2,y);q=(xx-np.sign(dx)*ww/2,yy)
  ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',mutation_scale=12,color='#536678',connectionstyle='arc3,rad=0.02'))
 fig.tight_layout();fig.savefig(d/name,dpi=180,bbox_inches='tight');plt.close(fig)
diagram('architecture.png',{'db':(1.5,9,2.3,1,'DB công khai\nSQLite'),'dl':(1.5,6.8,2.3,1.2,'MLP hai lớp ẩn\nPhân loại / Hồi quy'),'wb':(6.8,9,2.5,1,'Web + sách\nNIDDK / WHO'),'kb':(6.8,6.8,2.7,1.2,'KB / Neo4j\nDocument–Entity'),'ret':(6.8,4.6,2.7,1.1,'Truy xuất hybrid\nTF-IDF + RRF'),'rl':(2,4.5,2.8,1.1,'Q-learning + luật\nĐiều phối hỏi đáp'),'ag':(4.8,2.6,3.2,1.1,'Hệ đa Agent\nCoordinator điều phối'),'ui':(4.8,.6,3.2,.9,'Thông tin + kết quả\nWeb tiếng Việt')},[('db','dl'),('wb','kb'),('kb','ret'),('dl','ag'),('rl','ag'),('ret','ag'),('ag','ui')])
diagram('agent_flow.png',{'ui':(5,9.3,3,.9,'Web / API'),'s':(5,7.7,3,.9,'Coordinator + Safety'),'p':(1.8,5.5,3,1.2,'DataAgent\nPredictionAgent'),'r':(7.8,5.5,3,1.2,'RetrievalAgent\nPolicyAgent'),'a':(5,3.2,3,1,'AnswerAgent'),'v':(5,1.4,3,1,'VerificationAgent\nTrả kết quả + trace')},[('ui','s'),('s','p'),('s','r'),('p','a'),('r','a'),('a','v')])
diagram('dataset_flow.png',{'a':(2,9,3,.9,'UCI: 520 dòng'),'b':(2,7,3,1,'Bỏ 269 dòng trùng\n251 mẫu duy nhất'),'c':(2,5,3,1,'Bỏ 1 người <18 tuổi\n250 mẫu'),'d':(7,9,3,1,'Diabetes: 442 mẫu\n10 biến raw'),'e':(7,5,3,1.2,'Chia 70 / 15 / 15\n5 seed độc lập'),'f':(5,2.7,4,1.2,'Fit scaler bằng train\nValidation chọn checkpoint'),'g':(5,.7,4,1,'Test giữ riêng\nXuất metrics + trọng số')},[('a','b'),('b','c'),('c','e'),('d','e'),('e','f'),('f','g')])
fig,axs=plt.subplots(1,2,figsize=(11,4));c=m['classifier'][0];names=['MLP','Logistic','RandomForest'];vals=[c['mlp']['auc'],c['baselines']['LogisticRegression']['auc'],c['baselines']['RandomForest']['auc']];axs[0].bar(names,vals,color=['#247f83','#8498aa','#8498aa']);axs[0].set(ylim=(0,1),ylabel='ROC AUC',title='Phân loại — test 38 mẫu, seed42')
cm=np.array(c['mlp']['confusion']);axs[1].imshow(cm,cmap='Blues');axs[1].set(xticks=[0,1],yticks=[0,1],xticklabels=['Negative','Positive'],yticklabels=['Negative','Positive'],xlabel='Dự đoán',ylabel='Thực tế',title='Ma trận nhầm lẫn MLP')
for (i,j),v in np.ndenumerate(cm):axs[1].text(j,i,str(v),ha='center',va='center',color='white' if v>15 else 'black',fontsize=16)
fig.tight_layout();fig.savefig(d/'classification_results.png',dpi=180);plt.close(fig)
fig,axs=plt.subplots(1,2,figsize=(11,4));p=json.loads((r/'results/regressor_predictions.json').read_text(encoding='utf-8'));y=[x['truth'] for x in p];yp=[x['prediction'] for x in p];axs[0].scatter(y,yp,s=20,color='#247f83',alpha=.8);axs[0].plot([0,350],[0,350],'--',color='gray');axs[0].set(xlabel='Giá trị thật',ylabel='Dự đoán MLP',title='Hồi quy — test67mẫu, seed42');rr=m['regressor'][0];axs[1].bar(['MLP','Ridge','Trung bình'],[rr['mlp']['rmse'],rr['baselines']['Ridge']['rmse'],rr['baselines']['Mean']['rmse']],color=['#247f83','#8498aa','#8498aa']);axs[1].set(ylabel='RMSE (thấp hơn tốt hơn)',title='So sánh sai số');fig.tight_layout();fig.savefig(d/'regression_results.png',dpi=180);plt.close(fig)
fig,axs=plt.subplots(1,2,figsize=(11,4))
for ax,task in zip(axs,['classifier','regressor']):
 h=json.loads((r/f'results/{task}_history.json').read_text(encoding='utf-8'));ax.plot([x['epoch'] for x in h],[x['validation_metric'] for x in h],color='#247f83');ax.axvline(m[task][0]['best_epoch'],color='#b55440',ls='--');ax.set(xlabel='Epoch',ylabel='AUC' if task=='classifier' else '−MSE trên y chuẩn hóa',title=task+' — validation')
fig.tight_layout();fig.savefig(d/'learning_curves.png',dpi=180);plt.close(fig)
ret=json.loads((r/'results/retrieval_metrics.json').read_text(encoding='utf-8'))['results'];fig,ax=plt.subplots(figsize=(8,4));x=np.arange(3)
for j,k in enumerate(['hit1','hit3','mrr3']):ax.bar(x+(j-1)*.24,[v[k] for v in ret.values()],.24,label=k)
ax.set(xticks=x,xticklabels=list(ret),ylim=(0,1.12),ylabel='Điểm',title='Truy xuất — 32 câu có nhãn nguồn');ax.legend(ncol=3);fig.tight_layout();fig.savefig(d/'retrieval_results.png',dpi=180);plt.close(fig)
q=np.load(r/'artifacts/qtable.npy');fig,ax=plt.subplots(figsize=(7,5));im=ax.imshow(q,cmap='RdYlGn',vmin=-2,vmax=2,aspect='auto');ax.set(xticks=[0,1,2],xticklabels=['Trả lời','Hỏi rõ','Từ chối'],yticks=range(8),ylabel='Trạng thái mã hóa s',title='Q-table sau 10.000 episode')
for(i,j),v in np.ndenumerate(q):ax.text(j,i,f'{v:.2f}',ha='center',va='center')
fig.colorbar(im,ax=ax);fig.tight_layout();fig.savefig(d/'qtable.png',dpi=180);plt.close(fig)
print('Generated diagrams and plots')
