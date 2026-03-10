# 爬取https://quotes.toscrape.com/网站一页内容
# 1.调用向网站发送申请功能requests
import requests
# 2.用get功能发送申请，用response接收返回内容
response=requests.get("https://quotes.toscrape.com/")
# 3.验证申请是否通过.status_code,返回200说明通过
print(response.status_code)
# 4.打印获得的返回内容,打印成文本，所以添加.text
# print(response.text)
# 5.获取的是原始文本html（一堆标签），用beautifulsoup功能对文本进行整理，方便快速获得内容
from bs4 import BeautifulSoup
# 6.用soup接收整理后的文本，内部输入整理文本和功能，
soup=BeautifulSoup(response.text,"html.parser")# BeautifulSoup()内的文本要输入变量，而不是字符串
# 引入时间模块，规定休眠时间，避免爬的过快
import time
# 7.提取所有名言块
all_quote=soup.select('.quote')
print("我的名言数量是：",len(all_quote))
# 8.for循环从all_quote遍历所有quote
for quote in all_quote:
    author=quote.select_one('.author').get_text()# 8.提取作者，简介，内容,并用get_text方法转化为文本，单个元素用select_one
    tags=[tag.get_text() for tag in quote.select('.tag')]# 多个元素使用for循环提取，最后转化文本，包装成列表，且使用select
    text=quote.select_one('.text').get_text()
    print(author)
    print(tags)
    print(text)
    time.sleep(1)# 设置每秒爬一次
