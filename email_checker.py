import dns.resolver
import re

def check_email_domains(email_list):
    """
    Проверяет MX-записи для списка email-адресов
    """
    results = []
    
    for email in email_list:
        email = email.strip()
        if not email:
            continue
            
        print(f"Проверка: {email}")
        
        # Извлекаем домен из email
        match = re.match(r'^[^@]+@(.+)$', email)
        if not match:
            results.append(f"{email} - некорректный email-адрес")
            continue
            
        domain = match.group(1)
        
        try:
            # Проверяем MX-записи
            mx_records = dns.resolver.resolve(domain, 'MX')
            if mx_records:
                results.append(f"{email} - домен валиден")
            else:
                results.append(f"{email} - MX-записи отсутствуют или некорректны")
                
        except dns.resolver.NoAnswer:
            results.append(f"{email} - MX-записи отсутствуют или некорректны")
        except dns.resolver.NXDOMAIN:
            results.append(f"{email} - домен отсутствует")
        except dns.resolver.Timeout:
            results.append(f"{email} - таймаут при проверке MX-записей")
        except Exception as e:
            results.append(f"{email} - ошибка при проверке: {str(e)}")
    
    return results

if __name__ == "__main__":
    # Список email-адресов для проверки
    emails = [
        "spantmacwar@gmail.com",
        "mailmail@mail.ru",
        "test@example.com",
        "invalid@nonexistentdomain12345.com"
    ]
    
    print("Проверка MX-записей для email-адресов:")
    print("=" * 50)
    
    results = check_email_domains(emails)
    
    print("\nРезультаты:")
    print("=" * 50)
    for result in results:
        print(result)