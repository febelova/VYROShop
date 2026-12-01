from flask import Flask, render_template, abort

app = Flask(__name__)

PRODUK = [
    {
        "id": 1,
        "nama": "VYRO Pulse Runner Pro",
        "kategori": "Sepatu",
        "harga": 299000,
        "gambar": "sepatu.png",
        "deskripsi": "Sepatu olahraga dengan desain modern dan kombinasi warna putih-merah yang bold. Dirancang untuk memberikan kenyamanan dan mendukung setiap langkah, baik saat berolahraga maupun beraktivitas sehari-hari."
    },
    {
        "id": 2,
        "nama": "VYRO Grip Crew Socks",
        "kategori": "Kaos Kaki",
        "harga": 35000,
        "gambar": "kaos-kaki.png",
        "deskripsi": "Kaos kaki sporty dengan desain ribbed dan aksen merah khas VYRO. Memberikan kenyamanan dan dukungan untuk menemani aktivitas olahraga maupun penggunaan sehari-hari."
    },
    {
        "id": 3,
        "nama": "VYRO AeroDry Training Tee",
        "kategori": "Kaos",
        "harga": 95000,
        "gambar": "kaos.png",
        "deskripsi": "Kaos olahraga dengan material ringan dan desain breathable. Memiliki tampilan minimalis dengan detail merah yang sporty, cocok untuk workout, running, maupun casual activities."
    },
    {
        "id": 4,
        "nama": "VYRO FlexMove Sport Shorts",
        "kategori": "Celana",
        "harga": 119000,
        "gambar": "celana.png",
        "deskripsi": "Celana olahraga dengan potongan casual dan desain fleksibel untuk mendukung berbagai gerakan. Dilengkapi detail warna hitam dan merah yang memberikan sentuhan sporty dan modern."
    },
    {
        "id": 5,
        "nama": "VYRO HydroLock Tumbler",
        "kategori": "Tumbler",
        "harga": 115000,
        "gambar": "tumbler.png",
        "deskripsi": "Tumbler berdesain minimalis dengan perpaduan putih, hitam, dan merah. Memiliki kapasitas 1000 ml serta tutup praktis untuk menemani kebutuhan hidrasi saat olahraga maupun beraktivitas."
    },
    {
        "id": 6,
        "nama": "VYRO SweatStop Headband",
        "kategori": "Headband",
        "harga": 20000,
        "gambar": "headband.png",
        "deskripsi": "Headband unisex dengan desain simpel dan kombinasi warna khas VYRO. Ringan, fleksibel, dan cocok digunakan untuk running, gym, maupun berbagai aktivitas olahraga lainnya."
    }
]


@app.route("/")
def index():
    return render_template("index.html", produk=PRODUK)


@app.route("/detail/<int:id>")
@app.route("/produk/<int:id>")
def detail(id):
    barang_ditemukan = next((item for item in PRODUK if item["id"] == id), None)
    if barang_ditemukan is None:
        abort(404)
    return render_template("detail.html", barang=barang_ditemukan)


if __name__ == "__main__":
    app.run(debug=True)