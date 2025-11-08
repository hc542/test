# 2단부터 9단까지 구구단 전체를 출력하는 코드

def print_gugudan():
    """
    2단부터 9단까지의 구구단을 출력합니다.
    """
    # 단(dan)을 2부터 9까지 반복
    for dan in range(2, 10):
        print(f"\n--- {dan}단 ---") # 단 제목 출력
        # 곱해지는 수(i)를 1부터 9까지 반복
        for i in range(1, 10):
            # 결과 계산
            result = dan * i
            # 출력 형식: 단 x i = 결과
            print(f"{dan} x {i} = {result}")

# 함수 실행
print_gugudan()
