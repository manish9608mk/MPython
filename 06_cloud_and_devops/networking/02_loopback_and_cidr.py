"""Offline CIDR and TCP lab, no external network or scanning."""
import ipaddress
import socket
from threading import Thread

def main():
    network = ipaddress.ip_network("10.0.0.0/24")
    assert ipaddress.ip_address("10.0.0.42") in network
    assert ipaddress.ip_address("10.0.1.42") not in network
    subnets = list(network.subnets(new_prefix=26))
    assert len(subnets) == 4 and not subnets[0].overlaps(subnets[1])
    with socket.socket() as server:
        server.bind(("127.0.0.1",0))
        server.listen(1)
        server.settimeout(3)
        port = server.getsockname()[1]
        def handle():
            with server.accept()[0] as connection:
                connection.settimeout(3)
                message = connection.makefile("rb")
                with message:
                    if message.readline(32) == b"ping\n":
                        connection.sendall(b"pong\n")
        worker = Thread(target=handle)
        worker.start()
        try:
            with socket.create_connection(("127.0.0.1",port),timeout=3) as client:
                client.sendall(b"ping\n")
                with client.makefile("rb") as response:
                    assert response.readline(32) == b"pong\n"
        finally:
            worker.join(timeout=5)
        assert not worker.is_alive()
    print("CIDR and loopback TCP checks passed")

if __name__ == "__main__":
    main()
