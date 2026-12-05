label prolog:
    play music "audio/BGM/insomniac.mp3" loop volume 0.5
    scene bg_kelas
    with fade
    with dissolve
    
    ## SCENE 01 — JUST ANOTHER DAY
    ## Location: Ruang Kelas — Siang Hari

    "Kelas siang selalu punya masalah yang sama"
    "Entah materinya yang terlalu panjang, atau Luuk yang kurang tidur"
    "Hari ini, sepertinya dua-duanya"  

    show coder at enter_center_left
    pause 0.6
    show coder at char_center

    coder "(Ngantuk banget...)"
    coder "(Semoga kelas hari ini cepet selesai.)"
    coder "(Pulang, makan, terus main game kayaknya enak.)"

    show coder at move_left
    show designer at enter_right                                        
    pause 0.6

    designer "Psst."

    coder "Hm?"

    designer "Lo dengerin nggak dari tadi?"

    menu:
        "Dengerin kok. Sedikit.":
            coder "Dengerin kok, tadi."
            designer "Emang tadi bahas apa?"
            coder "..."
            coder "Oke, mungkin nggak semuanya."
            designer "Ya ampun, Luuk."

        "Jujur aja, gue nggak dengerin.":
            coder "Nggak. Ngantuk banget gue."
            designer "Yang penting jangan sampai ketiduran."
            coder "I'll try my best."
            designer "Good luck, then."

    hide coder
    hide designer                                                           
 
    
    "Jane menggelengkan kepalanya."
    "Mereka sudah cukup lama bersahabat. Walaupun memiliki kepribadian dan kebiasaan yang berbeda, keduanya sering mengerjakan tugas bersama."
    "Luuk lebih nyaman menghabiskan waktunya dengan pemrograman, sedangkan Jane lebih tertarik dengan desain dan tampilan antarmuka."
    "Satu hal yang mereka miliki bersama adalah kebiasaan meremehkan waktu yang masih tersisa."
    
    # [SFX: Ketukan meja.]
    show dosen at char_center
    dosen "Baik, semuanya. Sebelum kelas hari ini saya akhiri, ada informasi mengenai tugas akhir mata kuliah Pemrograman Web."
    "Suasana kelas perlahan menjadi tenang."
    dosen "Untuk tugas akhir semester ini, kalian diwajibkan membuat sebuah website interaktif."
    dosen "Website harus memiliki fungsi yang berjalan dengan baik, bukan hanya tampilan."
    dosen "Proyek ini akan dikerjakan secara berkelompok."
    dosen "Setiap kelompok wajib terdiri dari tiga orang. Tidak boleh kurang dan tidak boleh lebih."
    hide dosen

    show coder at char_center
    coder "(Website interaktif?)"
    coder "(Oke, masih masuk akal.)"
    hide coder

    show dosen at char_center
    dosen "Kalian diberikan waktu tiga bulan untuk menyelesaikannya."
    dosen "Manfaatkan waktu tersebut dengan baik. Saya tidak mau mendengar alasan proyek belum selesai ketika waktunya presentasi."
    hide dosen

    show coder at char_center
    coder "(Tiga bulan?)"
    coder "(Lama juga.)"
    coder "(Harusnya aman lah.)"
    
    show coder at move_left
    show designer at enter_right
    pause 0.6

    designer "Eh."

    coder "Apa?"
    
    designer "Kita sekelompok, kan?"
    
    coder "Ya iyalah."
    
    designer "Oke. Berarti kurang satu orang."
    
    coder "Gampang. Cari aja nanti."
    
    designer "Yakin?"
    
    coder "Yakin. Emangnya sesusah apa sih nyari satu orang?"
    show coder at exit_left
    show designer at exit_right
    pause 0.6
    hide coder
    hide designer

    "Kalimat yang terdengar begitu sederhana."
    "Dan, tanpa disadari Luuk, mungkin menjadi awal dari salah satu keputusan paling merepotkan dalam semester tersebut."

    
    ## SCENE 02 — LOOKING FOR A THIRD MEMBER
    ## Location: Ruang Kelas — Beberapa Menit Kemudian
    "Setelah dosen mempersilakan mahasiswa untuk menentukan kelompok, suasana kelas langsung menjadi ramai."
    "Beberapa mahasiswa mulai berpindah tempat duduk."
    "Sebagian lainnya sudah membentuk kelompok bahkan sebelum instruksi selesai disampaikan."
    
    show designer at enter_right
    show coder at enter_left
    pause 0.6

    designer "Oke. Kita ajak siapa?"

    coder "Coba yang duduk belakang."

    designer "Udah punya kelompok."

    coder "Yang depan?"

    designer "Udah juga."

    coder "Yang sebelah sana?"

    designer "Tadi gue udah tanya. Penuh."

    coder "..."

    designer "..."

    coder "Seriusan?"

    designer "Makanya. Lo tadi bilang gampang."

    coder "Ya gue kira masih banyak yang belum dapet."

    designer "Terus sekarang gimana?"

    coder "Coba kita tanya dosen aja. Siapa tahu boleh berdua."

    designer "Tadi jelas-jelas dibilang harus bertiga."

    coder "Ya siapa tahu ada pengecualian."

    hide coder
    hide designer

    "Dengan pilihan yang semakin terbatas, keduanya memutuskan untuk menghampiri dosen."
    "Namun, tepat ketika Luuk hendak berdiri dari kursinya..."
    
    show anomaly at enter_center_right
    pause 0.6

    anomaly "Permisi, Pak. Maaf saya terlambat."

    "Seorang mahasiswa laki-laki memasuki kelas."
    "Wajahnya terlihat sedikit terburu-buru, seolah baru saja berlari menuju ruangan."
    "Beberapa mahasiswa menoleh ke arahnya."

    show dosen at enter_left
    show anomaly at move_right
    pause 0.6

    dosen "Kamu baru datang?"

    anomaly "Iya, Pak. Maaf."

    dosen "Kalau begitu, kamu sudah punya kelompok untuk tugas akhir?"

    anomaly "Kelompok, Pak?"

    dosen "Iya. Tugas akhir Pemrograman Web. Satu kelompok tiga orang."

    anomaly "Oh... belum, Pak."

    dosen "Nah, kebetulan."

    dosen "Kalian berdua tadi belum dapat anggota ketiga, kan?"

    show anomaly at tengah_3
    show coder at masuk_kanan_3
    show dosen at kiri_3
    pause 0.6

    coder "Belum, Pak."

    dosen "Bagus. Berarti kalian bertiga satu kelompok."

    coder "Eh..."

    anomaly "Oh, oke, Pak."
    dosen "Sudah, berarti semua kelompok lengkap."
    show coder at exit_right
    show anomaly at move_right
    show dosen at move_left
    pause 0.6

    show anomaly at exit_right
    show dosen at back_center
    pause 0.6

    dosen "Silakan diskusikan proyek kalian masing-masing. Minggu depan saya ingin melihat gambaran awal konsep websitenya."
    hide dosen

    show coder at posisi_kiri_2
    show designer at posisi_kanan_2
    "Luuk menoleh ke arah Jane"
    "Jane membalas tatapannya"
    "Tak satu pun dari mereka mengatakan apa-apa."
    
    coder "(Ya... setidaknya kita udah dapet anggota ketiga.)"
    coder "(Meskipun agak mendadak.)"

    designer "Well... dapet juga akhirnya"

    coder "Iya."

    designer "Lo kenal dia?"

    coder "Nggak."

    designer "Gue juga nggak."

    coder "Ya udah, kenalan dulu aja."                                  
    
    ## SCENE 03 — THE NEW MEMBER
    ## Location: Ruang Kelas — Setelah Perkuliahan
    "Mahasiswa mulai meninggalkan kelas satu per satu."
    "Luuk dan Jane menghampiri anggota kelompok baru mereka yang sedang memasukkan barang ke dalam tas."

    show anomaly at char_center                                       
    show anomaly at kiri_3
    show coder at masuk_kanan_3
    show coder at tengah_3
    show designer at masuk_kanan_3
    pause 0.6

    coder "Bro."

    anomaly "Hm?"

    coder "Kita satu kelompok tadi, kan?"

    anomaly "Oh, iya."

    coder "Kenalin, gue Luuk. Ini Jane."

    designer "Hai."

    anomaly "Adrian."

    coder "Oke, salam kenal, bro."

    coder "Gue yang bakal ngerjain bagian programming. Ini temen gue, dia biasanya yang ngurus bagian desain."

    designer "Nanti kita perlu diskusi buat nentuin konsep website sama pembagian tugasnya."

    anomaly "Oh, oke."

    coder "Lo ada ide mau bikin website apa?"

    anomaly "Hmm..."
    anomaly "Terserah kalian aja sih."
  
    menu:                                                               
        "Oke, nanti kita pikirin bareng":
            coder "oh Oke, Nanti kita pikirin bareng aja"
            anomaly "Oke"
            designer "Gwe ada ide bagus buat nanti"
            coder "Oke, keep dulu aja"

        "Ada ide?":
            coder "Ada yang punya ide untuk sementara?"
            anomaly "Belum kepikiran sih"
            coder "Oh, coba dipikirin aja"
            designer "iya, kita masih bisa diskusi bareng"
            anomaly "Oke"                                               

    designer "Kalau gitu kita bikin grup dulu aja, ya?"

    anomaly "Boleh."                                                            

    "Mereka bertukar kontak dan membuat grup untuk koordinasi tugas."
    "Tidak ada yang terlihat terlalu aneh."
    "Anggota baru mereka memang tidak banyak berbicara, tetapi bukan berarti dia tidak bisa diajak bekerja sama."
    "Setidaknya..."
    "Belum ada alasan untuk berpikir sebaliknya."
    
    designer "Oke, udah gue masukin semua."
    designer "Lusa kita ketemu lagi buat bahas konsep awalnya. Bisa?"

    coder "Bisa."

    anomaly "Iya."

    coder "Sip. Berarti ketemu lusa."

    "Mereka kemudian berpisah."

    show designer at exit_right
    show coder at move_right
    show anomaly at move_left
    pause 0.6

    show coder at exit_right
    show anomaly at exit_left
    pause 0.6

    "Luuk dan Jane berjalan bersama meninggalkan kelas."
    "Sementara anggota ketiga mereka pergi ke arah lain."
    "Untuk saat ini, mereka bertiga belum benar-benar saling mengenal"
    "Tapi selama tiga bulan ke depan, mereka harus menemukan cara untuk bekerja sama"   
    
    ## SCENE 04 — LUNCH BREAK
    ## Location: Warung Makan Dekat Kampus
    scene kantin

    "Selesai kelas, Luuk dan Jane memutuskan untuk makan di sebuah warung dekat kampus."
    "Tempat tersebut sudah cukup sering mereka kunjungi."
    "Bukan karena makanannya luar biasa."
    "Hanya saja, harganya cukup bersahabat dengan kondisi dompet mahasiswa."
    
    show coder at enter_left
    show designer at enter_right
    pause 0.6

    designer "Jadi, gimana menurut lo?"

    coder "Soal apa?"

    designer "Kelompok kita."

    coder "Ya bagus, kan udah lengkap."

    designer "Maksud gue anggota baru kita."

    coder "Oh."
    coder "Kenapa emangnya?"

    designer "Nggak tahu. Kayaknya dia pendiem banget."

    coder "Mungkin emang orangnya begitu."

    designer "Iya, sih."
    designer "Cuma gue berharap nanti dia bisa diajak kerja sama."

    coder "Ya pasti bisa lah."

    designer "Lo optimis banget hari ini."

    coder "Daripada pesimis mulu."

    designer "Masalahnya, ini tugas akhir. Nilainya lumayan besar."

    coder "Masih tiga bulan, santai."

    designer "Nah. Itu dia."

    coder "Apa?"

    designer "Kalimat 'masih tiga bulan' itu bahaya."

    coder "Kenapa?"

    designer "Soalnya nanti bulan depan lo bilang masih dua bulan."
    designer "Bulan depannya lagi lo bilang masih satu bulan."
    designer "Terus pas tinggal seminggu baru panik."

    coder "..."
    coder "Kayaknya lo terlalu sering mikir buruk."

    designer "Dan kayaknya lo terlalu sering ngerjain tugas H-1."

    coder "Fitnah."

    designer "Tugas kemarin siapa yang baru selesai jam tiga pagi?"

    coder "..."
    coder "Itu beda kasus."

    "Jane tertawa kecil."
    "Luuk hanya menghela napas sebelum kembali menyantap makanannya."

    designer "Eh, tapi serius."

    coder "Hm?"

    designer "Menurut lo, kita perlu langsung nentuin jobdesk sekarang, atau tunggu diskusi lusa?"
    
    menu:
        "Bikin rancangan pembagian tugas dari sekarang.":

            coder "Bikin gambaran kasarnya sekarang aja."

            designer "Terus lusa kita bahas bareng Adrian?"

            coder "Iya. Biar dia juga bisa ngasih pendapat."

            designer "Oke, nanti gue catat."

            hide coder
            hide designer
            jump scene_05

        "Tunggu sampai semuanya kumpul.":

            coder "Lusa aja. Biar kita bertiga bisa nentuin bareng."

            designer "Hmm, boleh juga."

            designer "Tapi jangan lupa siapin ide masing-masing."

            coder "Siap, Bu."

            designer "Apaan sih."

            hide coder
            hide designer
            jump scene_05
    
label scene_05:
    ## SCENE 05 — THE BEGINNING OF EVERYTHING
    ## Location: Warung Makan — Menjelang Sore
    "Percakapan mengenai tugas akhirnya selesai."
    "Mereka mulai membicarakan hal-hal lain."
    "Game yang sedang mereka mainkan."
    "Tugas mata kuliah lain."
    "Dan berbagai hal kecil yang biasanya memenuhi keseharian mahasiswa."

    show coder at posisi_kiri_2
    show designer at posisi_kanan_2
    pause 0.6

    designer "Eh, nanti malem lo mau ngapain?"

    coder "Kayaknya main."

    designer "Game lagi?"

    coder "Ya masa ngerjain tugas terus?"

    designer "Padahal tugas aja belum dikerjain."

    coder "Kan masih tiga bulan."

    designer "Ya ampun, itu lagi."

    "Luuk tertawa."
    "Mereka menghabiskan waktu beberapa saat sebelum akhirnya meninggalkan warung."
    
    show coder at posisi_kiri_2
    show designer at posisi_kanan_2
    pause 0.6

    "Sebelum pulang, Jane sempat mengingatkan Luuk tentang pertemuan mereka lusa"
    "Luuk mengangguk. Pikirannya sudah lebih dulu tertuju pada game yang ingin ia mainkan malam itu"
    "Tiga bulan masih terasa lama"
    "Setidaknya, itulah yang mereka pikirkan hari itu"
    "Seandainya mereka tahu apa yang akan terjadi selama tiga bulan berikutnya..."
    "Mungkin mereka akan membuat keputusan yang berbeda hari itu."
    "Atau mungkin..."
    "Mereka tetap akan melakukan kesalahan yang sama."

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