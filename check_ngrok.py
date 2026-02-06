#!/usr/bin/env python3
import time
import subprocess
import re
import requests

def get_ngrok_url():
    """获取ngrok隧道URL"""
    try:
        response = requests.get('http://localhost:4040/api/tunnels', timeout=5)
        data = response.json()
        if 'tunnels' in data and len(data['tunnels']) > 0:
            for tunnel in data['tunnels']:
                if tunnel['proto'] == 'http':
                    return tunnel['public_url']
    except:
        pass
    return None

# 等待一段时间以确保ngrok已启动
time.sleep(8)

# 尝试获取ngrok URL
for i in range(10):
    url = get_ngrok_url()
    if url:
        print(f"成功获取到公共访问链接: {url}")
        print(f"您现在可以通过此链接分享您的飞书配置手册")
        print(f"链接地址: {url}/飞书长连接配置完整指导手册.html")
        break
    else:
        print("正在等待ngrok隧道建立...")
        time.sleep(2)
else:
    print("未能获取ngrok隧道URL，请检查ngrok进程是否正常运行")