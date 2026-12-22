# usage: python3 tools/hp_build.py <outdir> <staging|prod>
import sys,os,shutil
out,mode=sys.argv[1],sys.argv[2]
S=os.path.join(os.path.dirname(__file__),'hp_src')
r=lambda n:open(os.path.join(S,n),encoding='utf-8').read()
BASE='https://movliberty.co.jp/'
PAGES=[('', 'top.body.html','Liberty株式会社｜店舗集客を数字で管理する｜無料商圏診断','Liberty株式会社は、店舗の集客を数字で管理する会社です。商圏の人数から届ける相手を決め、施策する店と比べる店の売上・客数の差で効果を確かめます。1店舗あたり月6万円から。無料の商圏診断を受け付けています。'),
 ('company/','company.body.html','会社概要｜Liberty株式会社','Liberty株式会社の会社概要、理念、代表メッセージです。店舗集客の設計と効果検証を行っています。'),
 ('cases/','cases.body.html','事例・取引先｜Liberty株式会社','Liberty株式会社が実際の案件で出した数字と、そこから変えたことを掲載しています。'),
 ('news/','news.body.html','お知らせ｜Liberty株式会社','Liberty株式会社からのお知らせです。'),
 ('recruit/','recruit.body.html','採用情報｜Liberty株式会社','Liberty株式会社の採用情報です。'),
 ('contact/','contact.body.html','お問い合わせ｜Liberty株式会社','Liberty株式会社へのお問い合わせフォームです。サービス、協業、取材、採用のご連絡を受け付けています。')]
head,header,footer,tc,tt=r('head.html'),r('header.html'),r('footer.html'),r('tail_common.html'),r('tail_top.html')
for path,bodyf,title,desc in PAGES:
    R='' if path=='' else '../'
    if mode=='prod':
        robots=f'<link rel="canonical" href="{BASE}{path}">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="Liberty株式会社">\n<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n<meta property="og:url" content="{BASE}{path}">\n'
    else: robots='<meta name="robots" content="noindex,nofollow">\n'
    h=head.replace('{{TITLE}}',title).replace('{{DESC}}',desc).replace('{{ROBOTS}}\n',robots).replace('{{ROBOTS}}',robots)
    tail=(tt if path=='' else '\n</div>\n')+tc
    df=bodyf.replace('.body.html','.draft.body.html')
    if mode=='staging' and os.path.exists(os.path.join(S,df)): bodyf=df
    page=(h+header+r(bodyf)+footer+tail).replace('{{R}}',R)
    assert '{{' not in page,(path,page[page.find('{{'):page.find('{{')+40])
    d=os.path.join(out,path); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(page)
for a in ('logo.png','ceo.jpg'): shutil.copy(os.path.join(S,a),os.path.join(out,a))
if mode=='prod':
    open(os.path.join(out,'CNAME'),'w').write('movliberty.co.jp\n'); open(os.path.join(out,'.nojekyll'),'w').write('')
    open(os.path.join(out,'robots.txt'),'w').write('User-agent: *\nAllow: /\nSitemap: '+BASE+'sitemap.xml\n')
    open(os.path.join(out,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{p[0]}</loc></url>' for p in PAGES)+'</urlset>\n')
print('built',mode,len(PAGES))
