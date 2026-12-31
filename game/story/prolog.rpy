label prolog:
    # HUD baru ditampilkan saat tutorial gameplay di Chapter 1.
    $ hud_visible = False
    play music "audio/BGM/insomniac.mp3" fadeout 1.0 fadein 1.0 loop volume 0.38
    scene bg_kelas
    with fade

    ## SCENE 01 — JUST ANOTHER DAY
    ## Location: Ruang Kelas — Siang Hari

    "Kelas siang selalu punya masalah yang sama."
    "Entah materinya yang terlalu panjang atau Luuk yang kurang tidur."
    "Hari ini, sepertinya dua-duanya."

    show coder prtr_neutral at prtr_stage(0.50)
    with Dissolve(0.25)
    show coder prtr_neutral at prtr_stage(0.50)

    show coder prtr_thinking at prtr_stage(0.50)
    with Dissolve(0.12)
    coder "(Ngantuk banget...)"
    coder "(Semoga kelas hari ini cepet selesai.)"
    coder "(Pulang, makan, terus main game kayaknya enak.)"

    show coder prtr_neutral at prtr_stage(0.30)
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.25)

    designer "Psst."

    coder "Hm?"

    show designer prtr_arms_crossed at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Lo dengerin nggak dari tadi?"

    menu:
        "Dengerin kok. Sedikit.":
            coder "Dengerin kok. Tadi."
            designer "Emang tadi bahas apa?"
            coder "..."
            coder "Oke, mungkin nggak semuanya."
            designer "Ya ampun, Luuk."

        "Jujur aja, gue nggak dengerin.":
            coder "Nggak. Ngantuk banget gue."
            designer "Yang penting jangan sampai ketiduran."
            coder "I'll try my best."
            designer "Good luck, then."

    "Jane menggelengkan kepalanya."
    "Luuk dan Jane sudah lama berteman. Meski sifat mereka berbeda, keduanya sering mengerjakan tugas bersama."
    "Luuk lebih betah mengutak-atik kode, sementara Jane lebih tertarik pada desain dan tampilan antarmuka."
    "Sayangnya, Luuk sering mengira masih ada banyak waktu. Jane sudah terlalu hafal kebiasaan itu."

    # [SFX: Ketukan meja.]
    play sound "<from 1.85 to 3.45>audio/SFX/ketuk_meja_SFX.mp3" noloop volume 0.68
    hide coder
    hide designer
    show dosen prtr_formal_greeting at prtr_stage(0.50)
    with Dissolve(0.25)
    dosen "Baik, semuanya. Sebelum kelas hari ini saya akhiri, ada informasi mengenai tugas akhir mata kuliah Pemrograman Web."
    "Suasana kelas perlahan menjadi tenang."
    show dosen prtr_explaining at prtr_stage(0.50)
    with Dissolve(0.12)
    dosen "Untuk tugas akhir semester ini, kalian harus membuat website interaktif."
    dosen "Tampilannya saja tidak cukup. Fitur-fitur website juga harus berfungsi dengan baik."
    show dosen prtr_explaining at prtr_stage(0.50)
    with Dissolve(0.12)
    dosen "Proyek ini akan dikerjakan secara berkelompok."
    show dosen prtr_pointing at prtr_stage(0.50)
    with Dissolve(0.12)
    dosen "Setiap kelompok wajib terdiri dari tiga orang. Tidak boleh kurang dan tidak boleh lebih."
    show dosen prtr_explaining at prtr_stage(0.50)
    with Dissolve(0.12)
    dosen "Pada saat presentasi nanti, kalian juga wajib hadir bertiga. Setiap anggota harus siap menjelaskan bagian yang dikerjakannya."
    hide dosen
    with dissolve

    show coder prtr_neutral at prtr_stage(0.50)
    with dissolve
    coder "(Website interaktif?)"
    coder "(Oke, masih masuk akal.)"
    hide coder
    with dissolve

    show dosen prtr_explaining at prtr_stage(0.50)
    with dissolve
    dosen "Kalian diberikan waktu tiga bulan untuk menyelesaikannya."
    dosen "Setelah tiga bulan, kalian akan mendemonstrasikan website melalui pertemuan online. Jadwalnya akan saya informasikan nanti."
    show dosen prtr_pointing at prtr_stage(0.50)
    with Dissolve(0.12)
    dosen "Kalau ada anggota yang tidak hadir, presentasi kelompok tidak dapat dilanjutkan seperti biasa."
    dosen "Penilaian tidak hanya berdasarkan tampilan, tetapi juga fungsi website dan hasil demonstrasi."
    show dosen prtr_explaining at prtr_stage(0.50)
    with Dissolve(0.12)
    dosen "Kalau ada kendala dalam pengerjaan atau kehadiran anggota, komunikasikan sejak awal kepada saya."

    "Jane mencatat ketentuan tugas di ponselnya."
    show dosen prtr_neutral at prtr_stage(0.50)
    with Dissolve(0.12)
    dosen "Sekarang silakan bentuk kelompok masing-masing."
    hide dosen
    with dissolve

    show coder prtr_neutral at prtr_stage(0.50)
    with dissolve
    show coder prtr_thinking at prtr_stage(0.50)
    with Dissolve(0.12)
    coder "(Tiga bulan?)"
    coder "(Lama juga.)"
    show coder prtr_happy at prtr_stage(0.50)
    with Dissolve(0.12)
    coder "(Harusnya aman lah.)"

    show coder prtr_neutral at prtr_stage(0.30)
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.25)

    designer "Eh."

    coder "Apa?"

    designer "Kita sekelompok, kan?"

    coder "Ya iyalah."

    designer "Oke. Berarti kurang satu orang."

    show coder prtr_happy at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Gampang. Cari aja nanti."

    designer "Yakin?"

    coder "Yakin. Emangnya sesusah apa sih nyari satu orang?"
    hide coder
    hide designer
    with Dissolve(0.25)

    "Kalimat yang terdengar begitu sederhana."
    "Luuk belum tahu kalau mencari satu anggota ternyata tidak semudah itu."

    ## SCENE 02 — LOOKING FOR A THIRD MEMBER
    ## Location: Ruang Kelas — Beberapa Menit Kemudian
    "Begitu dosen mempersilakan mereka membentuk kelompok, kelas langsung ramai."
    "Beberapa mahasiswa mulai berpindah tempat duduk."
    "Sebagian malah sudah punya kelompok sebelum dosen selesai menjelaskan."

    show designer prtr_neutral at prtr_stage(0.70)
    show coder prtr_neutral at prtr_stage(0.30)
    with Dissolve(0.25)

    designer "Oke. Kita ajak siapa?"

    coder "Coba yang duduk belakang."

    designer "Udah punya kelompok."

    coder "Yang depan?"

    designer "Udah juga."

    coder "Yang sebelah sana?"

    designer "Tadi gue udah tanya. Penuh."

    coder "..."

    designer "..."

    show coder prtr_surprised at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Seriusan?"

    show designer prtr_skeptical at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Makanya. Lo tadi bilang gampang."

    coder "Ya gue kira masih banyak yang belum dapet."

    designer "Terus sekarang gimana?"

    show coder prtr_thinking at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Coba kita tanya dosen aja. Siapa tahu boleh berdua."

    designer "Tadi jelas-jelas dibilang harus bertiga."

    coder "Ya siapa tahu ada pengecualian."

    hide coder
    hide designer
    with dissolve

    "Karena tak kunjung menemukan anggota ketiga, mereka berniat menghampiri dosen."
    "Luuk mengangkat tangan. Namun, sebelum dosen sempat mempersilakannya berbicara, seseorang muncul di pintu kelas."

    show anomaly prtr_neutral at prtr_travel(1.30, 0.50)
    pause 0.6

    show anomaly prtr_confused at prtr_stage(0.50)
    with Dissolve(0.12)
    anomaly "Permisi, Pak. Maaf saya terlambat."

    "Seorang mahasiswa laki-laki muncul di pintu kelas."
    "Napasnya masih sedikit terengah, seolah baru saja berlari."
    "Beberapa mahasiswa menoleh ke arahnya."

    show dosen prtr_neutral at prtr_stage(0.30)
    show anomaly prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.25)

    show dosen prtr_arms_crossed at prtr_stage(0.30)
    with Dissolve(0.12)
    dosen "Kamu baru datang?"

    anomaly "Iya, Pak. Maaf."

    dosen "Kalau begitu, kamu sudah punya kelompok untuk tugas akhir?"

    show anomaly prtr_confused at prtr_stage(0.70)
    with Dissolve(0.12)
    anomaly "Kelompok, Pak?"

    show dosen prtr_explaining at prtr_stage(0.30)
    with Dissolve(0.12)
    dosen "Iya. Tugas akhir Pemrograman Web. Satu kelompok tiga orang."

    show anomaly prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.12)
    anomaly "Oh... belum, Pak."

    dosen "Nah, kebetulan."

    dosen "Luuk, tadi kamu mau bertanya soal kelompok?"

    show anomaly prtr_neutral at prtr_travel(0.70, 0.50)
    show coder prtr_neutral at prtr_travel(1.30, 0.80)
    show dosen prtr_neutral at prtr_travel(0.30, 0.20)
    pause 0.6

    coder "Iya, Pak. Kelompok kami masih kurang satu orang."

    "Dosen kembali menoleh kepada mahasiswa yang baru datang."
    show dosen prtr_explaining at prtr_stage(0.20)
    with Dissolve(0.12)
    dosen "Kalau begitu, kamu bergabung dengan Luuk dan temannya, ya."

    show coder prtr_surprised at prtr_stage(0.80)
    with Dissolve(0.12)
    coder "Eh..."

    anomaly "Oh, oke, Pak."
    show dosen prtr_neutral at prtr_stage(0.20)
    with Dissolve(0.12)
    dosen "Sudah, berarti semua kelompok lengkap."
    hide coder
    hide anomaly
    show dosen prtr_neutral at prtr_stage(0.50)
    with Dissolve(0.25)

    show dosen prtr_explaining at prtr_stage(0.50)
    with Dissolve(0.12)
    dosen "Silakan tentukan sendiri konsep website, pembagian tugas, dan jadwal pengerjaan bersama kelompok masing-masing."
    dosen "Baik, perkuliahan hari ini selesai."
    hide dosen
    with dissolve

    show coder prtr_neutral at prtr_stage(0.30)
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.25)
    "Luuk menoleh ke arah Jane."
    "Jane membalas tatapannya."
    "Tak satu pun dari mereka mengatakan apa-apa."

    coder "(Ya... setidaknya kita udah dapet anggota ketiga.)"
    coder "(Meskipun agak mendadak.)"

    show designer prtr_happy at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Well... dapet juga akhirnya."

    coder "Iya."

    show designer prtr_thinking at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Lo kenal dia?"

    coder "Nggak."

    designer "Gue juga nggak."

    coder "Ya udah, kenalan dulu aja."

    hide coder
    hide designer
    with dissolve

    ## SCENE 03 — THE NEW MEMBER
    ## Location: Ruang Kelas — Setelah Perkuliahan
    "Mahasiswa mulai meninggalkan kelas satu per satu."
    "Luuk dan Jane menghampiri anggota kelompok baru mereka yang sedang memasukkan barang ke dalam tas."

    show anomaly prtr_neutral at prtr_stage(0.20)
    with dissolve
    show coder prtr_neutral at prtr_travel(1.30, 0.50)
    pause 0.6
    show designer prtr_neutral at prtr_travel(1.30, 0.80)
    pause 0.6

    coder "Bro."

    anomaly "Hm?"

    coder "Kita satu kelompok tadi, kan?"

    anomaly "Oh, iya."

    coder "Kenalin, gue Luuk. Ini Jane."

    designer "Hai."

    anomaly "Adrian."

    coder "Oke, salam kenal, bro."

    show coder prtr_explaining at prtr_stage(0.50)
    with Dissolve(0.12)
    coder "Gue biasanya ngurus programming. Kalau Jane lebih sering ngerjain desain."

    show coder prtr_neutral at prtr_stage(0.50)
    show designer prtr_explaining at prtr_stage(0.80)
    with Dissolve(0.12)
    designer "Nanti kita diskusiin konsep website sama pembagian tugasnya, ya."

    show designer prtr_neutral at prtr_stage(0.80)
    with Dissolve(0.12)
    anomaly "Oh, oke."

    coder "Lo ada ide mau bikin website apa?"

    show anomaly prtr_shrugging at prtr_stage(0.20)
    with Dissolve(0.12)
    anomaly "Hmm..."
    anomaly "Terserah kalian aja sih."

    show anomaly prtr_neutral at prtr_stage(0.20)
    with Dissolve(0.12)
    menu:
        "Ajak Adrian berdiskusi nanti.":
            coder "Oke, nanti kita pikirin bareng aja."
            anomaly "Oke."
            designer "Gue juga ada beberapa ide buat dibahas nanti."
            coder "Sip. Simpen dulu, ya."

        "Tanya bagian yang diminati Adrian.":
            coder "Kalau soal tugasnya, lo lebih tertarik ngerjain bagian apa?"
            anomaly "Belum kepikiran sih."
            coder "Oh, oke. Coba dipikirin dulu."
            designer "Nggak apa-apa. Nanti kita bahas bareng."
            anomaly "Oke."

    designer "Kalau gitu kita bikin grup dulu aja, ya?"

    anomaly "Boleh."

    show coder prtr_checking_phone at prtr_stage(0.50)
    show anomaly prtr_checking_phone at prtr_stage(0.20)
    with Dissolve(0.12)
    "Mereka bertukar kontak, lalu membuat grup untuk membahas tugas."
    show coder prtr_neutral at prtr_stage(0.50)
    show anomaly prtr_neutral at prtr_stage(0.20)
    with Dissolve(0.12)
    "Perkenalan itu berjalan biasa saja."
    "Adrian memang tidak banyak bicara. Mungkin dia hanya belum merasa akrab."
    "Luuk tidak melihat alasan untuk terlalu memikirkannya."

    designer "Oke, udah gue masukin semua."
    designer "Tadi sebelum lo datang, dosen bilang presentasinya nanti online dan semua anggota harus hadir, ya."
    anomaly "Oh, oke. Kapan?"
    designer "Tiga bulan lagi. Jadwal pastinya nyusul. Kalau ada kendala, bilang di grup aja."
    anomaly "Siap."
    designer "Lusa kita ketemu lagi buat bahas konsep awalnya. Bisa?"

    coder "Bisa."

    anomaly "Iya."

    coder "Sip. Berarti ketemu lusa."

    "Mereka kemudian berpisah."

    show designer prtr_neutral at prtr_travel(0.80, 1.30)
    show coder prtr_neutral at prtr_travel(0.50, 0.70)
    show anomaly prtr_neutral at prtr_travel(0.20, -0.30)
    pause 0.6
    hide designer
    hide anomaly

    show coder prtr_neutral at prtr_travel(0.70, 1.30)
    pause 0.6
    hide coder

    "Luuk dan Jane berjalan bersama meninggalkan kelas."
    "Sementara anggota ketiga mereka pergi ke arah lain."
    "Mereka belum benar-benar mengenal Adrian."
    "Tapi selama tiga bulan ke depan, mereka harus belajar bekerja sama."

    ## SCENE 04 — LUNCH BREAK
    ## Location: Warung Makan Dekat Kampus
    scene kantin with dissolve

    "Selepas kelas, Luuk dan Jane mampir ke warung makan dekat kampus."
    "Warung itu sudah jadi langganan mereka."
    "Bukan karena makanannya luar biasa."
    "Hanya saja, harganya ramah di kantong mahasiswa."

    show coder prtr_neutral at prtr_stage(0.30)
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.25)

    designer "Jadi, gimana menurut lo?"

    coder "Soal apa?"

    designer "Kelompok kita."

    coder "Ya bagus, kan udah lengkap."

    designer "Maksud gue anggota baru kita."

    coder "Oh."
    coder "Kenapa emangnya?"

    show designer prtr_thinking at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Nggak tahu. Kayaknya dia pendiam banget."

    coder "Mungkin emang belum akrab aja."

    designer "Iya, sih."
    designer "Cuma gue berharap nanti dia bisa diajak kerja sama."
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.12)

    coder "Ya pasti bisa lah."

    designer "Lo optimis banget hari ini."

    coder "Daripada pesimis mulu."

    designer "Masalahnya, ini tugas akhir. Belum lagi nanti presentasinya harus lengkap."

    coder "Masih tiga bulan, santai."

    designer "Nah. Itu dia."

    coder "Apa?"

    show designer prtr_arms_crossed at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Kalimat 'masih tiga bulan' itu bahaya."

    coder "Kenapa?"

    designer "Soalnya nanti bulan depan lo bilang masih dua bulan."
    designer "Bulan depannya lagi lo bilang masih satu bulan."
    designer "Terus pas tinggal seminggu baru panik."

    show coder prtr_embarrassed at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "..."
    coder "Kayaknya lo terlalu sering mikir buruk."

    designer "Dan kayaknya lo terlalu sering ngerjain tugas H-1."

    show coder prtr_neutral at prtr_stage(0.30)
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.12)
    coder "Fitnah."

    designer "Tugas kemarin siapa yang baru selesai jam tiga pagi?"

    coder "..."
    coder "Itu beda kasus."

    show designer prtr_happy at prtr_stage(0.70)
    with Dissolve(0.12)
    "Jane tertawa kecil."
    show coder prtr_embarrassed at prtr_stage(0.30)
    with Dissolve(0.12)
    "Luuk hanya menghela napas sebelum kembali menyantap makanannya."
    show coder prtr_neutral at prtr_stage(0.30)
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.12)

    designer "Eh, tapi serius."

    coder "Hm?"

    designer "Menurut lo, kita bikin gambaran pembagian tugas sekarang atau tunggu Adrian lusa?"

    menu:
        "Bikin rancangan pembagian tugas dari sekarang.":

            coder "Bikin gambaran kasarnya sekarang aja."

            designer "Terus lusa kita bahas bareng Adrian?"

            coder "Iya. Biar dia juga bisa ngasih pendapat."

            designer "Oke, gue catat garis besarnya dulu."
            "Jane menuliskan beberapa poin singkat untuk dibahas saat rapat lusa."

        "Tunggu sampai semuanya kumpul.":

            coder "Lusa aja. Biar kita bertiga bisa nentuin bareng."

            designer "Hmm, boleh juga."

            designer "Tapi jangan lupa siapin ide masing-masing."

            coder "Siap, Bu."

            designer "Apaan sih."

    jump scene_05

label scene_05:
    ## SCENE 05 — THE BEGINNING OF EVERYTHING
    ## Location: Warung Makan — Menjelang Sore
    show expression "images/bg/td_kantin_senja.webp" as kantin behind coder, designer with dissolve
    "Obrolan soal tugas perlahan bergeser ke hal-hal lain."
    "Game yang sedang mereka mainkan, tugas mata kuliah lain, dan berbagai hal kecil dalam keseharian mahasiswa."

    designer "Eh, nanti malem lo mau ngapain?"

    coder "Kayaknya main."

    designer "Game lagi?"

    coder "Ya masa ngerjain tugas terus?"

    designer "Padahal tugas aja belum dikerjain."

    coder "Kan masih tiga bulan."

    designer "Ya ampun, itu lagi."

    show coder prtr_happy at prtr_stage(0.30)
    with Dissolve(0.12)
    "Luuk tertawa."
    "Mereka menghabiskan waktu beberapa saat sebelum akhirnya meninggalkan warung."

    show designer prtr_neutral at prtr_travel(0.70, 1.30)
    pause 0.6
    hide designer
    show coder prtr_neutral at prtr_travel(0.30, 1.30)
    pause 0.6
    hide coder

    "Sebelum berpisah, Jane kembali mengingatkan Luuk tentang pertemuan mereka lusa."
    "Luuk mengangguk. Pikirannya sudah lebih dulu tertuju pada game yang ingin ia mainkan malam itu."
    "Tugasnya sederhana: satu website, tiga orang, tiga bulan."
    "Untuk saat ini, sembilan puluh hari terdengar seperti waktu yang lebih dari cukup."
    "Dan besok, mereka masih punya delapan puluh sembilan hari."

    $ hud_visible = False

    scene black with fade
    stop music fadeout 3.0
    pause 0.8

    show title_90_days at truecenter, title_fade
    pause 2.5

    show title_90_days at truecenter, title_disappear
    pause 1.0
    hide title_90_days
    pause 0.5

    show title_deadliners at truecenter, title_fade
    pause 3.0

    show title_deadliners at truecenter, title_disappear
    pause 1.0
    hide title_deadliners
    pause 0.5

    jump chapter_1
