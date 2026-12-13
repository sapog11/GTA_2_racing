"""Per-car config for clean_sheet.py. z values: mm from the nose; 'r' = measured from the rear.  ids refer to tools/pipeline/man_<id>.py parts."""
def R(name,z0,z1,y0,y1,conf=False,rear=False,r=12):
    return dict(name=name,z0=z0,z1=z1,y0=y0,y1=y1,conf=conf,rear=rear,r=r)
CARS={
'bavorak':dict(L=4471.25,title='Bavorák E46',wr=371,disc=260,front=['80_spodni_mrizka','81_svetla_predni_par','82_mlhovky_par','83_spz_predni_vyklenek','86_zrcatka_par'],rear=['84_spz_zadni_vyklenek','85_vyfuk_par','86_zrcatka_par'],
  side=[R('Klika dveří',2500,2693,733,768,r=10),R('Zrcátko',1669,1906,913,1041,r=14)],bpillar=.48),
'imprezka':dict(L=4340.17,title='Imprezka WRX',wr=370,disc=222,front=['81_horni_mrizka','82_svetla_predni_par','83_mlhovky_par','84_spodni_vstup_a_spz','86_zrcatka_par'],rear=['85_vyfuk','86_zrcatka_par'],
  side=[R('Klika přední',2130,2340,797,879,r=10),R('Klika zadní',3117,3309,841,923,r=10),R('Sání na kapotě',655,950,893,954,r=14),R('Zadní křídlo',56,449,1021,1323,rear=True,r=14)],bpillar=None),
'felda':dict(L=3854.61,title='Škodovka Felda Turbo',wr=316,disc=194,front=['80_horni_mrizka','81_svetla_predni_par','82_spodni_vstup','84_zrcatka_par'],rear=['83_vyfuk','84_zrcatka_par'],
  side=[R('Klika přední',1914,2089,798,889,r=10),R('Klika zadní',2832,3005,809,900,r=10),R('Zrcátko',1315,1487,968,1108,r=14),R('Zadní světlo',3623,3782,673,980,r=16),R('Boční směrovka',1003,1073,732,770,r=8)],bpillar=None),
'supka':dict(L=4519.55,title='Supka',wr=384,disc=240,front=['80_svetla_predni_4kulata','81_spodni_mrizka','82_bocni_vstupy_pred','83_male_svetla_pred','84_zrcatka_par'],rear=['85_zadni_svetla_kulata','86_zadni_SPZ','84_zrcatka_par'],
  side=[R('Klika dveří',2622,2862,765,800,r=10),R('Zrcátko',1796,2070,919,1046,r=14),R('Boční nasávání',2409,2982,309,509,r=30),R('Zadní spoiler',104,578,975,1303,rear=True,r=14)],bpillar=None),
'civka':dict(L=4000,title='Civka (Drago)',wr=336,disc=222,front=['80_spodni_mrizka','81_svetla_predni','82_mlhovky_nasavani','83_zrcatka_par'],rear=['84_zadni_kulata_dvojice','85_zadni_klika_SPZ','86_strešní_spoiler','83_zrcatka_par'],
  side=[R('Klika dveří',2345,2498,718,753,r=10),R('Zrcátko',1473,1709,843,975,r=14),R('Zadní světlo',87,358,676,794,rear=True,r=20),R('Boční výdech',106,165,323,429,r=6),R('Střešní spoiler',351,582,1195,1300,rear=True,r=6)],bpillar=None),
'dzip':dict(L=4389.33,title='Džíp (Dzip)',wr=414,disc=260,front=['80_mrizka','81_svetla_predni','82_naraznik','83_zrcatka','84_strešní_nosic'],rear=['85_rezerva','86_zadni_okno_naraznik','83_zrcatka','84_strešní_nosic'],
  side=[R('Klika přední',1978,2144,1114,1174,r=10),R('Klika zadní',2805,2968,1114,1174,r=10),R('Zrcátko',1425,1542,1269,1439,r=10),R('Boční směrovka',1101,1210,1024,1070,r=8),R('Zadní rohové světlo',399,523,860,1120,rear=True,r=12),R('Přední rohové světlo',117,277,842,1114,r=12),R('Střešní nosič',1931,3688,1893,1929,r=6),R('Rezerva',0,376,795,1627,rear=True,r=40)],bpillar=None),
'krosik':dict(L=4300,title='Krosik',wr=364,disc=230,front=['80_spodni_mrizka','81_svetla_predni','82_svisle_svetlo','83_zrcatka'],rear=['84_zadni_SPZ_svetla','85_zadni_svetla','86_strecha','83_zrcatka'],
  side=[R('Klika přední',2035,2307,892,973,r=14),R('Klika zadní',3009,3257,999,1049,r=10),R('Zrcátko',1407,1660,1054,1214,r=16),R('Boční nasávání',241,297,461,715,r=6),R('Přední světlo',89,621,842,981,r=20),R('Střešní spoiler',373,1019,1394,1477,rear=True,r=14)],bpillar=None),
'koncept':dict(L=4656.04,title='Koncept Z (auto)',wr=395,disc=300,front=['80_predni_mrizka','81_svetla_predni','82_bocni_nasavani_pred'],rear=['83_zadni_svetla','84_zadni_vetrani','85_difuzor_pruh'],
  side=[R('Boční čepel (nasávání)',2686,3056,359,811,r=40),R('Boční lamely',1946,2650,290,310,r=4),R('Přední světlo (bok)',123,452,565,660,r=14),R('Zadní světlo (bok)',55,274,729,893,rear=True,r=14)],bpillar=None,nowin=True),
'traffic_jeep':None,
}
J=dict(CARS['dzip']);J['title']='Traffic Jeep (shodná geometrie s Džípem)';CARS['traffic_jeep']=J
def _t(cid,L,wr,title):CARS[cid]=dict(L=L,title=title,wr=wr,disc=int(wr*.6),front=[],rear=[],side=[],bpillar=None,auto=True)
_t('traffic_kombi',4631.84,342,'Traffic Kombi');_t('traffic_taxi',4799.56,421,'Traffic Taxi');_t('traffic_police',4799.89,350,'Traffic Police')
_t('traffic_sedan',4595.51,335,'Traffic Sedan');_t('traffic_mini',3600.0,285,'Traffic Mini');_t('traffic_mpv',4500.0,330,'Traffic MPV')
