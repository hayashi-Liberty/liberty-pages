# one-off: split current hp/index.html into partials
import re,io
h=open('hp/index.html',encoding='utf-8').read()
S='tools/hp_src/'
w=lambda n,t:open(S+n,'w',encoding='utf-8').write(t)
hd_end=h.find('<header'); f0=h.find('<footer'); f1=h.find('</footer>')+9
head=h[:hd_end]; header=h[hd_end:h.find('</header>')+9]; body=h[h.find('</header>')+9:f0]; footer=h[f0:f1]; tail=h[f1:]
# head: templating
t0=head.find('<title>'); t1=head.find('</title>')+8
head=head[:t0]+'<title>{{TITLE}}</title>'+head[t1:]
head=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="{{DESC}}">',head,1)
head=head.replace('<meta name="robots" content="noindex,nofollow">','{{ROBOTS}}')
assert '{{ROBOTS}}' in head and '{{DESC}}' in head
# header links
header=header.replace('<img src="logo.png" alt="Liberty" style="height: 34px; width: auto; display: block; margin-top: 8px">','<a href="{{R}}./" style="display: block"><img src="{{R}}logo.png" alt="Liberty株式会社" style="height: 34px; width: auto; display: block; margin-top: 8px"></a>')
header=header.replace('href="mailto:liberty0221@movliberty.com"','href="{{R}}contact/"')
header=re.sub(r'href="#(\w+)"',r'href="{{R}}#\1"',header)
header=header.replace('href="{{R}}#company"','href="{{R}}company/"')
assert header.count('{{R}}')>=9
# footer
lnk=lambda href,t:f'<a href="{href}" style="color: #1C2353; text-decoration: none; font-size: 14px; line-height: 2.2">{t}</a>'
col=lambda *a:'<div style="display: flex; flex-direction: column">'+''.join(a)+'</div>'
n0=footer.find('<nav'); n1=footer.find('</nav>')+6
nav='<nav aria-label="フッターメニュー" style="flex: 2 1 420px; min-width: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 0 24px">\n'+col(lnk('{{R}}#problem','課題'),lnk('{{R}}#method','やり方'),lnk('{{R}}#price','料金'),lnk('{{R}}#faq','よくある質問'))+'\n'+col(lnk('{{R}}company/','会社概要'),lnk('{{R}}cases/','事例・取引先'),lnk('{{R}}news/','お知らせ'),lnk('{{R}}recruit/','採用情報'))+'\n'+col(lnk('{{R}}#form','無料商圏診断'),lnk('{{R}}contact/','お問い合わせ'),lnk('{{R}}#privacy','プライバシーポリシー'))+'\n</nav>'
footer=footer[:n0]+nav+footer[n1:]
footer=footer.replace('src="logo.png"','src="{{R}}logo.png"')
w('head.html',head); w('header.html',header); w('footer.html',footer)
# tail: split tab/form script (top only) from bracket script (all pages)
i=tail.find('<script>{const O=')
w('tail_top.html',tail[:i]); w('tail_common.html',tail[i:])
# sections
def sec(i,src):
    a=src.find('<section id="%s"'%i); b=src.find('</section>',a)+10; return a,b
a,b=sec('company',body); comp=body[a:b]
ca,cb=sec('case',body); case=body[ca:cb]
pa,pb=sec('cta',body); cta=body[pa:pb]
w('_company_full.html',comp); w('_case.html',case); w('_cta.html',cta)
# compact company block for top
hend=comp.find('</h2>')+5
compact=comp[:hend]+'''
<div style="max-width: 860px; margin: 0 auto; display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 24px 36px">
<img src="ceo.jpg" alt="代表取締役社長 林 秀永" width="480" height="600" style="width: min(200px, 56%); height: auto; border-radius: 12px; display: block">
<div style="flex: 1 1 300px; min-width: 0">
<p style="margin: 0; font-size: clamp(21px, 2.6vw, 28px); font-weight: 900; letter-spacing: 0.06em; line-height: 1.6; color: #1C2353">意味の<wbr>見えない<wbr>集客を、<br>数字で<wbr>終わらせる。</p>
<p style="margin: 12px 0 0; font-size: 15px; font-weight: 700; line-height: 1.9; color: #1C2353">Liberty株式会社　<span class="nw">代表取締役社長　林 秀永</span></p>
<p style="margin: 6px 0 0; font-size: 14px; color: #1C2353">2021年設立／<wbr>神奈川県横浜市／<wbr>店舗集客の<wbr>設計と<wbr>効果検証</p>
<div style="display: flex; flex-wrap: wrap; gap: 10px; margin: 18px 0 0"><a href="company/" class="btn" style="display: inline-flex; align-items: center; justify-content: center; min-height: 48px; padding: 10px 26px; border-radius: 40px; background: #1B3676; color: #ffffff; text-decoration: none; font-size: 15px; font-weight: 900; letter-spacing: 0.06em">会社概要を<wbr>見る</a><a href="company/#message" style="display: inline-flex; align-items: center; justify-content: center; min-height: 48px; padding: 10px 26px; border-radius: 40px; border: 2px solid #1B3676; background: #ffffff; color: #1B3676; text-decoration: none; font-size: 15px; font-weight: 900; letter-spacing: 0.06em">代表メッセージを<wbr>読む</a></div>
</div>
</div>
</div>
</section>'''
top=body[:a]+compact+body[b:]
w('top.body.html',top)
print(len(head),len(header),len(footer),len(top),len(comp),len(case),len(cta))
