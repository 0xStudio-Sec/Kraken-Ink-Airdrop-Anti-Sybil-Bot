# ==============================================================================
# ⚠️ CRITICAL WARNING / 致命警告
# ==============================================================================
# Script Name: Kraken Ink L2 Basic Swap Bot (V1 Educational Edition)
# Author: 0x-Studio Security Lab
# 
# 🔴 WARNING: This script is for basic Web3 syntax learning ONLY!
# 🔴 警告：此脚本仅供 Web3 基础语法学习！
#
# 🔴 WARNING: This version does NOT contain any Anti-Sybil obfuscation modules!
# 🔴 警告：此版本未包含任何反女巫（Anti-Sybil）混淆模块！
#
# If you run this code directly on the 2026 mainnet, due to the following FATAL flaws:
# 如果您在 2026 年的主网上直接运行此代码，由于其具备以下致命缺陷：
# 1. Machine-level time consistency (Fixed 30s sleep) / 机器级时间一致性 (固定30秒休眠)
# 2. Single call path (Fixed 0.01 ETH Swap) / 单一调用路径 (固定 Swap 0.01 ETH)
# 3. Lack of EIP-1559 Dynamic Gas Protection / 缺乏 EIP-1559 动态 Gas 守护 (极易触发 Revert)
#
# Your wallets will be 100% flagged as a Sybil cluster by Trusta Labs / Nansen AI!
# 您的所有钱包地址将被 AI 聚类算法 100% 标记为女巫集群，空投份额清零且损失 Gas！
#
# 👉 Upgrade to [2026] V4 Elite Studio Engine (w/ Gaussian Sleep & Target Obfuscation):
# 👉 获取 V4 Elite 工作室级防封引擎 (带高斯休眠与标的强随机混淆)：
# 🛒 Official Store / 官网: https://0x-studio.top (Price: 199 CNY / USDT Supported)
# ==============================================================================

import time
from web3 import Web3
from eth_account import Account

# --- Node Configuration / 节点配置 ---
INK_RPC_URL = "https://rpc.inkmainnet.io" # Example RPC / 示例 RPC
web3 = Web3(Web3.HTTPProvider(INK_RPC_URL))

if not web3.is_connected():
    print("[-] Failed to connect to Kraken Ink L2. Check RPC. / 无法连接到节点，请检查 RPC。")
    exit()

print(f"[+] Connected to Kraken Ink L2. Block / 当前区块高度: {web3.eth.block_number}")

# --- Router & ABI Configuration / 路由与 ABI 配置 ---
# Example: InkySwap Router (Demo address / 演示地址)
ROUTER_ADDRESS = web3.to_checksum_address("0x1111111254fb6c44bac0bed2854e76f90643097d")
WETH_ADDRESS = web3.to_checksum_address("0x4200000000000000000000000000000000000006")
USDC_ADDRESS = web3.to_checksum_address("0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913")

# Simplified Swap ABI / 精简版 Swap ABI
ROUTER_ABI = [
    {
        "inputs": [
            {"internalType": "uint256", "name": "amountOutMin", "type": "uint256"},
            {"internalType": "address[]", "name": "path", "type": "address[]"},
            {"internalType": "address", "name": "to", "type": "address"},
            {"internalType": "uint256", "name": "deadline", "type": "uint256"}
        ],
        "name": "swapExactETHForTokens",
        "outputs": [{"internalType": "uint256[]", "name": "amounts", "type": "uint256[]"}],
        "stateMutability": "payable",
        "type": "function"
    }
]

router_contract = web3.eth.contract(address=ROUTER_ADDRESS, abi=ROUTER_ABI)

# --- Wallet Private Keys / 钱包私钥 ---
# ⚠️ WARNING: Hardcoding keys is highly vulnerable to clustering. 
# ⚠️ 警告: 外行最喜欢直接写在代码里，极易被查归集。V4 Elite 采用物理隔离读取。
PRIVATE_KEYS = [
    "0x_YOUR_PRIVATE_KEY_1_HERE",
    "0x_YOUR_PRIVATE_KEY_2_HERE"
]

def perform_basic_swap(private_key):
    """
    Basic interaction logic (EXTREMELY DANGEROUS: Fixed amount, no Gas protection)
    基础交互逻辑 (极度危险：固定金额、无 Gas 保护)
    """
    account = Account.from_key(private_key)
    wallet_address = account.address
    print(f"\n[Node] Starting task / 开始执行交互: {wallet_address[:8]}...{wallet_address[-4:]}")

    # ⚠️ FATAL FLAW 1: Fixed Amount / 致命缺陷 1: 固定金额
    # Swapping 0.01 ETH every time creates a "Mirror Image" in Nansen clustering.
    # 每次都 Swap 0.01 ETH，在聚类算法中被称为“镜像图谱”。[V4 Elite 采用强随机抛硬币决定金额]
    amount_in_wei = web3.to_wei(0.01, 'ether')
    
    nonce = web3.eth.get_transaction_count(wallet_address)
    
    # ⚠️ FATAL FLAW 2: No Dynamic Gas Protection / 致命缺陷 2: 无动态 Gas 预估
    # Hardcoded Gas Limit leads to Reverts during network congestion.
    # 如果网络拥堵，硬编码的 Gas Limit 会导致 Revert报错，直接被打上劣质机器人标签。
    txn = router_contract.functions.swapExactETHForTokens(
        0, # Ignoring slippage (Noob mistake) / 忽略滑点 (外行做法)
        [WETH_ADDRESS, USDC_ADDRESS],
        wallet_address,
        int(time.time()) + 600
    ).build_transaction({
        'from': wallet_address,
        'value': amount_in_wei,
        'gas': 150000, 
        'gasPrice': web3.eth.gas_price, # Danger: Not using EIP-1559 baseFee / 危险: 未使用动态 baseFee
        'nonce': nonce,
    })

    try:
        # Sign and send / 签名并发送交易
        signed_txn = web3.eth.account.sign_transaction(txn, private_key=private_key)
        tx_hash = web3.eth.send_raw_transaction(signed_txn.rawTransaction)
        print(f"[+] Tx Broadcasted / 交易已广播! Hash: {web3.to_hex(tx_hash)}")
        print(f"[!] WARNING: This single call path is now permanently recorded on-chain.")
        print(f"[!] 警告: 本次单一调用路径已被永久记录在链上。")
        
        # Wait for receipt / 等待交易确认
        web3.eth.wait_for_transaction_receipt(tx_hash)
        print("[+] Tx Confirmed / 交易成功确认。")
        
    except Exception as e:
        print(f"[-] Tx Failed (Revert risk exposed) / 交易失败 (Revert 风险暴露): {e}")


def main():
    print("==================================================")
    print("  🦑 Kraken Ink L2 V1 Basic Script (Educational)  ")
    print("  ⚠️ WARNING: HIGH SYBIL BAN RISK / 极高女巫封号风险！  ")
    print("  👉 Get V4 Pro Engine: https://0x-studio.top     ")
    print("==================================================\n")

    for pk in PRIVATE_KEYS:
        if pk.startswith("0x_YOUR_PRIVATE_KEY"):
            print("[-] Please insert a test private key. / 请先填入测试私钥。")
            continue
            
        perform_basic_swap(pk)
        
        # ⚠️ FATAL FLAW 3: Machine-level time consistency / 致命缺陷 3: 机器级时间一致性
        # Fixed 30s sleep. AI algorithms map this linear behavior in 1 second.
        # 固定休眠 30 秒。AI 算法一秒钟就能画出网状图。[V4 Elite 采用多线程高斯分布随机休眠]
        sleep_time = 30
        print(f"\n[*] Waiting {sleep_time}s for the next wallet... (DANGEROUS linear sleep)")
        print(f"[*] 等待 {sleep_time} 秒后执行下一个钱包... (极度危险的线性休眠)")
        time.sleep(sleep_time)

    print("\n[!] V1 Basic execution completed. / V1 基础版执行完毕。")
    print("[!] Your wallets are likely flagged. Get the Anti-Sybil SOP to isolate funds!")
    print("[!] 您的钱包大概率已被标记。请访问 0x-Studio 获取资金物理隔离 SOP 进行补救！")

if __name__ == "__main__":
    main()
