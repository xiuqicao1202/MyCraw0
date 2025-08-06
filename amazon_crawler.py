#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
亚马逊产品爬虫
爬取空调和空气净化器产品信息
"""

import os
import time
import json
import requests
from urllib.parse import urljoin, urlparse
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from fake_useragent import UserAgent
import pandas as pd
from PIL import Image
import io
from tqdm import tqdm
import re
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('crawler.log'),
        logging.StreamHandler()
    ]
)

class AmazonCrawler:
    def __init__(self):
        self.base_url = "https://www.amazon.com"
        self.session = requests.Session()
        self.ua = UserAgent()
        self.driver = None
        self.products = []
        
        # 创建目录
        self.create_directories()
        
        # 设置请求头
        self.session.headers.update({
            'User-Agent': self.ua.random,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        })
    
    def create_directories(self):
        """创建必要的目录"""
        directories = ['data', 'images', 'logs']
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
    
    def setup_driver(self):
        """设置Selenium WebDriver"""
        chrome_options = Options()
        chrome_options.add_argument('--headless')  # 无头模式
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--disable-dev-shm-usage')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--window-size=1920,1080')
        chrome_options.add_argument(f'--user-agent={self.ua.random}')
        
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)
        self.driver.implicitly_wait(10)
    
    def search_products(self, keyword, max_pages=10):
        """搜索产品"""
        logging.info(f"开始搜索: {keyword}")
        
        for page in range(1, max_pages + 1):
            try:
                if page == 1:
                    url = f"{self.base_url}/s?k={keyword.replace(' ', '+')}"
                else:
                    url = f"{self.base_url}/s?k={keyword.replace(' ', '+')}&page={page}"
                
                logging.info(f"爬取第 {page} 页: {url}")
                
                # 使用Selenium获取页面
                self.driver.get(url)
                time.sleep(3)  # 等待页面加载
                
                # 等待产品列表加载
                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "[data-component-type='s-search-result']"))
                )
                
                # 解析产品列表
                self.parse_product_list()
                
                # 检查是否有下一页
                if not self.has_next_page():
                    logging.info(f"已到达最后一页，共 {page} 页")
                    break
                    
            except Exception as e:
                logging.error(f"爬取第 {page} 页时出错: {str(e)}")
                continue
    
    def parse_product_list(self):
        """解析产品列表页面"""
        try:
            # 获取所有产品卡片
            product_cards = self.driver.find_elements(By.CSS_SELECTOR, "[data-component-type='s-search-result']")
            
            for card in product_cards:
                try:
                    product_info = self.extract_product_info(card)
                    if product_info:
                        self.products.append(product_info)
                        logging.info(f"提取产品: {product_info.get('title', 'Unknown')[:50]}...")
                except Exception as e:
                    logging.error(f"提取产品信息时出错: {str(e)}")
                    continue
                    
        except Exception as e:
            logging.error(f"解析产品列表时出错: {str(e)}")
    
    def extract_product_info(self, card):
        """从产品卡片中提取信息"""
        try:
            # 产品标题
            title_elem = card.find_element(By.CSS_SELECTOR, "h2 a span")
            title = title_elem.text if title_elem else ""
            
            # 产品链接
            link_elem = card.find_element(By.CSS_SELECTOR, "h2 a")
            product_url = link_elem.get_attribute("href") if link_elem else ""
            
            # 价格
            try:
                price_elem = card.find_element(By.CSS_SELECTOR, ".a-price-whole")
                price = price_elem.text if price_elem else ""
            except:
                price = ""
            
            # 评分
            try:
                rating_elem = card.find_element(By.CSS_SELECTOR, ".a-icon-alt")
                rating = rating_elem.get_attribute("innerHTML") if rating_elem else ""
            except:
                rating = ""
            
            # 评论数
            try:
                reviews_elem = card.find_element(By.CSS_SELECTOR, ".a-size-base")
                reviews = reviews_elem.text if reviews_elem else ""
            except:
                reviews = ""
            
            # 图片URL
            try:
                img_elem = card.find_element(By.CSS_SELECTOR, "img.s-image")
                img_url = img_elem.get_attribute("src") if img_elem else ""
            except:
                img_url = ""
            
            return {
                'title': title,
                'url': product_url,
                'price': price,
                'rating': rating,
                'reviews': reviews,
                'image_url': img_url,
                'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
            }
            
        except Exception as e:
            logging.error(f"提取产品信息时出错: {str(e)}")
            return None
    
    def get_product_details(self, product_url):
        """获取产品详细信息"""
        try:
            self.driver.get(product_url)
            time.sleep(3)
            
            # 等待页面加载
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "productTitle"))
            )
            
            details = {}
            
            # 产品标题
            try:
                title_elem = self.driver.find_element(By.ID, "productTitle")
                details['title'] = title_elem.text.strip()
            except:
                details['title'] = ""
            
            # 品牌
            try:
                brand_elem = self.driver.find_element(By.ID, "bylineInfo")
                details['brand'] = brand_elem.text.strip()
            except:
                details['brand'] = ""
            
            # 价格
            try:
                price_elem = self.driver.find_element(By.CSS_SELECTOR, ".a-price-whole")
                details['price'] = price_elem.text.strip()
            except:
                details['price'] = ""
            
            # 产品信息表格
            try:
                info_table = self.driver.find_element(By.ID, "productDetails_detailBullets_sections1")
                rows = info_table.find_elements(By.TAG_NAME, "tr")
                
                for row in rows:
                    try:
                        cells = row.find_elements(By.TAG_NAME, "td")
                        if len(cells) >= 2:
                            key = cells[0].text.strip()
                            value = cells[1].text.strip()
                            details[key] = value
                    except:
                        continue
            except:
                pass
            
            # 技术规格
            try:
                tech_specs = self.driver.find_element(By.ID, "productDetails_techSpec_section_1")
                rows = tech_specs.find_elements(By.TAG_NAME, "tr")
                
                for row in rows:
                    try:
                        cells = row.find_elements(By.TAG_NAME, "td")
                        if len(cells) >= 2:
                            key = cells[0].text.strip()
                            value = cells[1].text.strip()
                            details[key] = value
                    except:
                        continue
            except:
                pass
            
            # 图片
            details['images'] = self.get_product_images()
            
            return details
            
        except Exception as e:
            logging.error(f"获取产品详情时出错: {str(e)}")
            return {}
    
    def get_product_images(self):
        """获取产品图片"""
        images = []
        try:
            # 查找图片缩略图
            thumbnails = self.driver.find_elements(By.CSS_SELECTOR, "#altImages .imageThumbnail")
            
            for i, thumb in enumerate(thumbnails[:3]):  # 只取前3张
                try:
                    # 点击缩略图
                    thumb.click()
                    time.sleep(1)
                    
                    # 获取大图URL
                    img_elem = self.driver.find_element(By.CSS_SELECTOR, "#landingImage")
                    img_url = img_elem.get_attribute("src")
                    
                    if img_url:
                        images.append(img_url)
                        
                except Exception as e:
                    logging.error(f"获取第 {i+1} 张图片时出错: {str(e)}")
                    continue
                    
        except Exception as e:
            logging.error(f"获取产品图片时出错: {str(e)}")
        
        return images
    
    def download_image(self, img_url, product_id, index):
        """下载图片"""
        try:
            response = self.session.get(img_url, timeout=10)
            response.raise_for_status()
            
            # 保存图片
            img_path = f"images/{product_id}_img_{index}.jpg"
            with open(img_path, 'wb') as f:
                f.write(response.content)
            
            return img_path
            
        except Exception as e:
            logging.error(f"下载图片失败 {img_url}: {str(e)}")
            return None
    
    def has_next_page(self):
        """检查是否有下一页"""
        try:
            next_button = self.driver.find_element(By.CSS_SELECTOR, ".s-pagination-next:not(.s-pagination-disabled)")
            return True
        except:
            return False
    
    def save_data(self):
        """保存数据"""
        # 保存为JSON
        with open('data/products.json', 'w', encoding='utf-8') as f:
            json.dump(self.products, f, ensure_ascii=False, indent=2)
        
        # 保存为CSV
        df = pd.DataFrame(self.products)
        df.to_csv('data/products.csv', index=False, encoding='utf-8')
        
        logging.info(f"数据已保存，共 {len(self.products)} 个产品")
    
    def run(self):
        """运行爬虫"""
        try:
            self.setup_driver()
            
            # 搜索关键词
            keywords = ["air conditioner", "air purifier"]
            
            for keyword in keywords:
                logging.info(f"开始爬取: {keyword}")
                self.search_products(keyword, max_pages=10)
                
                # 获取产品详情
                for i, product in enumerate(tqdm(self.products, desc=f"获取 {keyword} 详情")):
                    if product.get('url'):
                        details = self.get_product_details(product['url'])
                        self.products[i].update(details)
                        
                        # 下载图片
                        if details.get('images'):
                            product_id = f"{keyword.replace(' ', '_')}_{i}"
                            for j, img_url in enumerate(details['images']):
                                self.download_image(img_url, product_id, j)
                        
                        time.sleep(2)  # 避免被封
            
            # 保存数据
            self.save_data()
            
        except Exception as e:
            logging.error(f"爬虫运行出错: {str(e)}")
        finally:
            if self.driver:
                self.driver.quit()

if __name__ == "__main__":
    crawler = AmazonCrawler()
    crawler.run() 