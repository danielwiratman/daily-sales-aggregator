# DAILY SALES SQLITE DB

```text
┌────────────┬─────────────────────────────┬───────────────┬─────────────┬────────────┐
│ product_id │        product_name         │ total_revenue │ order_count │  run_date  │
├────────────┼─────────────────────────────┼───────────────┼─────────────┼────────────┤
│ 1          │ UltraLink Processor Lite    │ 1406060000.0  │ 11          │ 2026-01-15 │
│ 2          │ Digital+ SSD Drive          │ 2570900000.0  │ 14          │ 2026-01-15 │
│ 3          │ EliteCore Smartwatch Max    │ 1909030000.0  │ 15          │ 2026-01-15 │
│ 4          │ NexGen Microphone Mini      │ 1321290000.0  │ 5           │ 2026-01-15 │
│ 5          │ EliteCore USB Cable Max     │ 1266420000.0  │ 8           │ 2026-01-15 │
│ 6          │ EliteCore Smartwatch        │ 2369940000.0  │ 9           │ 2026-01-15 │
│ 7          │ NexGen Phone Case Mini      │ 1234130000.0  │ 7           │ 2026-01-15 │
│ 8          │ SmartGear Headset           │ 1058540000.0  │ 9           │ 2026-01-15 │
│ 9          │ NexGen Phone Case           │ 922760000.0   │ 5           │ 2026-01-15 │
│ 10         │ UltraLink Headset Mini      │ 2791320000.0  │ 9           │ 2026-01-15 │
│ 11         │ Digital+ Phone Case         │ 3276500000.0  │ 8           │ 2026-01-15 │
│ 12         │ NexGen Headset Plus         │ 3336160000.0  │ 11          │ 2026-01-15 │
│ 13         │ SmartGear Processor Mini    │ 2211840000.0  │ 7           │ 2026-01-15 │
│ 14         │ UltraLink SSD Drive         │ 3569240000.0  │ 14          │ 2026-01-15 │
│ 15         │ UltraLink Mouse             │ 2787600000.0  │ 10          │ 2026-01-15 │
│ 16         │ SmartGear Mouse Pro         │ 2173620000.0  │ 9           │ 2026-01-15 │
│ 17         │ ProMax RAM Module           │ 1752620000.0  │ 9           │ 2026-01-15 │
│ 18         │ Digital+ Webcam             │ 1435390000.0  │ 12          │ 2026-01-15 │
│ 19         │ Digital+ Phone Case         │ 2559460000.0  │ 8           │ 2026-01-15 │
│ 20         │ EliteCore Laptop            │ 1993200000.0  │ 11          │ 2026-01-15 │
│ 21         │ UltraLink Graphics Card     │ 4532410000.0  │ 16          │ 2026-01-15 │
│ 22         │ EliteCore Processor         │ 3540460000.0  │ 10          │ 2026-01-15 │
│ 23         │ NexGen Headset Ultra        │ 2310210000.0  │ 8           │ 2026-01-15 │
│ 24         │ UltraLink Tablet            │ 797640000.0   │ 6           │ 2026-01-15 │
│ 25         │ Digital+ Tablet             │ 2551060000.0  │ 7           │ 2026-01-15 │
│ 26         │ EliteCore Power Bank        │ 2182430000.0  │ 8           │ 2026-01-15 │
│ 27         │ Digital+ Laptop Lite        │ 2883200000.0  │ 18          │ 2026-01-15 │
│ 28         │ EliteCore Webcam            │ 1425700000.0  │ 7           │ 2026-01-15 │
│ 29         │ Digital+ SSD Drive          │ 3490970000.0  │ 15          │ 2026-01-15 │
│ 30         │ Digital+ USB Cable          │ 1792840000.0  │ 10          │ 2026-01-15 │
│ 31         │ ProMax RAM Module Pro       │ 1665890000.0  │ 9           │ 2026-01-15 │
│ 32         │ UltraLink Speaker           │ 3113070000.0  │ 12          │ 2026-01-15 │
│ 33         │ EliteCore Charger Plus      │ 2960970000.0  │ 14          │ 2026-01-15 │
│ 34         │ TechPro Charger Mini        │ 4385910000.0  │ 16          │ 2026-01-15 │
│ 35         │ TechPro Tablet              │ 2042060000.0  │ 12          │ 2026-01-15 │
│ 36         │ UltraLink Router            │ 1889120000.0  │ 10          │ 2026-01-15 │
│ 37         │ SmartGear RAM Module        │ 2718190000.0  │ 9           │ 2026-01-15 │
│ 38         │ TechPro Microphone          │ 2040620000.0  │ 8           │ 2026-01-15 │
│ 39         │ UltraLink Monitor           │ 1118740000.0  │ 5           │ 2026-01-15 │
│ 40         │ SmartGear Monitor           │ 2962370000.0  │ 11          │ 2026-01-15 │
│ 41         │ ProMax Router               │ 1768140000.0  │ 9           │ 2026-01-15 │
│ 42         │ UltraLink Keyboard Pro      │ 1868560000.0  │ 6           │ 2026-01-15 │
│ 43         │ SmartGear Mouse             │ 3391910000.0  │ 13          │ 2026-01-15 │
│ 44         │ SmartGear USB Cable Plus    │ 4572440000.0  │ 15          │ 2026-01-15 │
│ 45         │ TechPro Microphone          │ 2950870000.0  │ 12          │ 2026-01-15 │
│ 46         │ ProMax USB Cable Mini       │ 3035750000.0  │ 13          │ 2026-01-15 │
│ 47         │ NexGen Mouse Mini           │ 4988040000.0  │ 14          │ 2026-01-15 │
│ 48         │ EliteCore Laptop Mini       │ 1114970000.0  │ 5           │ 2026-01-15 │
│ 49         │ ProMax RAM Module           │ 3446920000.0  │ 11          │ 2026-01-15 │
│ 50         │ TechPro Graphics Card Ultra │ 4946950000.0  │ 19          │ 2026-01-15 │
│ 51         │ UltraLink Monitor           │ 1578800000.0  │ 8           │ 2026-01-15 │
│ 52         │ Digital+ Webcam Plus        │ 2687900000.0  │ 10          │ 2026-01-15 │
│ 53         │ TechPro Keyboard            │ 1092230000.0  │ 11          │ 2026-01-15 │
│ 54         │ EliteCore SSD Drive Max     │ 2825380000.0  │ 8           │ 2026-01-15 │
│ 55         │ Digital+ Microphone Lite    │ 2348900000.0  │ 8           │ 2026-01-15 │
│ 56         │ NexGen Webcam               │ 1998570000.0  │ 10          │ 2026-01-15 │
│ 57         │ ProMax SSD Drive            │ 3855350000.0  │ 12          │ 2026-01-15 │
│ 58         │ Digital+ RAM Module Max     │ 4407330000.0  │ 13          │ 2026-01-15 │
│ 59         │ EliteCore Phone Case Mini   │ 2597690000.0  │ 10          │ 2026-01-15 │
│ 60         │ Digital+ Phone Case Pro     │ 1566530000.0  │ 10          │ 2026-01-15 │
│ 61         │ EliteCore Smartwatch Mini   │ 2383610000.0  │ 8           │ 2026-01-15 │
│ 62         │ SmartGear Tablet            │ 2430130000.0  │ 10          │ 2026-01-15 │
│ 63         │ SmartGear Power Bank        │ 3245390000.0  │ 11          │ 2026-01-15 │
│ 64         │ EliteCore Tablet Lite       │ 1007550000.0  │ 5           │ 2026-01-15 │
│ 65         │ EliteCore Power Bank        │ 2439650000.0  │ 9           │ 2026-01-15 │
│ 66         │ Digital+ Keyboard           │ 2387010000.0  │ 13          │ 2026-01-15 │
│ 67         │ ProMax Mouse Mini           │ 2145000000.0  │ 13          │ 2026-01-15 │
│ 68         │ EliteCore Webcam            │ 2387060000.0  │ 8           │ 2026-01-15 │
│ 69         │ ProMax Webcam Mini          │ 1131940000.0  │ 6           │ 2026-01-15 │
│ 70         │ Digital+ Charger            │ 371750000.0   │ 5           │ 2026-01-15 │
│ 71         │ EliteCore Graphics Card Pro │ 2714910000.0  │ 10          │ 2026-01-15 │
│ 72         │ TechPro Router              │ 1524280000.0  │ 8           │ 2026-01-15 │
│ 73         │ NexGen Smartwatch Max       │ 2558000000.0  │ 6           │ 2026-01-15 │
│ 74         │ ProMax Headset Plus         │ 1031580000.0  │ 5           │ 2026-01-15 │
│ 75         │ NexGen Graphics Card Plus   │ 1588180000.0  │ 6           │ 2026-01-15 │
│ 76         │ SmartGear USB Cable Ultra   │ 2119830000.0  │ 9           │ 2026-01-15 │
│ 77         │ SmartGear Processor         │ 1952440000.0  │ 5           │ 2026-01-15 │
│ 78         │ EliteCore Charger X         │ 1086640000.0  │ 9           │ 2026-01-15 │
│ 79         │ UltraLink Power Bank Ultra  │ 3816010000.0  │ 13          │ 2026-01-15 │
│ 80         │ UltraLink Processor         │ 3705660000.0  │ 11          │ 2026-01-15 │
│ 81         │ ProMax Tablet               │ 1797290000.0  │ 8           │ 2026-01-15 │
│ 82         │ SmartGear Tablet            │ 2534290000.0  │ 8           │ 2026-01-15 │
│ 83         │ UltraLink Smartwatch        │ 2310670000.0  │ 16          │ 2026-01-15 │
│ 84         │ ProMax Motherboard          │ 3093530000.0  │ 9           │ 2026-01-15 │
│ 85         │ UltraLink Microphone Plus   │ 1949000000.0  │ 8           │ 2026-01-15 │
│ 86         │ UltraLink Webcam            │ 2044190000.0  │ 10          │ 2026-01-15 │
│ 87         │ UltraLink Microphone Plus   │ 3344720000.0  │ 10          │ 2026-01-15 │
│ 88         │ ProMax Motherboard Lite     │ 2427970000.0  │ 10          │ 2026-01-15 │
│ 89         │ EliteCore Router X          │ 3225230000.0  │ 9           │ 2026-01-15 │
│ 90         │ Digital+ Webcam Lite        │ 2866830000.0  │ 12          │ 2026-01-15 │
│ 91         │ UltraLink Keyboard Max      │ 2029400000.0  │ 10          │ 2026-01-15 │
│ 92         │ Digital+ RAM Module Pro     │ 2238700000.0  │ 10          │ 2026-01-15 │
│ 93         │ TechPro Mouse               │ 4795640000.0  │ 18          │ 2026-01-15 │
│ 94         │ EliteCore Processor         │ 4094010000.0  │ 8           │ 2026-01-15 │
│ 95         │ NexGen Monitor              │ 4438020000.0  │ 16          │ 2026-01-15 │
│ 96         │ ProMax Tablet               │ 2022840000.0  │ 6           │ 2026-01-15 │
│ 97         │ SmartGear Monitor Ultra     │ 1664140000.0  │ 8           │ 2026-01-15 │
│ 98         │ NexGen Router               │ 1864200000.0  │ 13          │ 2026-01-15 │
│ 99         │ NexGen Webcam               │ 2304130000.0  │ 9           │ 2026-01-15 │
│ 100        │ Digital+ Monitor            │ 3117320000.0  │ 13          │ 2026-01-15 │
└────────────┴─────────────────────────────┴───────────────┴─────────────┴────────────┘

```

# DAILY REPORT CSV

```csv
rank,product_name,total_revenue
1,NexGen Mouse Mini,4988040000
2,TechPro Graphics Card Ultra,4946950000
3,TechPro Mouse,4795640000
4,SmartGear USB Cable Plus,4572440000
5,UltraLink Graphics Card,4532410000
```

All is equal to manual Excel calculations.
