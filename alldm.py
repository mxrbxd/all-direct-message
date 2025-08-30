import os
import requests
import json
import datetime
import time
from colorama import init, Fore, Style

# Renkleri etkinleştir
init()

def print_ascii_art():
    art = f"""
{Fore.RED}
███╗   ███╗ ██████╗ ██████╗ ██████╗ ██╗██████╗ 
████╗ ████║██╔═══██╗██╔══██╗██╔══██╗██║██╔══██╗
██╔████╔██║██║   ██║██████╔╝██████╔╝██║██║  ██║
██║╚██╔╝██║██║   ██║██╔══██╗██╔══██╗██║██║  ██║
██║ ╚═╝ ██║╚██████╔╝██║  ██║██║  ██║██║██████╔╝
╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝╚═════╝ 
{Style.RESET_ALL}
    """
    print(art)

def get_user_info(token):
    headers = {
        'Authorization': token,
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        response = requests.get('https://discord.com/api/v9/users/@me', headers=headers)
        response.raise_for_status()
        user_data = response.json()
        return user_data
    except requests.exceptions.RequestException as e:
        print(f"{Fore.RED}Hata: {e}{Style.RESET_ALL}")
        return None

def get_dm_channels(token):
    # Token formatını kontrol et ve düzelt
    if not token.startswith('Bot ') and not token.startswith('Bearer '):
        # User token için herhangi bir prefix olmamalı
        auth_token = token
    else:
        auth_token = token
    
    headers = {
        'Authorization': auth_token,
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': '*/*',
        'Accept-Language': 'tr-TR,tr;q=0.9,en;q=0.8',
        'Accept-Encoding': 'gzip, deflate, br',
        'DNT': '1',
        'Connection': 'keep-alive',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'same-origin',
        'X-Debug-Options': 'bugReporterEnabled',
        'X-Discord-Locale': 'tr',
        'X-Super-Properties': 'eyJvcyI6IldpbmRvd3MiLCJicm93c2VyIjoiQ2hyb21lIiwiZGV2aWNlIjoiIiwic3lzdGVtX2xvY2FsZSI6InRyLVRSIiwiYnJvd3Nlcl91c2VyX2FnZW50IjoiTW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzEyMC4wLjAuMCBTYWZhcmkvNTM3LjM2IiwiYnJvd3Nlcl92ZXJzaW9uIjoiMTIwLjAuMC4wIiwib3NfdmVyc2lvbiI6IjEwIiwicmVmZXJyZXIiOiIiLCJyZWZlcnJpbmdfZG9tYWluIjoiIiwicmVmZXJyZXJfY3VycmVudCI6IiIsInJlZmVycmluZ19kb21haW5fY3VycmVudCI6IiIsInJlbGVhc2VfY2hhbm5lbCI6InN0YWJsZSIsImNsaWVudF9idWlsZF9udW1iZXIiOjI1MTk4MCwiY2xpZW50X2V2ZW50X3NvdXJjZSI6bnVsbH0='
    }
    
    try:
        print(f"{Fore.CYAN}DM kanalları alınıyor...{Style.RESET_ALL}")
        response = requests.get('https://discord.com/api/v9/users/@me/channels', headers=headers, timeout=10)
        
        print(f"{Fore.CYAN}Yanıt kodu: {response.status_code}{Style.RESET_ALL}")
        
        if response.status_code == 400:
            print(f"{Fore.RED}Hata 400: Geçersiz istek{Style.RESET_ALL}")
            try:
                error_data = response.json()
                print(f"{Fore.RED}Hata detayı: {error_data}{Style.RESET_ALL}")
            except:
                print(f"{Fore.RED}Yanıt içeriği: {response.text[:200]}{Style.RESET_ALL}")
            return None
        elif response.status_code == 401:
            print(f"{Fore.RED}Hata 401: Geçersiz token{Style.RESET_ALL}")
            return None
        elif response.status_code == 403:
            print(f"{Fore.RED}Hata 403: Erişim reddedildi{Style.RESET_ALL}")
            return None
        elif response.status_code == 429:
            print(f"{Fore.RED}Hata 429: Çok fazla istek{Style.RESET_ALL}")
            return None
            
        response.raise_for_status()
        channels = response.json()
        # Sadece DM kanallarını filtrele (type 1 = DM)
        return [channel for channel in channels if channel.get('type') == 1]
        
    except requests.exceptions.RequestException as e:
        print(f"{Fore.RED}Bağlantı hatası: {e}{Style.RESET_ALL}")
        return None

def send_message(token, channel_id, message):
    # Token formatını kontrol et ve düzelt
    if not token.startswith('Bot ') and not token.startswith('Bearer '):
        auth_token = token
    else:
        auth_token = token
    
    headers = {
        'Authorization': auth_token,
        'Content-Type': 'application/json',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': '*/*',
        'Accept-Language': 'tr-TR,tr;q=0.9,en;q=0.8',
        'Accept-Encoding': 'gzip, deflate, br',
        'DNT': '1',
        'Connection': 'keep-alive',
        'Sec-Fetch-Dest': 'empty',
        'Sec-Fetch-Mode': 'cors',
        'Sec-Fetch-Site': 'same-origin',
        'X-Debug-Options': 'bugReporterEnabled',
        'X-Discord-Locale': 'tr',
        'X-Super-Properties': 'eyJvcyI6IldpbmRvd3MiLCJicm93c2VyIjoiQ2hyb21lIiwiZGV2aWNlIjoiIiwic3lzdGVtX2xvY2FsZSI6InRyLVRSIiwiYnJvd3Nlcl91c2VyX2FnZW50IjoiTW96aWxsYS81LjAgKFdpbmRvd3MgTlQgMTAuMDsgV2luNjQ7IHg2NCkgQXBwbGVXZWJLaXQvNTM3LjM2IChLSFRNTCwgbGlrZSBHZWNrbykgQ2hyb21lLzEyMC4wLjAuMCBTYWZhcmkvNTM3LjM2IiwiYnJvd3Nlcl92ZXJzaW9uIjoiMTIwLjAuMC4wIiwib3NfdmVyc2lvbiI6IjEwIiwicmVmZXJyZXIiOiIiLCJyZWZlcnJpbmdfZG9tYWluIjoiIiwicmVmZXJyZXJfY3VycmVudCI6IiIsInJlZmVycmluZ19kb21haW5fY3VycmVudCI6IiIsInJlbGVhc2VfY2hhbm5lbCI6InN0YWJsZSIsImNsaWVudF9idWlsZF9udW1iZXIiOjI1MTk4MCwiY2xpZW50X2V2ZW50X3NvdXJjZSI6bnVsbH0='
    }
    
    payload = {
        'content': message
    }
    
    try:
        response = requests.post(f'https://discord.com/api/v9/channels/{channel_id}/messages', 
                               headers=headers, json=payload, timeout=10)
        
        if response.status_code == 403:
            print(f"{Fore.YELLOW}403 Forbidden - Kullanıcı DM'leri kapatmış veya engellenmiş{Style.RESET_ALL}")
            return False
        elif response.status_code == 429:
            # Rate limit durumunda bekleme süresi
            retry_after = response.json().get('retry_after', 5)
            print(f"{Fore.YELLOW}Rate limit! {retry_after} saniye bekleniyor...{Style.RESET_ALL}")
            time.sleep(retry_after + 1)
            return False
        elif response.status_code == 400:
            print(f"{Fore.YELLOW}400 Bad Request - Geçersiz mesaj içeriği{Style.RESET_ALL}")
            return False
        
        response.raise_for_status()
        return True
    except requests.exceptions.RequestException as e:
        print(f"{Fore.RED}Hata: {e}{Style.RESET_ALL}")
        return False

def main():
    # Ekranı temizle
    os.system('cls' if os.name == 'nt' else 'clear')
    
    # ASCII sanatını yazdır
    print_ascii_art()
    
    print(f"{Fore.YELLOW}Discord DM Spam Programı{Style.RESET_ALL}")
    print(f"{Fore.RED}UYARI: Bu program tüm DM'lerinize mesaj gönderecektir!{Style.RESET_ALL}")
    print(f"{Fore.RED}Rate limit koruması aktif - güvenli hızda çalışır.{Style.RESET_ALL}")
    print(f"{Fore.RED}Lütfen dikkatli kullanın.{Style.RESET_ALL}\n")
    
    # Token al
    token = input("Discord Token'inizi girin: ").strip()
    
    # Kullanıcı bilgilerini al
    user_info = get_user_info(token)
    if not user_info:
        print(f"{Fore.RED}Geçersiz token veya bağlantı hatası!{Style.RESET_ALL}")
        return
    
    # Kullanıcı bilgilerini göster
    username = user_info.get('username', 'Bilinmiyor')
    discriminator = user_info.get('discriminator', '0000')
    user_id = user_info.get('id', 'Bilinmiyor')
    created_at = user_info.get('created_at', 'Bilinmiyor')
    
    # Discord'un epoch zamanı (2015-01-01)
    discord_epoch = 1420070400000
    created_date = 'Bilinmiyor'  # Varsayılan değer
    
    if created_at != 'Bilinmiyor':
        try:
            # Discord ID'sinden oluşturulma tarihini hesapla
            timestamp = ((int(user_id) >> 22) + discord_epoch) / 1000
            created_date = datetime.datetime.fromtimestamp(timestamp).strftime('%Y-%m-%d %H:%M:%S')
        except:
            created_date = created_at
    
    print(f"\n{Fore.GREEN}Giriş başarılı!{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Kullanıcı: {username}#{discriminator}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Hesap ID: {user_id}{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Hesap Oluşturulma Tarihi: {created_date}{Style.RESET_ALL}")
    
    # Mesaj al
    print(f"\n{Fore.YELLOW}Gönderilecek mesajı yazın:{Style.RESET_ALL}")
    message = input("Mesaj: ").strip()
    
    if not message:
        print(f"{Fore.RED}Mesaj boş olamaz!{Style.RESET_ALL}")
        return
    
    # DM kanallarını al
    print(f"\n{Fore.YELLOW}DM kanalları alınıyor...{Style.RESET_ALL}")
    dm_channels = get_dm_channels(token)
    
    if dm_channels is None:
        print(f"{Fore.RED}DM kanalları alınamadı!{Style.RESET_ALL}")
        return
    
    dm_count = len(dm_channels)
    print(f"{Fore.CYAN}Toplam DM kanalı sayısı: {dm_count}{Style.RESET_ALL}")
    
    if dm_count == 0:
        print(f"{Fore.YELLOW}DM kanalı bulunamadı.{Style.RESET_ALL}")
        return
    
    # DM kanallarını listele
    print(f"\n{Fore.CYAN}Mesaj gönderilecek kişiler:{Style.RESET_ALL}")
    for i, channel in enumerate(dm_channels, 1):
        recipients = channel.get('recipients', [])
        if recipients:
            recipient_name = recipients[0].get('username', 'Bilinmeyen')
            recipient_discriminator = recipients[0].get('discriminator', '0000')
            print(f"{Fore.YELLOW}[{i}] {recipient_name}#{recipient_discriminator}{Style.RESET_ALL}")
    
    # Onay iste
    print(f"\n{Fore.RED}TÜM DM'lere '{message}' mesajı gönderilecek!{Style.RESET_ALL}")
    confirmation = input("Devam etmek için '+' işaretini, iptal etmek için '-' işaretini girin: ").strip()
    
    if confirmation == '+':
        print(f"\n{Fore.RED}MESAJLAR GÖNDERİLİYOR...{Style.RESET_ALL}")
        success_count = 0
        fail_count = 0
        
        for i, channel in enumerate(dm_channels, 1):
            channel_id = channel['id']
            recipients = channel.get('recipients', [])
            
            if recipients:
                recipient_name = recipients[0].get('username', 'Bilinmeyen')
                recipient_discriminator = recipients[0].get('discriminator', '0000')
                
                print(f"{Fore.YELLOW}[{i}/{dm_count}] {recipient_name}#{recipient_discriminator} kişisine mesaj gönderiliyor...{Style.RESET_ALL}")
                
                if send_message(token, channel_id, message):
                    print(f"{Fore.GREEN}✓ {recipient_name}#{recipient_discriminator} kişisine mesaj gönderildi.{Style.RESET_ALL}")
                    success_count += 1
                else:
                    print(f"{Fore.RED}✗ {recipient_name}#{recipient_discriminator} kişisine mesaj gönderilemedi.{Style.RESET_ALL}")
                    fail_count += 1
                
                # Rate limiting için güvenli bekleme (2-3 saniye)
                time.sleep(2.5)
        
        print(f"\n{Fore.CYAN}İşlem tamamlandı!{Style.RESET_ALL}")
        print(f"{Fore.GREEN}Başarıyla gönderilen: {success_count}{Style.RESET_ALL}")
        print(f"{Fore.RED}Gönderilemeden: {fail_count}{Style.RESET_ALL}")
        
    elif confirmation == '-':
        print(f"\n{Fore.GREEN}İşlem iptal edildi.{Style.RESET_ALL}")
    else:
        print(f"\n{Fore.RED}Geçersiz seçenek. İşlem iptal edildi.{Style.RESET_ALL}")

if __name__ == "__main__":
    main()