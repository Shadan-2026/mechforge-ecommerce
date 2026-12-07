window.MECHFORGE_PRODUCTS = [
  {
    id: 'x870e-carbon-pro',
    name: 'X870E Carbon Pro ATX',
    sku: 'MF-X870E-PRO-01',
    category: 'motherboard',
    categoryLabel: 'Motherboard',
    badge: 'MOTHERBOARD · AM5',
    badgeTone: 'primary',
    catalogBadge: 'AM5 · ATX · WI-FI 7',
    specSummary: 'AM5 / DDR5-8000 / 5GbE',
    matrixSpec: 'AM5 · 20+2+2 VRM · Wi-Fi 7',
    price: 389,
    description: '20+2+2 phase 110A VRM, dual PCIe 5.0 M.2 slots, and integrated Wi-Fi 7.',
    longDescription: 'Engineered for Ryzen 9000 & 7000 processors with an 8-layer server-grade PCB, 20+2+2 phase 110A power stages, dual PCIe 5.0 M.2 thermal armor, and native USB4.',
    subtitle: 'Includes 3-year advance replacement',
    image: 'images/prod_motherboard.jpg',
    tiles: ['VRM: 20+2+2 110A', 'RAM: DDR5-8000', 'M.2: 2x Gen5, 3x Gen4', 'LAN: 5GbE + Wi-Fi 7'],
    specs: [
      { label: 'CPU Socket', value: 'AMD AM5 (Ryzen 9000/8000/7000)' },
      { label: 'Memory Support', value: '4x DDR5 up to 8000+ MT/s (192GB)' },
      { label: 'Expansion Slots', value: '2x PCIe 5.0 x16 + 1x PCIe 4.0 x4' },
      { label: 'Networking', value: '5GbE LAN + Wi-Fi 7 (320MHz) + BT 5.4' }
    ],
    qvl: [
      'Vanguard 64GB DDR5-6400 CL30 — PASS',
      'TriBand BE200 PCIe Card — PASS',
      'MF-75 8KHz USB4 Port — PASS'
    ],
    editions: [
      { label: 'Board Only', price: 389, sku: 'MF-X870E-PRO-01', note: '$389.00' },
      { label: '+ 64GB DDR5 Kit', price: 589, sku: 'MF-X870E-PRO-RAM', note: '$589.00 (Save $19)' }
    ],
    gallery: [
      { src: 'images/prod_motherboard.jpg', alt: 'Motherboard top view' },
      { src: 'images/prod_ram.jpg', alt: 'Compatible DDR5 RAM pairing' },
      { src: 'images/hero_custom_pc.jpg', alt: 'Installed inside Forge-One chassis' }
    ]
  },
  {
    id: 'mf-75-cnc-aluminum',
    name: 'MF-75 CNC Aluminum',
    sku: 'MF-KB-75HE-01',
    category: 'keyboard',
    categoryLabel: 'Keyboard',
    badge: 'KEYBOARD · HALL EFFECT',
    badgeTone: 'secondary',
    catalogBadge: '75% · HALL EFFECT · 8KHZ',
    specSummary: '75% / Hall Effect / 8KHz',
    matrixSpec: '75% · Hall Effect · 8KHz',
    price: 189,
    description: 'Gasket-mounted 75% chassis with adjustable 0.1mm actuation magnetic switches.',
    longDescription: 'CNC-machined 6063 aluminum 75% mechanical keyboard featuring rapid-trigger Hall-effect magnetic switches, Poron gasket isolation, and true 8000Hz polling.',
    subtitle: 'Includes coiled USB-C aviator cable',
    image: 'images/prod_keyboard.jpg',
    tiles: ['Switch: Magnetic HE', 'Actuation: 0.1–4.0mm', 'Mount: Poron Gasket', 'Keycaps: PBT Dye-Sub'],
    specs: [
      { label: 'Form Factor', value: '75% Exploded (82 Keys + Rotary)' },
      { label: 'Switch Type', value: 'Hot-Swap Magnetic Hall Effect' },
      { label: 'Actuation Range', value: '0.1mm – 4.0mm Rapid Trigger' },
      { label: 'Polling Rate', value: '8000Hz Native USB-C' }
    ],
    qvl: [
      'X870E Carbon Pro USB4 Port — PASS',
      'AeroMag Pro 8K Shared Hub — PASS',
      'Linux / macOS / Windows HID — PASS'
    ],
    editions: [
      { label: 'Barebones + Switches', price: 189, sku: 'MF-KB-75HE-01', note: '$189.00' },
      { label: 'Pre-built + PBT Kit', price: 229, sku: 'MF-KB-75HE-PRO', note: '$229.00' }
    ],
    gallery: [
      { src: 'images/prod_keyboard.jpg', alt: 'MF-75 CNC Aluminum Keyboard' },
      { src: 'images/prod_mouse.jpg', alt: 'Paired peripheral setup' },
      { src: 'images/hero_custom_pc.jpg', alt: 'Studio workstation setup' }
    ]
  },
  {
    id: 'aeromag-pro-8k',
    name: 'AeroMag Pro 8K Wireless',
    sku: 'MF-MS-AM8K-01',
    category: 'mouse',
    categoryLabel: 'Mouse',
    badge: 'MOUSE · 44G MAGNESIUM',
    badgeTone: 'primary',
    catalogBadge: '44G · PAW3950 · 8KHZ',
    specSummary: '44g / PAW3950 / 8KHz',
    matrixSpec: '44g Magnesium · PAW3950',
    price: 139,
    description: 'PAW3950 optical sensor, 8000Hz native polling, and 70-hour USB-C battery.',
    longDescription: 'Ultralight 44g magnesium alloy exoskeleton mouse engineered around the flagship PAW3950 sensor with crisp optical microswitches and zero-flex rigidity.',
    subtitle: 'Includes 8K wireless receiver dongle',
    image: 'images/prod_mouse.jpg',
    tiles: ['Shell: Magnesium', 'Weight: 44g', 'Polling: 8000Hz', 'Battery: 70 Hours'],
    specs: [
      { label: 'Chassis', value: 'CNC Magnesium Exoskeleton (44g)' },
      { label: 'Optical Sensor', value: 'PixArt PAW3950 (30,000 DPI)' },
      { label: 'Wireless Polling', value: '8000Hz Native Dongle Included' },
      { label: 'Battery Life', value: '70 Hours (USB-C Fast Charge)' }
    ],
    qvl: [
      'MF-75 CNC Aluminum Desk Sync — PASS',
      'X870E Rear 10Gbps USB-A — PASS',
      'PTFE Virgin Skates Included — PASS'
    ],
    editions: [
      { label: 'Standard 8K Edition', price: 139, sku: 'MF-MS-AM8K-01', note: '$139.00' },
      { label: '+ Glass Skate Pack', price: 159, sku: 'MF-MS-AM8K-GL', note: '$159.00' }
    ],
    gallery: [
      { src: 'images/prod_mouse.jpg', alt: 'AeroMag Pro 8K Wireless Mouse' },
      { src: 'images/prod_keyboard.jpg', alt: 'Peripheral kit pairing' },
      { src: 'images/hero_custom_pc.jpg', alt: 'Full rig ecosystem' }
    ]
  },
  {
    id: 'vanguard-64gb-ddr5',
    name: 'Vanguard 64GB Dual Kit',
    sku: 'MF-RAM-64G64-01',
    category: 'ram',
    categoryLabel: 'RAM',
    badge: 'MEMORY · DDR5-6400 CL30',
    badgeTone: 'primary',
    catalogBadge: 'DDR5 · 6400 MT/S · CL30',
    specSummary: '64GB / DDR5-6400 CL30',
    matrixSpec: 'DDR5-6400 CL30 EXPO',
    price: 219,
    description: '2x32GB EXPO & XMP 3.0 certified Hynix A-die with CNC aluminum heatspreaders.',
    longDescription: 'Hand-binned SK Hynix A-die 64GB (2x32GB) memory kit tuned for low-latency CL30 stability on AMD AM5 EXPO and Intel XMP 3.0 platforms.',
    subtitle: 'Lifetime QVL stability warranty',
    image: 'images/prod_ram.jpg',
    tiles: ['Cap: 2x32GB', 'Timing: 30-38-38-96', 'Profile: EXPO / XMP', 'Height: 35mm Low'],
    specs: [
      { label: 'Capacity', value: '64GB (2 x 32GB Dual Channel)' },
      { label: 'Speed & Timings', value: 'DDR5-6400 MT/s · CL30-38-38-96' },
      { label: 'Overclock Profiles', value: 'AMD EXPO & Intel XMP 3.0' },
      { label: 'Clearance', value: '35mm Low-Profile Anodized' }
    ],
    qvl: [
      'X870E Carbon Pro ATX — PASS',
      'B850M Forge Compact — PASS',
      '1:1 UCLK=MCLK Tested — PASS'
    ],
    editions: [
      { label: '64GB (2x32GB)', price: 219, sku: 'MF-RAM-64G64-01', note: '$219.00' },
      { label: '128GB (4x32GB)', price: 419, sku: 'MF-RAM-128G64-02', note: '$419.00' }
    ],
    gallery: [
      { src: 'images/prod_ram.jpg', alt: 'Vanguard 64GB DDR5 RAM Kit' },
      { src: 'images/prod_motherboard.jpg', alt: 'Compatible X870E DIMM slots' },
      { src: 'images/hero_custom_pc.jpg', alt: 'Installed in Studio ATX rig' }
    ]
  },
  {
    id: 'triband-be200-wifi7',
    name: 'TriBand BE200 PCIe Card',
    sku: 'MF-WIFI-BE200-01',
    category: 'wifi',
    categoryLabel: 'Wi-Fi Module',
    badge: 'WIRELESS · PCIe WI-FI 7',
    badgeTone: 'secondary',
    catalogBadge: 'WI-FI 7 · PCIE X1 · BT 5.4',
    specSummary: 'Wi-Fi 7 / 5.8Gbps / BT5.4',
    matrixSpec: 'Wi-Fi 7 · 5.8Gbps · BT 5.4',
    price: 69,
    description: '5.8Gbps tri-band 320MHz channels, Bluetooth 5.4, and magnetic desk antenna.',
    longDescription: 'Drop-in PCIe x1 Wi-Fi 7 expansion adapter delivering Multi-Link Operation across 2.4GHz, 5GHz, and 6GHz bands with 320MHz wide channels.',
    subtitle: 'Includes low-profile bracket',
    image: 'images/prod_wifi_module.jpg',
    tiles: ['Speed: 5.8 Gbps', 'Bands: 2.4 / 5 / 6GHz', 'Channel: 320MHz', 'Antenna: Magnetic Base'],
    specs: [
      { label: 'Wireless Standard', value: 'Wi-Fi 7 (802.11be) Tri-Band' },
      { label: 'Peak Throughput', value: 'Up to 5.8 Gbps (320MHz)' },
      { label: 'Interface', value: 'PCIe 3.0 x1 + Internal USB 2.0 BT' },
      { label: 'Bluetooth', value: 'Bluetooth 5.4 Low Energy' }
    ],
    qvl: [
      'X870E Carbon Pro ATX — PASS',
      'B850M Forge Compact — PASS',
      'Windows 11 24H2 / Linux 6.8+ — PASS'
    ],
    editions: [
      { label: 'PCIe Card + Antenna', price: 69, sku: 'MF-WIFI-BE200-01', note: '$69.00' }
    ],
    gallery: [
      { src: 'images/prod_wifi_module.jpg', alt: 'TriBand BE200 Wi-Fi 7 Card' },
      { src: 'images/prod_motherboard.jpg', alt: 'PCIe x1 expansion bay' },
      { src: 'images/hero_custom_pc.jpg', alt: 'Studio rig installation' }
    ]
  },
  {
    id: 'b850m-forge-compact',
    name: 'B850M Forge Compact',
    sku: 'MF-B850M-CMP-01',
    category: 'motherboard',
    categoryLabel: 'Motherboard',
    badge: 'MOTHERBOARD · M-ATX',
    badgeTone: 'primary',
    catalogBadge: 'AM5 · M-ATX · GEN5',
    specSummary: 'AM5 / mATX / DDR5-7600',
    matrixSpec: 'AM5 · 14+2+1 VRM · mATX',
    price: 279,
    description: 'Compact Micro-ATX AM5 board with 14+2+1 80A VRM, PCIe 5.0 M.2, and 2.5GbE LAN.',
    longDescription: 'Compact Micro-ATX AM5 motherboard engineered for small-form-factor builds without sacrificing PCIe 5.0 GPU and NVMe bandwidth.',
    subtitle: 'Includes 3-year advance replacement',
    image: 'images/prod_motherboard.jpg',
    tiles: ['VRM: 14+2+1 80A', 'RAM: DDR5-7600', 'M.2: 1x Gen5, 2x Gen4', 'LAN: 2.5GbE + Wi-Fi 6E'],
    specs: [
      { label: 'CPU Socket', value: 'AMD AM5 (Ryzen 9000/8000/7000)' },
      { label: 'Memory Support', value: '4x DDR5 up to 7600+ MT/s (192GB)' },
      { label: 'Storage', value: '1x PCIe 5.0 M.2 + 2x PCIe 4.0 M.2' },
      { label: 'Networking', value: '2.5GbE LAN + Wi-Fi 6E + BT 5.3' }
    ],
    qvl: [
      'Vanguard 64GB DDR5-6400 CL30 — PASS',
      'TriBand BE200 PCIe Card — PASS',
      'Standard mATX Chassis Clearance — PASS'
    ],
    editions: [
      { label: 'Board Only', price: 279, sku: 'MF-B850M-CMP-01', note: '$279.00' }
    ],
    gallery: [
      { src: 'images/prod_motherboard.jpg', alt: 'B850M Forge Compact Motherboard' },
      { src: 'images/prod_ram.jpg', alt: 'DDR5 memory compatibility' },
      { src: 'images/hero_custom_pc.jpg', alt: 'Workstation enclosure' }
    ]
  }
];

(function () {
  try {
    const saved = localStorage.getItem('mechforge_theme');
    if (saved === 'dark' || (!saved && window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches)) {
      document.documentElement.classList.add('dark');
    }
  } catch {}
})();

function syncThemeIcon() {
  const isDark = document.documentElement.classList.contains('dark');
  const icon = document.getElementById('theme-toggle-icon');
  if (icon) icon.textContent = isDark ? 'light_mode' : 'dark_mode';
}

window.toggleTheme = function () {
  const isDark = document.documentElement.classList.toggle('dark');
  try {
    localStorage.setItem('mechforge_theme', isDark ? 'dark' : 'light');
  } catch {}
  syncThemeIcon();
};

(function () {
  const STORAGE_KEY = 'mechforge_build_cart_v1';
  const DEFAULT_CART = [
    { id: 'x870e-carbon-pro', name: 'X870E Carbon Pro ATX', subtitle: 'AM5 · Wi-Fi 7 · PCIe 5.0', price: 389, qty: 1, image: 'images/prod_motherboard.jpg' },
    { id: 'vanguard-64gb-ddr5', name: 'Vanguard 64GB Dual Kit', subtitle: 'DDR5-6400 CL30 · EXPO', price: 219, qty: 1, image: 'images/prod_ram.jpg' },
    { id: 'mf-75-cnc-aluminum', name: 'MF-75 CNC Aluminum', subtitle: '75% Hall Effect · 8KHz', price: 189, qty: 1, image: 'images/prod_keyboard.jpg' }
  ];

  function loadCart() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw === null) {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(DEFAULT_CART));
        return [...DEFAULT_CART];
      }
      const parsed = JSON.parse(raw);
      return Array.isArray(parsed) ? parsed : [];
    } catch {
      return [...DEFAULT_CART];
    }
  }

  function saveCart(cart) {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(cart));
    } catch {}
    syncHeaderCart(cart);
  }

  function getTotals(cart) {
    let count = 0;
    let total = 0;
    for (const item of cart) {
      count += item.qty;
      total += item.price * item.qty;
    }
    return { count, total };
  }

  function syncHeaderCart(cart = loadCart()) {
    const { count, total } = getTotals(cart);
    const countEl = document.getElementById('header-cart-count');
    const totalEl = document.getElementById('header-cart-total');
    if (countEl) countEl.textContent = String(count);
    if (totalEl) totalEl.textContent = '$' + Math.round(total).toLocaleString();
  }

  function showToast(msg) {
    const toast = document.getElementById('build-toast');
    const msgEl = document.getElementById('build-toast-msg');
    if (!toast || !msgEl) return;
    msgEl.textContent = msg;
    toast.classList.remove('hidden');
    clearTimeout(window._toastTimer);
    window._toastTimer = setTimeout(() => toast.classList.add('hidden'), 2400);
  }

  window.MechForgeCart = {
    loadCart,
    saveCart,
    syncHeaderCart,
    showToast,
    addItem(item, qty = 1) {
      const cart = loadCart();
      const key = item.sku || item.id;
      const existing = cart.find(c => (c.sku || c.id) === key && c.price === item.price);
      if (existing) {
        existing.qty += qty;
      } else {
        cart.push({
          id: item.id,
          sku: item.sku || item.id,
          name: item.name,
          subtitle: item.subtitle || item.catalogBadge || '',
          price: item.price,
          qty: qty,
          image: item.image || 'images/prod_motherboard.jpg'
        });
      }
      saveCart(cart);
      showToast(item.name + ' added to Build Cart');
    },
    updateQty(index, delta) {
      const cart = loadCart();
      if (!cart[index]) return cart;
      cart[index].qty += delta;
      if (cart[index].qty <= 0) {
        cart.splice(index, 1);
      }
      saveCart(cart);
      return cart;
    },
    clearCart() {
      saveCart([]);
    }
  };

  document.addEventListener('DOMContentLoaded', () => {
    syncHeaderCart();
    syncThemeIcon();
  });
})();
