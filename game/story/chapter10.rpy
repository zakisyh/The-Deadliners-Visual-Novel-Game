# ============================================================
# CHAPTER 10 — AFTER THE DEADLINE
# ============================================================
label chapter_10:
    $ hud_visible = False
    $ days_left = 0
    scene black with fade
    stop music fadeout 2.0
    centered "{size=50}CHAPTER 10{/size}\n{size=42}AFTER THE DEADLINE{/size}"
    "Beberapa hari setelah presentasi, hasil penilaian Museum Arunika diumumkan."
    if hasil_ending == "secret":
        jump td_ending_secret
    elif hasil_ending == "good":
        jump td_ending_good
    elif hasil_ending == "true":
        jump td_ending_true
    else:
        jump td_ending_bad

label td_ending_good:
    play music "audio/BGM/Carefree.mp3" fadeout 1.0 fadein 1.0 loop volume 0.36
    scene expression Transform("images/bg ( new )/Midday Warung Near Campus-1.png", xysize=(1920, 1080)) with dissolve
    show coder prtr_neutral at prtr_stage(0.30)
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.25)
    "Luuk dan Jane kembali duduk di warung dekat kampus. Tidak ada laptop yang terbuka di meja."
    show designer prtr_happy at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Nilainya udah keluar."
    show coder prtr_surprised at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Serius?"
    designer "Lihat sendiri."
    show coder prtr_checking_phone at prtr_stage(0.30)
    with Dissolve(0.12)
    "Luuk membuka halaman penilaian pada ponselnya."
    centered "{size=40}HASIL PENILAIAN MUSEUM ARUNIKA{/size}\n\nLuuk — A\nJane — A\nAdrian — A"
    show coder prtr_happy at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "A."
    show designer prtr_happy at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Iya!"
    coder "Anjir, akhirnya."
    designer "Tiga bulan, Luuk. TIGA BULAN."
    coder "Gue tahu. Gue ada di sana."
    "Keduanya tertawa. Jane kembali membaca hasil penilaian."
    show designer prtr_skeptical at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Eh. Adrian juga A."
    show coder prtr_thinking at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Iya."
    designer "Padahal sampai terakhir kita nggak dapat bahan dari dia."
    coder "Dosen menilai hasil kelompoknya."
    designer "Gue seneng kita berhasil. Tapi bagian itu... ya, agak kesel."
    coder "Sama."
    play sound "<to 1.15>audio/SFX/chat_masuk_SFX.mp3" noloop volume 0.55
    "Sebuah pesan masuk ke grup."
    "Adrian (grup): Wah, A. Makasih ya semuanya."
    "Jane membaca pesan itu, lalu meletakkan ponselnya."
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Hmm."
    coder "Udahlah. Kita tahu siapa yang ngerjain apa."
    designer "Iya. Jangan sampai semester depan kita ulang pola yang sama."
    menu:
        "Yang penting kita akhirnya berhasil.":
            show coder prtr_happy at prtr_stage(0.30)
            with Dissolve(0.12)
            coder "Yang penting kita akhirnya berhasil."
            designer "Iya. Dan kita belajar banyak."
        "Lain kali pembagian tugasnya harus lebih tegas.":
            show coder prtr_thinking at prtr_stage(0.30)
            with Dissolve(0.12)
            coder "Lain kali pembagian tugasnya harus lebih tegas."
            designer "Setuju. Dari awal."
    "Setelah makan, mereka berjalan menuju kios es krim di area kampus."
    show designer prtr_happy at prtr_travel(0.70, 1.30)
    pause 0.6
    hide designer
    show coder prtr_happy at prtr_travel(0.30, 1.30)
    pause 0.6
    hide coder
    scene expression Transform("images/bg ( new )/Pastel Ice Cream Kiosk Courtyard-14.png", xysize=(1920, 1080)) with dissolve
    show coder prtr_happy at prtr_stage(0.30)
    show designer prtr_happy at prtr_stage(0.70)
    with Dissolve(0.25)
    "Mereka membeli es krim. Untuk sekali ini, tidak ada daftar bug yang harus dibawa pulang."
    show designer prtr_happy at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Malam ini Marvel?"
    show coder prtr_happy at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Boleh. Sekarang nggak ada museum yang ngejar gue."
    designer "Satu match?"
    coder "Jangan mulai."
    "Jane tertawa."
    "Museum Arunika berhasil dipresentasikan. Mereka mendapatkan hasil yang mereka inginkan, tetapi tidak semua orang mendapatkan nilai itu dengan usaha yang sama."
    scene black with fade
    centered "{size=52}GOOD ENDING{/size}\n{size=30}A shared victory.{/size}"
    jump td_final_credits

label td_ending_bad:
    play music "audio/BGM/KevinMacLeod_CleanSoul.mp3" fadeout 1.0 fadein 1.0 loop volume 0.36
    scene expression Transform("images/bg ( new )/Midday Warung Near Campus-1.png", xysize=(1920, 1080)) with dissolve
    show coder prtr_sad at prtr_stage(0.30)
    show designer prtr_stressed at prtr_stage(0.70)
    with Dissolve(0.25)
    play sound "<to 1.15>audio/SFX/chat_masuk_SFX.mp3" noloop volume 0.55
    "Luuk menerima pesan dari Jane tentang nilai. Mereka bertemu di warung dekat kampus setelah kelas."
    show designer prtr_thinking at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Lo udah lihat?"
    coder "Belum."
    show coder prtr_checking_phone at prtr_stage(0.30)
    with Dissolve(0.12)
    "Luuk membuka hasil penilaian."
    centered "{size=40}HASIL PENILAIAN MUSEUM ARUNIKA{/size}\n\nLuuk — C\nJane — C\nAdrian — C"
    "Tidak ada yang langsung berbicara."
    show coder prtr_sad at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "C."
    show designer prtr_sad at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Iya."
    if alasan_bad == "progress":
        show coder prtr_thinking at prtr_stage(0.30)
        with Dissolve(0.12)
        coder "Kita nggak sempat nyelesain fungsi yang diminta."
        designer "Iya. Ada bagian yang kelihatan jadi, tapi belum siap dipakai."
        show coder prtr_sad at prtr_stage(0.30)
        with Dissolve(0.12)
        coder "Harusnya beberapa pekerjaan kita mulai lebih awal."
        designer "Dan kita harus lebih jujur sama jadwal sendiri."
    else:
        coder "Padahal udah banyak yang kita bikin."
        designer "Iya. Tapi pas demo, kita nggak bisa nunjukkin hasilnya dengan baik."
        coder "Gue kurang siap waktu hasil tesnya beda sama yang kita harapkan."
        designer "Iya. Harusnya kita lebih siap kalau skenario demonya berubah."
    "Luuk membuka grup. Adrian belum memberikan penjelasan baru mengenai bahan koleksi."
    designer "Gue kesel sama hasilnya."
    coder "Gue juga."
    designer "Tapi gue nggak mau kita cuma nyalahin satu orang terus lupa apa yang bisa kita perbaiki."
    coder "Iya. Gue perlu belajar ngatur waktu dan cara ngetes."
    designer "Gue juga."
    menu:
        "Gue pengin belajar dari ini.":
            coder "Gue pengin belajar dari ini."
            designer "Sama. Biar proyek berikutnya beda."
        "Hari ini gue butuh istirahat dulu.":
            coder "Hari ini gue butuh istirahat dulu."
            designer "Oke. Nanti kalau udah siap, baru kita evaluasi."
    "Mereka tidak mencoba berpura-pura bahwa nilai C merupakan hasil yang mereka inginkan."
    "Namun, mereka tetap berjalan pulang sebagai sahabat. Tugas itu telah berakhir, dan kesempatan untuk belajar belum berakhir."
    show designer prtr_sad at prtr_travel(0.70, 1.30)
    pause 0.6
    hide designer
    show coder prtr_sad at prtr_travel(0.30, 1.30)
    pause 0.6
    hide coder
    scene black with fade
    centered "{size=52}BAD ENDING{/size}\n{size=30}Not enough time.{/size}"
    jump td_final_credits

label td_ending_true:
    play music "audio/BGM/KevinMacLeod_CleanSoul.mp3" fadeout 1.0 fadein 1.0 loop volume 0.36
    scene expression Transform("images/bg ( new )/Midday Warung Near Campus-1.png", xysize=(1920, 1080)) with dissolve
    show coder prtr_neutral at prtr_stage(0.30)
    show designer prtr_thinking at prtr_stage(0.70)
    with Dissolve(0.25)
    "Hasil penilaian muncul beberapa hari setelah presentasi yang dibatalkan. Luuk dan Jane membukanya bersama di warung dekat kampus."
    centered "{size=40}HASIL PENILAIAN MUSEUM ARUNIKA{/size}\n\nLuuk — C\nJane — B\nAdrian — E"
    show coder prtr_surprised at prtr_stage(0.30)
    show designer prtr_sad at prtr_stage(0.70)
    with Dissolve(0.12)
    coder "...C."
    designer "Gue B."
    "Mereka membaca hasil itu sekali lagi."
    designer "Luuk..."
    show coder prtr_stressed at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Gue nggak ngerti."
    designer "Gue juga berharap hasilnya beda."
    "Luuk masih menyimpan salinan website yang mereka siapkan untuk hari presentasi."
    coder "Kita udah ngerjain ini tiga bulan."
    designer "Iya."
    show coder prtr_sad at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Gue udah siap jelasin. Bahkan belum sempet share screen."
    designer "Gue tahu."
    "Dosen tetap mempertimbangkan pekerjaan individu yang telah dikumpulkan. Desain Jane dapat dinilai melalui dokumentasi dan berkas yang tersedia, sementara sebagian fungsi website yang dikerjakan Luuk membutuhkan demonstrasi langsung untuk membuktikan keberhasilannya."
    "Karena presentasi kelompok tidak terlaksana, Luuk kehilangan kesempatan untuk menunjukkan fungsi tersebut."
    "Adrian tidak hadir dan tidak memperoleh penilaian yang memadai atas kontribusinya."
    coder "Gue bukan kesel karena nilai lo B."
    designer "Gue tahu."
    show coder prtr_sad at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Gue cuma... pengin punya kesempatan nunjukkin kerjaan gue."
    show designer prtr_sad at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Iya. Lo memang pantas dapat kesempatan itu."
    "Jane tidak mencoba mengatakan bahwa hasil tersebut adil."
    menu:
        "Gue tetap bangga sama kerjaan kita.":
            show coder prtr_thinking at prtr_stage(0.30)
            with Dissolve(0.12)
            coder "Gue tetap bangga sama kerjaan kita."
            designer "Sama. Nilai ini nggak menghapus hasil kerja kita."
        "Lain kali kita harus punya dokumentasi yang lebih kuat.":
            show coder prtr_sad at prtr_stage(0.30)
            with Dissolve(0.12)
            coder "Lain kali kita harus punya dokumentasi yang lebih kuat."
            if jumlah_bukti_rahasia >= 3 and not website_stabil:
                designer "Dokumentasi kita sebenarnya udah lumayan lengkap. Tapi kita juga harus pastiin hasil kerja kita siap dibuktikan."
                coder "Iya. Catatan aja ternyata nggak cukup."
            else:
                designer "Iya. Bukan buat cari musuh, tapi supaya kontribusi kita jelas."
    "Luuk menutup halaman penilaian. Ia menyimpan proyeknya, bukan karena ingin mengulang presentasi yang telah lewat, melainkan karena itu adalah hasil pekerjaannya sendiri."
    "Mereka kembali membicarakan kelas berikutnya. Percakapan berjalan pelan, tetapi mereka masih saling mendengarkan."
    "Deadline telah berlalu. Website yang mereka kerjakan tidak pernah mendapat kesempatan untuk ditunjukkan dalam presentasi kelompok."
    scene black with fade
    centered "{size=52}TRUE ENDING{/size}\n{size=30}The work nobody saw.{/size}"
    jump td_final_credits

label td_ending_secret:
    play music "audio/BGM/StudyandRelax.mp3" fadeout 1.0 fadein 1.0 loop volume 0.36
    scene expression Transform("images/bg ( new )/Midday Warung Near Campus-1.png", xysize=(1920, 1080)) with dissolve
    show coder prtr_neutral at prtr_stage(0.30)
    show designer prtr_neutral at prtr_stage(0.70)
    with Dissolve(0.25)
    play sound "<to 1.15>audio/SFX/chat_masuk_SFX.mp3" noloop volume 0.55
    "Jane mengirim pesan singkat kepada Luuk. Nilai telah diumumkan."
    "Mereka bertemu di warung dekat kampus dan membuka hasilnya bersama."
    centered "{size=40}HASIL PENILAIAN MUSEUM ARUNIKA{/size}\n\nLuuk — A\nJane — A\nAdrian — E"
    show coder prtr_surprised at prtr_stage(0.30)
    show designer prtr_happy at prtr_stage(0.70)
    with Dissolve(0.12)
    "Luuk terdiam selama beberapa detik."
    designer "Luuk?"
    coder "A."
    designer "Iya. Gue juga A."
    show coder prtr_happy at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Beneran?"
    designer "Lo mau gue screenshot-in?"
    coder "Gue lagi lihat sendiri."
    "Keduanya tertawa."
    "Dokumentasi yang mereka simpan dan demonstrasi yang berhasil telah memberi dosen dasar untuk menilai Luuk dan Jane sebagai duo. Adrian dinilai terpisah karena tidak hadir dan tidak menunjukkan kontribusi yang memadai."
    show designer prtr_explaining at prtr_stage(0.70)
    with Dissolve(0.12)
    designer "Ternyata catatan yang kita simpan dari awal ada gunanya juga."
    show coder prtr_happy at prtr_stage(0.30)
    with Dissolve(0.12)
    coder "Iya. Bukan cuma buat nginget bug."
    designer "Dan untung website kita bisa jalan waktu diminta demo."
    coder "Kalau cuma punya dokumen tapi websitenya gagal, beda lagi ceritanya."
    designer "Bener."
    "Jane menutup ponselnya."
    designer "Gue seneng karena kita akhirnya bisa nunjukkin apa yang kita kerjain."
    coder "Gue juga."
    designer "Nggak perlu ngakuin kerjaan orang lain, nggak perlu bikin alasan."
    coder "Cukup hasil yang ada."
    menu:
        "Tim yang bagus itu bukan cuma soal hasil.":
            coder "Tim yang bagus itu bukan cuma soal hasil."
            designer "Iya. Soal tanggung jawab juga."
        "Kita akhirnya dapat kesempatan yang adil.":
            coder "Kita akhirnya dapat kesempatan yang adil."
            designer "Dan kita nggak nyia-nyiainnya."
    "Setelah makan, mereka berjalan menuju kios es krim di area kampus."
    show designer prtr_happy at prtr_travel(0.70, 1.30)
    pause 0.6
    hide designer
    show coder prtr_happy at prtr_travel(0.30, 1.30)
    pause 0.6
    hide coder
    scene expression Transform("images/bg ( new )/Pastel Ice Cream Kiosk Courtyard-14.png", xysize=(1920, 1080)) with dissolve
    show coder prtr_happy at prtr_stage(0.30)
    show designer prtr_happy at prtr_stage(0.70)
    with Dissolve(0.25)
    "Mereka membeli es krim dan duduk sedikit lebih lama daripada biasanya."
    designer "Marvel malam ini?"
    coder "Gas."
    designer "Dua match."
    coder "Beneran dua."
    designer "Iya."
    coder "Gue simpan chat-nya, ya?"
    designer "ANJIR."
    "Mereka tertawa. Kali ini tidak ada deadline yang menunggu."
    "Tiga bulan lalu, mereka memulai proyek itu sebagai sebuah kelompok. Pada akhirnya, kerja keras mereka mendapatkan pengakuan yang layak."
    scene black with fade
    centered "{size=52}SECRET ENDING{/size}\n{size=30}Credit where it is due.{/size}"
    jump td_final_credits

label td_final_credits:
    $ hud_visible = False
    scene black with fade
    centered "{size=55}THE DEADLINERS{/size}\n\n{size=30}90 days. One project. Different consequences.{/size}"
    centered "{size=36}THANK YOU FOR PLAYING{/size}"

    stop music fadeout 1.0
    return
