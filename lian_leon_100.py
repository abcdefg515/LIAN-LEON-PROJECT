import os, time

OWNERS = "LIAN & LEON"

class UltimateEngine:
    def __init__(self):
        self.red, self.white, self.reset = '\033[31m', '\033[1;37m', '\033[0m'
        self.tools = [
            'Dox_Search', 'IP_Tracker', 'Port_Scan', 'DNS_Lookup', 'User_Finder',
            'Mail_Check', 'Phone_OSINT', 'Hash_Crack', 'Web_Crawler', 'SQL_Inject',
            'Admin_Find', 'Proxy_Scrape', 'Sub_Finder', 'Metadata_X', 'EXIF_Data',
            'Packet_Sniff', 'Wifi_Deauth', 'Mac_Change', 'Ping_Flood', 'URL_Encode',
            'Base64_Tool', 'Pass_Gen', 'Stealer_Gen', 'Payload_X', 'Backdoor_X',
            'Cloud_Check', 'Cloudflare_B', 'Dir_Brute', 'XSS_Scanner', 'DDoS_Test',
            'Botnet_Core', 'Ransom_Sim', 'Keylog_Gen', 'Social_Eng', 'Phish_Link',
            'Sms_Bomber', 'Mail_Spam', 'Call_Spoof', 'DB_Explorer', 'Table_Drop',
            'Log_Cleaner', 'Root_Check', 'Kernel_Expl', 'Process_Kill', 'System_Lock',
            'File_Encrypt', 'Disk_Wiper', 'Memory_Dump', 'Cam_Hack', 'Mic_Listen',
            'GPS_Track', 'Contact_Ext', 'Sms_Reader', 'Call_Log_X', 'WhatsApp_S',
            'Insta_Brute', 'Face_Track', 'Token_Grab', 'Cookie_Eat', 'Session_X',
            'SSH_Brute', 'FTP_Login', 'SMTP_Relay', 'RDP_Attack', 'Telnet_X',
            'VNC_Viewer', 'SMB_Ghost', 'Blue_Sniff', 'RFID_Clone', 'NFC_Burn',
            'Tor_Proxy', 'Dark_Search', 'Onion_Scan', 'Silk_Road_X', 'I2P_Tunnel',
            'ZeroDay_S', 'Buffer_Ovf', 'Heap_Spray', 'Shell_Drop', 'Reverse_S',
            'AWS_S3_Leak', 'Azure_Scan', 'Docker_Esc', 'K8s_Attack', 'Cloud_Wipe',
            'Binary_Mod', 'Hex_Editor', 'Disasm_X', 'Debugger_L', 'Obfuscator',
            'VPN_Kill', 'Firewall_B', 'AV_Evasion', 'Sandbox_X', 'Rootkit_L',
            'Log_Falsify', 'Identity_S', 'Deep_Fake', 'Crypto_Drain', 'Final_Annih'
        ]

    def banner(self):
        os.system('clear')
        print(f'{self.red}┌────────────────────────────────────────────────────────────────────────────┐')
        print(f'│{self.white}           ARCHITECTS: {OWNERS}  |  STATUS: 100 MODULES READY {self.red}       │')
        print(f'└────────────────────────────────────────────────────────────────────────────┘{self.reset}')

    def display(self):
        for i in range(0, 100, 4):
            line = ''
            for j in range(4):
                if i + j < 100:
                    idx = str(i + j + 1).zfill(2)
                    name = self.tools[i + j][:14].ljust(14)
                    line += f'{self.red}[{idx}] {self.white}{name}  '
            print(line)

    def run(self):
        while True:
            self.banner(); self.display()
            print(f'{self.red}──────────────────────────────────────────────────────────────────────────────')
            c = input(f'{self.white} {OWNERS}@OVERRIDE:~$ {self.reset}')
            if c.lower() == "q": break

if __name__ == "__main__":
    UltimateEngine().run()

