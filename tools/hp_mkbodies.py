import re
S='tools/hp_src/'
r=lambda n:open(S+n,encoding='utf-8').read()
w=lambda n,t:open(S+n,'w',encoding='utf-8').write(t)
fix=lambda s: re.sub(r'href="#(\w+)"',r'href="{{R}}#\1"',s).replace('src="ceo.jpg"','src="{{R}}ceo.jpg"').replace('src="logo.png"','src="{{R}}logo.png"')
H1='<h1 style="margin: 0 0 10px; font-size: clamp(26px, 6vw, 38px); font-weight: 900; letter-spacing: 0.1em; line-height: 1.5; text-align: center; color: #1C2353">%s</h1>'
LEAD='<p style="margin: 0 auto 36px; max-width: 760px; font-size: 16px; line-height: 1.9; text-align: center; color: #1C2353">%s</p>'
H2='<h2 id="%s" style="margin: 48px 0 18px; padding: 0 0 10px; border-bottom: 3px solid #6EBFCB; font-size: clamp(20px, 4.6vw, 26px); font-weight: 900; letter-spacing: 0.08em; color: #1C2353; scroll-margin-top: 110px">%s</h2>'
open_=lambda mw=1000:'<section style="background: #ffffff"><div class="sp-tight" style="max-width: %dpx; margin: 0 auto; padding: 56px 32px 56px">'%mw
close='</div></section>'
cta=fix(r('_cta.html')).replace('<section id="cta"','<section')
# company
c=r('_company_full.html')
parts=c.split('<div class="pane" data-pane="')
panes={}
for p in parts[1:]:
    k=p[:p.find('"')]; body=p[p.find('>')+1:]
    panes[k]=body
panes['msg']=panes['msg'].rstrip()
assert panes['msg'].endswith('</div>\n</section>'); panes['msg']=panes['msg'][:-len('</div>\n</section>')]
for k in panes:
    s=panes[k].rstrip(); assert s.endswith('</div>'),k; panes[k]=s[:-6]
panes['msg']=panes['msg'].replace('<details','<details open',1)
w('company.body.html',open_()+H1%'会社概要'+LEAD%'店舗の<wbr>集客を、<wbr>数字で<wbr>管理する<wbr>会社です。'+(H2%('info','会社情報')).replace('margin: 48px','margin: 0')+fix(panes['info'])+H2%('mvv','理念')+fix(panes['mvv'])+H2%('message','代表メッセージ')+fix(panes['msg'])+close+cta)
# cases
case=fix(r('_case.html')).replace('<section id="case"','<section')
w('cases.body.html',open_()+H1%'事例・取引先'+LEAD%'実際の<wbr>案件で<wbr>出た<wbr>数字と、<wbr>そこから<wbr>変えた<wbr>ことを<wbr>載せています。'+close+case+open_()+(H2%('clients','取引先')).replace('margin: 48px','margin: 0')+'<p style="margin: 0; font-size: 16px; line-height: 1.9; color: #1C2353">掲載の<wbr>許可を<wbr>いただいた<wbr>企業から、<wbr>順に<wbr>掲載します。</p>'+close)
# news
item=lambda d,t:f'<li style="display: flex; flex-wrap: wrap; gap: 4px 24px; padding: 18px 0; border-top: 1px solid #e3e6ee"><time style="flex: 0 0 120px; font-size: 15px; font-weight: 900; color: #1B3676">{d}</time><span style="flex: 1 1 280px; font-size: 16px; line-height: 1.8; color: #1C2353">{t}</span></li>'
w('news.body.html',open_(860)+H1%'お知らせ'+'<ul style="list-style: none; margin: 28px 0 0; padding: 0; border-bottom: 1px solid #e3e6ee">'+item('2026年12月','ホームページを<wbr>リニューアル<wbr>しました。')+'</ul>'+close+cta)
# recruit
btn='<a href="{{R}}contact/" class="btn" style="display: inline-flex; align-items: center; justify-content: center; min-height: 54px; padding: 12px 34px; border-radius: 40px; background: #DE4F5A; color: #ffffff; text-decoration: none; font-size: 16px; font-weight: 900; letter-spacing: 0.08em">お問い合わせ<wbr>フォームへ</a>'
w('recruit.body.html',open_(860)+H1%'採用情報'+LEAD%'募集の<wbr>内容は、<wbr>現在<wbr>準備中です。'+'<p style="margin: 0 0 28px; font-size: 16px; line-height: 1.9; text-align: center; color: #1C2353">ご興味の<wbr>ある方は、<wbr>お問い合わせ<wbr>フォームで<wbr>「採用について」を<wbr>選んで<wbr>ご連絡ください。<br>会社の<wbr>考え方は<a href="{{R}}company/#mvv">理念</a>に<wbr>まとめています。</p><p style="margin: 0; text-align: center">'+btn+'</p>'+close)
# contact
inp='width: 100%; box-sizing: border-box; min-height: 52px; padding: 12px 16px; border: 1px solid transparent; border-radius: 4px; font-size: 16px; font-family: inherit; background: #F0F1F3'
req='<span style="background: #DE4F5A; color: #ffffff; font-size: 12px; font-weight: 900; padding: 3px 12px; border-radius: 20px; white-space: nowrap; flex: 0 0 auto; letter-spacing: 0.1em">必須</span>'
lab=lambda t,f,r_=True:f'<label style="display: flex; flex-direction: column; gap: 8px; min-width: 0; font-size: 16px; font-weight: 900; letter-spacing: 0.06em; color: #1C2353"><span style="display: flex; align-items: center; gap: 10px">{req if r_ else ""}{t}</span>{f}</label>'
form=('<form id="cform" style="display: flex; flex-direction: column; gap: 18px; max-width: 640px; margin: 0 auto">'
 +lab('ご用件',f'<select id="c-kind" required style="{inp}"><option value="">選んでください</option><option>サービスについて</option><option>協業・提携について</option><option>取材について</option><option>採用について</option><option>その他</option></select>')
 +lab('会社名',f'<input id="c-company" type="text" autocomplete="organization" placeholder="個人の方は空欄で構いません" style="{inp}">',False)
 +lab('お名前',f'<input id="c-name" type="text" required autocomplete="name" placeholder="例）山田 太郎" style="{inp}">')
 +lab('メールアドレス',f'<input id="c-mail" type="email" required autocomplete="email" placeholder="例）your@example.com" style="{inp}">')
 +lab('お問い合わせ内容',f'<textarea id="c-body" required rows="6" style="{inp}; min-height: 160px; line-height: 1.7; resize: vertical"></textarea>')
 +'<p style="margin: 0; font-size: 14px; color: #1C2353">当社の<a href="{{R}}#privacy" style="color: #3AA6B5">プライバシーポリシー</a>に同意の上、送信してください。</p>'
 +f'<label style="display: flex; align-items: center; gap: 12px; font-size: 16px; font-weight: 900; color: #1C2353"><input id="c-agree" type="checkbox" required style="width: 22px; height: 22px; flex: 0 0 auto">{req}プライバシーポリシーに同意する</label>'
 +'<button type="submit" class="submit" style="font-family: inherit; min-height: 60px; border-radius: 40px; border: 2px solid #3AA6B5; background: #ffffff; color: #3AA6B5; font-size: 18px; font-weight: 900; letter-spacing: 0.2em; cursor: pointer">送信する</button></form>')
js='''<script>{const f=document.getElementById('cform'),btn=f.querySelector('button');const U='https://docs.google.com/forms/d/e/1FAIpQLSeRAd4AHdhjVwyLBp2RmPOvW74Ej8clQj0B7xV_LPP2mm0BKg/formResponse';const M={'c-kind':'1288393513','c-company':'1847142784','c-name':'1915713965','c-mail':'105527858','c-body':'1333973006'};
const k=new URLSearchParams(location.search).get('kind');if(k==='recruit')document.getElementById('c-kind').value='採用について';
f.addEventListener('submit',e=>{e.preventDefault();const b=new URLSearchParams();for(const i in M)b.append('entry.'+M[i],document.getElementById(i).value.trim());const lab=btn.textContent;btn.disabled=true;btn.textContent='送信中…';
fetch(U,{method:'POST',mode:'no-cors',body:b}).then(()=>{const s=document.createElement('div');s.style.cssText='padding:24px 8px;text-align:center;color:#1C2353';s.innerHTML='<p style="margin:0;font-size:20px;font-weight:900">お問い合わせありがとうございます</p><p style="margin:12px 0 0;font-size:15px;line-height:1.9">内容を確認のうえ、担当よりメールでご連絡します。</p>';f.replaceWith(s)}).catch(()=>{btn.disabled=false;btn.textContent=lab;let w=document.getElementById('c-err');if(!w){w=document.createElement('p');w.id='c-err';w.style.cssText='margin:0;color:#B3261E;font-size:14px;font-weight:700';btn.after(w)}w.textContent='送信できませんでした。通信環境をご確認のうえ、もう一度お試しください。'})})}</script>'''
w('contact.body.html',open_(860)+H1%'お問い合わせ'+LEAD%'無料の<wbr>商圏診断は<a href="{{R}}#form">こちらの<wbr>フォーム</a>から<wbr>お申し込み<wbr>ください。<wbr>それ以外の<wbr>ご連絡は、<wbr>下の<wbr>フォームで<wbr>受け付けています。'+form+close+js)
print('ok')
