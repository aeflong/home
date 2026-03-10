# my first web spider

##项目简介
爬取quotes.toscrape.com的名言，提取文本，作者，标签

##文件说明
my-first-spider.py:主爬虫脚本
readme.md:项目说明

##如何运行
安装:pip install requests beautifulsoup4
运行:my-first-spider.py

##脚本思路
1.调取requests，BeautifulSoup模块
2.向网站发送申请response=request.get
3.判断申请是否通过response.status_code，返回200说明申请通过
4.此时得到的是html文本，需要用BeatuifulSoup整理BeautifulSoup(response.text,""html.parser)# 第一个参数是文本
5.提取所有名言模块soup.select('.quote')# 提取所有用select()
6.for循环遍历将所有all_quote全部遍历，挨个提取元素
7.提取单元素test，author转文本用select_one().get_text，提取多元素转文本用for循环遍历挨个取出形成列表，再转文本[tag.get_text() for tag in quote.select('.tag')]
8.打印
9.调用time，设置time.sleep(1)，减慢爬取速度
