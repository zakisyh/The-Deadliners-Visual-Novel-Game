# =====================================================================
# CHAPTER 1 — THE FIRST MEETING
# 88 DAYS LEFT | Dua hari setelah prolog
# =====================================================================

label chapter_1:
    scene black with fade
    $ days_left = 88
    centered "{size=50}CHAPTER 01{/size}\n{size=42}THE FIRST MEETING{/size}\n{size=34}88 DAYS LEFT{/size}"

    play music "audio/BGM/insomniac.mp3" fadeout 1.0 fadein 1.0 loop volume 0.38

    jump ch1_scene_01


# =====================================================================
# SCENE 01 — TWO DAYS LATER
# Lokasi cerita: area duduk dekat perpustakaan kampus, BUKAN kelas.
# =====================================================================

label ch1_scene_01:
    scene expression "images/bg/td_perpustakaan_siang.webp" with dissolve

    $ hud_visible = True

    "Dua hari setelah pembentukan kelompok."
    "Sesuai janji di grup, mereka akan bertemu untuk membahas konsep proyek."
    "Tempatnya di area duduk dekat perpustakaan kampus."
    "Ketika Luuk sampai, Jane sudah lebih dulu berada di sana."

    # Gameplay guide: only once in this playthrough.
    if not td_gameplay_guide_seen:
        call screen td_gameplay_guide
        $ td_gameplay_guide_seen = True

    show designer prtr_neutral at prtr_stage(0.70)
    with dissolve
    show coder prtr_neutral at prtr_travel(-0.30, 0.30)
    pause 0.6

    designer "Eh, sini."
    coder "Lo udah lama?"
    designer "Nggak juga. Baru beberapa menit."
    coder "Gue kira gue telat."
    designer "Belum. Masih sesuai jamnya, kok."
    coder "Syukurlah."
    show designer prtr_skeptical at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Tapi tumben juga lo datang tepat waktu."

    # PILIHAN 1 — Hanya mengubah respons Coder
    menu:
        "Ya masa gue telat terus.":
            show coder prtr_embarrassed at prtr_stage(0.30)
            with Dissolve(0.12)
            coder "Ya masa gue telat terus."
            designer "Kemarin pas kelas juga lo hampir kesiangan."
            coder "Iya, kan hampir. Bukan beneran."
            designer "Oke deh, terserah lo."

        "Gue juga kaget bisa tepat waktu.":
            coder "Gue juga kaget bisa tepat waktu."
            designer "Setidaknya lo sadar."
            coder "Bisa nggak sih sekali aja lo muji?"
            designer "Bagus, hari ini lo nggak telat."
            coder "Nah, gitu dong."

    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Btw, Adrian udah ngabarin lo belum?"
    coder "Belum ngecek grup gue"
    designer "Tadi katanya lagi ke sini"
    coder "Oh, ya udah. Tunggu bentar"
    designer "Iya. Sambil nunggu, lo udah kepikiran mau bikin web apa?"
    show coder prtr_thinking at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Belum yang jelas. Gue malah mau denger ide lo dulu."
    designer "Gue ada satu, sih. Nanti tunggu lengkap aja."
    coder "Oke."

    "Tak lama kemudian, anggota ketiga mereka datang sambil membawa tas."

    show coder prtr_neutral at prtr_travel(0.30, 0.20)
    show designer prtr_neutral at prtr_travel(0.70, 0.50)
    show anomaly prtr_neutral at prtr_travel(1.30, 0.80)
    pause 0.6

    anomaly "Eh, di sini, ya?"
    designer "Iya, sini aja."
    coder "Kirain lo nyasar."
    anomaly "Hampir. Gue jarang ke sini soalnya."
    designer "Lo biasanya nongkrong di mana?"
    anomaly "Kantin paling. Kalau nggak ada kelas, langsung balik."
    coder "Wah, sama berarti."

    "Dia duduk dan meletakkan tas di samping kursi."
    "Untuk beberapa saat, mereka hanya sibuk menyiapkan HP dan catatan masing-masing."

    designer "Oke, udah lengkap. Kita bahas konsepnya dulu, ya?"
    coder "Boleh."
    anomaly "Iya."

    jump ch1_scene_02


# =====================================================================
# SCENE 02 — THE MUSEUM PROJECT
# Lokasi: masih di area duduk dekat perpustakaan
# =====================================================================

label ch1_scene_02:
    "Jane membuka catatan di HP-nya."

    designer "Jadi, hari ini kita tentuin dulu konsep website yang mau kita bikin, ya?"
    coder "Iya. Yang penting kita sepakat dulu soal konsep sama fitur utamanya."
    show designer prtr_explaining at prtr_stage(0.50)
    with Dissolve(0.12)
    designer "Nah, gue kepikiran bikin website museum."
    coder "Museum?"
    designer "Iya. Yang ada informasi tempatnya, koleksinya, sama pesan tiket."
    coder "Oh, bisa juga."
    designer "Menurut lo ribet nggak?"
    show coder prtr_thinking at prtr_stage(0.20)
    with Dissolve(0.12)
    coder "Kalau cuma tampilan mah enggak. Yang perlu dipikirin sistem tiketnya."
    designer "Kan tugasnya memang harus interaktif."
    show coder prtr_thinking at prtr_stage(0.20)
    with Dissolve(0.12)
    coder "Iya, gue tahu. Gue cuma mikirin cara bikinnya."
    designer "Misalnya pengunjung bisa pilih tanggal sama jumlah tiket."
    coder "Terus isi nama atau data pengunjung."
    designer "Habis itu ada konfirmasi pesanan."
    coder "Nah, itu masuk akal."

    show designer prtr_neutral at prtr_stage(0.50)
    show anomaly prtr_checking_phone at prtr_stage(0.80)
    with Dissolve(0.12)
    "Adrian mengikuti pembicaraan sambil sesekali melihat catatan di layar HP-nya."

    designer "Kalau museumnya bikin sendiri aja gimana? Maksud gue, museum fiktif."
    coder "Malah lebih gampang. Kita bisa bikin informasi sama koleksinya sendiri."
    show anomaly prtr_confused at prtr_stage(0.80)
    with Dissolve(0.12)
    anomaly "Oh, museum buatan kita gitu?"
    show anomaly prtr_neutral at prtr_stage(0.80)
    show coder prtr_neutral at prtr_stage(0.20)
    with Dissolve(0.12)
    designer "Iya, kurang lebih."
    anomaly "Oke."

    designer "Tema sejarah sama budaya kota mungkin cocok."
    coder "Boleh. Tapi data koleksinya jangan asal-asalan juga."
    designer "Iya, nanti kita bikin yang nyambung semua."
    coder "Terus nama museumnya?"
    designer "Gue tadi kepikiran... Museum Arunika."
    coder "Arunika?"
    designer "Iya. Gimana?"
    coder "Lumayan. Enak didenger."
    designer "Berarti oke?"
    coder "Oke."
    designer "Lo gimana?"
    show designer prtr_skeptical at prtr_stage(0.50)
    show anomaly prtr_happy at prtr_stage(0.80)
    with Dissolve(0.12)
    anomaly "Bagus sih, menurut gue."
    designer "Yaudah, sementara itu dulu."

    show anomaly prtr_neutral at prtr_stage(0.80)
    show coder prtr_explaining at prtr_stage(0.20)
    with Dissolve(0.12)
    coder "Berarti kita punya info museum, galeri koleksi, sama halaman tiket."
    designer "Sama jam buka dan harga tiket."
    coder "Iya. Tapi pembayaran jangan yang beneran dulu."
    show designer prtr_neutral at prtr_stage(0.50)
    show coder prtr_neutral at prtr_stage(0.20)
    with Dissolve(0.12)
    designer "Maksudnya simulasi?"
    coder "Iya. Sampai ada ringkasan dan konfirmasi pesanan aja."
    designer "Setuju. Yang penting alurnya jalan."
    anomaly "Eh, kalau orang mau ke museumnya, perlu ada alamat juga nggak?"
    designer "Oh iya, sama lokasi."
    coder "Bisa. Kita masukin di halaman informasi."
    anomaly "Biar orang nggak cuma lihat koleksinya doang."
    designer "Nah, itu boleh juga."

    designer "Enaknya sekarang kita bahas dari mana dulu?"

    # PILIHAN 2 — Urutan diskusi berbeda, rencana akhirnya tetap sama
    menu:
        "Dari tampilan dan halaman websitenya dulu.":
            coder "Dari halamannya dulu aja. Biar kelihatan bagian apa yang dibutuhin."
            designer "Oke. Gue catat dulu struktur halamannya."
            coder "Beranda, info museum, koleksi, sama pemesanan tiket."
            designer "Nanti gue coba bikin sketsanya."
            coder "Sip, nanti kita cocokkin sama alur tiketnya."

        "Dari alur pemesanan tiket dulu.":
            coder "Dari alur tiket aja. Soalnya itu yang harus bener-bener berfungsi."
            designer "Oke. Mulai pilih tanggal sama jumlah tiket?"
            coder "Iya, terus isi data, cek total, baru konfirmasi."
            designer "Berarti gue perlu desain form sama halaman ringkasan."
            coder "Nah, bener."

    "Diskusi berlanjut. Mereka mencatat fitur-fitur yang disepakati."

    designer "Jadi yang wajib ada: halaman utama, informasi museum, sama galeri koleksi."
    coder "Sama pemesanan tiket dan konfirmasinya."
    designer "Untuk galeri, berarti kita butuh foto sama deskripsi tiap koleksi."
    coder "Iya, biar halamannya nggak kosong."
    designer "Kita bikin yang dasar dulu aja. Kalau langsung banyak fitur, takutnya nggak selesai."
    coder "Setuju. Mending yang penting-penting jalan."
    anomaly "Hmm."
    designer "Gimana? Ada yang kepikiran?"
    anomaly "Enggak, udah oke sih menurut gue."
    designer "Oke."

    "Belum ada perdebatan besar. Mereka justru cukup cepat menemukan konsep yang sama-sama bisa diterima."
    "Untuk pertemuan pertama, itu sudah terasa seperti awal yang bagus."

    jump ch1_scene_03


# =====================================================================
# SCENE 03 — DIVIDING THE WORK
# Lokasi: masih di area duduk dekat perpustakaan
# =====================================================================

label ch1_scene_03:
    show designer prtr_explaining at prtr_stage(0.50)
    with Dissolve(0.12)
    designer "Nah, sekarang pembagian kerja."
    show coder prtr_explaining at prtr_stage(0.20)
    with Dissolve(0.12)
    coder "Gue coding, ya. Struktur web sama fitur tiketnya."
    designer "Oke. Gue UI/UX, layout, sama prototype."
    coder "Nanti kalau desain form tiketnya udah ada, kirim ke gue."
    designer "Iya, biar nggak beda pas dibikin."
    show coder prtr_neutral at prtr_stage(0.20)
    show designer prtr_neutral at prtr_stage(0.50)
    with Dissolve(0.12)
    coder "Terus buat konten museumnya gimana?"

    "Luuk dan Jane menoleh ke anggota ketiga mereka."

    show anomaly prtr_shrugging at prtr_stage(0.80)
    with Dissolve(0.12)
    anomaly "Hmm..."
    anomaly "Gue ikut pembagiannya aja sih."

    show anomaly prtr_neutral at prtr_stage(0.80)
    with Dissolve(0.12)
    # PILIHAN 3 — Cara mengajak Anomaly, pembagian akhirnya sama
    menu:
        "Tanya dia lebih nyaman ngerjain bagian apa.":
            coder "Kalau lo sendiri lebih nyaman bagian apa?"
            anomaly "Belum kepikiran juga."
            coder "Oh, oke."
            designer "Kalau bagian konten sama cari referensi gambar gimana?"
            anomaly "Boleh, kayaknya bisa."

        "Tawarkan bagian aset dan informasi museum.":
            coder "Gimana kalau lo bantu cari aset sama informasi buat museumnya?"
            anomaly "Oh, yang buat isi websitenya?"
            coder "Iya, foto referensi sama deskripsi koleksi."
            anomaly "Oke, boleh."

    designer "Sip. Berarti kita bertiga udah punya bagian masing-masing."
    coder "Yang penting nanti kalau ada yang nggak jelas, langsung tanya aja."
    anomaly "Iya."
    designer "Biar gampang, kita tentuin target awal juga, ya."
    coder "Boleh. Biar pas ketemu lagi ada yang bisa dibahas."
    designer "Gue usahain minggu depan udah ada wireframe beberapa halaman."
    coder "Gue bikin struktur proyek sama alur form tiketnya dulu."
    designer "Terus buat kontennya, kita butuh beberapa bahan."
    anomaly "Kayak apa?"
    show designer prtr_explaining at prtr_stage(0.50)
    with Dissolve(0.12)
    designer "Buat awal, coba kumpulin sepuluh gambar referensi dan deskripsi singkat lima koleksi museum."
    anomaly "Sepuluh gambar, lima deskripsi?"
    designer "Iya. Nggak perlu panjang-panjang dulu. Nanti kita sesuaikan sama desain."
    show designer prtr_neutral at prtr_stage(0.50)
    with Dissolve(0.12)
    anomaly "Oke."
    show coder prtr_explaining at prtr_stage(0.20)
    with Dissolve(0.12)
    coder "Kalau susah cari referensi, bilang di grup aja."
    anomaly "Iya, siap."
    designer "Nanti gue bikin folder Drive buat asetnya, ya."
    anomaly "Oke."
    designer "Kalau udah dapet beberapa gambar, upload aja dulu. Nggak harus nunggu lengkap."
    coder "Iya, biar gue sama Jane bisa mulai pakai bahannya."
    anomaly "Siap."

    "Jane merapikan catatannya, lalu mengirim ringkasan pembagian tugas ke grup yang mereka buat dua hari lalu."

    designer "Udah gue kirim di grup, ya. Coba cek."
    coder "Masuk."
    anomaly "Iya, masuk."
    designer "Nanti kita lihat progresnya minggu depan."
    coder "Oke. Masih cukup waktu buat mulai pelan-pelan."
    designer "Pelan-pelan boleh, asal mulai."
    coder "Iya, iya."

    jump ch1_scene_04


# =====================================================================
# SCENE 04 — SOMETHING FEELS OFF
# Lokasi: masih di area duduk dekat perpustakaan
# =====================================================================

label ch1_scene_04:
    "Rapat sudah hampir selesai."
    "Jane memeriksa catatannya satu kali lagi sebelum menutup HP."

    designer "Bentar. Minggu depan berarti kita cek hasil awal, ya."
    coder "Iya."
    designer "Gue bawa wireframe. Lo bawa struktur web sama form tiket."
    coder "Siap."

    show coder prtr_neutral at prtr_stage(0.20)
    show anomaly prtr_checking_phone at prtr_stage(0.80)
    with Dissolve(0.12)
    "HP di tangan anggota ketiga mereka menyala sebentar. Dia melihat layarnya."

    designer "Terus buat konten museum..."
    show coder prtr_thinking at prtr_stage(0.20)
    show designer prtr_arms_crossed at prtr_stage(0.50)
    with Dissolve(0.12)
    designer "Lo ingat targetnya, kan?"
    anomaly "Hm?"
    anomaly "Oh, iya. Sepuluh gambar sama lima deskripsi koleksi."
    designer "Iya, itu."
    anomaly "Oke."

    show anomaly prtr_neutral at prtr_stage(0.80)
    show designer prtr_neutral at prtr_stage(0.50)
    with Dissolve(0.12)
    "Dia mematikan layar HP dan kembali memperhatikan pembicaraan."
    "Luuk sempat melihatnya sekilas, lalu kembali ke catatannya sendiri."

    coder "Kalau gitu buat sekarang udah cukup, ya?"
    designer "Kayaknya udah. Nanti kalau ada yang kepikiran, tinggal bahas di grup."
    anomaly "Iya."

    # Progress diberikan setelah konsep, pembagian tugas, dan target awal disepakati.
    $ td_set_website_progress(min(100, website_progress + td_progress(10)), "Rencana proyek siap")

    "Mereka mulai merapikan barang."

    anomaly "Gue balik duluan, ya."
    coder "Oh, oke."
    show designer prtr_skeptical at prtr_stage(0.50)
    with Dissolve(0.12)
    designer "Oke, hati-hati."
    anomaly "Iya, sampai nanti."

    show anomaly prtr_neutral at prtr_travel(0.80, 1.30)
    pause 0.6
    hide anomaly
    show coder prtr_neutral at prtr_travel(0.20, 0.30)
    show designer prtr_neutral at prtr_travel(0.50, 0.70)
    pause 0.6

    show designer prtr_skeptical at prtr_stage(0.70)
    with Dissolve(0.12)
    "Tinggal Luuk dan Jane di tempat duduk itu."

    designer "Yaudah, kita juga beres-beres."
    coder "Eh, lo langsung pulang?"
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Belum tahu. Laper, sih."
    coder "Nah, sama."
    designer "Makan dulu aja, yuk."
    coder "Ayo."
    show designer prtr_neutral at prtr_travel(0.70, 1.30)
    pause 0.6
    hide designer
    show coder prtr_neutral at prtr_travel(0.30, 1.30)
    pause 0.6
    hide coder

    jump ch1_scene_05


# =====================================================================
# SCENE 05 — JUST ANOTHER LUNCH
# Lokasi: warung makan dekat kampus, seperti di prolog
# =====================================================================

label ch1_scene_05:
    scene kantin with dissolve

    "Seperti dua hari lalu, mereka mampir ke warung dekat kampus."
    "Setelah memesan makanan, keduanya duduk di meja yang biasa mereka pilih."

    show coder prtr_neutral at prtr_stage(0.30)
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.25)

    show coder prtr_happy at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Akhirnya makan juga."
    designer "Lo tadi belum sarapan?"
    coder "Cuma minum. Tadi buru-buru."
    designer "Pantes dari tadi liat jam mulu."
    show coder prtr_neutral at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Gue liat jam karena lapar, bukan karena rapatnya lama."
    designer "Iya, iya."
    designer "Eh, kalau web ini beneran jadi, lumayan buat portofolio kita."
    coder "Tumben mikir sampai situ."
    designer "Ya daripada habis dinilai terus dibuang."
    coder "Bener juga, sih."
    show designer prtr_explaining at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Makanya gue pengen desainnya agak serius."
    coder "Oke. Nanti gue coba bikin fiturnya yang bener."
    designer "Gue inget omongan lo, ya."
    show coder prtr_embarrassed at prtr_stage(0.30)
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.12)
    coder "Aduh, nyesel gue ngomong."

    show coder prtr_neutral at prtr_stage(0.30)
    with Dissolve(0.12)
    "Mereka sempat membahas beberapa hal kecil tentang tugas mata kuliah lain."
    "Obrolannya lalu kembali ke rapat tadi."

    designer "Eh, menurut lo anggota ketiga kita gimana?"
    coder "Gimana apanya?"
    show designer prtr_thinking at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Tadi dia lebih banyak diem."
    coder "Iya, emang pendiem kayaknya."
    designer "Bukan masalah sih. Gue cuma belum tahu dia udah paham apa belum."
    coder "Pas kita ulangin targetnya, dia inget kok."
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Iya, bener."
    designer "Cuma nanti kan bagian galeri butuh bahan dari dia."
    coder "Hmm."

    # PILIHAN 4 — Respons Coder, bukan penilaian atau hukuman untuk Anomaly
    menu:
        "Kasih dia waktu dulu aja.":
            coder "Baru rapat pertama. Kasih dia waktu dulu aja."
            designer "Iya juga. Gue nggak mau langsung mikir yang aneh-aneh."
            coder "Nanti juga kelihatan pas progres minggu depan."
            designer "Oke. Semoga lancar."

        "Kita saling ingetin progres di grup.":
            $ poin_good += 1
            coder "Kita saling ingetin progres di grup aja."
            designer "Boleh. Jadi kalau ada yang bingung bisa langsung ngomong."
            coder "Buat semuanya, termasuk gue sama lo."
            designer "Iya, justru itu."

    "Tak lama kemudian, pesanan mereka datang."
    "Topik mengenai anggota kelompok pun selesai sampai di situ."

    coder "Eh, nanti malam lo ada kegiatan?"
    designer "Paling ngerjain tugas kalau nggak keburu capek. Kenapa?"
    coder "Gue mau main bentar kayaknya."
    designer "Game lagi?"
    coder "Ya habis itu ngerjain."
    designer "Yang bener aja."
    coder "Iya. Gue juga pengen proyek ini kelar, kok."
    designer "Gue tahu. Cuma jangan kebiasaan bilang nanti."
    coder "Lo juga suka nunda kadang-kadang."
    designer "Iya, makanya gue ngomong ke kita berdua."
    coder "Yaudah. Nanti malam kita kabarin progres masing-masing aja."
    designer "Boleh."

    "Mereka melanjutkan makan sambil ngobrol tentang kelas dan rencana akhir pekan."
    "Tidak ada pertengkaran hari itu."
    "Tidak ada yang menuduh siapa pun."
    "Konsep website, pembagian tugas, dan rancangan awal akhirnya terbentuk."
    "Belum ada website yang siap digunakan, tapi setidaknya mereka sudah punya gambaran tentang apa yang akan dibuat."
    "Semuanya terasa cukup terkendali."
    "Dan waktu yang tersisa masih terlihat panjang."

    $ hud_visible = False

    scene black with fade
    stop music fadeout 2.0
    centered "{size=50}CHAPTER 01 COMPLETE{/size}\n{size=36}88 DAYS LEFT{/size}"

    jump chapter_2
