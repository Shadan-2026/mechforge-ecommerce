import os
import django

if __name__ == '__main__':
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
    django.setup()

from store.models import Product

product_data = [
    {
        'name': 'X870E Carbon Pro ATX',
        'sku': 'MF-X870E-PRO-01',
        'category': 'motherboard',
        'badge': 'MOTHERBOARD · AM5',
        'catalog_badge': 'AM5 · ATX · WI-FI 7',
        'spec_summary': 'AM5 / DDR5-8000 / 5GbE',
        'price': 389.00,
        'description': '20+2+2 phase 110A VRM, dual PCIe 5.0 M.2 slots, and integrated Wi-Fi 7.',
        'static_image': 'store/images/prod_motherboard.jpg',
        'specs_json': {
            'tiles': ['VRM: 20+2+2 110A', 'RAM: DDR5-8000', 'M.2: 2x Gen5, 3x Gen4', 'LAN: 5GbE + Wi-Fi 7'],
            'matrix_category': 'Motherboard',
            'matrix_spec': 'AM5 · 20+2+2 VRM · Wi-Fi 7',
            'detail_subtitle': 'Includes 3-year advance replacement',
            'long_description': 'Engineered for Ryzen 9000 & 7000 processors with an 8-layer server-grade PCB, 20+2+2 phase 110A power stages, dual PCIe 5.0 M.2 thermal armor, and native USB4.',
            'specs': [
                {'label': 'CPU Socket', 'value': 'AMD AM5 (Ryzen 9000/8000/7000)'},
                {'label': 'Memory Support', 'value': '4x DDR5 up to 8000+ MT/s (192GB)'},
                {'label': 'Expansion Slots', 'value': '2x PCIe 5.0 x16 + 1x PCIe 4.0 x4'},
                {'label': 'Networking', 'value': '5GbE LAN + Wi-Fi 7 (320MHz) + BT 5.4'},
            ],
            'qvl': [
                'Vanguard 64GB DDR5-6400 CL30 — PASS',
                'TriBand BE200 PCIe Card — PASS',
                'MF-75 8KHz USB4 Port — PASS',
            ],
            'editions': [
                {'label': 'Board Only', 'price': 389.00, 'sku': 'MF-X870E-PRO-01', 'note': '$389.00'},
                {'label': '+ 64GB DDR5 Kit', 'price': 589.00, 'sku': 'MF-X870E-PRO-RAM', 'note': '$589.00 (Save $19)'},
            ],
            'gallery': [
                {'src': 'store/images/prod_motherboard.jpg', 'alt': 'Motherboard top view'},
                {'src': 'store/images/prod_ram.jpg', 'alt': 'Compatible DDR5 RAM pairing'},
                {'src': 'store/images/hero_custom_pc.jpg', 'alt': 'Installed inside Forge-One chassis'},
            ],
        },
    },
    {
        'name': 'MF-75 CNC Aluminum',
        'sku': 'MF-KB-75HE-01',
        'category': 'keyboard',
        'badge': 'KEYBOARD · HALL EFFECT',
        'catalog_badge': '75% · HALL EFFECT · 8KHZ',
        'spec_summary': '75% / Hall Effect / 8KHz',
        'price': 189.00,
        'description': 'Gasket-mounted 75% chassis with adjustable 0.1mm actuation magnetic switches.',
        'static_image': 'store/images/prod_keyboard.jpg',
        'specs_json': {
            'tiles': ['Switch: Magnetic HE', 'Actuation: 0.1–4.0mm', 'Mount: Poron Gasket', 'Keycaps: PBT Dye-Sub'],
            'matrix_category': 'Keyboard',
            'matrix_spec': '75% · Hall Effect · 8KHz',
            'detail_subtitle': 'Includes coiled USB-C aviator cable',
            'long_description': 'CNC-machined 6063 aluminum 75% mechanical keyboard featuring rapid-trigger Hall-effect magnetic switches, Poron gasket isolation, and true 8000Hz polling.',
            'specs': [
                {'label': 'Form Factor', 'value': '75% Exploded (82 Keys + Rotary)'},
                {'label': 'Switch Type', 'value': 'Hot-Swap Magnetic Hall Effect'},
                {'label': 'Actuation Range', 'value': '0.1mm – 4.0mm Rapid Trigger'},
                {'label': 'Polling Rate', 'value': '8000Hz Native USB-C'},
            ],
            'qvl': [
                'X870E Carbon Pro USB4 Port — PASS',
                'AeroMag Pro 8K Shared Hub — PASS',
                'Linux / macOS / Windows HID — PASS',
            ],
            'editions': [
                {'label': 'Barebones + Switches', 'price': 189.00, 'sku': 'MF-KB-75HE-01', 'note': '$189.00'},
                {'label': 'Pre-built + PBT Kit', 'price': 229.00, 'sku': 'MF-KB-75HE-PRO', 'note': '$229.00'},
            ],
            'gallery': [
                {'src': 'store/images/prod_keyboard.jpg', 'alt': 'MF-75 CNC Aluminum Keyboard'},
                {'src': 'store/images/prod_mouse.jpg', 'alt': 'Paired peripheral setup'},
                {'src': 'store/images/hero_custom_pc.jpg', 'alt': 'Studio workstation setup'},
            ],
        },
    },
    {
        'name': 'AeroMag Pro 8K Wireless',
        'sku': 'MF-MS-AM8K-01',
        'category': 'mouse',
        'badge': 'MOUSE · 44G MAGNESIUM',
        'catalog_badge': '44G · PAW3950 · 8KHZ',
        'spec_summary': '44g / PAW3950 / 8KHz',
        'price': 139.00,
        'description': 'PAW3950 optical sensor, 8000Hz native polling, and 70-hour USB-C battery.',
        'static_image': 'store/images/prod_mouse.jpg',
        'specs_json': {
            'tiles': ['Shell: Magnesium', 'Weight: 44g', 'Polling: 8000Hz', 'Battery: 70 Hours'],
            'matrix_category': 'Mouse',
            'matrix_spec': '44g Magnesium · PAW3950',
            'detail_subtitle': 'Includes 8K wireless receiver dongle',
            'long_description': 'Ultralight 44g magnesium alloy exoskeleton mouse engineered around the flagship PAW3950 sensor with crisp optical microswitches and zero-flex rigidity.',
            'specs': [
                {'label': 'Chassis', 'value': 'CNC Magnesium Exoskeleton (44g)'},
                {'label': 'Optical Sensor', 'value': 'PixArt PAW3950 (30,000 DPI)'},
                {'label': 'Wireless Polling', 'value': '8000Hz Native Dongle Included'},
                {'label': 'Battery Life', 'value': '70 Hours (USB-C Fast Charge)'},
            ],
            'qvl': [
                'MF-75 CNC Aluminum Desk Sync — PASS',
                'X870E Rear 10Gbps USB-A — PASS',
                'PTFE Virgin Skates Included — PASS',
            ],
            'editions': [
                {'label': 'Standard 8K Edition', 'price': 139.00, 'sku': 'MF-MS-AM8K-01', 'note': '$139.00'},
                {'label': '+ Glass Skate Pack', 'price': 159.00, 'sku': 'MF-MS-AM8K-GL', 'note': '$159.00'},
            ],
            'gallery': [
                {'src': 'store/images/prod_mouse.jpg', 'alt': 'AeroMag Pro 8K Wireless Mouse'},
                {'src': 'store/images/prod_keyboard.jpg', 'alt': 'Peripheral kit pairing'},
                {'src': 'store/images/hero_custom_pc.jpg', 'alt': 'Full rig ecosystem'},
            ],
        },
    },
    {
        'name': 'Vanguard 64GB Dual Kit',
        'sku': 'MF-RAM-64G64-01',
        'category': 'ram',
        'badge': 'MEMORY · DDR5-6400 CL30',
        'catalog_badge': 'DDR5 · 6400 MT/S · CL30',
        'spec_summary': '64GB / DDR5-6400 CL30',
        'price': 219.00,
        'description': '2x32GB EXPO & XMP 3.0 certified Hynix A-die with CNC aluminum heatspreaders.',
        'static_image': 'store/images/prod_ram.jpg',
        'specs_json': {
            'tiles': ['Cap: 2x32GB', 'Timing: 30-38-38-96', 'Profile: EXPO / XMP', 'Height: 35mm Low'],
            'matrix_category': 'RAM',
            'matrix_spec': 'DDR5-6400 CL30 EXPO',
            'detail_subtitle': 'Lifetime QVL stability warranty',
            'long_description': 'Hand-binned SK Hynix A-die 64GB (2x32GB) memory kit tuned for low-latency CL30 stability on AMD AM5 EXPO and Intel XMP 3.0 platforms.',
            'specs': [
                {'label': 'Capacity', 'value': '64GB (2 x 32GB Dual Channel)'},
                {'label': 'Speed & Timings', 'value': 'DDR5-6400 MT/s · CL30-38-38-96'},
                {'label': 'Overclock Profiles', 'value': 'AMD EXPO & Intel XMP 3.0'},
                {'label': 'Clearance', 'value': '35mm Low-Profile Anodized'},
            ],
            'qvl': [
                'X870E Carbon Pro ATX — PASS',
                'B850M Forge Compact — PASS',
                '1:1 UCLK=MCLK Tested — PASS',
            ],
            'editions': [
                {'label': '64GB (2x32GB)', 'price': 219.00, 'sku': 'MF-RAM-64G64-01', 'note': '$219.00'},
                {'label': '128GB (4x32GB)', 'price': 419.00, 'sku': 'MF-RAM-128G64-02', 'note': '$419.00'},
            ],
            'gallery': [
                {'src': 'store/images/prod_ram.jpg', 'alt': 'Vanguard 64GB DDR5 RAM Kit'},
                {'src': 'store/images/prod_motherboard.jpg', 'alt': 'Compatible X870E DIMM slots'},
                {'src': 'store/images/hero_custom_pc.jpg', 'alt': 'Installed in Studio ATX rig'},
            ],
        },
    },
    {
        'name': 'TriBand BE200 PCIe Card',
        'sku': 'MF-WIFI-BE200-01',
        'category': 'wifi',
        'badge': 'WIRELESS · PCIe WI-FI 7',
        'catalog_badge': 'WI-FI 7 · PCIE X1 · BT 5.4',
        'spec_summary': 'Wi-Fi 7 / 5.8Gbps / BT5.4',
        'price': 69.00,
        'description': '5.8Gbps tri-band 320MHz channels, Bluetooth 5.4, and magnetic desk antenna.',
        'static_image': 'store/images/prod_wifi_module.jpg',
        'specs_json': {
            'tiles': ['Speed: 5.8 Gbps', 'Bands: 2.4 / 5 / 6GHz', 'Channel: 320MHz', 'Antenna: Magnetic Base'],
            'matrix_category': 'Wi-Fi Module',
            'matrix_spec': 'Wi-Fi 7 · 5.8Gbps · BT 5.4',
            'detail_subtitle': 'Includes low-profile bracket',
            'long_description': 'Drop-in PCIe x1 Wi-Fi 7 expansion adapter delivering Multi-Link Operation across 2.4GHz, 5GHz, and 6GHz bands with 320MHz wide channels.',
            'specs': [
                {'label': 'Wireless Standard', 'value': 'Wi-Fi 7 (802.11be) Tri-Band'},
                {'label': 'Peak Throughput', 'value': 'Up to 5.8 Gbps (320MHz)'},
                {'label': 'Interface', 'value': 'PCIe 3.0 x1 + Internal USB 2.0 BT'},
                {'label': 'Bluetooth', 'value': 'Bluetooth 5.4 Low Energy'},
            ],
            'qvl': [
                'X870E Carbon Pro ATX — PASS',
                'B850M Forge Compact — PASS',
                'Windows 11 24H2 / Linux 6.8+ — PASS',
            ],
            'editions': [
                {'label': 'PCIe Card + Antenna', 'price': 69.00, 'sku': 'MF-WIFI-BE200-01', 'note': '$69.00'},
            ],
            'gallery': [
                {'src': 'store/images/prod_wifi_module.jpg', 'alt': 'TriBand BE200 Wi-Fi 7 Card'},
                {'src': 'store/images/prod_motherboard.jpg', 'alt': 'PCIe x1 expansion bay'},
                {'src': 'store/images/hero_custom_pc.jpg', 'alt': 'Studio rig installation'},
            ],
        },
    },
    {
        'name': 'B850M Forge Compact',
        'sku': 'MF-B850M-CMP-01',
        'category': 'motherboard',
        'badge': 'MOTHERBOARD · M-ATX',
        'catalog_badge': 'AM5 · M-ATX · GEN5',
        'spec_summary': 'AM5 / mATX / DDR5-7600',
        'price': 279.00,
        'description': 'Compact Micro-ATX AM5 board with 14+2+1 80A VRM, PCIe 5.0 M.2, and 2.5GbE LAN.',
        'static_image': 'store/images/prod_motherboard.jpg',
        'specs_json': {
            'tiles': ['VRM: 14+2+1 80A', 'RAM: DDR5-7600', 'M.2: 1x Gen5, 2x Gen4', 'LAN: 2.5GbE + Wi-Fi 6E'],
            'matrix_category': 'Motherboard',
            'matrix_spec': 'AM5 · 14+2+1 VRM · mATX',
            'detail_subtitle': 'Includes 3-year advance replacement',
            'long_description': 'Compact Micro-ATX AM5 motherboard engineered for small-form-factor builds without sacrificing PCIe 5.0 GPU and NVMe bandwidth.',
            'specs': [
                {'label': 'CPU Socket', 'value': 'AMD AM5 (Ryzen 9000/8000/7000)'},
                {'label': 'Memory Support', 'value': '4x DDR5 up to 7600+ MT/s (192GB)'},
                {'label': 'Storage', 'value': '1x PCIe 5.0 M.2 + 2x PCIe 4.0 M.2'},
                {'label': 'Networking', 'value': '2.5GbE LAN + Wi-Fi 6E + BT 5.3'},
            ],
            'qvl': [
                'Vanguard 64GB DDR5-6400 CL30 — PASS',
                'TriBand BE200 PCIe Card — PASS',
                'Standard mATX Chassis Clearance — PASS',
            ],
            'editions': [
                {'label': 'Board Only', 'price': 279.00, 'sku': 'MF-B850M-CMP-01', 'note': '$279.00'},
            ],
            'gallery': [
                {'src': 'store/images/prod_motherboard.jpg', 'alt': 'B850M Forge Compact Motherboard'},
                {'src': 'store/images/prod_ram.jpg', 'alt': 'DDR5 memory compatibility'},
                {'src': 'store/images/hero_custom_pc.jpg', 'alt': 'Workstation enclosure'},
            ],
        },
    },
]

for item in product_data:
    Product.objects.update_or_create(
        name=item['name'],
        defaults={
            'sku': item['sku'],
            'category': item['category'],
            'badge': item['badge'],
            'catalog_badge': item['catalog_badge'],
            'spec_summary': item['spec_summary'],
            'price': item['price'],
            'description': item['description'],
            'static_image': item['static_image'],
            'specs_json': item['specs_json'],
            'in_stock': True,
        },
    )

print(f"Seeded {len(product_data)} MechForge hardware products successfully!")
