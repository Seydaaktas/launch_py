# launch_py — İki Kaplumbağa Launch Dosyası (ROS 2 Humble)

ROS 2 (`launch`, `launch_ros`, `rclpy`) ve `turtlesim` kullanılarak iki ayrı Turtlesim simülatörünün (`kt1` ve `kt2` namespace'leri altında) eş zamanlı başlatılmasını, her birinin kendi `daire_param` düğümüyle farklı parametrelerde dairesel hareket yapmasını sağlayan ROS 2 Python paketidir.

## Özellikler

- **Launch dosyası:** `launch/iki_kaplumbaga.launch.py`
- **İki simülatör:** `turtlesim_node`, `kt1` ve `kt2` namespace'leriyle iki kez başlatılır (`/kt1/turtlesim` ve `/kt2/turtlesim`).
- **Hareket düğümleri:** `daire_param` düğümü, göreli `turtle1/cmd_vel` topic'ine `Twist` mesajı yayınlayarak her namespace için bağımsız dairesel hareket üretir (`/kt1/daire_param` → `/kt1/turtle1/cmd_vel`, `/kt2/daire_param` → `/kt2/turtle1/cmd_vel`).
- **Komut satırı argümanları:** `hiz1` ve `hiz2` argümanlarıyla iki kaplumbağanın doğrusal hızları komut satırından değiştirilebilir.
- **Bonus (YAML parametre dosyası):** Tüm düğüm parametreleri (`hiz`, `acisal_hiz`, `frekans` ve arka plan renkleri) `config/kaplumbaga_params.yaml` dosyasından okunur; `hiz1` ve `hiz2` argümanları ile hızlar anlık olarak geçersiz kılınabilir.

## Paket Yapısı

```text
launch_py/
├── config/
│   └── kaplumbaga_params.yaml       # Bonus: YAML parametre dosyası
├── launch/
│   └── iki_kaplumbaga.launch.py     # İki kaplumbağa launch dosyası
├── launch_py/
│   ├── __init__.py
│   └── daire_param.py               # Parametreli dairesel hareket düğümü
├── resource/
│   └── launch_py
├── package.xml
├── setup.cfg
├── setup.py
├── rqt_graph.png                    # rqt_graph ekran görüntüsü
├── turtlesim_iki_kaplumbaga.png     # İki simülatör ekran görüntüsü
└── README.md
```

## Kurulum ve Derleme

```bash
cd ~/ros2_ws
colcon build --packages-select launch_py
source install/setup.bash
```

## Çalıştırma Komutları

### 1. Varsayılan Parametrelerle Başlatma (YAML + Varsayılan Argümanlar)

```bash
source ~/ros2_ws/install/setup.bash
ros2 launch launch_py iki_kaplumbaga.launch.py
```

Varsayılan değerler (`config/kaplumbaga_params.yaml`):
- **`kt1`:** `hiz = 2.0`, `acisal_hiz = 1.0`, `frekans = 10.0 Hz`
- **`kt2`:** `hiz = 1.2`, `acisal_hiz = -1.2`, `frekans = 10.0 Hz`

### 2. Komut Satırından `hiz1` ve `hiz2` Argümanlarıyla Başlatma

```bash
source ~/ros2_ws/install/setup.bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=3.0 hiz2:=1.5
```

### 3. Mevcut Launch Argümanlarını Görüntüleme

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py --show-args
```

### 4. Düğüm, Topic ve Parametre Doğrulama Komutları

İkinci bir terminalde:

```bash
ros2 node list
ros2 topic list
ros2 param get /kt1/daire_param hiz
ros2 param get /kt1/daire_param acisal_hiz
ros2 param get /kt2/daire_param hiz
ros2 param get /kt2/daire_param acisal_hiz
```

### 5. `rqt_graph` ile Düğüm Grafiğini Görüntüleme

```bash
rqt_graph
```

## `rqt_graph` Ekran Görüntüsü

![rqt_graph İki Kaplumbağa Düğüm Grafiği](rqt_graph.png)

## Turtlesim Simülatör Ekran Görüntüsü

![İki Kaplumbağa Turtlesim Simülatörü](turtlesim_iki_kaplumbaga.png)
