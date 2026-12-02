# https_connectivity_test
测试HTTPS的网络连通性

## 某测试结果1
```
_query_rdata: 1 
 www.wshifen.com. 76 IN A 103.235.47.188
www.wshifen.com. 76 IN A 103.235.46.96
103.235.47.188 None 200 OK {'tcp_connect_ms': 199.92569996975362, 'tls_handshake_ms': 599.9413999961689, 'ttfb_ms': 225.73299997020513, 'total_ms': 1025.9727999800816} None
103.235.47.188 g.cn 200 OK {'tcp_connect_ms': 188.94270004238933, 'tls_handshake_ms': 422.15520003810525, 'ttfb_ms': 250.26189989876002, 'total_ms': 861.7058000527322} None
103.235.47.188 bing.com 200 OK {'tcp_connect_ms': 235.57130002882332, 'tls_handshake_ms': 636.7429998936132, 'ttfb_ms': 237.04490007366985, 'total_ms': 1109.6808000002056} None
103.235.47.188 www.baidu.com 200 OK {'tcp_connect_ms': 190.3192000463605, 'tls_handshake_ms': 405.46589996665716, 'ttfb_ms': 230.9469000902027, 'total_ms': 826.9842000445351} None
103.235.46.96 None 200 OK {'tcp_connect_ms': 224.13490002509207, 'tls_handshake_ms': 886.3054000539705, 'ttfb_ms': 251.72920001205057, 'total_ms': 1362.4674000311643} None
103.235.46.96 g.cn 200 OK {'tcp_connect_ms': 285.49629996996373, 'tls_handshake_ms': 833.9084000326693, 'ttfb_ms': 299.06660004053265, 'total_ms': 1418.8399999402463} None
103.235.46.96 bing.com 200 OK {'tcp_connect_ms': 260.2648999309167, 'tls_handshake_ms': 532.9185000155121, 'ttfb_ms': 288.00760000012815, 'total_ms': 1081.5548999235034} None
103.235.46.96 www.baidu.com 200 OK {'tcp_connect_ms': 261.83190010488033, 'tls_handshake_ms': 530.254099983722, 'ttfb_ms': 302.3376000346616, 'total_ms': 1094.7417001007125} None
```

## 某测试结果2
```
_query_rdata: 65 
 tls-ech.dev. 993 IN HTTPS 1 . ech="AEn+DQBFKwAgACABWIHUGj4u+PIggYXcR5JF0gYk3dCRioBW8uJq9H4mKAAIAAEAAQABAANAEnB1YmxpYy50bHMtZWNoLmRldgAA"
_query_rdata: 1 
 tls-ech.dev. 600 IN A 34.138.246.121
34.138.246.121 None 200 OK {'tcp_connect_ms': 248.84569994173944, 'tls_handshake_ms': 253.02609999198467, 'ttfb_ms': 501.7598000122234, 'total_ms': 1003.8917999481782} b'\x00I\xfe\r\x00E+\x00 \x00 \x01X\x81\xd4\x1a>.\xf8\xf2 \x81\x85\xdcG\x92E\xd2\x06$\xdd\xd0\x91\x8a\x80V\xf2\xe2j\xf4~&(\x00\x08\x00\x01\x00\x01\x00\x01\x00\x03@\x12public.tls-ech.dev\x00\x00'
34.138.246.121 None 200 OK {'tcp_connect_ms': 233.49449993111193, 'tls_handshake_ms': 250.4396999720484, 'ttfb_ms': 783.0013000639156, 'total_ms': 1267.2604999970645} None
34.138.246.121 g.cn 200 OK {'tcp_connect_ms': 286.64750000461936, 'tls_handshake_ms': 307.85769992507994, 'ttfb_ms': 607.5585000216961, 'total_ms': 1202.3203000426292} b'\x00I\xfe\r\x00E+\x00 \x00 \x01X\x81\xd4\x1a>.\xf8\xf2 \x81\x85\xdcG\x92E\xd2\x06$\xdd\xd0\x91\x8a\x80V\xf2\xe2j\xf4~&(\x00\x08\x00\x01\x00\x01\x00\x01\x00\x03@\x12public.tls-ech.dev\x00\x00'
34.138.246.121 g.cn 200 OK {'tcp_connect_ms': 231.9808000465855, 'tls_handshake_ms': 252.00499990023673, 'ttfb_ms': 520.03410004545, 'total_ms': 1004.3767000315711} None
34.138.246.121 tls-ech.dev. 200 OK {'tcp_connect_ms': 228.0777000123635, 'tls_handshake_ms': 244.60619990713894, 'ttfb_ms': 521.3304000208154, 'total_ms': 994.4049000041559} b'\x00I\xfe\r\x00E+\x00 \x00 \x01X\x81\xd4\x1a>.\xf8\xf2 \x81\x85\xdcG\x92E\xd2\x06$\xdd\xd0\x91\x8a\x80V\xf2\xe2j\xf4~&(\x00\x08\x00\x01\x00\x01\x00\x01\x00\x03@\x12public.tls-ech.dev\x00\x00'
34.138.246.121 tls-ech.dev. 200 OK {'tcp_connect_ms': 300.67129991948605, 'tls_handshake_ms': 291.60520003642887, 'ttfb_ms': 618.4937000507489, 'total_ms': 1210.9974999912083} None
34.138.246.121 tls-ech.dev 200 OK {'tcp_connect_ms': 234.9362000823021, 'tls_handshake_ms': 241.61909997928888, 'ttfb_ms': 513.9857999747619, 'total_ms': 990.8372000791132} b'\x00I\xfe\r\x00E+\x00 \x00 \x01X\x81\xd4\x1a>.\xf8\xf2 \x81\x85\xdcG\x92E\xd2\x06$\xdd\xd0\x91\x8a\x80V\xf2\xe2j\xf4~&(\x00\x08\x00\x01\x00\x01\x00\x01\x00\x03@\x12public.tls-ech.dev\x00\x00'
34.138.246.121 tls-ech.dev 200 OK {'tcp_connect_ms': 258.99320002645254, 'tls_handshake_ms': 237.32910002581775, 'ttfb_ms': 539.7807999979705, 'total_ms': 1036.3888000138104} None
```
