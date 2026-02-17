from icrawler.builtin import BingImageCrawler, BaiduImageCrawler,GoogleImageCrawler
import os

base_path = "Fish_Species_Dataset/train/Healthy"

os.makedirs(base_path, exist_ok=True)

bing = BingImageCrawler(storage={'root_dir': base_path})
bing.crawl(keyword="Perch Fish in Water", max_num=100, filters={'type': 'photo'})

# google = GoogleImageCrawler(storage={'root_dir': base_path})
# google.crawl(keyword="Perch Fish in Water", max_num=100)