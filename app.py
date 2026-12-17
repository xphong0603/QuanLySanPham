from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def trang_chu():
    san_pham = {
        "Laptop Acer" : 15000000,
        "Laptop ASUS" : 13000000,
        "Macbook" : 20000000,
        "bàn phím Aula" : 900000
    }

    san_pham1 = {
        "Laptop Acer" : 15,
        "Laptop ASUS" : 13,
        "Macbook" : 20,
        "bàn phím Aula" : 9
    }
    so_loai = len(san_pham)
    tong_hang = sum(san_pham1.values())
    return render_template(
        "index.html",
        san_pham=san_pham, 
        san_pham1=san_pham1,
        so_loai=so_loai,
        tong_hang=tong_hang

    )

if __name__ == "__main__":
    app.run(debug=True)

