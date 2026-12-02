# pip install dnspython[doh]
# pip install utls
"""
# HTTPS连通性测试
1. 查询DoH服务器，得到ECH配置和IP地址
2. 遍历IP列表，尝试连接方式：ECH、SNI伪装、无SNI
3. 可只测试预设IP不查询DNS记录

"""

import http.client
import socket
import time

import dns.message
import dns.query
import dns.rdatatype
from dns.rdtypes.svcbbase import ParamKey
from utls import SSLContext, PROTOCOL_TLS_CLIENT


def _extract_svcb_params(rdata):
    """把 HTTPS/SVCB rdata 的 params 转成普通 dict，缺失项为 None。"""
    out = {
        "mandatory": None,
        "alpn": None,
        "no_default_alpn": False,
        "port": None,
        "ipv4hint": [],
        "ech": None,
        "ipv6hint": [],
        "dohpath": None,
        "ohttp": None,
        "docpath": None,
        "raw": {},
    }
    for key, param in rdata.params.items():
        out["raw"][key] = param
        if key == ParamKey.MANDATORY:
            out["mandatory"] = [pk.value for pk in param.keys]
        elif key == ParamKey.ALPN:
            out["alpn"] = list(param.ids)
        elif key == ParamKey.NO_DEFAULT_ALPN:
            out["no_default_alpn"] = True
        elif key == ParamKey.PORT:
            out["port"] = param.port
        elif key == ParamKey.IPV4HINT:
            out["ipv4hint"] = list(param.addresses)
        elif key == ParamKey.IPV6HINT:
            out["ipv6hint"] = list(param.addresses)
        elif key == ParamKey.ECH:
            out["ech"] = param.ech
        elif key == ParamKey.DOHPATH:
            out["dohpath"] = param.value.decode()
        elif key == ParamKey.OHTTP:
            out["ohttp"] = param.value
        elif key == ParamKey.DOCPATH:
            out["docpath"] = param.value.decode()
    return out


def _query_rdata(
        name,
        rdtype,
        server="https://dns.decloudus.com/dns-query",
        bootstrap_address=None,
        timeout=10,
        http_version=dns.query.HTTPVersion.HTTP_2,
):
    """通用 DoH 查询：返回指定 rdtype 的所有 rdata 列表，不存在返回 []。"""
    q = dns.message.make_query(name, rdtype)
    try:
        resp = dns.query.https(
            q,
            server,
            bootstrap_address=bootstrap_address,
            timeout=timeout,
            http_version=http_version,
        )
    except Exception:
        return []

    out = []
    for rrset in resp.answer:
        if rrset.rdtype != rdtype:
            continue
        print("_query_rdata:", rrset.rdtype, "\n", rrset)
        out.extend(list(rrset))
    return out


def query_https(name, **kw):
    return [_extract_svcb_params(r) for r in _query_rdata(name, dns.rdatatype.HTTPS, **kw)]


def query_a(name, **kw):
    return [str(r) for r in _query_rdata(name, dns.rdatatype.A, **kw)]


def query_aaaa(name, **kw):
    return [str(r) for r in _query_rdata(name, dns.rdatatype.AAAA, **kw)]


def https_get(ip, server_hostname, host, ech=None, path="/", timeout=5, port=443):
    timings = {}
    base = SSLContext(PROTOCOL_TLS_CLIENT)
    base.load_default_certs()
    base.check_hostname = False  # 关闭域名匹配校验
    ctx = base.set_ech_configs(ech) if ech else base

    t0 = time.perf_counter()
    sock = socket.create_connection((ip, port), timeout=timeout)
    timings["tcp_connect_ms"] = (time.perf_counter() - t0) * 1000

    t1 = time.perf_counter()
    ssock = ctx.wrap_socket(sock, server_hostname=server_hostname)
    timings["tls_handshake_ms"] = (time.perf_counter() - t1) * 1000

    req = f"GET {path} HTTP/1.0\r\nHost: {host}\r\nConnection: close\r\n\r\n"
    t2 = time.perf_counter()
    ssock.sendall(req.encode())
    resp = http.client.HTTPResponse(ssock, method="GET")
    resp.begin()
    timings["ttfb_ms"] = (time.perf_counter() - t2) * 1000

    try:
        body = resp.read()
    except http.client.IncompleteRead as e:
        body = e.partial
    finally:
        ssock.close()

    timings["total_ms"] = (time.perf_counter() - t0) * 1000
    return resp.status, resp.reason, body, timings


def query_dns(domain, server, bootstrap_address):
    records = query_https(domain, server=server, bootstrap_address=bootstrap_address)
    a_list = query_a(domain, server=server, bootstrap_address=bootstrap_address)
    aaaa_list = query_aaaa(domain, server=server, bootstrap_address=bootstrap_address)

    ipv4 = []
    ipv6 = []
    for p in records:
        ipv4 += [str(x) for x in p["ipv4hint"]]
    for p in records:
        ipv6 += [str(x) for x in p["ipv6hint"]]

    ech = records[0]["ech"] if records else None

    return ech, ipv4, ipv6, a_list, aaaa_list


def merge_args(*args):
    return [x for a in args for x in a]


def https_test(IPs, SNIs, domain, ech):
    ips = list(dict.fromkeys(IPs))
    echs = [ech, None] if ech else [None]
    for ip in ips:
        for sni in SNIs:
            for ech in echs:
                try:
                    status, reason, body, timings = https_get(ip, sni, domain, ech=ech)
                    print(ip, sni, status, reason, timings, ech)
                    # print("-" * 40)
                    # print(body.decode()[:1024])
                except Exception as ex:
                    print(ip, sni, ex, ech)


if __name__ == "__main__":
    # DoH查询服务
    # doh_kw = dict(server="https://dns.decloudus.com/dns-query", bootstrap_address="46.224.208.209")
    doh_kw = dict(server="https://doh.cleanbrowsing.org/doh/security-filter/", bootstrap_address="185.228.168.9")

    # DOMAIN = "tls-ech.dev"  # 真实域名
    # SNIs = [None, "g.cn", f"{DOMAIN}.", DOMAIN]  # 伪装域名。伪域名放前面
    # DEFAULT_IPs = []  # 预设IP
    # ech, ipv4, ipv6, a_list, aaaa_list = query_dns(DOMAIN, **doh_kw)
    # IPs = merge_args(DEFAULT_IPs, ipv4, ipv6, a_list, aaaa_list)
    # https_test(IPs, SNIs, DOMAIN, ech)

    # DOMAIN = "www.youtube.com"  # 真实域名
    # SNIs = ["g.cn", ]  # 伪装域名。伪域名放前面
    # DEFAULT_IPs = ["66.102.1.117", '66.102.1.84']  # 预设IP
    # ech, ipv4, ipv6, a_list, aaaa_list = query_dns(DOMAIN, **doh_kw)
    # IPs = merge_args(DEFAULT_IPs, ipv4, ipv6, a_list, aaaa_list)
    # https_test(IPs, SNIs, DOMAIN, ech)

    # DOMAIN = "t.co"  # 真实域名
    # SNIs = [None, "g.cn", f"{DOMAIN}.", DOMAIN]  # 伪装域名。伪域名放前面
    # DEFAULT_IPs = ["172.64.145.17"]  # 预设IP
    # ech, ipv4, ipv6, a_list, aaaa_list = query_dns(DOMAIN, **doh_kw)
    # IPs = merge_args(DEFAULT_IPs, ipv4, ipv6, a_list, aaaa_list)
    # https_test(IPs, SNIs, DOMAIN, ech)

    DOMAIN = "www.baidu.com"  # 真实域名
    SNIs = [None, "g.cn", f"bing.com", DOMAIN]  # 伪装域名。伪域名放前面
    DEFAULT_IPs = []  # 预设IP
    ech, ipv4, ipv6, a_list, aaaa_list = query_dns(DOMAIN, **doh_kw)
    IPs = merge_args(DEFAULT_IPs, ipv4, ipv6, a_list, aaaa_list)
    https_test(IPs, SNIs, DOMAIN, ech)
