from pathlib import Path
from html import escape
import os, shutil

ROOT=Path(__file__).resolve().parent.parent
phone='+7 (495) 095-95-99'
products=[('ballon-2-l','Баллон 2 л','Компактный формат для задач пищевого производства и профессиональной кухни.'),('ballon-3-5-l','Баллон 3,5 л','Формат для кафе, кондитерской или другой профессиональной кухни.'),('ballon-5-l','Баллон 5 л','Вариант для регулярных задач пищевого производства.'),('ballon-10-l','Баллон 10 л','Увеличенный объём для предприятий с более высоким расходом.'),('nasadka','Насадка на баллон','Совместимость насадки и оборудования уточняйте перед заказом.'),('podstavka','Подставка для баллона','Аксессуар для устойчивого размещения совместимого баллона.')]
articles=[('primenenie','Где применяется пищевая закись азота','Пищевая добавка E942 применяется в пищевой промышленности как газ-пропеллент и упаковочный газ. В профессиональной кухне её используют с совместимым оборудованием для приготовления отдельных продуктов. Для каждой задачи необходимо выбирать газ и оборудование с подходящей маркировкой и документацией.'),('bezopasnost','Безопасное обращение с баллонами','Храните и используйте баллоны в соответствии с маркировкой и инструкциями поставщика и производителя оборудования. Защищайте их от нагрева и повреждений, надёжно закрепляйте и не пытайтесь самостоятельно ремонтировать. Закись азота не предназначена для вдыхания: это опасно для здоровья.'),('kak-vybrat','Как выбрать баллон для кухни','При выборе учитывайте рабочие задачи, расход газа, место для безопасного хранения и совместимость оборудования. Документы на продукт, условия поставки и доступные объёмы уточняйте у поставщика перед заказом.'),('obmen','Обмен и возврат тары','Возможность обмена или возврата тары, требования к состоянию баллона и все условия необходимо согласовать с поставщиком до оформления заказа. Не занимайтесь самостоятельной перезаправкой: обращайтесь к уполномоченным специалистам.')]

def build(preview):
 base=ROOT/('test' if preview else '.')
 def url(current,target):
  target=base/target
  return os.path.relpath(target, current.parent).replace(os.sep,'/')+('/' if target.is_dir() else '')
 def link(cur,target,label,cls=''): return f'<a {("class="+chr(34)+cls+chr(34)) if cls else ""} href="{url(cur,target)}">{label}</a>'
 def asset(cur,name): return os.path.relpath(ROOT/"assets"/name,cur.parent).replace(os.sep,"/")
 def product_visual(cur, slug, name, big=False):
  image = "product-nozzle.jpg" if slug == "nasadka" else "product-stand.jpg" if slug == "podstavka" else "product-cylinder.jpg"
  tag = {"ballon-2-l":"2 Л", "ballon-3-5-l":"3,5 Л", "ballon-5-l":"5 Л", "ballon-10-l":"10 Л", "nasadka":"НАСАДКА", "podstavka":"ПОДСТАВКА"}[slug]
  return f'<div class="product-visual{" big" if big else ""}"><img src="{asset(cur,image)}" alt="Иллюстрация: {escape(name, quote=True)}" loading="lazy"><span class="product-badge">{tag} ↗</span><span class="product-note">ИЗОБРАЖЕНИЕ УСЛОВНОЕ</span></div>'
 pages={
 'index.html':('Пищевая закись азота E942 в баллонах — купить в Москве','home'),
 'catalog/index.html':('Каталог','catalog'),
 'delivery/index.html':('Доставка','delivery'),
 'reviews/index.html':('Отзывы','reviews'),
 'articles/index.html':('Статьи','articles'),
 }
 for slug,name,desc in products: pages[f'catalog/{slug}/index.html']=(name,'product')
 for slug,name,desc in articles: pages[f'articles/{slug}/index.html']=(name,'article')
 # create dirs first so URL generation can detect directory links
 for path in pages: (base/path).parent.mkdir(parents=True,exist_ok=True)
 def product_cards(cur):
  return ''.join(f'<article class="card product">{product_visual(cur,s,n)}<div><span class="eyebrow">E942 · ПИЩЕВОЕ ПРИМЕНЕНИЕ</span><h3>{escape(n)}</h3><p>{escape(d)}</p>{link(cur,"catalog/"+s+"/", "Подробнее →", "text-link")}</div></article>' for s,n,d in products)
 def article_cards(cur):
  return ''.join(f'<article class="card article"><span class="eyebrow">ПОЛЕЗНО ЗНАТЬ</span><h3>{escape(n)}</h3><p>{escape(d[:140])}…</p>{link(cur,"articles/"+s+"/","Читать статью →","text-link")}</article>' for s,n,d in articles)
 for path,(title,kind) in pages.items():
  cur=base/path
  nav=''.join(link(cur,p,n) for p,n in [('catalog/','Каталог'),('reviews/','Отзывы'),('delivery/','Доставка'),('articles/','Статьи')])
  hero='''<section class="hero"><div class="hero-inner"><span class="hero-tag">МОСКВА &nbsp;↗&nbsp; ПИЩЕВОЙ ГАЗ E942</span><h1>Пищевая закись азота в Москве <em>с доставкой 24/7</em></h1><ul class="hero-list"><li>Пищевая добавка E942 для кухни и производства</li><li>Баллоны 2, 3,5, 5 и 10 литров</li><li>Обмен, выкуп и аренда баллонов</li></ul><div class="actions">'''+link(cur,'catalog/','Смотреть каталог ↗','button')+'''<a class="button outline" href="tel:+74950959599">Позвонить</a></div><div class="hero-foot">ПИЩЕВОЕ ПРИМЕНЕНИЕ <span>✳</span> E942 <span>✳</span> МОСКВА</div></div><div class="hero-stamp" aria-hidden="true">GOOD<br>FOOD<br>GAS ✳</div></section><div class="ticker" aria-hidden="true"><span>АЗОТ МОСКВА ✳ ПИЩЕВОЙ ГАЗ ✳ КАТАЛОГ ✳ АЗОТ МОСКВА ✳ ПИЩЕВОЙ ГАЗ ✳ КАТАЛОГ ✳</span></div><section class="benefits"><div><b>01</b><strong>Пищевой газ E942</strong><span>Назначение и документы уточняйте при заказе</span></div><div><b>02</b><strong>Разные объёмы</strong><span>Баллоны для разных производственных задач</span></div><div><b>03</b><strong>Москва</strong><span>Условия доставки согласуем по телефону</span></div></section><section class="section"><div class="heading"><div><span class="eyebrow">ВЫБИРАЙ СВОЙ ФОРМАТ</span><h2>Всё по делу<span class="heading-star">✳</span></h2></div>'''+link(cur,'catalog/','Весь каталог ↗','text-link')+'''</div><div class="grid">'''+product_cards(cur)+'''</div></section><section class="band"><span class="eyebrow light">АЗОТ МОСКВА</span><h2>Создавай вкус.<br>Мы — про газ.</h2><p>Работаете с десертами, напитками или производством продуктов? Обсудим совместимость оборудования и подберём подходящий вариант.</p><a class="button" href="tel:+74950959599">Обсудить заказ ↗</a></section><section class="section"><div class="heading"><div><span class="eyebrow">ЖУРНАЛ</span><h2>Разберёмся?</h2></div>'''+link(cur,'articles/','Все статьи ↗','text-link')+'''</div><div class="grid articles">'''+article_cards(cur)+'''</div></section>'''
  intro=f'<section class="page-intro"><span class="eyebrow">АЗОТ МОСКВА / МОСКВА</span><h1>{escape(title)}</h1></section>'
  if kind=='home': content=hero
  elif kind=='catalog': content=intro+'<section class="section"><p class="lead">Пищевая закись азота в баллонах и аксессуары. Наличие, характеристики, документы и стоимость уточняйте по телефону.</p><div class="grid">'+product_cards(cur)+'</div></section>'
  elif kind=='delivery': content=intro+'''<section class="section prose"><h2>Доставка по Москве</h2><p>Поможем согласовать доставку пищевой закиси азота в баллонах и аксессуаров. Укажите адрес, нужный объём и способ связи при обращении.</p><h2>Как оформить заказ</h2><ol><li>Выберите товары в каталоге.</li><li>Позвоните и уточните наличие и совместимость.</li><li>Согласуйте адрес, сроки, стоимость доставки и оплату с менеджером.</li></ol><p>Районы обслуживания и условия доставки за пределы Москвы уточняйте отдельно. Сроки и стоимость не являются подтверждёнными до согласования заказа.</p><a class="button" href="tel:+74950959599">Позвонить</a></section>'''
  elif kind=='reviews': content=intro+'''<section class="section prose"><h2>Отзывы наших клиентов</h2><p>Здесь появятся отзывы после их получения и проверки. Мы не публикуем вымышленные отзывы.</p><p>Хотите поделиться опытом? Свяжитесь с нами по телефону.</p><a class="button" href="tel:+74950959599">Связаться</a></section>'''
  elif kind=='articles': content=intro+'<section class="section"><p class="lead">Материалы о пищевой закиси азота, баллонах и безопасном обращении с оборудованием.</p><div class="grid articles">'+article_cards(cur)+'</div></section>'
  elif kind=='product':
   slug=path.split('/')[1];_,name,desc=next(x for x in products if x[0]==slug)
   content=intro+f'''<section class="section detail">{product_visual(cur,slug,name,True)}<div><span class="eyebrow">КАТАЛОГ / ПИЩЕВОЕ ПРИМЕНЕНИЕ</span><h2>{escape(name)}</h2><p>{escape(desc)}</p><p>Наличие, стоимость, характеристики, совместимость и документы уточняйте при обращении. Изображение товара условное.</p><a class="button" href="tel:+74950959599">Уточнить по телефону ↗</a></div></section>'''
  else:
   slug=path.split('/')[1];_,name,desc=next(x for x in articles if x[0]==slug)
   content=intro+f'<section class="section prose"><p class="lead">{escape(desc)}</p><h2>Что важно учитывать</h2><p>Применяйте продукцию только по назначению и следуйте инструкциям производителя. Характеристики, совместимость и документы уточняйте перед покупкой.</p>'+link(cur,'articles/','← Все статьи','text-link')+'</section>'
  robots='<meta name="robots" content="noindex,nofollow">' if preview else ''
  description = ('Пищевая закись азота E942 в баллонах 2, 3,5, 5 и 10 л для сифонов, кондитерских и HoReCa. Доставка по Москве и МО 24/7, обмен и выкуп баллонов — Азот Москва.' if kind == 'home' else f'{title} — пищевая закись азота E942, баллоны газа и аксессуары для профессиональной кухни. Подробности в Азот Москва.')
  html=f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)} — Азот Москва</title><meta name="description" content="{escape(description, quote=True)}">{robots}<link rel="stylesheet" href="{asset(cur,'style.css')}?v=3"><script src="{asset(cur,'gate.js')}"></script></head><body><header class="header"><div class="head-inner">{link(cur,'index.html','<span>АЗОТ</span> МОСКВА','logo')}<nav aria-label="Основная навигация">{nav}</nav><a class="phone" href="tel:+74950959599">{phone}</a></div></header><main>{content}</main><footer><div class="footer-inner"><div><div class="logo"><span>АЗОТ</span> МОСКВА</div><p>Пищевая закись азота для профессиональной кухни.</p></div><div><strong>Разделы</strong><nav>{nav}</nav></div><div><strong>Контакты</strong><p><a href="tel:+74950959599">{phone}</a><br>Москва, Мещанская ул., 18</p><p>Контакты и адрес требуют подтверждения заказчика.</p></div></div><div class="footnote">Продукция предназначена для пищевого применения. Вдыхание закиси азота опасно для здоровья. Изображения носят иллюстративный характер.</div></footer></body></html>'''
  cur.write_text(html,encoding='utf-8')
build(False);build(True)
