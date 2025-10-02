# classic-railfence.py

def rail_fence_encrypt(plain_text, key):
    """
    레일 펜스 암호로 평문을 암호화합니다.
    
    :param plain_text: 암호화할 평문 (문자열)
    :param key: 레일의 개수 (정수)
    :return: 암호화된 암호문 (문자열)
    """
    # 키가 1 이하면 의미가 없으므로 평문을 그대로 반환
    if key <= 1:
        return plain_text

    # 암호화 과정에서 공백을 제거
    text = plain_text.replace(" ", "")
    
    # 각 레일(행)을 리스트의 요소로 표현
    # 예: key=3 -> [[], [], []]
    fence = [[] for _ in range(key)]
    
    rail_index = 0
    direction = 1  # 1은 아래로, -1은 위로

    # 평문의 각 글자를 순회하며 펜스에 지그재그로 채움
    for char in text:
        fence[rail_index].append(char)
        
        # 다음 레일 인덱스 계산
        rail_index += direction
        
        # 방향 전환: 맨 위 또는 맨 아래 레일에 도달하면 방향을 바꿈
        if rail_index == 0 or rail_index == key - 1:
            direction *= -1
    
    # 각 레일에 있는 문자들을 순서대로 합쳐서 암호문 생성
    encrypted_text = ""
    for rail in fence:
        encrypted_text += "".join(rail)
        
    return encrypted_text

def rail_fence_decrypt(cipher_text, key):
    """
    레일 펜스 암호로 암호화된 텍스트를 복호화합니다.
    
    :param cipher_text: 복호화할 암호문 (문자열)
    :param key: 암호화 시 사용된 레일의 개수 (정수)
    :return: 복호화된 평문 (문자열)
    """
    # 키가 1 이하면 암호화되지 않았으므로 그대로 반환
    if key <= 1:
        return cipher_text

    text_len = len(cipher_text)
    
    # 1. 원래 펜스 구조에서 각 위치에 몇 글자가 들어가는지 파악
    #    - 실제 글자를 채우지 않고, 지그재그 경로만 파악하여 각 레일의 글자 수를 계산
    rail_lengths = [0] * key
    rail_index = 0
    direction = 1
    for _ in range(text_len):
        rail_lengths[rail_index] += 1
        rail_index += direction
        if rail_index == 0 or rail_index == key - 1:
            direction *= -1

    # 2. 암호문을 각 레일의 길이에 맞게 잘라서 분배
    fence = []
    start = 0
    for length in rail_lengths:
        fence.append(list(cipher_text[start : start + length]))
        start += length

    # 3. 펜스에서 다시 지그재그 경로로 글자를 읽어와 평문 복원
    decrypted_text = ""
    rail_index = 0
    direction = 1
    
    # 각 레일에서 다음에 읽을 문자의 인덱스를 추적
    rail_read_indices = [0] * key
    
    for _ in range(text_len):
        # 현재 rail_index에 해당하는 레일에서 글자를 하나 가져옴
        char = fence[rail_index][rail_read_indices[rail_index]]
        decrypted_text += char
        rail_read_indices[rail_index] += 1
        
        # 다음 rail_index로 이동
        rail_index += direction
        if rail_index == 0 or rail_index == key - 1:
            direction *= -1
            
    return decrypted_text

# --- 예제 사용 ---
plain_text = "Hello, Rail Fence Cipher"
encryption_key = 3 # 키를 3으로 설정

# 암호화
cipher_text = rail_fence_encrypt(plain_text, encryption_key)
print(f"평문: {plain_text}")
print(f"키 (레일 개수): {encryption_key}")
print(f"암호화된 텍스트: {cipher_text}")

# 복호화
decrypted_text = rail_fence_decrypt(cipher_text, encryption_key)
print(f"복호화된 텍스트: {decrypted_text}")

print("\n" + "="*30 + "\n")

# --- 다른 예시 ---
plain_text_2 = "Cryptography is an interesting field"
encryption_key_2 = 4
cipher_text_2 = rail_fence_encrypt(plain_text_2, encryption_key_2)
print(f"평문: {plain_text_2}")
print(f"키 (레일 개수): {encryption_key_2}")
print(f"암호화된 텍스트: {cipher_text_2}")
decrypted_text_2 = rail_fence_decrypt(cipher_text_2, encryption_key_2)
print(f"복호화된 텍스트: {decrypted_text_2}")