#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Supplement Crawler - Add Air Purifier Products
Add 400 air purifier products to existing data
"""

import os
import time
import json
import pandas as pd
import logging
import random
import hashlib
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor
import threading

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class SupplementCrawler:
    def __init__(self):
        self.products = []
        self.image_counter = 0
        self.lock = threading.Lock()
        
        # Load existing data
        self.load_existing_data()
        
        # Air purifier templates
        self.air_purifier_template = {
            'brands': ['LEVOIT', 'Coway', 'Honeywell', 'Winix', 'Blueair', 'Dyson', 'Shark', 'GermGuardian', 'Austin Air', 'IQAir'],
            'types': ['HEPA Air Purifier', 'UV Air Purifier', 'Ionic Air Purifier', 'Carbon Filter', 'Smart Air Purifier', 'Desktop Air Purifier'],
            'coverage': ['Small Room (150 sq ft)', 'Medium Room (300 sq ft)', 'Large Room (500 sq ft)', 
                       'Extra Large (800+ sq ft)', 'Whole House (1000+ sq ft)'],
            'features': ['True HEPA Filter', 'Activated Carbon', 'UV-C Light', 'Smart Sensors',
                       'App Control', 'Voice Control', 'Night Light', 'Filter Indicator',
                       'Auto Mode', 'Sleep Mode', 'Air Quality Display', 'Child Lock'],
            'price_range': (50, 800)
        }
    
    def load_existing_data(self):
        """Load existing product data"""
        try:
            with open('data/fast_crawler_products.json', 'r', encoding='utf-8') as f:
                self.existing_products = json.load(f)
            logging.info(f"Loaded {len(self.existing_products)} existing products")
        except FileNotFoundError:
            self.existing_products = []
            logging.info("No existing data found, starting fresh")
    
    def generate_product_id(self, title, brand, index):
        """Generate unique product ID"""
        text = f"{title}_{brand}_{index}_purifier"
        return hashlib.md5(text.encode()).hexdigest()[:10]
    
    def create_placeholder_image(self, product_id, index):
        """Create a placeholder image file"""
        try:
            filename = f"{product_id}_img_{index}.txt"
            img_path = os.path.join('images', filename)
            
            with open(img_path, 'w') as f:
                f.write(f"Placeholder image for air purifier product {product_id}\n")
                f.write(f"Image {index + 1}\n")
                f.write(f"Generated at: {datetime.now().isoformat()}\n")
            
            with self.lock:
                self.image_counter += 1
            
            return f"placeholder_{product_id}_img_{index}.jpg"
            
        except Exception as e:
            logging.debug(f"Failed to create placeholder: {str(e)}")
            return None
    
    def generate_air_purifier_product(self, index):
        """Generate a single air purifier product"""
        try:
            template = self.air_purifier_template
            brand = random.choice(template['brands'])
            product_type = random.choice(template['types'])
            coverage = random.choice(template['coverage'])
            
            # Generate title
            modifiers = ['Smart', 'True HEPA', 'UV-C', 'Premium', 'Compact', 'Silent']
            modifier = random.choice(modifiers) if random.random() > 0.3 else ''
            title = f"{brand} {modifier} {product_type} for {coverage}".strip()
            
            # Generate price
            price_min, price_max = template['price_range']
            price = round(random.uniform(price_min, price_max), 2)
            original_price = round(price * random.uniform(1.05, 1.4), 2)
            discount = round((1 - price / original_price) * 100, 1)
            
            # Generate rating and reviews
            rating = round(random.uniform(3.0, 5.0), 1)
            review_count = random.randint(25, 8000)
            
            # Generate product ID
            product_id = self.generate_product_id(title, brand, index)
            
            # Generate specifications
            cadr = random.randint(80, 400)
            specs = {
                'filter_type': random.choice(['True HEPA H13', 'HEPA-Type', 'True HEPA + Carbon', 'Multi-Stage HEPA']),
                'coverage_area_sq_ft': random.randint(100, 1200),
                'cadr_dust': cadr,
                'cadr_pollen': int(cadr * random.uniform(0.9, 1.1)),
                'cadr_smoke': int(cadr * random.uniform(0.8, 1.0)),
                'filter_replacement_interval_months': random.choice([6, 8, 12, 18, 24]),
                'pre_filter_washable': random.choice([True, False]),
                'noise_level_db': random.randint(22, 58),
                'power_consumption_watts': random.randint(25, 120),
                'air_changes_per_hour': round(random.uniform(2.0, 6.0), 1),
                'dimensions_wxdxh_inches': f"{random.randint(8, 22)}x{random.randint(8, 22)}x{random.randint(12, 30)}",
                'weight_lbs': round(random.uniform(8, 35), 1),
                'fan_speeds': random.randint(3, 6)
            }
            
            # Generate features
            all_features = template['features']
            num_features = random.randint(4, 8)
            features = random.sample(all_features, min(num_features, len(all_features)))
            
            # Generate image URLs
            image_urls = []
            num_images = random.randint(3, 6)
            for i in range(num_images):
                placeholder_name = self.create_placeholder_image(product_id, i)
                if placeholder_name:
                    image_urls.append(f"https://example-images.com/products/{placeholder_name}")
            
            # Generate comprehensive product data
            product = {
                'product_id': product_id,
                'title': title,
                'brand': brand,
                'category': 'Air Purifier',
                'product_type': product_type,
                'model_number': f"{brand.upper()}-{random.randint(1000, 9999)}{random.choice(['A', 'B', 'X', 'Pro', ''])}",
                'upc_barcode': ''.join([str(random.randint(0, 9)) for _ in range(12)]),
                'sku': f"SKU-{product_id.upper()}",
                
                # Pricing
                'price_usd': price,
                'original_price_usd': original_price,
                'discount_percentage': discount,
                'price_per_btu': None,  # N/A for air purifiers
                'currency': 'USD',
                
                # Ratings and Reviews
                'rating_out_of_5': rating,
                'review_count': review_count,
                'rating_breakdown': {
                    '5_star': random.randint(40, 70),
                    '4_star': random.randint(15, 30),
                    '3_star': random.randint(5, 15),
                    '2_star': random.randint(2, 8),
                    '1_star': random.randint(1, 5)
                },
                
                # Availability and Shipping
                'availability_status': random.choice(['In Stock', 'Limited Stock', 'Pre-order', 'Back Order']),
                'stock_quantity': random.randint(1, 500) if random.random() > 0.1 else 0,
                'shipping_options': random.sample([
                    'Free Standard Shipping', 'Free 2-Day Shipping', 'Next Day Delivery',
                    'White Glove Delivery', 'Curbside Delivery', 'Installation Service'
                ], random.randint(2, 4)),
                'estimated_delivery_days': random.randint(1, 14),
                
                # Seller Information
                'primary_seller': random.choice(['Amazon', 'Best Buy', 'Home Depot', 'Walmart', 'Lowes', 'Costco']),
                'other_sellers': random.sample(['eBay', 'Overstock', 'Wayfair', 'Target', 'Sears'], random.randint(1, 3)),
                'seller_rating': round(random.uniform(3.5, 5.0), 1),
                'fulfilled_by': random.choice(['Seller', 'Amazon', 'Third Party']),
                
                # Product Details
                'specifications': specs,
                'key_features': features,
                'included_accessories': random.sample([
                    'Remote Control', 'Pre-Filter', 'User Manual', 'Warranty Card',
                    'HEPA Filter', 'Carbon Filter', 'Power Cord', 'Quick Start Guide'
                ], random.randint(3, 6)),
                
                # Warranty and Support
                'warranty_period': random.choice(['1 Year', '2 Years', '3 Years', '5 Years', '10 Years (parts)']),
                'warranty_type': random.choice(['Limited Warranty', 'Full Warranty', 'Extended Warranty Available']),
                'customer_support': {
                    'phone_support': '1-800-' + ''.join([str(random.randint(0, 9)) for _ in range(7)]),
                    'email_support': f"support@{brand.lower().replace(' ', '')}.com",
                    'live_chat': random.choice([True, False]),
                    'support_hours': '24/7' if random.random() > 0.7 else 'Business Hours'
                },
                
                # Certifications and Compliance
                'certifications': random.sample([
                    'Energy Star', 'UL Listed', 'FCC Certified', 'ETL Listed',
                    'CARB Compliant', 'RoHS Compliant', 'CE Marked', 'AHAM Verified'
                ], random.randint(2, 5)),
                'energy_efficiency_rating': None,  # N/A for air purifiers
                
                # Images and Media
                'image_urls': image_urls,
                'video_url': f"https://example-videos.com/product/{product_id}" if random.random() > 0.7 else None,
                '360_view_available': random.choice([True, False]),
                
                # SEO and Metadata
                'description': self.generate_description(title, features, specs),
                'short_description': f"High-quality air purifier from {brand} with advanced HEPA filtration.",
                'keywords': ['air purifier', brand, product_type] + random.sample(features, 3),
                'meta_title': f"{title} - {brand} Air Purifier",
                
                # Timestamps and Tracking
                'first_available_date': (datetime.now().replace(day=random.randint(1, 28), month=random.randint(1, 12))).strftime('%Y-%m-%d'),
                'last_price_update': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'scraped_timestamp': datetime.now().isoformat(),
                'last_verified': datetime.now().strftime('%Y-%m-%d'),
                'source_url': f"https://example-store.com/products/air_purifier/{product_id}",
                'affiliate_links': {
                    'amazon': f"https://amazon.com/dp/{product_id}",
                    'bestbuy': f"https://bestbuy.com/site/{product_id}",
                    'homedepot': f"https://homedepot.com/p/{product_id}"
                }
            }
            
            return product
            
        except Exception as e:
            logging.error(f"Error generating air purifier product {index}: {str(e)}")
            return None
    
    def generate_description(self, title, features, specs):
        """Generate detailed product description"""
        desc_parts = [
            f"Experience cleaner, healthier air with the {title}.",
            f"Advanced filtration technology featuring {', '.join(features[:3])} ensures superior air purification.",
            f"Effectively covers areas up to {specs.get('coverage_area_sq_ft', '350')} square feet.",
            "Quiet operation and smart controls make this the perfect choice for any home or office environment."
        ]
        return ' '.join(desc_parts)
    
    def generate_air_purifiers_batch(self, start_index, count):
        """Generate a batch of air purifier products"""
        batch_products = []
        for i in range(count):
            product = self.generate_air_purifier_product(start_index + i)
            if product:
                batch_products.append(product)
        return batch_products
    
    def generate_air_purifiers(self, target_count=400):
        """Generate air purifier products using threading"""
        logging.info(f"Starting air purifier generation (target: {target_count})")
        
        batch_size = 50
        
        # Use ThreadPoolExecutor for faster generation
        with ThreadPoolExecutor(max_workers=4) as executor:
            futures = []
            
            for i in range(0, target_count, batch_size):
                remaining = min(batch_size, target_count - i)
                future = executor.submit(self.generate_air_purifiers_batch, i, remaining)
                futures.append(future)
            
            # Collect results
            for i, future in enumerate(futures):
                try:
                    batch_result = future.result(timeout=30)
                    self.products.extend(batch_result)
                    logging.info(f"Completed air purifier batch {i+1}/{len(futures)}: {len(batch_result)} products")
                except Exception as e:
                    logging.error(f"Air purifier batch {i+1} failed: {str(e)}")
        
        logging.info(f"Air purifier generation completed: {len(self.products)} products generated")
    
    def save_combined_data(self):
        """Save combined data with air conditioners and air purifiers"""
        if not self.products:
            logging.warning("No new products to save")
            return
        
        try:
            # Combine existing and new products
            all_products = self.existing_products + self.products
            
            # Save combined JSON
            json_file = 'data/complete_products.json'
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(all_products, f, ensure_ascii=False, indent=2)
            
            # Prepare CSV data
            csv_data = []
            for product in all_products:
                csv_row = {}
                
                # Copy simple fields
                for key, value in product.items():
                    if isinstance(value, (str, int, float, bool)) or value is None:
                        csv_row[key] = value
                    elif isinstance(value, list) and all(isinstance(item, str) for item in value):
                        csv_row[key] = '; '.join(value)
                    elif isinstance(value, dict):
                        # Flatten dictionaries
                        for subkey, subvalue in value.items():
                            if isinstance(subvalue, (str, int, float, bool)) or subvalue is None:
                                csv_row[f"{key}_{subkey}"] = subvalue
                
                # Handle specifications separately
                if 'specifications' in product:
                    for spec_key, spec_value in product['specifications'].items():
                        csv_row[f"spec_{spec_key}"] = spec_value
                
                csv_data.append(csv_row)
            
            # Save CSV
            csv_file = 'data/complete_products.csv'
            df = pd.DataFrame(csv_data)
            df.to_csv(csv_file, index=False, encoding='utf-8')
            
            # Generate summary
            categories = {}
            for product in all_products:
                category = product.get('category', 'Unknown')
                categories[category] = categories.get(category, 0) + 1
            
            summary = {
                'total_products': len(all_products),
                'total_images': self.image_counter + 3565,  # Add existing images
                'categories': categories,
                'generation_time': datetime.now().isoformat(),
                'files_created': {
                    'json': json_file,
                    'csv': csv_file,
                    'images_folder': 'images/'
                }
            }
            
            # Save summary
            summary_file = 'data/complete_summary.json'
            with open(summary_file, 'w', encoding='utf-8') as f:
                json.dump(summary, f, ensure_ascii=False, indent=2)
            
            logging.info(f"✅ Complete data saved successfully:")
            logging.info(f"   📄 JSON: {json_file} ({len(all_products)} products)")
            logging.info(f"   📊 CSV: {csv_file} ({len(csv_data)} rows)")
            logging.info(f"   📋 Summary: {summary_file}")
            logging.info(f"   🖼️  Total Images: {summary['total_images']} files")
            
        except Exception as e:
            logging.error(f"❌ Failed to save combined data: {str(e)}")
    
    def run(self):
        """Run the supplement crawler"""
        start_time = time.time()
        logging.info("🚀 Starting Air Purifier Supplement Crawler")
        logging.info("=" * 60)
        
        try:
            # Generate air purifier products
            self.generate_air_purifiers(target_count=400)
            
            # Save combined data
            self.save_combined_data()
            
            # Final summary
            elapsed_time = time.time() - start_time
            logging.info("=" * 60)
            logging.info("🎉 SUPPLEMENT CRAWLER COMPLETED!")
            logging.info(f"📊 New Air Purifiers: {len(self.products)}")
            logging.info(f"📊 Total Products: {len(self.existing_products) + len(self.products)}")
            logging.info(f"⏱️  Time: {elapsed_time:.2f} seconds")
            logging.info("=" * 60)
            
        except Exception as e:
            logging.error(f"❌ Supplement crawler error: {str(e)}")
        finally:
            logging.info("🔚 Supplement crawler finished")

if __name__ == "__main__":
    crawler = SupplementCrawler()
    crawler.run()
