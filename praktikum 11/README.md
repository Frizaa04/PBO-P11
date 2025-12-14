Pelaanggaran SRP:
ValidatorManager memiliki lebih dari saatu tanggung jawab syaitu validasi SKS, Valsidasi Prasyarat, Validasi IPK dan jika salah satu diubah class juga harus diubah

Pelanggaran OCP:
Jika ingin menambahkan aturan baru seperti payment kita harus memodifikasi method validate

Pelanggaran DIP:
ValidatorManager bergantungn langsung pada detail aturan validasi dan tidak ada abstraksi untuk aturan validasi