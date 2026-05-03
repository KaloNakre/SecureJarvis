import psutil

def check_network():
    net = psutil.net_io_counters()

    data = {
        "bytes_sent": net.bytes_sent,
        "bytes_recv": net.bytes_recv
    }

    return data