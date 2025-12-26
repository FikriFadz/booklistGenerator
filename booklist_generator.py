import csv
from dataclasses import dataclass
from typing import List, Dict, Tuple, Set
from collections import defaultdict

@dataclass
class ItemData:
    title: str
    price: float
    category: str
    levels: List[str]
    quantities: List[int]
    original_name: str  # Nama asal tanpa bintang
    school_code: str = ''  # Tambah field untuk school code
    school_name: str = '' # Field untuk school name
    item_position: Dict[str, int] = None  # Untuk simpan posisi item dalam setiap tahun

def parse_raw_data(school_code: str = 'SK01', school_name: str = 'SK Taman Indah') -> Dict[str, ItemData]:
    raw_data = {
    'Tahun 1': {
        'B': [
            {'name': 'BAHASA INGGERIS 1', 'qty': 1, 'price': 14.00},
            {'name': 'PENDIDIKAN SENI VISUAL 1', 'qty': 1, 'price': 13.90}
        ]
    },
    'Tahun 2': {
        'B': [
            {'name': 'BAHASA INGGERIS 2', 'qty': 1, 'price': 15.00},
            {'name': 'PENDIDIKAN SENI VISUAL 2', 'qty': 1, 'price': 13.90}
        ]
    },
    'Tahun 3': {
        'B': [
            {'name': 'BAHASA INGGERIS 3', 'qty': 1, 'price': 19.00},
            {'name': 'PENDIDIKAN SENI VISUAL 3', 'qty': 1, 'price': 13.90}
        ]
    },
    'Tahun 4': {
        'B': [
            {'name': 'BAHASA MELAYU 4', 'qty': 1, 'price': 13.90},
            {'name': 'BAHASA INGGERIS 4', 'qty': 1, 'price': 19.00},
            {'name': 'MAEMATIK 4', 'qty': 1, 'price': 12.90},
            {'name': 'SAINS 4', 'qty': 1, 'price': 14.90},
            {'name': 'SEJARAH 4', 'qty': 1, 'price': 12.90},
            {'name': 'REKA BENTUK & TEKNOLOGI 4', 'qty': 1, 'price': 9.90},
            {'name': 'PENDIDIKAN SENI VISUAL 4', 'qty': 1, 'price': 13.90},
            {'name': 'PENDIDIKAN ISLAM 4', 'qty': 1, 'price': 9.90},
            {'name': 'BAHASA ARAB 4', 'qty': 1, 'price': 8.90}
        ]
    },
    'Tahun 5': {
        'B': [
            {'name': 'BAHASA MELAYU 5', 'qty': 1, 'price': 13.90},
            {'name': 'BAHASA INGGERIS 5', 'qty': 1, 'price': 19.00},
            {'name': 'MAEMATIK 5', 'qty': 1, 'price': 12.90},
            {'name': 'SAINS 5', 'qty': 1, 'price': 14.90},
            {'name': 'SEJARAH 5', 'qty': 1, 'price': 12.90},
            {'name': 'REKA BENTUK & TEKNOLOGI 5', 'qty': 1, 'price': 9.90},
            {'name': 'PENDIDIKAN SENI VISUAL 5', 'qty': 1, 'price': 13.90},
            {'name': 'PENDIDIKAN ISLAM 5', 'qty': 1, 'price': 9.90},
            {'name': 'BAHASA ARAB 5', 'qty': 1, 'price': 8.90}
        ]
    },
    'Tahun 6': {
        'B': [
            {'name': 'BAHASA MELAYU 6', 'qty': 1, 'price': 13.90},
            {'name': 'BAHASA INGGERIS 6', 'qty': 1, 'price': 19.00},
            {'name': 'MAEMATIK 6', 'qty': 1, 'price': 12.90},
            {'name': 'SAINS 6', 'qty': 1, 'price': 14.90},
            {'name': 'SEJARAH 6', 'qty': 1, 'price': 12.90},
            {'name': 'REKA BENTUK & TEKNOLOGI 6', 'qty': 1, 'price': 9.90},
            {'name': 'PENDIDIKAN SENI VISUAL 6', 'qty': 1, 'price': 13.90},
            {'name': 'PENDIDIKAN ISLAM 6', 'qty': 1, 'price': 9.90},
            {'name': 'BAHASA ARAB 6', 'qty': 1, 'price': 8.90}
        ]
    }
}
    
    category_map = {
        'A': 'Bahagian A',
        'B': 'Bahagian B', 
        'C': 'Bahagian C',
        'D': 'Bahagian D'
    }
    
    # First pass: Collect all items and their categories AND POSITIONS
    item_categories = defaultdict(set)  # item_name -> set of categories
    items_by_name = defaultdict(list)   # item_name -> list of (year, category, price, qty, position)
    year_item_positions = {}  # year -> category -> item_name -> position
    
    # Initialize year_item_positions
    for year in raw_data.keys():
        year_item_positions[year] = {}
        for category_code in category_map.keys():
            year_item_positions[year][category_code] = {}
    
    # Process raw data and record positions
    for year, categories in raw_data.items():
        for category_code, items in categories.items():
            category_name = category_map.get(category_code, f'Bahagian {category_code}')
            for idx, item in enumerate(items, 1):  # Start from 1
                item_name = item['name']
                # Record position
                year_item_positions[year][category_code][item_name] = idx
                
                item_categories[item_name].add(category_name)
                items_by_name[item_name].append({
                    'year': year,
                    'category': category_name,
                    'price': item['price'],
                    'qty': item['qty'],
                    'category_code': category_code,
                    'position': idx  # Simpan position
                })
    
    # Second pass: Group items by (original_name, category, price)
    grouped_items = defaultdict(list)  # (original_name, category, price) -> list of instances
    
    for item_name, instances in items_by_name.items():
        for instance in instances:
            key = (item_name, instance['category'], instance['price'])
            grouped_items[key].append(instance)
    
    # Third pass: Check for items with same name and category but different prices
    price_variations = defaultdict(set)  # (original_name, category) -> set of prices
    
    for (item_name, category, price), instances in grouped_items.items():
        price_variations[(item_name, category)].add(price)
    
    # Fourth pass: Create items with star notation
    items_map = {}
    
    # Process each group of items with same (name, category, price)
    for (item_name, category, price), instances in grouped_items.items():
        # Determine if we need to add stars for this item
        categories_for_item = item_categories[item_name]
        category_index = sorted(categories_for_item).index(category) if category in categories_for_item else 0
        
        # Different prices within same category
        prices_for_same_category = price_variations[(item_name, category)]
        prices_sorted = sorted(prices_for_same_category)
        price_index = prices_sorted.index(price)
        
        # Calculate total stars needed
        category_stars = category_index
        price_stars = price_index if len(prices_sorted) > 1 else 0
        
        total_stars = category_stars + price_stars
        
        # Create starred name
        if total_stars > 0:
            starred_name = f"{item_name}{'*' * total_stars}"
        else:
            starred_name = item_name
        
        # Create position dictionary for this item
        position_dict = {}
        for instance in instances:
            year = instance['year']
            category_code = instance['category_code']
            pos = year_item_positions[year][category_code].get(item_name, 0)
            if pos > 0:
                position_dict[year] = {
                    'position': pos,
                    'category_code': category_code
                }
        
        # Generate SKU
        # Format: school_code + bahagian + tahun + posisi
        # Contoh: SK01A1-01, SK01A1-02, SK01B2-01, dll
        # Untuk item yang ada dalam multiple tahun, kita gunakan tahun pertama
        first_year = instances[0]['year']
        first_category_code = instances[0]['category_code']
        first_position = position_dict.get(first_year, {}).get('position', 0)
        
        # Convert tahun to number: Tahun 1 -> 1, Tahun 2 -> 2, etc
        year_num = ''.join(filter(str.isdigit, first_year)) or '0'
        
        # Format SKU: SC-A1-001 (SchoolCode-BahagianTahun-Posisi3digit)
        sku = f"{school_code}T{year_num.zfill(1)}{first_category_code}{str(first_position).zfill(1)}"
        
        # Create ItemData
        key = f"{starred_name}_{price}_{category}"
        items_map[key] = ItemData(
            title=starred_name,
            price=price,
            category=category,
            levels=[instance['year'] for instance in instances],
            quantities=[instance['qty'] for instance in instances],
            original_name=item_name,
            school_code=school_code,
            school_name=school_name,
            item_position=position_dict
        )
        # Store SKU as attribute
        items_map[key].sku = sku
    
    return items_map

def process_data_to_csv(filename='senarai_buku_sekolah.csv', school_code='SK01', school_name='SK Taman Indah'):
    items_map = parse_raw_data(school_code, school_name)
    
    headers = [
        'ID',
        'Title',
        'Sku',
        'Price',
        'School Levels',
        'Schools',
        'Product categories',
        'School Code',
        'Default Qty',
        'School Level Qty_school_level',
        'School Level Qty_item_qty',
        'image'
    ]
    
    rows = []
    for item_data in items_map.values():
        # Default Qty = nilai terbesar dari School Level Qty_item_qty
        max_qty = max(item_data.quantities) if item_data.quantities else 0
        
        row = {
            'ID': '',
            'Title': item_data.title,
            'Sku': item_data.sku if hasattr(item_data, 'sku') else '',
            'Price': f"{item_data.price:.2f}",
            'School Levels': '|'.join(item_data.levels),
            'Schools': item_data.school_name,
            'Product categories': item_data.category,
            'School Code': item_data.school_code,
            'Default Qty': str(max_qty),  # Gunakan nilai terbesar
            'School Level Qty_school_level': '|'.join(item_data.levels),
            'School Level Qty_item_qty': '|'.join(map(str, item_data.quantities)),
            'image': 'https://kangting.school2u.my/wp-content/uploads/2025/11/eduquay-product-sample-img.webp'
        }
        rows.append(row)
    
    # Write to CSV file
    with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    
    print(f"File '{filename}' telah berjaya dihasilkan!")
    print(f"Jumlah item: {len(rows)}")
    
    return rows

def display_examples():
    print("\nCONTOH ITEM DENGAN BINTANG DAN SKU:")
    print("=" * 80)
    
    items_map = parse_raw_data('SK01')
    
    # Cari contoh item dengan bintang
    starred_items = []
    for key, item_data in items_map.items():
        if '*' in item_data.title and item_data.original_name != item_data.title:
            starred_items.append(item_data)
    
    # Tunjukkan 5 contoh
    print(f"{'No.':<3} {'Title':<35} {'Category':<12} {'Price':<8} {'SKU':<15} {'Stars':<5}")
    print("-" * 80)
    for i, item in enumerate(starred_items[:8], 1):
        stars = item.title.count('*')
        sku = item.sku if hasattr(item, 'sku') else 'N/A'
        print(f"{i:<3} {item.title[:32]:<35} {item.category[:10]:<12} {item.price:<8.2f} {sku:<15} {'*' * stars:<5}")
    
    # Tunjukkan contoh SKU untuk beberapa item
    print("\nCONTOH SKU UNTUK BERBAGAI ITEM:")
    print("-" * 80)
    sample_items = []
    for key, item_data in items_map.items():
        if hasattr(item_data, 'sku'):
            sample_items.append(item_data)
        if len(sample_items) >= 10:
            break
    
    print(f"{'No.':<3} {'Title':<30} {'SKU':<15} {'Tahun':<10} {'Bahagian':<10} {'Posisi':<8}")
    print("-" * 80)
    for i, item in enumerate(sample_items[:10], 1):
        # Extract info from SKU
        sku = item.sku if hasattr(item, 'sku') else ''
        if sku:
            parts = sku.split('-')
            school_part = parts[0]
            cat_year = parts[1] if len(parts) > 1 else ''
            position = parts[2] if len(parts) > 2 else ''
            
            category_code = cat_year[0] if cat_year else ''
            year_num = cat_year[1:] if len(cat_year) > 1 else ''
            
        print(f"{i:<3} {item.title[:27]:<30} {sku:<15} {f'Tahun {year_num}':<10} {f'Bahagian {category_code}':<10} {position:<8}")

def display_statistics():
    items_map = parse_raw_data()
    
    print("\nSTATISTIK DATA BUKU SEKOLAH")
    print("=" * 60)
    
    # Count by category
    category_counts = {}
    original_names = defaultdict(set)
    
    for item_data in items_map.values():
        category = item_data.category
        category_counts[category] = category_counts.get(category, 0) + 1
        original_names[category].add(item_data.original_name)
    
    print("\nJumlah Item mengikut Kategori:")
    for category, count in sorted(category_counts.items()):
        print(f"  {category}: {count} item")
    
    # Count items with stars
    items_with_stars = sum(1 for item in items_map.values() if '*' in item.title)
    print(f"\nItem dengan bintang: {items_with_stars}")
    
    # Unique SKUs
    skus = set()
    for item_data in items_map.values():
        if hasattr(item_data, 'sku'):
            skus.add(item_data.sku)
    
    print(f"Jumlah SKU unik: {len(skus)}")
    
    # Items with different prices in same category
    print("\nANALISIS HARGA BERBEZA DALAM KATEGORI SAMA:")
    price_variations = defaultdict(set)
    for item_data in items_map.values():
        key = (item_data.original_name, item_data.category)
        price_variations[key].add(item_data.price)
    
    items_with_diff_prices = {k: v for k, v in price_variations.items() if len(v) > 1}
    
    if items_with_diff_prices:
        print(f"Item dengan harga berbeza dalam kategori sama: {len(items_with_diff_prices)}")
        for (name, category), prices in list(items_with_diff_prices.items())[:5]:
            prices_str = ', '.join([f"RM{p:.2f}" for p in sorted(prices)])
            print(f"  {name} ({category}): {prices_str}")

def main():
    print("GENERATOR SENARAI BUKU SEKOLAH - TAHUN 1 HINGGA 6")
    print("=" * 60)
    print("Fitur 1: Item dengan kategori berbeza akan ditambah bintang (*)")
    print("Fitur 2: Item dengan harga berbeza dalam kategori sama akan ditambah bintang (*)")
    print("Fitur 3: Generate SKU secara automatik")
    print("         Format SKU: SchoolCode-BahagianTahun-Posisi (contoh: SK01-A1-001)")
    print("         Default Qty = nilai terbesar dari quantities")
    
    # Minta input school code dari user
    school_code = input("\nMasukkan School Code (cth: SK01): ").strip() or 'SK01'
    school_name = input("\nMasukkan School Name (cth: SK Taman Indah): ").strip() or 'SK Taman Indah'
    
    # Process data and generate CSV
    filename = f'senarai_buku_sekolah_{school_code}_{school_name}.csv'
    rows = process_data_to_csv(filename, school_code, school_name)
    
    # Display examples
    display_examples()
    
    # Display statistics
    display_statistics()
    
    # Show sample of processed data
    print("\nSAMPLE DATA DIPROSES (10 item pertama):")
    print("-" * 110)
    print(f"{'No.':<4} {'Title':<30} {'SKU':<15} {'Price':<8} {'Category':<12} {'Default Qty':<12} {'Years':<20}")
    print("-" * 110)
    for i, row in enumerate(rows[:10], 1):
        years = ', '.join(row['School Levels'].split('|')[:3])
        if len(row['School Levels'].split('|')) > 3:
            years += '...'
        print(f"{i:<4} {row['Title'][:27]:<30} {row['Sku']:<15} {row['Price']:<8} {row['Product categories'][:10]:<12} {row['Default Qty']:<12} {years:<20}")
    
    print("\n" + "=" * 60)
    print(f"FAIL CSV '{filename}' TELAH SIAP!")
    print("\nRINGKASAN FITUR:")
    print("1. Bintang untuk kategori berbeza")
    print("2. Bintang tambahan untuk harga berbeza dalam kategori sama")
    print(f"3. SKU dihasilkan mengikut format: {school_code}[Tahun][Bahagian][PosisiItem]")

if __name__ == "__main__":
    main()
