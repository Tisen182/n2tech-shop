<<<<<<< HEAD
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import Product, CartItem
import json

# Create tables
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)


def seed_products():
    """Seed the database with all N2TECH SHOP products"""
    db = SessionLocal()

    # Clear existing products and related data to ensure a clean seed
    db.query(CartItem).delete()
    db.query(Product).delete()
    db.commit()

    products_data = [
        {
            "id": 1,
            "name": "RTX 4090",
            "brand": "NVIDIA",
            "category": "gpu",
            "price": 1599.99,
            "old_price": 1799.99,
            "img": "images/product_gpu.png",
            "badge": "hot",
            "rating": 4.8,
            "reviews": 234,
            "description": "Flagship GPU for ultimate gaming performance and AI workloads.",
            "long_description": "The NVIDIA GeForce RTX 4090 is the ultimate GeForce GPU. It brings an enormous leap in performance, efficiency, and AI-powered graphics. Experience ultra-high performance gaming, incredibly detailed virtual worlds, unprecedented productivity, and new ways to create. It's powered by the NVIDIA Ada Lovelace architecture and comes with 24 GB of G6X memory to deliver the ultimate experience for gamers and creators.",
            "features": [
                "New Streaming Multiprocessors: Up to 2x performance and power efficiency",
                "Fourth-Gen Tensor Cores: Up to 2x AI performance",
                "Third-Gen RT Cores: Up to 2x ray tracing performance",
                "NVIDIA Ada Lovelace architecture",
                "NVIDIA DLSS 3 support",
                "Game Ready and NVIDIA Studio Drivers"
            ],
            "specs": {
                "Memory": "24GB GDDR6X",
                "Power Requirement": "450W (750W PSU recommended)",
                "Interface": "PCI Express 4.0",
                "Cores": "16384 CUDA Cores",
                "Boost Clock": "2.52 GHz",
                "Outputs": "3x DisplayPort 1.4a, 1x HDMI 2.1"
            }
        },
        {
            "id": 2,
            "name": "Intel Core i9-13900K",
            "brand": "Intel",
            "category": "cpu",
            "price": 589.99,
            "img": "images/product_cpu.png",
            "badge": "hot",
            "rating": 4.9,
            "reviews": 267,
            "description": "Top-tier gaming and workstation CPU with hybrid architecture.",
            "long_description": "13th Gen Intel Core i9-13900K desktop processor. Featuring Intel Adaptive Boost Technology, Intel Thermal Velocity Boost, Intel Turbo Boost Max Technology 3.0, and PCIe 5.0 & 4.0 support, DDR5 and DDR4 support, 13th Gen Intel Core i9 desktop processors are optimized for enthusiast gamers and serious creators and help deliver high performance.",
            "features": [
                "24 Cores & 32 Threads",
                "Hybrid Architecture: 8 Performance-cores & 16 Efficient-cores",
                "Intel Turbo Boost Max Technology 3.0 frequency of up to 5.8 GHz",
                "Compatible with Intel 600-series and 700-series chipset-based motherboards",
                "Unlocked for overclocking",
                "Integrated Intel UHD Graphics 770"
            ],
            "specs": {
                "Cores": "24 (8P + 16E)",
                "Threads": "32",
                "Boost Clock": "5.8GHz",
                "Socket": "LGA1700",
                "TDP": "125W (Base) / 253W (Max)",
                "Cache": "36MB L3, 32MB L2"
            }
        },
        {
            "id": 3,
            "name": "Samsung 990 Pro 2TB",
            "brand": "Samsung",
            "category": "ssd",
            "price": 199.99,
            "img": "images/product_ssd.png",
            "badge": "hot",
            "rating": 4.9,
            "reviews": 267,
            "description": "Fastest NVMe SSD available for gaming and professional workflows.",
            "long_description": "Reach max performance of PCIe 4.0. Experience longer-lasting, opponent-blasting speed. The in-house controller's smart heat control delivers supreme power efficiency while maintaining ferocious speed and performance, to always keep you at the top of your game.",
            "features": [
                "Sequential read speeds up to 7,450 MB/s",
                "Sequential write speeds up to 6,900 MB/s",
                "Energy efficient with smart heat control",
                "Samsung Magician Software for drive management",
                "World's #1 Flash Memory brand since 2003"
            ],
            "specs": {
                "Capacity": "2TB",
                "Interface": "PCIe Gen 4.0 x4, NVMe 2.0",
                "Form Factor": "M.2 (2280)",
                "Read Speed": "7,450 MB/s",
                "Write Speed": "6,900 MB/s",
                "Warranty": "5-Year Limited"
            }
        },
        {
            "id": 4,
            "name": "Logitech G Pro X Superlight",
            "brand": "Logitech",
            "category": "peripherals",
            "price": 149.99,
            "img": "images/product_gpu.png",
            "badge": "best",
            "rating": 4.9,
            "reviews": 512,
            "description": "Ultra-lightweight wireless gaming mouse trusted by pros.",
            "long_description": "Remove all obstacles in the way of winning with our lightest and fastest PRO mouse ever. The new weapon of choice for the world's top esports professional athletes, it weighs less than 63 grams and delivers glide with near zero friction.",
            "features": [
                "Ultra-lightweight at less than 63 grams",
                "LIGHTSPEED Wireless technology",
                "HERO 25K Sensor for sub-micron precision",
                "Large, zero-additive PTFE feet",
                "Carbon neutral certification"
            ],
            "specs": {
                "Weight": "< 63g",
                "Sensor": "HERO 25K",
                "DPI": "100 – 25,600",
                "Battery Life": "70h (constant motion)",
                "Buttons": "5",
                "Connectivity": "LIGHTSPEED Wireless"
            }
        },
        {
            "id": 5,
            "name": "Fractal Design North",
            "brand": "Fractal Design",
            "category": "case",
            "price": 149.99,
            "img": "images/product_case.png",
            "badge": "hot",
            "rating": 4.9,
            "reviews": 342,
            "description": "Elegant case with walnut front panel and superior airflow.",
            "long_description": "North reimagines the gaming PC, introducing natural materials and bespoke details to make gaming a stylish addition to the living space. Fusing design and airflow engineering, the case features fine-patterned mesh ventilation and an open front with real walnut or oak panels.",
            "features": [
                "Genuine walnut front panel",
                "Support for radiators up to 360 mm",
                "Included two 140 mm Aspect PWM fans",
                "Sleek and minimalist design",
                "Easy-to-clean high-airflow mesh"
            ],
            "specs": {
                "Material": "Steel / Walnut",
                "Form Factor": "ATX / mATX / ITX",
                "GPU Clearance": "355 mm",
                "CPU Cooler Clearance": "170 mm",
                "Dimensions": "447 x 215 x 469 mm",
                "Weight": "7.6 kg"
            }
        },
        {
            "id": 6,
            "name": "RTX 4070 Super",
            "brand": "NVIDIA",
            "category": "gpu",
            "price": 599.99,
            "img": "images/product_gpu.png",
            "rating": 4.6,
            "reviews": 112,
            "description": "Great 1440p performer",
            "long_description": "The GeForce RTX 4070 Super features 7168 CUDA cores and 12GB of GDDR6X memory, making it a powerhouse for 1440p gaming with DLSS 3.5 support.",
            "features": ["DLSS 3.5 support", "Efficient Ada architecture", "Great 1440p performance"],
            "specs": {"Memory": "12GB GDDR6X", "TDP": "220W", "Interface": "PCIe 4.0", "Cores": "7168"}
        },
        {
            "id": 7,
            "name": "RX 7700 XT",
            "brand": "AMD",
            "category": "gpu",
            "price": 449.99,
            "img": "images/product_gpu.png",
            "rating": 4.4,
            "reviews": 88,
            "description": "Excellent value 1440p card",
            "long_description": "AMD Radeon RX 7700 XT offers 12GB VRAM and RDNA 3 architecture, delivering high-speed gaming and incredible visuals at 1440p.",
            "features": ["RDNA 3 architecture", "12GB GDDR6", "FSR 3 support"],
            "specs": {"Memory": "12GB GDDR6", "TDP": "245W", "Interface": "PCIe 4.0", "Stream Processors": "3456"}
        },
        {
            "id": 8,
            "name": "Ryzen 5 7600X",
            "brand": "AMD",
            "category": "cpu",
            "price": 229.99,
            "img": "images/product_cpu.png",
            "rating": 4.7,
            "reviews": 310,
            "description": "The best entry-level AM5 CPU",
            "long_description": "The AMD Ryzen 5 7600X features 6 cores and 12 threads, based on the Zen 4 architecture, offering exceptional single-core performance for gaming.",
            "features": ["Zen 4 architecture", "PCIe 5.0 support", "AM5 socket compatibility"],
            "specs": {"Cores": "6", "Threads": "12", "Boost": "5.3GHz", "Socket": "AM5", "TDP": "105W"}
        },
        {
            "id": 9,
            "name": "Core i5-14600K",
            "brand": "Intel",
            "category": "cpu",
            "price": 319.99,
            "img": "images/product_cpu.png",
            "rating": 4.8,
            "reviews": 205,
            "description": "Solid gaming performance",
            "long_description": "Intel's 14th Gen i5 offering balanced performance with its hybrid architecture, perfect for mid-range gaming builds.",
            "features": ["14 cores (6P + 8E)", "Up to 5.3GHz", "DDR5 support"],
            "specs": {"Cores": "14", "Threads": "20", "Socket": "LGA1700", "Boost": "5.3GHz", "Cache": "24MB L3"}
        },
        {
            "id": 10,
            "name": "B760M Gaming X",
            "brand": "Gigabyte",
            "category": "mobo",
            "price": 159.99,
            "img": "images/product_mobo.png",
            "rating": 4.5,
            "reviews": 45,
            "description": "Affordable LGA1700 motherboard",
            "long_description": "Feature-rich Micro-ATX board supporting 12th, 13th, and 14th Gen Intel processors with DDR5 support.",
            "features": ["Hybrid VRM design", "PCIe 4.0 support", "2.5GbE LAN"],
            "specs": {"Socket": "LGA1700", "Form": "Micro-ATX", "RAM": "DDR5", "M.2 Slots": "2"}
        },
        {
            "id": 11,
            "name": "X670E Aorus Master",
            "brand": "Gigabyte",
            "category": "mobo",
            "price": 499.99,
            "img": "images/product_mobo.png",
            "rating": 4.8,
            "reviews": 60,
            "description": "Premium AM5 board",
            "long_description": "High-end X670E motherboard with robust power delivery for extreme Ryzen 7000/8000 series overclocking.",
            "features": ["Twin 16+2+2 phase VRM", "PCIe 5.0 GPU & M.2", "WIFI 6E"],
            "specs": {"Socket": "AM5", "Form": "E-ATX", "Chipset": "X670E", "RAM": "DDR5", "USB Ports": "12"}
        },
        {
            "id": 12,
            "name": "Vengeance LPX 16GB",
            "brand": "Corsair",
            "category": "ram",
            "price": 69.99,
            "img": "images/product_ram.png",
            "rating": 4.6,
            "reviews": 550,
            "description": "Compact DDR4 memory",
            "long_description": "Reliable and high-performance DDR4 memory with a low-profile heat spreader for wide compatibility.",
            "features": ["Low-profile design", "Aluminum heat spreader", "XMP 2.0 support"],
            "specs": {"Capacity": "16GB (2x8GB)", "Speed": "3200MHz", "Type": "DDR4", "Latency": "CL16"}
        },
        {
            "id": 13,
            "name": "Fury Renegade 32GB",
            "brand": "Kingston",
            "category": "ram",
            "price": 189.99,
            "img": "images/product_ram.png",
            "rating": 4.8,
            "reviews": 120,
            "description": "Fast DDR5 performance",
            "long_description": "High-speed DDR5 memory designed for the latest Intel and AMD platforms with aggressive heat spreader design.",
            "features": ["High speed low latency", "Intel XMP 3.0", "On-die ECC"],
            "specs": {"Capacity": "32GB (2x16GB)", "Speed": "6000MHz", "Type": "DDR5", "Latency": "CL32"}
        },
        {
            "id": 14,
            "name": "980 Pro 1TB",
            "brand": "Samsung",
            "category": "ssd",
            "price": 99.99,
            "img": "images/product_ssd.png",
            "rating": 4.8,
            "reviews": 890,
            "description": "Reliable Gen4 storage",
            "long_description": "The 980 Pro provides lightning-fast speeds for demanding applications and smooth gaming experiences.",
            "features": ["7000MB/s reads", "Nickel-coated controller", "Thermal control"],
            "specs": {"Capacity": "1TB", "Interface": "PCIe 4.0", "DRAM": "Yes", "MTBF": "1.5 Million Hours"}
        },
        {
            "id": 15,
            "name": "Crucial P3 2TB",
            "brand": "Crucial",
            "category": "ssd",
            "price": 109.99,
            "img": "images/product_ssd.png",
            "rating": 4.4,
            "reviews": 340,
            "description": "High capacity budget SSD",
            "long_description": "Large capacity NVMe storage at an affordable price point, ideal for game libraries and secondary storage.",
            "features": ["Great value", "3500MB/s reads", "5-year warranty"],
            "specs": {"Capacity": "2TB", "Interface": "PCIe 3.0", "Form": "M.2", "Endurance": "440 TBW"}
        },
        {
            "id": 16,
            "name": "Hyper 212 Black",
            "brand": "Cooler Master",
            "category": "cooling",
            "price": 45.99,
            "img": "images/product_cooling.png",
            "rating": 4.5,
            "reviews": 420,
            "description": "The classic air cooler",
            "long_description": "A refreshed take on the legendary air cooler, now in a sleek black finish with improved mounting hardware.",
            "features": ["4 Direct Contact heat pipes", "Silencio FP120 fan", "Universal mounting"],
            "specs": {"Type": "Air", "Height": "159mm", "Fans": "1x 120mm", "Socket Support": "Multi"}
        },
        {
            "id": 17,
            "name": "Liquid Freezer II 360",
            "brand": "Arctic",
            "category": "cooling",
            "price": 129.99,
            "img": "images/product_cooling.png",
            "rating": 4.9,
            "reviews": 210,
            "description": "Superior AIO cooling",
            "long_description": "Highly acclaimed liquid cooler known for its thick radiator and integrated VRM fan for superior motherboard cooling.",
            "features": ["VRM cooling fan", "Thick 38mm radiator", "Efficient pump"],
            "specs": {"Type": "AIO", "Radiator": "360mm", "Fans": "3x 120mm", "Warranty": "6 Years"}
        },
        {
            "id": 18,
            "name": "RM850x Gold",
            "brand": "Corsair",
            "category": "psu",
            "price": 149.99,
            "img": "images/product_psu.png",
            "rating": 4.8,
            "reviews": 305,
            "description": "Whisper quiet operation",
            "long_description": "Fully modular power supply with 80 PLUS Gold efficiency and magnetic levitation fans for quiet, reliable power.",
            "features": ["80+ Gold efficiency", "Fully modular", "10-year warranty"],
            "specs": {"Wattage": "850W", "Rating": "Gold", "Cables": "Modular", "Fan": "135mm ML"}
        },
        {
            "id": 19,
            "name": "SuperNOVA 750 GT",
            "brand": "EVGA",
            "category": "psu",
            "price": 119.99,
            "img": "images/product_psu.png",
            "rating": 4.6,
            "reviews": 150,
            "description": "Reliable modular PSU",
            "long_description": "Compact and reliable power supply with 80 PLUS Gold certification and an auto-ECO mode for silent operation.",
            "features": ["80+ Gold", "Fluid Dynamic Bearing fan", "Compact size"],
            "specs": {"Wattage": "750W", "Rating": "Gold", "Cables": "Modular", "Warranty": "7 Years"}
        },
        {
            "id": 20,
            "name": "H5 Flow",
            "brand": "NZXT",
            "category": "case",
            "price": 94.99,
            "img": "images/product_case.png",
            "rating": 4.7,
            "reviews": 280,
            "description": "Compact airflow case",
            "long_description": "Mid-tower case featuring a perforated front panel for maximum airflow and a dedicated GPU cooling fan.",
            "features": ["High-airflow mesh", "Intuitive cable management", "Sleek NZXT look"],
            "specs": {"Size": "Mid-Tower", "Fans": "2x 120mm included", "GPU": "365mm", "Radiator Support": "280mm"}
        },
        {
            "id": 21,
            "name": "4000D Airflow",
            "brand": "Corsair",
            "category": "case",
            "price": 104.99,
            "img": "images/product_case.png",
            "rating": 4.8,
            "reviews": 950,
            "description": "Industry standard for airflow",
            "long_description": "The 4000D Airflow is a distinctive, high-airflow optimized mid-tower ATX case with easy cable management and exceptional cooling.",
            "features": ["RapidRoute cable management", "High-airflow front panel", "Two 120mm AirGuide fans"],
            "specs": {"Size": "Mid-Tower", "Fans": "2 included", "Radiator": "Up to 360mm", "Weight": "7.8kg"}
        },
        {
            "id": 22,
            "name": "DeathAdder V3 Pro",
            "brand": "Razer",
            "category": "peripherals",
            "price": 159.99,
            "img": "images/product_peripherals_mouse.png",
            "rating": 4.7,
            "reviews": 410,
            "description": "Ergonomic gaming mouse",
            "long_description": "The Razer DeathAdder V3 Pro is refined for competitive play, featuring ultra-lightweight design and cutting-edge sensor technology.",
            "features": ["63g lightweight design", "Focus Pro 30K Optical Sensor", "90 hours battery"],
            "specs": {"Weight": "63g", "Sensor": "30K Optical", "Buttons": "5", "DPI": "30000"}
        },
        {
            "id": 23,
            "name": "K70 Core",
            "brand": "Corsair",
            "category": "peripherals",
            "price": 99.99,
            "img": "images/product_peripherals_keyboard.png",
            "rating": 4.5,
            "reviews": 130,
            "description": "Responsive mechanical feel",
            "long_description": "A full-sized mechanical gaming keyboard with CORSAIR MLX Red linear switches and multi-function rotary dial.",
            "features": ["Linear Red switches", "Rotary dial", "Aluminum top plate"],
            "specs": {"Type": "Mechanical", "Layout": "Full Size", "Switches": "Red", "RGB": "Per-key"}
        },
        {
            "id": 24,
            "name": "G27Q Monitor",
            "brand": "Gigabyte",
            "category": "peripherals",
            "price": 299.99,
            "img": "images/product_peripherals_monitor.png",
            "rating": 4.6,
            "reviews": 220,
            "description": "1440p 144Hz Gaming",
            "long_description": "27-inch IPS panel with 1440p resolution and 144Hz refresh rate, perfect for both competitive and cinematic gaming.",
            "features": ["IPS Panel", "144Hz refresh rate", "1ms response time"],
            "specs": {"Resolution": "2560x1440", "Panel": "IPS", "Size": "27 inch", "Refresh": "144Hz"}
        },
        {
            "id": 25,
            "name": "QuietComfort 45",
            "brand": "Bose",
            "category": "peripherals",
            "price": 329.99,
            "img": "images/product_peripherals_headset.png",
            "rating": 4.8,
            "reviews": 600,
            "description": "Exceptional comfort",
            "long_description": "The latest version of the iconic headphones, with best-in-class noise cancelling performance and premium comfort.",
            "features": ["World-class noise cancelling", "High-fidelity audio", "24 hours battery"],
            "specs": {"Type": "Over-ear", "Noise Cancelling": "Yes", "Battery": "24h", "Bluetooth": "5.1"}
        },
        {
            "id": 26,
            "name": "RTX 4080 Super",
            "brand": "NVIDIA",
            "category": "gpu",
            "price": 999.99,
            "img": "images/product_gpu.png",
            "badge": "hot",
            "rating": 4.8,
            "reviews": 142,
            "description": "Ultimate 4K gaming powerhouse with superb ray tracing support.",
            "long_description": "Supercharge your PC with the NVIDIA GeForce RTX 4080 Super. Bring your games and creative projects to life with accelerated ray tracing and AI-powered graphics. It is powered by the ultra-efficient Ada Lovelace architecture and 16GB of super-fast GDDR6X memory.",
            "features": [
                "Ada Lovelace Architecture",
                "DLSS 3 Frame Generation",
                "16GB GDDR6X 256-bit VRAM",
                "Ideal for 4K Ultra gaming settings"
            ],
            "specs": {
                "Memory": "16GB GDDR6X",
                "Cores": "10240 CUDA Cores",
                "Interface": "PCIe 4.0",
                "TDP": "320W"
            }
        },
        {
            "id": 27,
            "name": "Ryzen 7 7800X3D",
            "brand": "AMD",
            "category": "cpu",
            "price": 389.99,
            "img": "images/product_cpu.png",
            "badge": "hot",
            "rating": 4.9,
            "reviews": 520,
            "description": "The undisputed king of gaming CPUs with 3D V-Cache.",
            "long_description": "The AMD Ryzen 7 7800X3D is the ultimate gaming processor, equipped with AMD 3D V-Cache technology for massive gaming performance boosts. With 8 cores and 16 threads, it delivers unbelievable frame rates and incredibly smooth gaming performance.",
            "features": [
                "AMD 3D V-Cache Technology",
                "8 Cores & 16 Threads, fully unlocked",
                "Built for AMD AM5 Socket platform",
                "Outstanding power efficiency in games"
            ],
            "specs": {
                "Cores": "8",
                "Threads": "16",
                "Socket": "AM5",
                "L3 Cache": "96MB",
                "TDP": "120W"
            }
        },
        {
            "id": 28,
            "name": "WD Black SN850X 2TB",
            "brand": "Western Digital",
            "category": "ssd",
            "price": 159.99,
            "img": "images/product_ssd.png",
            "rating": 4.8,
            "reviews": 312,
            "description": "Top-tier PCIe Gen4 gaming SSD with lightning-fast speeds.",
            "long_description": "Crush load times and slash throttling with the WD_BLACK SN850X NVMe SSD. Achieve top-tier PCIe Gen4 speeds up to 7,300MB/s to give you elite performance and ridiculously fast loading times for an absolute competitive edge.",
            "features": [
                "Extremely high read speeds up to 7,300 MB/s",
                "Game Mode 2.0 for automatic performance optimizations",
                "Near-zero load times for intensive games",
                "High reliability backed by WD Black"
            ],
            "specs": {
                "Capacity": "2TB",
                "Interface": "PCIe Gen4 x4, NVMe 1.4",
                "Read Speed": "7,300 MB/s",
                "Write Speed": "6,600 MB/s",
                "TBW": "1200"
            }
        },
        {
            "id": 29,
            "name": "Lian Li O11 Dynamic EVO",
            "brand": "Lian Li",
            "category": "case",
            "price": 169.99,
            "img": "images/product_case.png",
            "badge": "best",
            "rating": 4.9,
            "reviews": 421,
            "description": "Iconic dual-chamber modular PC case optimized for water cooling.",
            "long_description": "The Lian Li O11 Dynamic EVO is the evolution of the famous O11D case. Featuring dual-chamber design, reversible orientation option, multi-directional airflow, and dual-PSU capability, it is the ultimate case for custom water cooling and showpiece builds.",
            "features": [
                "Modular dual-chamber structure",
                "Reversible configuration design",
                "Panoramic tempered glass windows",
                "Support for up to three 360mm radiators"
            ],
            "specs": {
                "Size": "Mid-Tower",
                "Form Factor": "E-ATX / ATX / Micro-ATX",
                "Materials": "Aluminum / Steel / Tempered Glass",
                "Dimensions": "459 x 285 x 465 mm",
                "GPU Clearance": "422 mm"
            }
        },
        {
            "id": 30,
            "name": "Seasonic Focus GX-850",
            "brand": "Seasonic",
            "category": "psu",
            "price": 139.99,
            "img": "images/product_psu.png",
            "rating": 4.7,
            "reviews": 180,
            "description": "Highly reliable 80+ Gold fully modular PSU with compact design.",
            "long_description": "The Seasonic Focus GX-850 is a top-performing power supply featuring 80 PLUS Gold efficiency, fully modular cables, flat black cabling, and a compact 140mm depth. Backed by Seasonic's industry-leading 10-year warranty.",
            "features": [
                "80 PLUS Gold certified efficiency",
                "Fully modular cable system",
                "Premium hybrid fan control (silent operation)",
                "Tight voltage regulation and low ripple"
            ],
            "specs": {
                "Wattage": "850W",
                "Rating": "80+ Gold",
                "Cables": "Fully Modular",
                "Fan Size": "120mm FDB",
                "Warranty": "10 Years"
            }
        },
        {
            "id": 31,
            "name": "iCUE H150i Elite Capellix",
            "brand": "Corsair",
            "category": "cooling",
            "price": 189.99,
            "img": "images/product_cooling.png",
            "badge": "hot",
            "rating": 4.7,
            "reviews": 294,
            "description": "Stunning 360mm RGB liquid CPU cooler with high-performance pump.",
            "long_description": "The Corsair iCUE H150i ELITE CAPELLIX Liquid CPU Cooler delivers powerful, low-noise cooling for your CPU, with a massive 360mm radiator, three CORSAIR ML120 RGB Magnetic Levitation PWM fans, and an ultra-bright CAPELLIX RGB pump head.",
            "features": [
                "Ultra-bright CAPELLIX RGB LED pump head",
                "Includes Corsair iCUE Commander CORE controller",
                "Three 120mm Magnetic Levitation PWM fans",
                "Powerful Corsair iCUE software control"
            ],
            "specs": {
                "Type": "AIO Liquid Cooler",
                "Radiator Size": "360mm",
                "Fans": "3x 120mm Magnetic Levitation",
                "Noise Level": "10 - 36 dBA",
                "Intel Socket": "LGA 1700, 1200, 115X",
                "AMD Socket": "AM5, AM4"
            }
        },
        {
            "id": 32,
            "name": "ROG Strix B650-A Gaming WiFi",
            "brand": "ASUS",
            "category": "mobo",
            "price": 229.99,
            "img": "images/product_mobo.png",
            "rating": 4.6,
            "reviews": 98,
            "description": "Sleek white-themed AM5 motherboard with PCIe 5.0 and robust power.",
            "long_description": "The ASUS ROG Strix B650-A Gaming WiFi provides rock-solid performance with 12+2 power stages, DDR5 memory support, and PCIe 5.0 M.2 slots. Wrapped in beautiful silver and white heatsinks, it is perfect for white-themed gaming rigs.",
            "features": [
                "12+2 power stages with alloy chokes",
                "PCIe 5.0 slot for ultra-fast M.2 SSDs",
                "Onboard WiFi 6E and Intel 2.5Gb Ethernet",
                "Two-Way AI Noise Cancelation for clear voice"
            ],
            "specs": {
                "Socket": "AM5",
                "Chipset": "AMD B650",
                "Form Factor": "ATX",
                "RAM": "DDR5 (Up to 7600+ O.C.)",
                "M.2 Slots": "3 slots (1x PCIe 5.0, 2x PCIe 4.0)"
            }
        },
        {
            "id": 33,
            "name": "Trident Z5 RGB 32GB",
            "brand": "G.Skill",
            "category": "ram",
            "price": 124.99,
            "img": "images/product_ram.png",
            "rating": 4.8,
            "reviews": 324,
            "description": "Premium high-speed DDR5 memory with customizable RGB lightbar.",
            "long_description": "Trident Z5 RGB series DDR5 memory is G.Skill's flagship memory kits designed for ultra-high overclocked performance on next-gen platforms. Featuring a sleek, streamlined aluminum heatspreader and customizable RGB lighting, it is the premier choice for enthusiasts.",
            "features": [
                "Designed for high-end gaming and overclocking",
                "Customizable RGB lighting support via motherboard software",
                "Premium brushed aluminum sleek heatspreader",
                "Intel XMP 3.0 profile support"
            ],
            "specs": {
                "Capacity": "32GB (2x16GB)",
                "Speed": "6000MHz",
                "Timing": "CL36-36-36-96",
                "Type": "DDR5",
                "Voltage": "1.35V"
            }
        },
        {
            "id": 34,
            "name": "RX 7800 XT",
            "brand": "AMD",
            "category": "gpu",
            "price": 499.99,
            "img": "images/product_gpu.png",
            "badge": "sale",
            "rating": 4.7,
            "reviews": 245,
            "description": "High-performance 1440p graphics card with 16GB VRAM.",
            "long_description": "Experience incredible performance, visuals, and efficiency when gaming and streaming with the AMD Radeon RX 7800 XT graphics card, powered by the AMD RDNA 3 architecture. Set your sights on elite 1440p gaming configurations.",
            "features": [
                "High-performance RDNA 3 chiplets",
                "Generous 16GB GDDR6 dedicated memory",
                "AMD FidelityFX Super Resolution (FSR) 3",
                "AV1 hardware encoding support"
            ],
            "specs": {
                "Memory": "16GB GDDR6",
                "Boost Clock": "2.43 GHz",
                "TDP": "263W",
                "Stream Processors": "3840"
            }
        },
        {
            "id": 35,
            "name": "Ryzen 9 7950X",
            "brand": "AMD",
            "category": "cpu",
            "price": 549.99,
            "img": "images/product_cpu.png",
            "rating": 4.8,
            "reviews": 198,
            "description": "Ultimate 16-core processing powerhouse for creators and gamers.",
            "long_description": "The AMD Ryzen 9 7950X is the ultimate creator processor, packed with 16 cores and 32 threads to blast through heavy 3D rendering, video encoding, and complex code compiling, while delivering top-tier gaming performance.",
            "features": [
                "16 Cores and 32 processing threads",
                "Unlocked for custom performance tuning",
                "AM5 Socket platform, PCIe 5.0 and DDR5 support",
                "Blazing fast boost frequencies up to 5.7 GHz"
            ],
            "specs": {
                "Cores": "16",
                "Threads": "32",
                "Base Clock": "4.5 GHz",
                "Boost Clock": "5.7 GHz",
                "TDP": "170W",
                "Socket": "AM5"
            }
        },
        {
            "id": 36,
            "name": "MAG Z790 Tomahawk WiFi",
            "brand": "MSI",
            "category": "mobo",
            "price": 259.99,
            "img": "images/product_mobo.png",
            "rating": 4.7,
            "reviews": 156,
            "description": "Robust Z790 board with massive VRM cooling and premium connectivity.",
            "long_description": "The MSI MAG Z790 Tomahawk WiFi is built to dominate, offering a robust 16+1+1 Duet Rail Power System, heavy plated VRM heatsinks, DDR5 memory support, four PCIe 4.0 M.2 slots, and premium WiFi 6E for elite reliability.",
            "features": [
                "16+1+1 Duet Rail Power System with Smart Power Stages",
                "Four onboard PCIe 4.0 M.2 slots with Shield Frozr",
                "Premium thermal layout and server-grade PCB",
                "Lightning fast USB 3.2 Gen 2x2 20Gbps Type-C"
            ],
            "specs": {
                "Socket": "LGA1700",
                "Chipset": "Intel Z790",
                "Form Factor": "ATX",
                "RAM": "DDR5 (Up to 7200+ O.C.)",
                "LAN": "2.5Gb Ethernet + WiFi 6E"
            }
        },
        {
            "id": 37,
            "name": "Vengeance RGB DDR5 32GB",
            "brand": "Corsair",
            "category": "ram",
            "price": 119.99,
            "img": "images/product_ram.png",
            "rating": 4.6,
            "reviews": 184,
            "description": "Stunning dynamic RGB lighting with outstanding DDR5 performance.",
            "long_description": "CORSAIR VENGEANCE RGB DDR5 memory delivers DDR5 performance, higher frequencies, and greater capacities optimized for Intel motherboards, while illuminating your PC with dynamic, individually addressable ten-zone RGB lighting.",
            "features": [
                "Ten-zone dynamic addressable RGB lighting",
                "Onboard voltage regulation for easier overclocking",
                "Custom Intel XMP 3.0 profiles",
                "Optimized for modern Intel and AMD systems"
            ],
            "specs": {
                "Capacity": "32GB (2x16GB)",
                "Speed": "6000MHz",
                "Type": "DDR5",
                "Latency": "CL36",
                "Voltage": "1.35V"
            }
        },
        {
            "id": 38,
            "name": "Crucial T700 Gen5 1TB",
            "brand": "Crucial",
            "category": "ssd",
            "price": 179.99,
            "img": "images/product_ssd.png",
            "badge": "new",
            "rating": 4.8,
            "reviews": 54,
            "description": "Blazing fast PCIe Gen5 NVMe storage with next-gen read speeds.",
            "long_description": "Experience the absolute cutting edge of storage with the Crucial T700 PCIe 5.0 NVMe SSD. Delivering breathtaking sequential read speeds up to 11,700MB/s, it is nearly double the speed of top-tier Gen4 SSDs for instantaneous game loading.",
            "features": [
                "Unbelievable Gen5 speeds up to 11,700 MB/s",
                "Microsoft DirectStorage optimized for faster gaming",
                "Backwards compatible with PCIe Gen3 and Gen4 slots",
                "232-layer TLC NAND technology"
            ],
            "specs": {
                "Capacity": "1TB",
                "Interface": "PCIe Gen 5.0 x4, NVMe 2.0",
                "Read Speed": "11,700 MB/s",
                "Write Speed": "9,500 MB/s",
                "TBW": "600"
            }
        },
        {
            "id": 39,
            "name": "Noctua NH-D15",
            "brand": "Noctua",
            "category": "cooling",
            "price": 109.99,
            "img": "images/product_cooling.png",
            "rating": 4.9,
            "reviews": 850,
            "description": "The legendary champion of dual-tower quiet air cooling.",
            "long_description": "The Noctua NH-D15 is a premium-quality dual-tower CPU cooler built to satisfy elite silent-cooling enthusiasts. Featuring two premium NF-A15 140mm fans, six heatpipes, and the renowned SecuFirm2 mounting system, it rivals many AIO liquid coolers.",
            "features": [
                "State-of-the-art 6-heatpipe dual-tower design",
                "Dual NF-A15 140mm quiet fans with PWM support",
                "Exceptional quietness and massive heat dissipation",
                "6-year manufacturer warranty"
            ],
            "specs": {
                "Type": "Dual-Tower Air Cooler",
                "Height": "165 mm",
                "Fans": "2x 140mm NF-A15 PWM",
                "Noise Level": "19.2 - 24.6 dBA",
                "Socket Compatibility": "Intel LGA1700/1200/115X, AMD AM5/AM4"
            }
        },
        {
            "id": 40,
            "name": "EVGA SuperNOVA 1000 G6",
            "brand": "EVGA",
            "category": "psu",
            "price": 199.99,
            "img": "images/product_psu.png",
            "rating": 4.8,
            "reviews": 110,
            "description": "Compact 1000W 80+ Gold power supply with exceptional ripple control.",
            "long_description": "The EVGA SuperNOVA G6 power supplies feature an updated design with highly refined internals, solid-state capacitors, and a premium 135mm Fluid Dynamic Bearing fan. Extremely compact at 140mm depth, it delivers rock-solid 1000W output.",
            "features": [
                "80 PLUS Gold certified efficiency",
                "100% Japanese Capacitors on main board",
                "Ultra-compact 140mm chassis size",
                "Eco-mode fan switch for completely silent low load"
            ],
            "specs": {
                "Wattage": "1000W",
                "Rating": "80+ Gold",
                "Cables": "Fully Modular",
                "Fan Size": "135mm FDB",
                "Warranty": "10 Years"
            }
        },
        {
            "id": 41,
            "name": "NZXT H9 Flow",
            "brand": "NZXT",
            "category": "case",
            "price": 159.99,
            "img": "images/product_case.png",
            "badge": "hot",
            "rating": 4.8,
            "reviews": 215,
            "description": "Panoramic dual-chamber mid-tower airflow case with wrap-around glass.",
            "long_description": "The NZXT H9 Flow is designed to cool powerful GPUs with massive thermal capability. It features a seamless wrap-around tempered glass panel for a breathtaking look at components, dual-chamber layout, and outstanding airflow with pre-installed fans.",
            "features": [
                "Seamless wrap-around tempered glass panel",
                "Dual-chamber design for clean cable routing",
                "Perforated top panel for maximum thermal exhaust",
                "Pre-installed four 120mm quiet airflow fans"
            ],
            "specs": {
                "Size": "Mid-Tower",
                "Form Factor": "ATX / Micro-ATX / Mini-ITX",
                "Materials": "SGCC Steel / Tempered Glass",
                "GPU Clearance": "435 mm",
                "Radiator Support": "Up to 360mm top/side/bottom"
            }
        },
        {
            "id": 42,
            "name": "SteelSeries Apex Pro TKL",
            "brand": "SteelSeries",
            "category": "peripherals",
            "price": 189.99,
            "img": "images/product_peripherals_keyboard.png",
            "badge": "best",
            "rating": 4.8,
            "reviews": 310,
            "description": "The world's fastest mechanical gaming keyboard with adjustable switches.",
            "long_description": "The SteelSeries Apex Pro TKL features OmniPoint 2.0 adjustable mechanical switches, delivering 11x faster response and 10x swifter actuation. Fully customize the actuation point of every key from a hair-trigger 0.2mm to 3.8mm.",
            "features": [
                "OmniPoint 2.0 adjustable mechanical switches",
                "Built-in smart OLED display for profile monitoring",
                "Aircraft-grade aluminum frame construction",
                "Premium magnetic wrist rest included"
            ],
            "specs": {
                "Type": "Mechanical",
                "Form Factor": "TKL (Tenkeyless)",
                "Switches": "OmniPoint 2.0 (Adjustable)",
                "RGB": "Per-Key RGB",
                "Actuation": "0.2mm to 3.8mm"
            }
        },
        {
            "id": 43,
            "name": "Keychron Q1 Pro",
            "brand": "Keychron",
            "category": "peripherals",
            "price": 199.99,
            "img": "images/product_peripherals_keyboard.png",
            "rating": 4.9,
            "reviews": 78,
            "description": "Premium full-metal wireless custom mechanical keyboard.",
            "long_description": "The Keychron Q1 Pro is a premium all-aluminum wireless mechanical keyboard. With a double-gasket design, custom sound absorbing foams, hot-swappable switches, and QMK/VIA key remapping support, it is the ultimate typing tool.",
            "features": [
                "Full CNC machined aluminum premium body",
                "Bluetooth 5.1 & Wired dual connectivity modes",
                "Double-Gasket mount structure for flexible typing feel",
                "QMK/VIA open-source firmware compatibility"
            ],
            "specs": {
                "Type": "Custom Mechanical",
                "Form Factor": "75% Layout",
                "Switches": "Keychron K Pro Red (Linear)",
                "Hot-Swappable": "Yes (5-pin & 3-pin)",
                "Body": "CNC Aluminum"
            }
        },
        {
            "id": 44,
            "name": "ASUS ROG Swift PG27AQDM",
            "brand": "ASUS",
            "category": "peripherals",
            "price": 899.99,
            "img": "images/product_peripherals_monitor.png",
            "badge": "hot",
            "rating": 4.9,
            "reviews": 115,
            "description": "Stunning 27-inch 1440p 240Hz OLED gaming monitor.",
            "long_description": "The ROG Swift OLED PG27AQDM features a 27-inch 1440p OLED panel with a blazing 240Hz refresh rate and a near-instant 0.03ms response time. Boasting a highly efficient custom heatsink, it reduces burn-in risk and delivers 17% higher peak brightness.",
            "features": [
                "27-inch WQHD (2560x1440) OLED panel",
                "Blazing 240Hz refresh rate, 0.03ms response time",
                "Intelligent cooling system to prevent burn-in",
                "HDR10 support and 1000 nits peak brightness"
            ],
            "specs": {
                "Size": "27 inch",
                "Panel Type": "OLED",
                "Resolution": "2560 x 1440 (WQHD)",
                "Refresh Rate": "240Hz",
                "Response Time": "0.03ms (GtG)",
                "Sync Tech": "G-Sync / FreeSync Compatible"
            }
        },
        {
            "id": 45,
            "name": "BlackShark V2 Pro",
            "brand": "Razer",
            "category": "peripherals",
            "price": 179.99,
            "img": "images/product_peripherals_headset.png",
            "rating": 4.7,
            "reviews": 432,
            "description": "Ultimate wireless esports gaming headset with studio microphone.",
            "long_description": "If esports is your calling, answer it with the Razer BlackShark V2 Pro. Featuring Razer HyperSpeed Wireless, custom Triforce Titanium 50mm drivers, and a brand-new super-wideband studio-quality microphone, it is the premier competitive headset.",
            "features": [
                "Razer HyperSpeed Wireless technology for lossless audio",
                "Razer TriForce Titanium 50mm Drivers",
                "Next-gen super-wideband detachable microphone",
                "Advanced passive noise isolation padding"
            ],
            "specs": {
                "Type": "Over-Ear Wireless",
                "Drivers": "50mm Titanium",
                "Microphone": "Detachable 9.9mm Cardioid",
                "Battery": "Up to 70 hours",
                "Weight": "320g"
            }
        },
        {
            "id": 46,
            "name": "Logitech G502 X Plus",
            "brand": "Logitech",
            "category": "peripherals",
            "price": 159.99,
            "img": "images/product_peripherals_mouse.png",
            "rating": 4.7,
            "reviews": 290,
            "description": "Iconic gaming mouse with hybrid optical-mechanical switches and RGB.",
            "long_description": "The Logitech G502 X Plus is the latest iteration of the world's most popular gaming mouse. Redesigned with hybrid LIGHTFORCE optical-mechanical switches, LIGHTSPEED wireless protocol, and customizable active RGB lighting.",
            "features": [
                "LIGHTFORCE hybrid optical-mechanical switches",
                "LIGHTSPEED wireless connectivity with 68% faster response",
                "HERO 25K sub-micron precision gaming sensor",
                "Dual-mode hyper-fast scroll wheel"
            ],
            "specs": {
                "Sensor": "HERO 25K",
                "DPI": "100 - 25,600",
                "Battery": "Up to 120 hours (RGB off)",
                "RGB": "8-Zone Active RGB",
                "Weight": "106g"
            }
        },
        {
            "id": 47,
            "name": "RTX 4060",
            "brand": "NVIDIA",
            "category": "gpu",
            "price": 299.99,
            "img": "images/product_gpu.png",
            "rating": 4.5,
            "reviews": 310,
            "description": "Efficient 1080p gaming with DLSS 3 frame generation.",
            "long_description": "The NVIDIA GeForce RTX 4060 delivers incredible performance for gamers and creators at 1080p. Enjoy immersive ray-traced graphics and ultra-high framerates with DLSS 3 support, while consuming extremely low power.",
            "features": [
                "Ada Lovelace high-efficiency architecture",
                "NVIDIA DLSS 3 Frame Generation",
                "8GB GDDR6 128-bit memory",
                "Extremely low power usage (115W gaming average)"
            ],
            "specs": {
                "Memory": "8GB GDDR6",
                "Cores": "3072 CUDA Cores",
                "Interface": "PCIe 4.0 x8",
                "TDP": "115W"
            }
        },
        {
            "id": 48,
            "name": "RX 7900 XTX",
            "brand": "AMD",
            "category": "gpu",
            "price": 929.99,
            "img": "images/product_gpu.png",
            "badge": "hot",
            "rating": 4.8,
            "reviews": 185,
            "description": "AMD's flagship graphics card with massive 24GB VRAM and RDNA 3.",
            "long_description": "Experience unprecedented 4K performance and visuals with the AMD Radeon RX 7900 XTX graphics card, featuring 24GB of ultra-fast GDDR6 memory, next-generation AMD RDNA 3 architecture, and advanced ray-tracing acceleration.",
            "features": [
                "AMD RDNA 3 chiplet architecture",
                "Massive 24GB GDDR6 VRAM",
                "DisplayPort 2.1 support for ultra-high refresh rates",
                "AV1 dual hardware encoders"
            ],
            "specs": {
                "Memory": "24GB GDDR6",
                "Bus Width": "384-bit",
                "Boost Clock": "2.50 GHz",
                "TDP": "355W"
            }
        },
        {
            "id": 49,
            "name": "Corsair SF750 SFX",
            "brand": "Corsair",
            "category": "psu",
            "price": 179.99,
            "img": "images/product_psu.png",
            "rating": 4.9,
            "reviews": 340,
            "description": "The gold standard for small form factor (SFF) builds with Platinum efficiency.",
            "long_description": "The CORSAIR SF750 is an elite SFX power supply, delivering a massive 750W power output inside small form factor chassis. Boasting 80 PLUS Platinum efficiency and individually sleeved cables, it is the undisputed choice for SFF enthusiasts.",
            "features": [
                "80 PLUS Platinum certified efficiency",
                "SFX Form factor for small cases (SFF)",
                "Individually sleeved premium black cables",
                "Zero RPM fan mode for near-silent operation"
            ],
            "specs": {
                "Wattage": "750W",
                "Rating": "80+ Platinum",
                "Form Factor": "SFX",
                "Cables": "Fully Modular",
                "Warranty": "7 Years"
            }
        },
        {
            "id": 50,
            "name": "Kraken Elite 360 RGB",
            "brand": "NZXT",
            "category": "cooling",
            "price": 279.99,
            "img": "images/product_cooling.png",
            "badge": "new",
            "rating": 4.9,
            "reviews": 96,
            "description": "High-performance liquid cooler with customizable 2.36\" LCD display.",
            "long_description": "Get high-performance cooling and display a favorite GIF or image, track real-time PC performance metrics, and more with the NZXT Kraken Elite 360 RGB liquid cooler. Featuring an ultra-crisp wide-angle LCD screen and premium static pressure fans.",
            "features": [
                "2.36-inch wide-angle LCD display with 640x640 resolution",
                "Show custom GIFs, images, or real-time system stats",
                "Includes three F120 RGB Core high-static fans",
                "Asetek pump provides whisper-quiet optimal cooling"
            ],
            "specs": {
                "Type": "AIO Liquid Cooler",
                "Radiator Size": "360mm",
                "Pump RPM": "800 - 2800 RPM",
                "LCD Size": "2.36 inch (640x640 resolution)",
                "Fans": "3x 120mm RGB Core PWM"
            }
        },
        {
            "id": 51,
            "name": "RTX 4070 Ti Super",
            "brand": "NVIDIA",
            "category": "gpu",
            "price": 799.99,
            "img": "images/product_gpu.png",
            "badge": "hot",
            "rating": 4.7,
            "reviews": 118,
            "description": "Perfect 1440p and entry 4K GPU with 16GB high-speed memory.",
            "long_description": "The NVIDIA GeForce RTX 4070 Ti Super is equipped with 16GB of VRAM and a 256-bit bus, making it the perfect upgrade for super-high frame rate 1440p gaming and highly detailed entry-level 4K gaming experiences.",
            "features": ["16GB GDDR6X VRAM", "DLSS 3.5 Support", "Generous 256-bit bus width"],
            "specs": {"Memory": "16GB GDDR6X", "Cores": "8448 CUDA Cores", "TDP": "285W"}
        },
        {
            "id": 52,
            "name": "Ryzen 7 5700X3D",
            "brand": "AMD",
            "category": "cpu",
            "price": 204.99,
            "img": "images/product_cpu.png",
            "rating": 4.8,
            "reviews": 215,
            "description": "The ultimate gaming upgrade for existing AM4 motherboard users.",
            "long_description": "Breathe new life into your AM4 gaming rig with the AMD Ryzen 7 5700X3D. Featuring AMD 3D V-Cache technology, this 8-core CPU delivers staggering gaming boosts to match much newer platforms.",
            "features": ["AMD 3D V-Cache", "8 Cores & 16 Threads", "Socket AM4 Compatibility"],
            "specs": {"Cores": "8", "Threads": "16", "Socket": "AM4", "L3 Cache": "96MB", "TDP": "105W"}
        },
        {
            "id": 53,
            "name": "Core i7-14700K",
            "brand": "Intel",
            "category": "cpu",
            "price": 389.99,
            "img": "images/product_cpu.png",
            "badge": "hot",
            "rating": 4.8,
            "reviews": 310,
            "description": "Outstanding 20-core processor with incredible gaming and productivity speeds.",
            "long_description": "The Intel Core i7-14700K desktop processor features 20 cores (8 P-cores + 12 E-cores) and 28 threads. Designed for gamers and creators, it provides robust boost speeds up to 5.6 GHz out of the box.",
            "features": ["20 Cores / 28 Threads", "Up to 5.6 GHz max clock", "Intel LGA1700 Socket support"],
            "specs": {"Cores": "20 (8P + 12E)", "Threads": "28", "Boost": "5.6GHz", "TDP": "125W Base"}
        },
        {
            "id": 54,
            "name": "TUF Gaming B650-Plus WiFi",
            "brand": "ASUS",
            "category": "mobo",
            "price": 199.99,
            "img": "images/product_mobo.png",
            "rating": 4.6,
            "reviews": 165,
            "description": "Military-grade AM5 motherboard with outstanding heat dissipation.",
            "long_description": "The ASUS TUF Gaming B650-Plus WiFi takes all the essential elements of the latest AMD Ryzen processors and combines them with game-ready features and proven durability, backed by robust power delivery.",
            "features": ["12+2 DrMOS power stages", "PCIe 5.0 for M.2 SSD", "Onboard WiFi 6 + 2.5Gb LAN"],
            "specs": {"Socket": "AM5", "Chipset": "AMD B650", "Form": "ATX", "M.2 Slots": "3"}
        },
        {
            "id": 55,
            "name": "MPG B650 Carbon WiFi",
            "brand": "MSI",
            "category": "mobo",
            "price": 269.99,
            "img": "images/product_mobo.png",
            "rating": 4.7,
            "reviews": 84,
            "description": "Premium AM5 board with high-end carbon looks and massive VRM.",
            "long_description": "MSI MPG B650 Carbon WiFi features a sleek carbon-black color scheme, robust 16+2+1 Duet Rail Power System, heavy VRM heatsinks, DDR5 compatibility, and advanced wireless speeds for competitive gamers.",
            "features": ["16+2+1 VRM Power Design", "PCIe 5.0 GPU & M.2 slots", "Extended Heatsink with Heatpipe"],
            "specs": {"Socket": "AM5", "Chipset": "AMD B650", "Form": "ATX", "RAM": "DDR5"}
        },
        {
            "id": 56,
            "name": "Vengeance 32GB DDR5 5600",
            "brand": "Corsair",
            "category": "ram",
            "price": 104.99,
            "img": "images/product_ram.png",
            "rating": 4.6,
            "reviews": 290,
            "description": "Optimized high-performance DDR5 memory with compact heatspreader.",
            "long_description": "CORSAIR VENGEANCE DDR5 delivers the higher frequencies and greater capacities of DDR5 technology in a high-quality, compact module that fits in almost any custom desktop PC build.",
            "features": ["High-frequency DDR5 capability", "Compact low-profile form factor", "Custom XMP 3.0 support"],
            "specs": {"Capacity": "32GB (2x16GB)", "Speed": "5600MHz", "Type": "DDR5", "Voltage": "1.25V"}
        },
        {
            "id": 57,
            "name": "Ripjaws S5 32GB DDR5",
            "brand": "G.Skill",
            "category": "ram",
            "price": 109.99,
            "img": "images/product_ram.png",
            "rating": 4.7,
            "reviews": 115,
            "description": "Low-profile high-speed DDR5 memory designed for Intel/AMD rigs.",
            "long_description": "Ripjaws S5 is a performance DDR5 memory series custom-built with hand-screened ICs and designed for optimal compatibility and low-profile installation under massive CPU air coolers.",
            "features": ["Low-profile 33mm height", "Hand-screened ICs for reliability", "Optimal sub-timing CL30 configuration"],
            "specs": {"Capacity": "32GB (2x16GB)", "Speed": "6000MHz", "Type": "DDR5", "Latency": "CL30"}
        },
        {
            "id": 58,
            "name": "WD Blue SN580 1TB",
            "brand": "Western Digital",
            "category": "ssd",
            "price": 64.99,
            "img": "images/product_ssd.png",
            "rating": 4.5,
            "reviews": 178,
            "description": "Affordable and highly efficient PCIe Gen4 NVMe storage.",
            "long_description": "Spark your creativity and boost gaming workflows with the WD Blue SN580 NVMe SSD. Featuring high-speed PCIe Gen4 read speeds up to 4,150MB/s at a very budget-friendly price point.",
            "features": ["PCIe Gen 4.0 x4 technology", "Up to 4,150 MB/s read speeds", "Low power consumption design"],
            "specs": {"Capacity": "1TB", "Read": "4,150 MB/s", "Write": "4,150 MB/s", "Form": "M.2"}
        },
        {
            "id": 59,
            "name": "Crucial T500 2TB",
            "brand": "Crucial",
            "category": "ssd",
            "price": 149.99,
            "img": "images/product_ssd.png",
            "rating": 4.8,
            "reviews": 134,
            "description": "Premium Gen4 SSD offering flagship speeds for PS5 and PC gaming.",
            "long_description": "Get exceptional performance with the Crucial T500 Gen4 NVMe SSD. Experience blazing fast sequential speeds up to 7,400MB/s, making it the perfect drive for high-end PCs and PS5 console upgrades.",
            "features": ["Sequential reads up to 7,400 MB/s", "Microsoft DirectStorage optimized", "Ideal for PS5 console expansion"],
            "specs": {"Capacity": "2TB", "Read": "7,400 MB/s", "Write": "7,000 MB/s", "TBW": "1200"}
        },
        {
            "id": 60,
            "name": "DeepCool LS720 SE",
            "brand": "DeepCool",
            "category": "cooling",
            "price": 99.99,
            "img": "images/product_cooling.png",
            "rating": 4.7,
            "reviews": 184,
            "description": "Affordable 360mm AIO cooler with high-performance anti-leak tech.",
            "long_description": "The DeepCool LS720 SE is a premium 360mm liquid CPU cooler featuring high-performance fourth-generation pump design, narrow frame ARGB fans, and custom anti-leak pressure release technology.",
            "features": ["4th Gen high-efficiency water pump", "Addressable RGB fans", "Patented anti-leak technology"],
            "specs": {"Type": "Liquid AIO", "Radiator": "360mm", "Fans": "3x 120mm ARGB", "Noise": "32.9 dBA"}
        },
        {
            "id": 61,
            "name": "NH-U12S chromax.black",
            "brand": "Noctua",
            "category": "cooling",
            "price": 89.99,
            "img": "images/product_cooling.png",
            "rating": 4.8,
            "reviews": 320,
            "description": "Compact premium single-tower air cooler in an all-black stealth look.",
            "long_description": "The NH-U12S chromax.black is an all-black version of Noctua's award-winning NH-U12S premium-quality quiet CPU cooler. Offering the same slim tower shape for 100% RAM clearance with a sleek stealth finish.",
            "features": ["All-black stealthy design", "100% RAM compatibility clearance", "Premium NF-F12 focused-flow fan"],
            "specs": {"Type": "Air Cooler", "Height": "158 mm", "Fans": "1x 120mm PWM", "Weight": "755 g"}
        },
        {
            "id": 62,
            "name": "Corsair RM750e",
            "brand": "Corsair",
            "category": "psu",
            "price": 99.99,
            "img": "images/product_psu.png",
            "rating": 4.7,
            "reviews": 412,
            "description": "ATX 3.0 fully modular 80+ Gold power supply with compact depth.",
            "long_description": "CORSAIR RMe Series Fully Modular Low-Noise Power Supplies provide quiet, reliable power with 80 PLUS Gold efficiency to your PC. Support for modern PCIe 5.0 12VHPWR cables included.",
            "features": ["80+ Gold Certified", "ATX 3.0 & PCIe 5.0 Ready", "Extremely compact 140mm depth"],
            "specs": {"Wattage": "750W", "Rating": "Gold", "Cables": "Modular", "12VHPWR": "Yes"}
        },
        {
            "id": 63,
            "name": "Vertex GX-1000",
            "brand": "Seasonic",
            "category": "psu",
            "price": 229.99,
            "img": "images/product_psu.png",
            "badge": "new",
            "rating": 4.9,
            "reviews": 56,
            "description": "Premium ATX 3.0 1000W PSU featuring native 12VHPWR connector.",
            "long_description": "The Seasonic Vertex GX-1000 is custom designed to power high-draw PCIe 5.0 graphics cards like the RTX 4090. Native ATX 3.0 standards and 80 Plus Gold certification guarantee smooth power.",
            "features": ["ATX 3.0 & PCIe 5.0 standard", "Native 12VHPWR cable included", "Fluid dynamic bearing silent fan"],
            "specs": {"Wattage": "1000W", "Rating": "Gold", "Form": "ATX", "Warranty": "10 Years"}
        },
        {
            "id": 64,
            "name": "LANCOOL 216 RGB",
            "brand": "Lian Li",
            "category": "case",
            "price": 99.99,
            "img": "images/product_case.png",
            "rating": 4.8,
            "reviews": 384,
            "description": "Mid-tower chassis featuring two massive 160mm front ARGB fans.",
            "long_description": "The Lian Li LANCOOL 216 is a mainstream mid-tower PC case designed for exceptional airflow. Featuring dual pre-installed 160mm ARGB fans and modular back panel configurations.",
            "features": ["Two 160mm and one 140mm PWM fans", "Modular rear panel layout", "Superb top radiator clearance"],
            "specs": {"Size": "Mid-Tower", "Form": "ATX / Micro-ATX", "Fans": "3 included", "GPU": "392mm"}
        },
        {
            "id": 65,
            "name": "Hyte Y60",
            "brand": "HYTE",
            "category": "case",
            "price": 199.99,
            "img": "images/product_case.png",
            "badge": "hot",
            "rating": 4.9,
            "reviews": 210,
            "description": "Panoramic 3-piece tempered glass case for a wrap-around aesthetic.",
            "long_description": "HYTE Y60 is a majestic mid-tower case featuring a panoramic 3-piece tempered glass bezel. It showcases your graphics card vertically, while providing rich ventilation channels around the base.",
            "features": ["3-piece panoramic glass layout", "Included custom PCIe 4.0 riser cable", "Cold floor cooling design"],
            "specs": {"Size": "Mid-Tower", "GPU Mount": "Vertical Only", "Riser": "PCIe 4.0", "Weight": "9.6 kg"}
        },
        {
            "id": 66,
            "name": "Logitech G502 Hero",
            "brand": "Logitech",
            "category": "peripherals",
            "price": 49.99,
            "img": "images/product_gpu.png",
            "rating": 4.6,
            "reviews": 920,
            "description": "The best-selling wired gaming mouse with customizable weights.",
            "long_description": "Logitech G502 HERO features an advanced optical gaming sensor for maximum tracking accuracy, customizable RGB lighting, custom game profiles, and adjustable weights.",
            "features": ["HERO 25K high-precision sensor", "11 fully programmable buttons", "Five adjustable 3.6g weights"],
            "specs": {"Sensor": "HERO 25K", "DPI": "25600", "Weight": "121g (+ weights)", "Connection": "Wired"}
        },
        {
            "id": 67,
            "name": "Arctis Nova Pro Wireless",
            "brand": "SteelSeries",
            "category": "peripherals",
            "price": 349.99,
            "img": "images/product_gpu.png",
            "rating": 4.8,
            "reviews": 184,
            "description": "Ultimate multi-system wireless gaming headset with active noise cancellation.",
            "long_description": "The Arctis Nova Pro Wireless reaches almighty audio levels, pairing premium high-fidelity speaker drivers with active noise cancellation, dual-battery hot-swapping, and multi-system DAC controls.",
            "features": ["Active Noise Cancellation (ANC)", "Hot-swappable dual battery system", "Multi-System Game DAC Hub"],
            "specs": {"Type": "Over-Ear Wireless", "Battery": "Infinite (hot-swap)", "ANC": "Yes", "DAC": "Included"}
        },
        {
            "id": 68,
            "name": "Keychron V1",
            "brand": "Keychron",
            "category": "peripherals",
            "price": 84.99,
            "img": "images/product_gpu.png",
            "rating": 4.7,
            "reviews": 134,
            "description": "Affordable 75% mechanical keyboard with hot-swappable switches.",
            "long_description": "The Keychron V1 is a fully customizable mechanical keyboard ready for any desktop. With a compact 75% layout, screw-in stabilizers, and hot-swappable switches, it delivers premium typing at a budget price.",
            "features": ["Compact 75% layout design", "Hot-swappable switch sockets", "Acoustic absorbing foam layers"],
            "specs": {"Type": "Mechanical", "Layout": "75%", "Switches": "Keychron K Pro Brown", "Hot-Swap": "Yes"}
        },
        {
            "id": 69,
            "name": "ROG Swift PG32UCDM",
            "brand": "ASUS",
            "category": "peripherals",
            "price": 1299.99,
            "img": "images/product_gpu.png",
            "badge": "hot",
            "rating": 5.0,
            "reviews": 42,
            "description": "Flagship 32-inch 4K 240Hz QD-OLED gaming monitor.",
            "long_description": "The ROG Swift OLED PG32UCDM boasts a 32-inch 4K QD-OLED panel that delivers incredibly vibrant colors, deep blacks, and a jaw-dropping 240Hz refresh rate with a near-instantaneous 0.03ms response time.",
            "features": ["32-inch 4K QD-OLED panel", "Blazing 240Hz / 0.03ms response", "Extreme 99% DCI-P3 color gamut"],
            "specs": {"Size": "32 inch", "Resolution": "3840 x 2160", "Panel": "QD-OLED", "Refresh": "240Hz"}
        },
        {
            "id": 70,
            "name": "RX 7900 XT",
            "brand": "AMD",
            "category": "gpu",
            "price": 699.99,
            "img": "images/product_gpu.png",
            "rating": 4.7,
            "reviews": 168,
            "description": "High-performance RDNA 3 graphics card with 20GB of VRAM.",
            "long_description": "Gamers demanding extreme frame rates at 1440p and high-fidelity 4K settings will find their perfect match in the AMD Radeon RX 7900 XT, featuring 20GB GDDR6 memory.",
            "features": ["AMD RDNA 3 Chiplet design", "20GB GDDR6 dedicated memory", "AV1 hardware encoding support"],
            "specs": {"Memory": "20GB GDDR6", "Cores": "5376 Stream Processors", "TDP": "315W"}
        }
    ]

    for data in products_data:
        product = Product(**data)
        db.add(product)

    db.commit()
    db.close()
    print(f"Successfully seeded {len(products_data)} products")


if __name__ == "__main__":
    seed_products()
=======
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import Product, CartItem
import json

# Create tables
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)


def seed_products():
    """Seed the database with all N2TECH SHOP products"""
    db = SessionLocal()

    # Clear existing products and related data to ensure a clean seed
    db.query(CartItem).delete()
    db.query(Product).delete()
    db.commit()

    products_data = [
        {
            "id": 1,
            "name": "RTX 4090",
            "brand": "NVIDIA",
            "category": "gpu",
            "price": 1599.99,
            "old_price": 1799.99,
            "img": "images/product_gpu.png",
            "badge": "hot",
            "rating": 4.8,
            "reviews": 234,
            "description": "Flagship GPU for ultimate gaming performance and AI workloads.",
            "long_description": "The NVIDIA GeForce RTX 4090 is the ultimate GeForce GPU. It brings an enormous leap in performance, efficiency, and AI-powered graphics. Experience ultra-high performance gaming, incredibly detailed virtual worlds, unprecedented productivity, and new ways to create. It's powered by the NVIDIA Ada Lovelace architecture and comes with 24 GB of G6X memory to deliver the ultimate experience for gamers and creators.",
            "features": [
                "New Streaming Multiprocessors: Up to 2x performance and power efficiency",
                "Fourth-Gen Tensor Cores: Up to 2x AI performance",
                "Third-Gen RT Cores: Up to 2x ray tracing performance",
                "NVIDIA Ada Lovelace architecture",
                "NVIDIA DLSS 3 support",
                "Game Ready and NVIDIA Studio Drivers"
            ],
            "specs": {
                "Memory": "24GB GDDR6X",
                "Power Requirement": "450W (750W PSU recommended)",
                "Interface": "PCI Express 4.0",
                "Cores": "16384 CUDA Cores",
                "Boost Clock": "2.52 GHz",
                "Outputs": "3x DisplayPort 1.4a, 1x HDMI 2.1"
            }
        },
        {
            "id": 2,
            "name": "Intel Core i9-13900K",
            "brand": "Intel",
            "category": "cpu",
            "price": 589.99,
            "img": "images/product_cpu.png",
            "badge": "hot",
            "rating": 4.9,
            "reviews": 267,
            "description": "Top-tier gaming and workstation CPU with hybrid architecture.",
            "long_description": "13th Gen Intel Core i9-13900K desktop processor. Featuring Intel Adaptive Boost Technology, Intel Thermal Velocity Boost, Intel Turbo Boost Max Technology 3.0, and PCIe 5.0 & 4.0 support, DDR5 and DDR4 support, 13th Gen Intel Core i9 desktop processors are optimized for enthusiast gamers and serious creators and help deliver high performance.",
            "features": [
                "24 Cores & 32 Threads",
                "Hybrid Architecture: 8 Performance-cores & 16 Efficient-cores",
                "Intel Turbo Boost Max Technology 3.0 frequency of up to 5.8 GHz",
                "Compatible with Intel 600-series and 700-series chipset-based motherboards",
                "Unlocked for overclocking",
                "Integrated Intel UHD Graphics 770"
            ],
            "specs": {
                "Cores": "24 (8P + 16E)",
                "Threads": "32",
                "Boost Clock": "5.8GHz",
                "Socket": "LGA1700",
                "TDP": "125W (Base) / 253W (Max)",
                "Cache": "36MB L3, 32MB L2"
            }
        },
        {
            "id": 3,
            "name": "Samsung 990 Pro 2TB",
            "brand": "Samsung",
            "category": "ssd",
            "price": 199.99,
            "img": "images/product_ssd.png",
            "badge": "hot",
            "rating": 4.9,
            "reviews": 267,
            "description": "Fastest NVMe SSD available for gaming and professional workflows.",
            "long_description": "Reach max performance of PCIe 4.0. Experience longer-lasting, opponent-blasting speed. The in-house controller's smart heat control delivers supreme power efficiency while maintaining ferocious speed and performance, to always keep you at the top of your game.",
            "features": [
                "Sequential read speeds up to 7,450 MB/s",
                "Sequential write speeds up to 6,900 MB/s",
                "Energy efficient with smart heat control",
                "Samsung Magician Software for drive management",
                "World's #1 Flash Memory brand since 2003"
            ],
            "specs": {
                "Capacity": "2TB",
                "Interface": "PCIe Gen 4.0 x4, NVMe 2.0",
                "Form Factor": "M.2 (2280)",
                "Read Speed": "7,450 MB/s",
                "Write Speed": "6,900 MB/s",
                "Warranty": "5-Year Limited"
            }
        },
        {
            "id": 4,
            "name": "Logitech G Pro X Superlight",
            "brand": "Logitech",
            "category": "peripherals",
            "price": 149.99,
            "img": "images/product_gpu.png",
            "badge": "best",
            "rating": 4.9,
            "reviews": 512,
            "description": "Ultra-lightweight wireless gaming mouse trusted by pros.",
            "long_description": "Remove all obstacles in the way of winning with our lightest and fastest PRO mouse ever. The new weapon of choice for the world's top esports professional athletes, it weighs less than 63 grams and delivers glide with near zero friction.",
            "features": [
                "Ultra-lightweight at less than 63 grams",
                "LIGHTSPEED Wireless technology",
                "HERO 25K Sensor for sub-micron precision",
                "Large, zero-additive PTFE feet",
                "Carbon neutral certification"
            ],
            "specs": {
                "Weight": "< 63g",
                "Sensor": "HERO 25K",
                "DPI": "100 – 25,600",
                "Battery Life": "70h (constant motion)",
                "Buttons": "5",
                "Connectivity": "LIGHTSPEED Wireless"
            }
        },
        {
            "id": 5,
            "name": "Fractal Design North",
            "brand": "Fractal Design",
            "category": "case",
            "price": 149.99,
            "img": "images/product_case.png",
            "badge": "hot",
            "rating": 4.9,
            "reviews": 342,
            "description": "Elegant case with walnut front panel and superior airflow.",
            "long_description": "North reimagines the gaming PC, introducing natural materials and bespoke details to make gaming a stylish addition to the living space. Fusing design and airflow engineering, the case features fine-patterned mesh ventilation and an open front with real walnut or oak panels.",
            "features": [
                "Genuine walnut front panel",
                "Support for radiators up to 360 mm",
                "Included two 140 mm Aspect PWM fans",
                "Sleek and minimalist design",
                "Easy-to-clean high-airflow mesh"
            ],
            "specs": {
                "Material": "Steel / Walnut",
                "Form Factor": "ATX / mATX / ITX",
                "GPU Clearance": "355 mm",
                "CPU Cooler Clearance": "170 mm",
                "Dimensions": "447 x 215 x 469 mm",
                "Weight": "7.6 kg"
            }
        },
        {
            "id": 6,
            "name": "RTX 4070 Super",
            "brand": "NVIDIA",
            "category": "gpu",
            "price": 599.99,
            "img": "images/product_gpu.png",
            "rating": 4.6,
            "reviews": 112,
            "description": "Great 1440p performer",
            "long_description": "The GeForce RTX 4070 Super features 7168 CUDA cores and 12GB of GDDR6X memory, making it a powerhouse for 1440p gaming with DLSS 3.5 support.",
            "features": ["DLSS 3.5 support", "Efficient Ada architecture", "Great 1440p performance"],
            "specs": {"Memory": "12GB GDDR6X", "TDP": "220W", "Interface": "PCIe 4.0", "Cores": "7168"}
        },
        {
            "id": 7,
            "name": "RX 7700 XT",
            "brand": "AMD",
            "category": "gpu",
            "price": 449.99,
            "img": "images/product_gpu.png",
            "rating": 4.4,
            "reviews": 88,
            "description": "Excellent value 1440p card",
            "long_description": "AMD Radeon RX 7700 XT offers 12GB VRAM and RDNA 3 architecture, delivering high-speed gaming and incredible visuals at 1440p.",
            "features": ["RDNA 3 architecture", "12GB GDDR6", "FSR 3 support"],
            "specs": {"Memory": "12GB GDDR6", "TDP": "245W", "Interface": "PCIe 4.0", "Stream Processors": "3456"}
        },
        {
            "id": 8,
            "name": "Ryzen 5 7600X",
            "brand": "AMD",
            "category": "cpu",
            "price": 229.99,
            "img": "images/product_cpu.png",
            "rating": 4.7,
            "reviews": 310,
            "description": "The best entry-level AM5 CPU",
            "long_description": "The AMD Ryzen 5 7600X features 6 cores and 12 threads, based on the Zen 4 architecture, offering exceptional single-core performance for gaming.",
            "features": ["Zen 4 architecture", "PCIe 5.0 support", "AM5 socket compatibility"],
            "specs": {"Cores": "6", "Threads": "12", "Boost": "5.3GHz", "Socket": "AM5", "TDP": "105W"}
        },
        {
            "id": 9,
            "name": "Core i5-14600K",
            "brand": "Intel",
            "category": "cpu",
            "price": 319.99,
            "img": "images/product_cpu.png",
            "rating": 4.8,
            "reviews": 205,
            "description": "Solid gaming performance",
            "long_description": "Intel's 14th Gen i5 offering balanced performance with its hybrid architecture, perfect for mid-range gaming builds.",
            "features": ["14 cores (6P + 8E)", "Up to 5.3GHz", "DDR5 support"],
            "specs": {"Cores": "14", "Threads": "20", "Socket": "LGA1700", "Boost": "5.3GHz", "Cache": "24MB L3"}
        },
        {
            "id": 10,
            "name": "B760M Gaming X",
            "brand": "Gigabyte",
            "category": "mobo",
            "price": 159.99,
            "img": "images/product_mobo.png",
            "rating": 4.5,
            "reviews": 45,
            "description": "Affordable LGA1700 motherboard",
            "long_description": "Feature-rich Micro-ATX board supporting 12th, 13th, and 14th Gen Intel processors with DDR5 support.",
            "features": ["Hybrid VRM design", "PCIe 4.0 support", "2.5GbE LAN"],
            "specs": {"Socket": "LGA1700", "Form": "Micro-ATX", "RAM": "DDR5", "M.2 Slots": "2"}
        },
        {
            "id": 11,
            "name": "X670E Aorus Master",
            "brand": "Gigabyte",
            "category": "mobo",
            "price": 499.99,
            "img": "images/product_mobo.png",
            "rating": 4.8,
            "reviews": 60,
            "description": "Premium AM5 board",
            "long_description": "High-end X670E motherboard with robust power delivery for extreme Ryzen 7000/8000 series overclocking.",
            "features": ["Twin 16+2+2 phase VRM", "PCIe 5.0 GPU & M.2", "WIFI 6E"],
            "specs": {"Socket": "AM5", "Form": "E-ATX", "Chipset": "X670E", "RAM": "DDR5", "USB Ports": "12"}
        },
        {
            "id": 12,
            "name": "Vengeance LPX 16GB",
            "brand": "Corsair",
            "category": "ram",
            "price": 69.99,
            "img": "images/product_ram.png",
            "rating": 4.6,
            "reviews": 550,
            "description": "Compact DDR4 memory",
            "long_description": "Reliable and high-performance DDR4 memory with a low-profile heat spreader for wide compatibility.",
            "features": ["Low-profile design", "Aluminum heat spreader", "XMP 2.0 support"],
            "specs": {"Capacity": "16GB (2x8GB)", "Speed": "3200MHz", "Type": "DDR4", "Latency": "CL16"}
        },
        {
            "id": 13,
            "name": "Fury Renegade 32GB",
            "brand": "Kingston",
            "category": "ram",
            "price": 189.99,
            "img": "images/product_ram.png",
            "rating": 4.8,
            "reviews": 120,
            "description": "Fast DDR5 performance",
            "long_description": "High-speed DDR5 memory designed for the latest Intel and AMD platforms with aggressive heat spreader design.",
            "features": ["High speed low latency", "Intel XMP 3.0", "On-die ECC"],
            "specs": {"Capacity": "32GB (2x16GB)", "Speed": "6000MHz", "Type": "DDR5", "Latency": "CL32"}
        },
        {
            "id": 14,
            "name": "980 Pro 1TB",
            "brand": "Samsung",
            "category": "ssd",
            "price": 99.99,
            "img": "images/product_ssd.png",
            "rating": 4.8,
            "reviews": 890,
            "description": "Reliable Gen4 storage",
            "long_description": "The 980 Pro provides lightning-fast speeds for demanding applications and smooth gaming experiences.",
            "features": ["7000MB/s reads", "Nickel-coated controller", "Thermal control"],
            "specs": {"Capacity": "1TB", "Interface": "PCIe 4.0", "DRAM": "Yes", "MTBF": "1.5 Million Hours"}
        },
        {
            "id": 15,
            "name": "Crucial P3 2TB",
            "brand": "Crucial",
            "category": "ssd",
            "price": 109.99,
            "img": "images/product_ssd.png",
            "rating": 4.4,
            "reviews": 340,
            "description": "High capacity budget SSD",
            "long_description": "Large capacity NVMe storage at an affordable price point, ideal for game libraries and secondary storage.",
            "features": ["Great value", "3500MB/s reads", "5-year warranty"],
            "specs": {"Capacity": "2TB", "Interface": "PCIe 3.0", "Form": "M.2", "Endurance": "440 TBW"}
        },
        {
            "id": 16,
            "name": "Hyper 212 Black",
            "brand": "Cooler Master",
            "category": "cooling",
            "price": 45.99,
            "img": "images/product_cooling.png",
            "rating": 4.5,
            "reviews": 420,
            "description": "The classic air cooler",
            "long_description": "A refreshed take on the legendary air cooler, now in a sleek black finish with improved mounting hardware.",
            "features": ["4 Direct Contact heat pipes", "Silencio FP120 fan", "Universal mounting"],
            "specs": {"Type": "Air", "Height": "159mm", "Fans": "1x 120mm", "Socket Support": "Multi"}
        },
        {
            "id": 17,
            "name": "Liquid Freezer II 360",
            "brand": "Arctic",
            "category": "cooling",
            "price": 129.99,
            "img": "images/product_cooling.png",
            "rating": 4.9,
            "reviews": 210,
            "description": "Superior AIO cooling",
            "long_description": "Highly acclaimed liquid cooler known for its thick radiator and integrated VRM fan for superior motherboard cooling.",
            "features": ["VRM cooling fan", "Thick 38mm radiator", "Efficient pump"],
            "specs": {"Type": "AIO", "Radiator": "360mm", "Fans": "3x 120mm", "Warranty": "6 Years"}
        },
        {
            "id": 18,
            "name": "RM850x Gold",
            "brand": "Corsair",
            "category": "psu",
            "price": 149.99,
            "img": "images/product_psu.png",
            "rating": 4.8,
            "reviews": 305,
            "description": "Whisper quiet operation",
            "long_description": "Fully modular power supply with 80 PLUS Gold efficiency and magnetic levitation fans for quiet, reliable power.",
            "features": ["80+ Gold efficiency", "Fully modular", "10-year warranty"],
            "specs": {"Wattage": "850W", "Rating": "Gold", "Cables": "Modular", "Fan": "135mm ML"}
        },
        {
            "id": 19,
            "name": "SuperNOVA 750 GT",
            "brand": "EVGA",
            "category": "psu",
            "price": 119.99,
            "img": "images/product_psu.png",
            "rating": 4.6,
            "reviews": 150,
            "description": "Reliable modular PSU",
            "long_description": "Compact and reliable power supply with 80 PLUS Gold certification and an auto-ECO mode for silent operation.",
            "features": ["80+ Gold", "Fluid Dynamic Bearing fan", "Compact size"],
            "specs": {"Wattage": "750W", "Rating": "Gold", "Cables": "Modular", "Warranty": "7 Years"}
        },
        {
            "id": 20,
            "name": "H5 Flow",
            "brand": "NZXT",
            "category": "case",
            "price": 94.99,
            "img": "images/product_case.png",
            "rating": 4.7,
            "reviews": 280,
            "description": "Compact airflow case",
            "long_description": "Mid-tower case featuring a perforated front panel for maximum airflow and a dedicated GPU cooling fan.",
            "features": ["High-airflow mesh", "Intuitive cable management", "Sleek NZXT look"],
            "specs": {"Size": "Mid-Tower", "Fans": "2x 120mm included", "GPU": "365mm", "Radiator Support": "280mm"}
        },
        {
            "id": 21,
            "name": "4000D Airflow",
            "brand": "Corsair",
            "category": "case",
            "price": 104.99,
            "img": "images/product_case.png",
            "rating": 4.8,
            "reviews": 950,
            "description": "Industry standard for airflow",
            "long_description": "The 4000D Airflow is a distinctive, high-airflow optimized mid-tower ATX case with easy cable management and exceptional cooling.",
            "features": ["RapidRoute cable management", "High-airflow front panel", "Two 120mm AirGuide fans"],
            "specs": {"Size": "Mid-Tower", "Fans": "2 included", "Radiator": "Up to 360mm", "Weight": "7.8kg"}
        },
        {
            "id": 22,
            "name": "DeathAdder V3 Pro",
            "brand": "Razer",
            "category": "peripherals",
            "price": 159.99,
            "img": "images/product_peripherals_mouse.png",
            "rating": 4.7,
            "reviews": 410,
            "description": "Ergonomic gaming mouse",
            "long_description": "The Razer DeathAdder V3 Pro is refined for competitive play, featuring ultra-lightweight design and cutting-edge sensor technology.",
            "features": ["63g lightweight design", "Focus Pro 30K Optical Sensor", "90 hours battery"],
            "specs": {"Weight": "63g", "Sensor": "30K Optical", "Buttons": "5", "DPI": "30000"}
        },
        {
            "id": 23,
            "name": "K70 Core",
            "brand": "Corsair",
            "category": "peripherals",
            "price": 99.99,
            "img": "images/product_peripherals_keyboard.png",
            "rating": 4.5,
            "reviews": 130,
            "description": "Responsive mechanical feel",
            "long_description": "A full-sized mechanical gaming keyboard with CORSAIR MLX Red linear switches and multi-function rotary dial.",
            "features": ["Linear Red switches", "Rotary dial", "Aluminum top plate"],
            "specs": {"Type": "Mechanical", "Layout": "Full Size", "Switches": "Red", "RGB": "Per-key"}
        },
        {
            "id": 24,
            "name": "G27Q Monitor",
            "brand": "Gigabyte",
            "category": "peripherals",
            "price": 299.99,
            "img": "images/product_peripherals_monitor.png",
            "rating": 4.6,
            "reviews": 220,
            "description": "1440p 144Hz Gaming",
            "long_description": "27-inch IPS panel with 1440p resolution and 144Hz refresh rate, perfect for both competitive and cinematic gaming.",
            "features": ["IPS Panel", "144Hz refresh rate", "1ms response time"],
            "specs": {"Resolution": "2560x1440", "Panel": "IPS", "Size": "27 inch", "Refresh": "144Hz"}
        },
        {
            "id": 25,
            "name": "QuietComfort 45",
            "brand": "Bose",
            "category": "peripherals",
            "price": 329.99,
            "img": "images/product_peripherals_headset.png",
            "rating": 4.8,
            "reviews": 600,
            "description": "Exceptional comfort",
            "long_description": "The latest version of the iconic headphones, with best-in-class noise cancelling performance and premium comfort.",
            "features": ["World-class noise cancelling", "High-fidelity audio", "24 hours battery"],
            "specs": {"Type": "Over-ear", "Noise Cancelling": "Yes", "Battery": "24h", "Bluetooth": "5.1"}
        },
        {
            "id": 26,
            "name": "RTX 4080 Super",
            "brand": "NVIDIA",
            "category": "gpu",
            "price": 999.99,
            "img": "images/product_gpu.png",
            "badge": "hot",
            "rating": 4.8,
            "reviews": 142,
            "description": "Ultimate 4K gaming powerhouse with superb ray tracing support.",
            "long_description": "Supercharge your PC with the NVIDIA GeForce RTX 4080 Super. Bring your games and creative projects to life with accelerated ray tracing and AI-powered graphics. It is powered by the ultra-efficient Ada Lovelace architecture and 16GB of super-fast GDDR6X memory.",
            "features": [
                "Ada Lovelace Architecture",
                "DLSS 3 Frame Generation",
                "16GB GDDR6X 256-bit VRAM",
                "Ideal for 4K Ultra gaming settings"
            ],
            "specs": {
                "Memory": "16GB GDDR6X",
                "Cores": "10240 CUDA Cores",
                "Interface": "PCIe 4.0",
                "TDP": "320W"
            }
        },
        {
            "id": 27,
            "name": "Ryzen 7 7800X3D",
            "brand": "AMD",
            "category": "cpu",
            "price": 389.99,
            "img": "images/product_cpu.png",
            "badge": "hot",
            "rating": 4.9,
            "reviews": 520,
            "description": "The undisputed king of gaming CPUs with 3D V-Cache.",
            "long_description": "The AMD Ryzen 7 7800X3D is the ultimate gaming processor, equipped with AMD 3D V-Cache technology for massive gaming performance boosts. With 8 cores and 16 threads, it delivers unbelievable frame rates and incredibly smooth gaming performance.",
            "features": [
                "AMD 3D V-Cache Technology",
                "8 Cores & 16 Threads, fully unlocked",
                "Built for AMD AM5 Socket platform",
                "Outstanding power efficiency in games"
            ],
            "specs": {
                "Cores": "8",
                "Threads": "16",
                "Socket": "AM5",
                "L3 Cache": "96MB",
                "TDP": "120W"
            }
        },
        {
            "id": 28,
            "name": "WD Black SN850X 2TB",
            "brand": "Western Digital",
            "category": "ssd",
            "price": 159.99,
            "img": "images/product_ssd.png",
            "rating": 4.8,
            "reviews": 312,
            "description": "Top-tier PCIe Gen4 gaming SSD with lightning-fast speeds.",
            "long_description": "Crush load times and slash throttling with the WD_BLACK SN850X NVMe SSD. Achieve top-tier PCIe Gen4 speeds up to 7,300MB/s to give you elite performance and ridiculously fast loading times for an absolute competitive edge.",
            "features": [
                "Extremely high read speeds up to 7,300 MB/s",
                "Game Mode 2.0 for automatic performance optimizations",
                "Near-zero load times for intensive games",
                "High reliability backed by WD Black"
            ],
            "specs": {
                "Capacity": "2TB",
                "Interface": "PCIe Gen4 x4, NVMe 1.4",
                "Read Speed": "7,300 MB/s",
                "Write Speed": "6,600 MB/s",
                "TBW": "1200"
            }
        },
        {
            "id": 29,
            "name": "Lian Li O11 Dynamic EVO",
            "brand": "Lian Li",
            "category": "case",
            "price": 169.99,
            "img": "images/product_case.png",
            "badge": "best",
            "rating": 4.9,
            "reviews": 421,
            "description": "Iconic dual-chamber modular PC case optimized for water cooling.",
            "long_description": "The Lian Li O11 Dynamic EVO is the evolution of the famous O11D case. Featuring dual-chamber design, reversible orientation option, multi-directional airflow, and dual-PSU capability, it is the ultimate case for custom water cooling and showpiece builds.",
            "features": [
                "Modular dual-chamber structure",
                "Reversible configuration design",
                "Panoramic tempered glass windows",
                "Support for up to three 360mm radiators"
            ],
            "specs": {
                "Size": "Mid-Tower",
                "Form Factor": "E-ATX / ATX / Micro-ATX",
                "Materials": "Aluminum / Steel / Tempered Glass",
                "Dimensions": "459 x 285 x 465 mm",
                "GPU Clearance": "422 mm"
            }
        },
        {
            "id": 30,
            "name": "Seasonic Focus GX-850",
            "brand": "Seasonic",
            "category": "psu",
            "price": 139.99,
            "img": "images/product_psu.png",
            "rating": 4.7,
            "reviews": 180,
            "description": "Highly reliable 80+ Gold fully modular PSU with compact design.",
            "long_description": "The Seasonic Focus GX-850 is a top-performing power supply featuring 80 PLUS Gold efficiency, fully modular cables, flat black cabling, and a compact 140mm depth. Backed by Seasonic's industry-leading 10-year warranty.",
            "features": [
                "80 PLUS Gold certified efficiency",
                "Fully modular cable system",
                "Premium hybrid fan control (silent operation)",
                "Tight voltage regulation and low ripple"
            ],
            "specs": {
                "Wattage": "850W",
                "Rating": "80+ Gold",
                "Cables": "Fully Modular",
                "Fan Size": "120mm FDB",
                "Warranty": "10 Years"
            }
        },
        {
            "id": 31,
            "name": "iCUE H150i Elite Capellix",
            "brand": "Corsair",
            "category": "cooling",
            "price": 189.99,
            "img": "images/product_cooling.png",
            "badge": "hot",
            "rating": 4.7,
            "reviews": 294,
            "description": "Stunning 360mm RGB liquid CPU cooler with high-performance pump.",
            "long_description": "The Corsair iCUE H150i ELITE CAPELLIX Liquid CPU Cooler delivers powerful, low-noise cooling for your CPU, with a massive 360mm radiator, three CORSAIR ML120 RGB Magnetic Levitation PWM fans, and an ultra-bright CAPELLIX RGB pump head.",
            "features": [
                "Ultra-bright CAPELLIX RGB LED pump head",
                "Includes Corsair iCUE Commander CORE controller",
                "Three 120mm Magnetic Levitation PWM fans",
                "Powerful Corsair iCUE software control"
            ],
            "specs": {
                "Type": "AIO Liquid Cooler",
                "Radiator Size": "360mm",
                "Fans": "3x 120mm Magnetic Levitation",
                "Noise Level": "10 - 36 dBA",
                "Intel Socket": "LGA 1700, 1200, 115X",
                "AMD Socket": "AM5, AM4"
            }
        },
        {
            "id": 32,
            "name": "ROG Strix B650-A Gaming WiFi",
            "brand": "ASUS",
            "category": "mobo",
            "price": 229.99,
            "img": "images/product_mobo.png",
            "rating": 4.6,
            "reviews": 98,
            "description": "Sleek white-themed AM5 motherboard with PCIe 5.0 and robust power.",
            "long_description": "The ASUS ROG Strix B650-A Gaming WiFi provides rock-solid performance with 12+2 power stages, DDR5 memory support, and PCIe 5.0 M.2 slots. Wrapped in beautiful silver and white heatsinks, it is perfect for white-themed gaming rigs.",
            "features": [
                "12+2 power stages with alloy chokes",
                "PCIe 5.0 slot for ultra-fast M.2 SSDs",
                "Onboard WiFi 6E and Intel 2.5Gb Ethernet",
                "Two-Way AI Noise Cancelation for clear voice"
            ],
            "specs": {
                "Socket": "AM5",
                "Chipset": "AMD B650",
                "Form Factor": "ATX",
                "RAM": "DDR5 (Up to 7600+ O.C.)",
                "M.2 Slots": "3 slots (1x PCIe 5.0, 2x PCIe 4.0)"
            }
        },
        {
            "id": 33,
            "name": "Trident Z5 RGB 32GB",
            "brand": "G.Skill",
            "category": "ram",
            "price": 124.99,
            "img": "images/product_ram.png",
            "rating": 4.8,
            "reviews": 324,
            "description": "Premium high-speed DDR5 memory with customizable RGB lightbar.",
            "long_description": "Trident Z5 RGB series DDR5 memory is G.Skill's flagship memory kits designed for ultra-high overclocked performance on next-gen platforms. Featuring a sleek, streamlined aluminum heatspreader and customizable RGB lighting, it is the premier choice for enthusiasts.",
            "features": [
                "Designed for high-end gaming and overclocking",
                "Customizable RGB lighting support via motherboard software",
                "Premium brushed aluminum sleek heatspreader",
                "Intel XMP 3.0 profile support"
            ],
            "specs": {
                "Capacity": "32GB (2x16GB)",
                "Speed": "6000MHz",
                "Timing": "CL36-36-36-96",
                "Type": "DDR5",
                "Voltage": "1.35V"
            }
        },
        {
            "id": 34,
            "name": "RX 7800 XT",
            "brand": "AMD",
            "category": "gpu",
            "price": 499.99,
            "img": "images/product_gpu.png",
            "badge": "sale",
            "rating": 4.7,
            "reviews": 245,
            "description": "High-performance 1440p graphics card with 16GB VRAM.",
            "long_description": "Experience incredible performance, visuals, and efficiency when gaming and streaming with the AMD Radeon RX 7800 XT graphics card, powered by the AMD RDNA 3 architecture. Set your sights on elite 1440p gaming configurations.",
            "features": [
                "High-performance RDNA 3 chiplets",
                "Generous 16GB GDDR6 dedicated memory",
                "AMD FidelityFX Super Resolution (FSR) 3",
                "AV1 hardware encoding support"
            ],
            "specs": {
                "Memory": "16GB GDDR6",
                "Boost Clock": "2.43 GHz",
                "TDP": "263W",
                "Stream Processors": "3840"
            }
        },
        {
            "id": 35,
            "name": "Ryzen 9 7950X",
            "brand": "AMD",
            "category": "cpu",
            "price": 549.99,
            "img": "images/product_cpu.png",
            "rating": 4.8,
            "reviews": 198,
            "description": "Ultimate 16-core processing powerhouse for creators and gamers.",
            "long_description": "The AMD Ryzen 9 7950X is the ultimate creator processor, packed with 16 cores and 32 threads to blast through heavy 3D rendering, video encoding, and complex code compiling, while delivering top-tier gaming performance.",
            "features": [
                "16 Cores and 32 processing threads",
                "Unlocked for custom performance tuning",
                "AM5 Socket platform, PCIe 5.0 and DDR5 support",
                "Blazing fast boost frequencies up to 5.7 GHz"
            ],
            "specs": {
                "Cores": "16",
                "Threads": "32",
                "Base Clock": "4.5 GHz",
                "Boost Clock": "5.7 GHz",
                "TDP": "170W",
                "Socket": "AM5"
            }
        },
        {
            "id": 36,
            "name": "MAG Z790 Tomahawk WiFi",
            "brand": "MSI",
            "category": "mobo",
            "price": 259.99,
            "img": "images/product_mobo.png",
            "rating": 4.7,
            "reviews": 156,
            "description": "Robust Z790 board with massive VRM cooling and premium connectivity.",
            "long_description": "The MSI MAG Z790 Tomahawk WiFi is built to dominate, offering a robust 16+1+1 Duet Rail Power System, heavy plated VRM heatsinks, DDR5 memory support, four PCIe 4.0 M.2 slots, and premium WiFi 6E for elite reliability.",
            "features": [
                "16+1+1 Duet Rail Power System with Smart Power Stages",
                "Four onboard PCIe 4.0 M.2 slots with Shield Frozr",
                "Premium thermal layout and server-grade PCB",
                "Lightning fast USB 3.2 Gen 2x2 20Gbps Type-C"
            ],
            "specs": {
                "Socket": "LGA1700",
                "Chipset": "Intel Z790",
                "Form Factor": "ATX",
                "RAM": "DDR5 (Up to 7200+ O.C.)",
                "LAN": "2.5Gb Ethernet + WiFi 6E"
            }
        },
        {
            "id": 37,
            "name": "Vengeance RGB DDR5 32GB",
            "brand": "Corsair",
            "category": "ram",
            "price": 119.99,
            "img": "images/product_ram.png",
            "rating": 4.6,
            "reviews": 184,
            "description": "Stunning dynamic RGB lighting with outstanding DDR5 performance.",
            "long_description": "CORSAIR VENGEANCE RGB DDR5 memory delivers DDR5 performance, higher frequencies, and greater capacities optimized for Intel motherboards, while illuminating your PC with dynamic, individually addressable ten-zone RGB lighting.",
            "features": [
                "Ten-zone dynamic addressable RGB lighting",
                "Onboard voltage regulation for easier overclocking",
                "Custom Intel XMP 3.0 profiles",
                "Optimized for modern Intel and AMD systems"
            ],
            "specs": {
                "Capacity": "32GB (2x16GB)",
                "Speed": "6000MHz",
                "Type": "DDR5",
                "Latency": "CL36",
                "Voltage": "1.35V"
            }
        },
        {
            "id": 38,
            "name": "Crucial T700 Gen5 1TB",
            "brand": "Crucial",
            "category": "ssd",
            "price": 179.99,
            "img": "images/product_ssd.png",
            "badge": "new",
            "rating": 4.8,
            "reviews": 54,
            "description": "Blazing fast PCIe Gen5 NVMe storage with next-gen read speeds.",
            "long_description": "Experience the absolute cutting edge of storage with the Crucial T700 PCIe 5.0 NVMe SSD. Delivering breathtaking sequential read speeds up to 11,700MB/s, it is nearly double the speed of top-tier Gen4 SSDs for instantaneous game loading.",
            "features": [
                "Unbelievable Gen5 speeds up to 11,700 MB/s",
                "Microsoft DirectStorage optimized for faster gaming",
                "Backwards compatible with PCIe Gen3 and Gen4 slots",
                "232-layer TLC NAND technology"
            ],
            "specs": {
                "Capacity": "1TB",
                "Interface": "PCIe Gen 5.0 x4, NVMe 2.0",
                "Read Speed": "11,700 MB/s",
                "Write Speed": "9,500 MB/s",
                "TBW": "600"
            }
        },
        {
            "id": 39,
            "name": "Noctua NH-D15",
            "brand": "Noctua",
            "category": "cooling",
            "price": 109.99,
            "img": "images/product_cooling.png",
            "rating": 4.9,
            "reviews": 850,
            "description": "The legendary champion of dual-tower quiet air cooling.",
            "long_description": "The Noctua NH-D15 is a premium-quality dual-tower CPU cooler built to satisfy elite silent-cooling enthusiasts. Featuring two premium NF-A15 140mm fans, six heatpipes, and the renowned SecuFirm2 mounting system, it rivals many AIO liquid coolers.",
            "features": [
                "State-of-the-art 6-heatpipe dual-tower design",
                "Dual NF-A15 140mm quiet fans with PWM support",
                "Exceptional quietness and massive heat dissipation",
                "6-year manufacturer warranty"
            ],
            "specs": {
                "Type": "Dual-Tower Air Cooler",
                "Height": "165 mm",
                "Fans": "2x 140mm NF-A15 PWM",
                "Noise Level": "19.2 - 24.6 dBA",
                "Socket Compatibility": "Intel LGA1700/1200/115X, AMD AM5/AM4"
            }
        },
        {
            "id": 40,
            "name": "EVGA SuperNOVA 1000 G6",
            "brand": "EVGA",
            "category": "psu",
            "price": 199.99,
            "img": "images/product_psu.png",
            "rating": 4.8,
            "reviews": 110,
            "description": "Compact 1000W 80+ Gold power supply with exceptional ripple control.",
            "long_description": "The EVGA SuperNOVA G6 power supplies feature an updated design with highly refined internals, solid-state capacitors, and a premium 135mm Fluid Dynamic Bearing fan. Extremely compact at 140mm depth, it delivers rock-solid 1000W output.",
            "features": [
                "80 PLUS Gold certified efficiency",
                "100% Japanese Capacitors on main board",
                "Ultra-compact 140mm chassis size",
                "Eco-mode fan switch for completely silent low load"
            ],
            "specs": {
                "Wattage": "1000W",
                "Rating": "80+ Gold",
                "Cables": "Fully Modular",
                "Fan Size": "135mm FDB",
                "Warranty": "10 Years"
            }
        },
        {
            "id": 41,
            "name": "NZXT H9 Flow",
            "brand": "NZXT",
            "category": "case",
            "price": 159.99,
            "img": "images/product_case.png",
            "badge": "hot",
            "rating": 4.8,
            "reviews": 215,
            "description": "Panoramic dual-chamber mid-tower airflow case with wrap-around glass.",
            "long_description": "The NZXT H9 Flow is designed to cool powerful GPUs with massive thermal capability. It features a seamless wrap-around tempered glass panel for a breathtaking look at components, dual-chamber layout, and outstanding airflow with pre-installed fans.",
            "features": [
                "Seamless wrap-around tempered glass panel",
                "Dual-chamber design for clean cable routing",
                "Perforated top panel for maximum thermal exhaust",
                "Pre-installed four 120mm quiet airflow fans"
            ],
            "specs": {
                "Size": "Mid-Tower",
                "Form Factor": "ATX / Micro-ATX / Mini-ITX",
                "Materials": "SGCC Steel / Tempered Glass",
                "GPU Clearance": "435 mm",
                "Radiator Support": "Up to 360mm top/side/bottom"
            }
        },
        {
            "id": 42,
            "name": "SteelSeries Apex Pro TKL",
            "brand": "SteelSeries",
            "category": "peripherals",
            "price": 189.99,
            "img": "images/product_peripherals_keyboard.png",
            "badge": "best",
            "rating": 4.8,
            "reviews": 310,
            "description": "The world's fastest mechanical gaming keyboard with adjustable switches.",
            "long_description": "The SteelSeries Apex Pro TKL features OmniPoint 2.0 adjustable mechanical switches, delivering 11x faster response and 10x swifter actuation. Fully customize the actuation point of every key from a hair-trigger 0.2mm to 3.8mm.",
            "features": [
                "OmniPoint 2.0 adjustable mechanical switches",
                "Built-in smart OLED display for profile monitoring",
                "Aircraft-grade aluminum frame construction",
                "Premium magnetic wrist rest included"
            ],
            "specs": {
                "Type": "Mechanical",
                "Form Factor": "TKL (Tenkeyless)",
                "Switches": "OmniPoint 2.0 (Adjustable)",
                "RGB": "Per-Key RGB",
                "Actuation": "0.2mm to 3.8mm"
            }
        },
        {
            "id": 43,
            "name": "Keychron Q1 Pro",
            "brand": "Keychron",
            "category": "peripherals",
            "price": 199.99,
            "img": "images/product_peripherals_keyboard.png",
            "rating": 4.9,
            "reviews": 78,
            "description": "Premium full-metal wireless custom mechanical keyboard.",
            "long_description": "The Keychron Q1 Pro is a premium all-aluminum wireless mechanical keyboard. With a double-gasket design, custom sound absorbing foams, hot-swappable switches, and QMK/VIA key remapping support, it is the ultimate typing tool.",
            "features": [
                "Full CNC machined aluminum premium body",
                "Bluetooth 5.1 & Wired dual connectivity modes",
                "Double-Gasket mount structure for flexible typing feel",
                "QMK/VIA open-source firmware compatibility"
            ],
            "specs": {
                "Type": "Custom Mechanical",
                "Form Factor": "75% Layout",
                "Switches": "Keychron K Pro Red (Linear)",
                "Hot-Swappable": "Yes (5-pin & 3-pin)",
                "Body": "CNC Aluminum"
            }
        },
        {
            "id": 44,
            "name": "ASUS ROG Swift PG27AQDM",
            "brand": "ASUS",
            "category": "peripherals",
            "price": 899.99,
            "img": "images/product_peripherals_monitor.png",
            "badge": "hot",
            "rating": 4.9,
            "reviews": 115,
            "description": "Stunning 27-inch 1440p 240Hz OLED gaming monitor.",
            "long_description": "The ROG Swift OLED PG27AQDM features a 27-inch 1440p OLED panel with a blazing 240Hz refresh rate and a near-instant 0.03ms response time. Boasting a highly efficient custom heatsink, it reduces burn-in risk and delivers 17% higher peak brightness.",
            "features": [
                "27-inch WQHD (2560x1440) OLED panel",
                "Blazing 240Hz refresh rate, 0.03ms response time",
                "Intelligent cooling system to prevent burn-in",
                "HDR10 support and 1000 nits peak brightness"
            ],
            "specs": {
                "Size": "27 inch",
                "Panel Type": "OLED",
                "Resolution": "2560 x 1440 (WQHD)",
                "Refresh Rate": "240Hz",
                "Response Time": "0.03ms (GtG)",
                "Sync Tech": "G-Sync / FreeSync Compatible"
            }
        },
        {
            "id": 45,
            "name": "BlackShark V2 Pro",
            "brand": "Razer",
            "category": "peripherals",
            "price": 179.99,
            "img": "images/product_peripherals_headset.png",
            "rating": 4.7,
            "reviews": 432,
            "description": "Ultimate wireless esports gaming headset with studio microphone.",
            "long_description": "If esports is your calling, answer it with the Razer BlackShark V2 Pro. Featuring Razer HyperSpeed Wireless, custom Triforce Titanium 50mm drivers, and a brand-new super-wideband studio-quality microphone, it is the premier competitive headset.",
            "features": [
                "Razer HyperSpeed Wireless technology for lossless audio",
                "Razer TriForce Titanium 50mm Drivers",
                "Next-gen super-wideband detachable microphone",
                "Advanced passive noise isolation padding"
            ],
            "specs": {
                "Type": "Over-Ear Wireless",
                "Drivers": "50mm Titanium",
                "Microphone": "Detachable 9.9mm Cardioid",
                "Battery": "Up to 70 hours",
                "Weight": "320g"
            }
        },
        {
            "id": 46,
            "name": "Logitech G502 X Plus",
            "brand": "Logitech",
            "category": "peripherals",
            "price": 159.99,
            "img": "images/product_peripherals_mouse.png",
            "rating": 4.7,
            "reviews": 290,
            "description": "Iconic gaming mouse with hybrid optical-mechanical switches and RGB.",
            "long_description": "The Logitech G502 X Plus is the latest iteration of the world's most popular gaming mouse. Redesigned with hybrid LIGHTFORCE optical-mechanical switches, LIGHTSPEED wireless protocol, and customizable active RGB lighting.",
            "features": [
                "LIGHTFORCE hybrid optical-mechanical switches",
                "LIGHTSPEED wireless connectivity with 68% faster response",
                "HERO 25K sub-micron precision gaming sensor",
                "Dual-mode hyper-fast scroll wheel"
            ],
            "specs": {
                "Sensor": "HERO 25K",
                "DPI": "100 - 25,600",
                "Battery": "Up to 120 hours (RGB off)",
                "RGB": "8-Zone Active RGB",
                "Weight": "106g"
            }
        },
        {
            "id": 47,
            "name": "RTX 4060",
            "brand": "NVIDIA",
            "category": "gpu",
            "price": 299.99,
            "img": "images/product_gpu.png",
            "rating": 4.5,
            "reviews": 310,
            "description": "Efficient 1080p gaming with DLSS 3 frame generation.",
            "long_description": "The NVIDIA GeForce RTX 4060 delivers incredible performance for gamers and creators at 1080p. Enjoy immersive ray-traced graphics and ultra-high framerates with DLSS 3 support, while consuming extremely low power.",
            "features": [
                "Ada Lovelace high-efficiency architecture",
                "NVIDIA DLSS 3 Frame Generation",
                "8GB GDDR6 128-bit memory",
                "Extremely low power usage (115W gaming average)"
            ],
            "specs": {
                "Memory": "8GB GDDR6",
                "Cores": "3072 CUDA Cores",
                "Interface": "PCIe 4.0 x8",
                "TDP": "115W"
            }
        },
        {
            "id": 48,
            "name": "RX 7900 XTX",
            "brand": "AMD",
            "category": "gpu",
            "price": 929.99,
            "img": "images/product_gpu.png",
            "badge": "hot",
            "rating": 4.8,
            "reviews": 185,
            "description": "AMD's flagship graphics card with massive 24GB VRAM and RDNA 3.",
            "long_description": "Experience unprecedented 4K performance and visuals with the AMD Radeon RX 7900 XTX graphics card, featuring 24GB of ultra-fast GDDR6 memory, next-generation AMD RDNA 3 architecture, and advanced ray-tracing acceleration.",
            "features": [
                "AMD RDNA 3 chiplet architecture",
                "Massive 24GB GDDR6 VRAM",
                "DisplayPort 2.1 support for ultra-high refresh rates",
                "AV1 dual hardware encoders"
            ],
            "specs": {
                "Memory": "24GB GDDR6",
                "Bus Width": "384-bit",
                "Boost Clock": "2.50 GHz",
                "TDP": "355W"
            }
        },
        {
            "id": 49,
            "name": "Corsair SF750 SFX",
            "brand": "Corsair",
            "category": "psu",
            "price": 179.99,
            "img": "images/product_psu.png",
            "rating": 4.9,
            "reviews": 340,
            "description": "The gold standard for small form factor (SFF) builds with Platinum efficiency.",
            "long_description": "The CORSAIR SF750 is an elite SFX power supply, delivering a massive 750W power output inside small form factor chassis. Boasting 80 PLUS Platinum efficiency and individually sleeved cables, it is the undisputed choice for SFF enthusiasts.",
            "features": [
                "80 PLUS Platinum certified efficiency",
                "SFX Form factor for small cases (SFF)",
                "Individually sleeved premium black cables",
                "Zero RPM fan mode for near-silent operation"
            ],
            "specs": {
                "Wattage": "750W",
                "Rating": "80+ Platinum",
                "Form Factor": "SFX",
                "Cables": "Fully Modular",
                "Warranty": "7 Years"
            }
        },
        {
            "id": 50,
            "name": "Kraken Elite 360 RGB",
            "brand": "NZXT",
            "category": "cooling",
            "price": 279.99,
            "img": "images/product_cooling.png",
            "badge": "new",
            "rating": 4.9,
            "reviews": 96,
            "description": "High-performance liquid cooler with customizable 2.36\" LCD display.",
            "long_description": "Get high-performance cooling and display a favorite GIF or image, track real-time PC performance metrics, and more with the NZXT Kraken Elite 360 RGB liquid cooler. Featuring an ultra-crisp wide-angle LCD screen and premium static pressure fans.",
            "features": [
                "2.36-inch wide-angle LCD display with 640x640 resolution",
                "Show custom GIFs, images, or real-time system stats",
                "Includes three F120 RGB Core high-static fans",
                "Asetek pump provides whisper-quiet optimal cooling"
            ],
            "specs": {
                "Type": "AIO Liquid Cooler",
                "Radiator Size": "360mm",
                "Pump RPM": "800 - 2800 RPM",
                "LCD Size": "2.36 inch (640x640 resolution)",
                "Fans": "3x 120mm RGB Core PWM"
            }
        },
        {
            "id": 51,
            "name": "RTX 4070 Ti Super",
            "brand": "NVIDIA",
            "category": "gpu",
            "price": 799.99,
            "img": "images/product_gpu.png",
            "badge": "hot",
            "rating": 4.7,
            "reviews": 118,
            "description": "Perfect 1440p and entry 4K GPU with 16GB high-speed memory.",
            "long_description": "The NVIDIA GeForce RTX 4070 Ti Super is equipped with 16GB of VRAM and a 256-bit bus, making it the perfect upgrade for super-high frame rate 1440p gaming and highly detailed entry-level 4K gaming experiences.",
            "features": ["16GB GDDR6X VRAM", "DLSS 3.5 Support", "Generous 256-bit bus width"],
            "specs": {"Memory": "16GB GDDR6X", "Cores": "8448 CUDA Cores", "TDP": "285W"}
        },
        {
            "id": 52,
            "name": "Ryzen 7 5700X3D",
            "brand": "AMD",
            "category": "cpu",
            "price": 204.99,
            "img": "images/product_cpu.png",
            "rating": 4.8,
            "reviews": 215,
            "description": "The ultimate gaming upgrade for existing AM4 motherboard users.",
            "long_description": "Breathe new life into your AM4 gaming rig with the AMD Ryzen 7 5700X3D. Featuring AMD 3D V-Cache technology, this 8-core CPU delivers staggering gaming boosts to match much newer platforms.",
            "features": ["AMD 3D V-Cache", "8 Cores & 16 Threads", "Socket AM4 Compatibility"],
            "specs": {"Cores": "8", "Threads": "16", "Socket": "AM4", "L3 Cache": "96MB", "TDP": "105W"}
        },
        {
            "id": 53,
            "name": "Core i7-14700K",
            "brand": "Intel",
            "category": "cpu",
            "price": 389.99,
            "img": "images/product_cpu.png",
            "badge": "hot",
            "rating": 4.8,
            "reviews": 310,
            "description": "Outstanding 20-core processor with incredible gaming and productivity speeds.",
            "long_description": "The Intel Core i7-14700K desktop processor features 20 cores (8 P-cores + 12 E-cores) and 28 threads. Designed for gamers and creators, it provides robust boost speeds up to 5.6 GHz out of the box.",
            "features": ["20 Cores / 28 Threads", "Up to 5.6 GHz max clock", "Intel LGA1700 Socket support"],
            "specs": {"Cores": "20 (8P + 12E)", "Threads": "28", "Boost": "5.6GHz", "TDP": "125W Base"}
        },
        {
            "id": 54,
            "name": "TUF Gaming B650-Plus WiFi",
            "brand": "ASUS",
            "category": "mobo",
            "price": 199.99,
            "img": "images/product_mobo.png",
            "rating": 4.6,
            "reviews": 165,
            "description": "Military-grade AM5 motherboard with outstanding heat dissipation.",
            "long_description": "The ASUS TUF Gaming B650-Plus WiFi takes all the essential elements of the latest AMD Ryzen processors and combines them with game-ready features and proven durability, backed by robust power delivery.",
            "features": ["12+2 DrMOS power stages", "PCIe 5.0 for M.2 SSD", "Onboard WiFi 6 + 2.5Gb LAN"],
            "specs": {"Socket": "AM5", "Chipset": "AMD B650", "Form": "ATX", "M.2 Slots": "3"}
        },
        {
            "id": 55,
            "name": "MPG B650 Carbon WiFi",
            "brand": "MSI",
            "category": "mobo",
            "price": 269.99,
            "img": "images/product_mobo.png",
            "rating": 4.7,
            "reviews": 84,
            "description": "Premium AM5 board with high-end carbon looks and massive VRM.",
            "long_description": "MSI MPG B650 Carbon WiFi features a sleek carbon-black color scheme, robust 16+2+1 Duet Rail Power System, heavy VRM heatsinks, DDR5 compatibility, and advanced wireless speeds for competitive gamers.",
            "features": ["16+2+1 VRM Power Design", "PCIe 5.0 GPU & M.2 slots", "Extended Heatsink with Heatpipe"],
            "specs": {"Socket": "AM5", "Chipset": "AMD B650", "Form": "ATX", "RAM": "DDR5"}
        },
        {
            "id": 56,
            "name": "Vengeance 32GB DDR5 5600",
            "brand": "Corsair",
            "category": "ram",
            "price": 104.99,
            "img": "images/product_ram.png",
            "rating": 4.6,
            "reviews": 290,
            "description": "Optimized high-performance DDR5 memory with compact heatspreader.",
            "long_description": "CORSAIR VENGEANCE DDR5 delivers the higher frequencies and greater capacities of DDR5 technology in a high-quality, compact module that fits in almost any custom desktop PC build.",
            "features": ["High-frequency DDR5 capability", "Compact low-profile form factor", "Custom XMP 3.0 support"],
            "specs": {"Capacity": "32GB (2x16GB)", "Speed": "5600MHz", "Type": "DDR5", "Voltage": "1.25V"}
        },
        {
            "id": 57,
            "name": "Ripjaws S5 32GB DDR5",
            "brand": "G.Skill",
            "category": "ram",
            "price": 109.99,
            "img": "images/product_ram.png",
            "rating": 4.7,
            "reviews": 115,
            "description": "Low-profile high-speed DDR5 memory designed for Intel/AMD rigs.",
            "long_description": "Ripjaws S5 is a performance DDR5 memory series custom-built with hand-screened ICs and designed for optimal compatibility and low-profile installation under massive CPU air coolers.",
            "features": ["Low-profile 33mm height", "Hand-screened ICs for reliability", "Optimal sub-timing CL30 configuration"],
            "specs": {"Capacity": "32GB (2x16GB)", "Speed": "6000MHz", "Type": "DDR5", "Latency": "CL30"}
        },
        {
            "id": 58,
            "name": "WD Blue SN580 1TB",
            "brand": "Western Digital",
            "category": "ssd",
            "price": 64.99,
            "img": "images/product_ssd.png",
            "rating": 4.5,
            "reviews": 178,
            "description": "Affordable and highly efficient PCIe Gen4 NVMe storage.",
            "long_description": "Spark your creativity and boost gaming workflows with the WD Blue SN580 NVMe SSD. Featuring high-speed PCIe Gen4 read speeds up to 4,150MB/s at a very budget-friendly price point.",
            "features": ["PCIe Gen 4.0 x4 technology", "Up to 4,150 MB/s read speeds", "Low power consumption design"],
            "specs": {"Capacity": "1TB", "Read": "4,150 MB/s", "Write": "4,150 MB/s", "Form": "M.2"}
        },
        {
            "id": 59,
            "name": "Crucial T500 2TB",
            "brand": "Crucial",
            "category": "ssd",
            "price": 149.99,
            "img": "images/product_ssd.png",
            "rating": 4.8,
            "reviews": 134,
            "description": "Premium Gen4 SSD offering flagship speeds for PS5 and PC gaming.",
            "long_description": "Get exceptional performance with the Crucial T500 Gen4 NVMe SSD. Experience blazing fast sequential speeds up to 7,400MB/s, making it the perfect drive for high-end PCs and PS5 console upgrades.",
            "features": ["Sequential reads up to 7,400 MB/s", "Microsoft DirectStorage optimized", "Ideal for PS5 console expansion"],
            "specs": {"Capacity": "2TB", "Read": "7,400 MB/s", "Write": "7,000 MB/s", "TBW": "1200"}
        },
        {
            "id": 60,
            "name": "DeepCool LS720 SE",
            "brand": "DeepCool",
            "category": "cooling",
            "price": 99.99,
            "img": "images/product_cooling.png",
            "rating": 4.7,
            "reviews": 184,
            "description": "Affordable 360mm AIO cooler with high-performance anti-leak tech.",
            "long_description": "The DeepCool LS720 SE is a premium 360mm liquid CPU cooler featuring high-performance fourth-generation pump design, narrow frame ARGB fans, and custom anti-leak pressure release technology.",
            "features": ["4th Gen high-efficiency water pump", "Addressable RGB fans", "Patented anti-leak technology"],
            "specs": {"Type": "Liquid AIO", "Radiator": "360mm", "Fans": "3x 120mm ARGB", "Noise": "32.9 dBA"}
        },
        {
            "id": 61,
            "name": "NH-U12S chromax.black",
            "brand": "Noctua",
            "category": "cooling",
            "price": 89.99,
            "img": "images/product_cooling.png",
            "rating": 4.8,
            "reviews": 320,
            "description": "Compact premium single-tower air cooler in an all-black stealth look.",
            "long_description": "The NH-U12S chromax.black is an all-black version of Noctua's award-winning NH-U12S premium-quality quiet CPU cooler. Offering the same slim tower shape for 100% RAM clearance with a sleek stealth finish.",
            "features": ["All-black stealthy design", "100% RAM compatibility clearance", "Premium NF-F12 focused-flow fan"],
            "specs": {"Type": "Air Cooler", "Height": "158 mm", "Fans": "1x 120mm PWM", "Weight": "755 g"}
        },
        {
            "id": 62,
            "name": "Corsair RM750e",
            "brand": "Corsair",
            "category": "psu",
            "price": 99.99,
            "img": "images/product_psu.png",
            "rating": 4.7,
            "reviews": 412,
            "description": "ATX 3.0 fully modular 80+ Gold power supply with compact depth.",
            "long_description": "CORSAIR RMe Series Fully Modular Low-Noise Power Supplies provide quiet, reliable power with 80 PLUS Gold efficiency to your PC. Support for modern PCIe 5.0 12VHPWR cables included.",
            "features": ["80+ Gold Certified", "ATX 3.0 & PCIe 5.0 Ready", "Extremely compact 140mm depth"],
            "specs": {"Wattage": "750W", "Rating": "Gold", "Cables": "Modular", "12VHPWR": "Yes"}
        },
        {
            "id": 63,
            "name": "Vertex GX-1000",
            "brand": "Seasonic",
            "category": "psu",
            "price": 229.99,
            "img": "images/product_psu.png",
            "badge": "new",
            "rating": 4.9,
            "reviews": 56,
            "description": "Premium ATX 3.0 1000W PSU featuring native 12VHPWR connector.",
            "long_description": "The Seasonic Vertex GX-1000 is custom designed to power high-draw PCIe 5.0 graphics cards like the RTX 4090. Native ATX 3.0 standards and 80 Plus Gold certification guarantee smooth power.",
            "features": ["ATX 3.0 & PCIe 5.0 standard", "Native 12VHPWR cable included", "Fluid dynamic bearing silent fan"],
            "specs": {"Wattage": "1000W", "Rating": "Gold", "Form": "ATX", "Warranty": "10 Years"}
        },
        {
            "id": 64,
            "name": "LANCOOL 216 RGB",
            "brand": "Lian Li",
            "category": "case",
            "price": 99.99,
            "img": "images/product_case.png",
            "rating": 4.8,
            "reviews": 384,
            "description": "Mid-tower chassis featuring two massive 160mm front ARGB fans.",
            "long_description": "The Lian Li LANCOOL 216 is a mainstream mid-tower PC case designed for exceptional airflow. Featuring dual pre-installed 160mm ARGB fans and modular back panel configurations.",
            "features": ["Two 160mm and one 140mm PWM fans", "Modular rear panel layout", "Superb top radiator clearance"],
            "specs": {"Size": "Mid-Tower", "Form": "ATX / Micro-ATX", "Fans": "3 included", "GPU": "392mm"}
        },
        {
            "id": 65,
            "name": "Hyte Y60",
            "brand": "HYTE",
            "category": "case",
            "price": 199.99,
            "img": "images/product_case.png",
            "badge": "hot",
            "rating": 4.9,
            "reviews": 210,
            "description": "Panoramic 3-piece tempered glass case for a wrap-around aesthetic.",
            "long_description": "HYTE Y60 is a majestic mid-tower case featuring a panoramic 3-piece tempered glass bezel. It showcases your graphics card vertically, while providing rich ventilation channels around the base.",
            "features": ["3-piece panoramic glass layout", "Included custom PCIe 4.0 riser cable", "Cold floor cooling design"],
            "specs": {"Size": "Mid-Tower", "GPU Mount": "Vertical Only", "Riser": "PCIe 4.0", "Weight": "9.6 kg"}
        },
        {
            "id": 66,
            "name": "Logitech G502 Hero",
            "brand": "Logitech",
            "category": "peripherals",
            "price": 49.99,
            "img": "images/product_gpu.png",
            "rating": 4.6,
            "reviews": 920,
            "description": "The best-selling wired gaming mouse with customizable weights.",
            "long_description": "Logitech G502 HERO features an advanced optical gaming sensor for maximum tracking accuracy, customizable RGB lighting, custom game profiles, and adjustable weights.",
            "features": ["HERO 25K high-precision sensor", "11 fully programmable buttons", "Five adjustable 3.6g weights"],
            "specs": {"Sensor": "HERO 25K", "DPI": "25600", "Weight": "121g (+ weights)", "Connection": "Wired"}
        },
        {
            "id": 67,
            "name": "Arctis Nova Pro Wireless",
            "brand": "SteelSeries",
            "category": "peripherals",
            "price": 349.99,
            "img": "images/product_gpu.png",
            "rating": 4.8,
            "reviews": 184,
            "description": "Ultimate multi-system wireless gaming headset with active noise cancellation.",
            "long_description": "The Arctis Nova Pro Wireless reaches almighty audio levels, pairing premium high-fidelity speaker drivers with active noise cancellation, dual-battery hot-swapping, and multi-system DAC controls.",
            "features": ["Active Noise Cancellation (ANC)", "Hot-swappable dual battery system", "Multi-System Game DAC Hub"],
            "specs": {"Type": "Over-Ear Wireless", "Battery": "Infinite (hot-swap)", "ANC": "Yes", "DAC": "Included"}
        },
        {
            "id": 68,
            "name": "Keychron V1",
            "brand": "Keychron",
            "category": "peripherals",
            "price": 84.99,
            "img": "images/product_gpu.png",
            "rating": 4.7,
            "reviews": 134,
            "description": "Affordable 75% mechanical keyboard with hot-swappable switches.",
            "long_description": "The Keychron V1 is a fully customizable mechanical keyboard ready for any desktop. With a compact 75% layout, screw-in stabilizers, and hot-swappable switches, it delivers premium typing at a budget price.",
            "features": ["Compact 75% layout design", "Hot-swappable switch sockets", "Acoustic absorbing foam layers"],
            "specs": {"Type": "Mechanical", "Layout": "75%", "Switches": "Keychron K Pro Brown", "Hot-Swap": "Yes"}
        },
        {
            "id": 69,
            "name": "ROG Swift PG32UCDM",
            "brand": "ASUS",
            "category": "peripherals",
            "price": 1299.99,
            "img": "images/product_gpu.png",
            "badge": "hot",
            "rating": 5.0,
            "reviews": 42,
            "description": "Flagship 32-inch 4K 240Hz QD-OLED gaming monitor.",
            "long_description": "The ROG Swift OLED PG32UCDM boasts a 32-inch 4K QD-OLED panel that delivers incredibly vibrant colors, deep blacks, and a jaw-dropping 240Hz refresh rate with a near-instantaneous 0.03ms response time.",
            "features": ["32-inch 4K QD-OLED panel", "Blazing 240Hz / 0.03ms response", "Extreme 99% DCI-P3 color gamut"],
            "specs": {"Size": "32 inch", "Resolution": "3840 x 2160", "Panel": "QD-OLED", "Refresh": "240Hz"}
        },
        {
            "id": 70,
            "name": "RX 7900 XT",
            "brand": "AMD",
            "category": "gpu",
            "price": 699.99,
            "img": "images/product_gpu.png",
            "rating": 4.7,
            "reviews": 168,
            "description": "High-performance RDNA 3 graphics card with 20GB of VRAM.",
            "long_description": "Gamers demanding extreme frame rates at 1440p and high-fidelity 4K settings will find their perfect match in the AMD Radeon RX 7900 XT, featuring 20GB GDDR6 memory.",
            "features": ["AMD RDNA 3 Chiplet design", "20GB GDDR6 dedicated memory", "AV1 hardware encoding support"],
            "specs": {"Memory": "20GB GDDR6", "Cores": "5376 Stream Processors", "TDP": "315W"}
        }
    ]

    for data in products_data:
        product = Product(**data)
        db.add(product)

    db.commit()
    db.close()
    print(f"Successfully seeded {len(products_data)} products")


if __name__ == "__main__":
    seed_products()
>>>>>>> cad25c1464ccaae415f8921a4a451638d87fa508
