#!/usr/bin/env python3
"""디지털 포렌식 전문가 1급/2급 모의고사 프로그램"""

import random
import json
from datetime import datetime


QUESTIONS = {
    "1급": [
        {
            "question": "NTFS 파일 시스템에서 파일 메타데이터를 저장하는 핵심 구조체는?",
            "options": ["A. FAT", "B. MFT (Master File Table)", "C. inode", "D. Superblock"],
            "answer": "B",
            "explanation": "NTFS는 MFT(Master File Table)에 모든 파일의 메타데이터를 저장합니다."
        },
        {
            "question": "Volatility 도구에서 Windows 메모리 덤프의 프로세스 목록을 확인하는 명령어는?",
            "options": ["A. vol.py pslist", "B. vol.py proclist", "C. vol.py tasklist", "D. vol.py pstree"],
            "answer": "A",
            "explanation": "pslist 플러그인은 메모리 덤프에서 실행 중이던 프로세스 목록을 출력합니다."
        },
        {
            "question": "파일 카빙(File Carving)에 대한 설명으로 올바른 것은?",
            "options": [
                "A. 파일 시스템 메타데이터 없이 헤더/푸터로 파일을 복구하는 기법",
                "B. 암호화된 파일을 복호화하는 기법",
                "C. 파일 해시값을 계산하는 기법",
                "D. 네트워크 패킷을 캡처하는 기법"
            ],
            "answer": "A",
            "explanation": "파일 카빙은 파일 시스템 정보 없이 파일 매직 바이트(헤더/푸터)를 기반으로 파일을 복구합니다."
        },
        {
            "question": "디지털 증거의 무결성 검증에 주로 사용되는 해시 알고리즘이 아닌 것은?",
            "options": ["A. MD5", "B. SHA-256", "C. SHA-1", "D. RSA"],
            "answer": "D",
            "explanation": "RSA는 암호화 알고리즘이며, 무결성 검증에는 MD5, SHA-1, SHA-256 등의 해시 알고리즘을 사용합니다."
        },
        {
            "question": "네트워크 포렌식에서 Wireshark로 특정 IP의 TCP 트래픽만 필터링하는 표현식은?",
            "options": [
                "A. ip.addr == 192.168.1.1 && tcp",
                "B. ip == 192.168.1.1 and tcp",
                "C. filter ip 192.168.1.1 tcp",
                "D. src ip 192.168.1.1 tcp"
            ],
            "answer": "A",
            "explanation": "Wireshark 필터는 'ip.addr == <IP> && tcp' 형식을 사용합니다."
        },
        {
            "question": "스테가노그래피(Steganography)란?",
            "options": [
                "A. 데이터를 암호화하는 기술",
                "B. 데이터를 다른 데이터 안에 숨기는 기술",
                "C. 삭제된 파일을 복구하는 기술",
                "D. 해시값을 계산하는 기술"
            ],
            "answer": "B",
            "explanation": "스테가노그래피는 이미지, 오디오 등의 파일 안에 비밀 데이터를 숨기는 기술입니다."
        },
        {
            "question": "클라우드 포렌식에서 AWS CloudTrail이 제공하는 정보는?",
            "options": [
                "A. EC2 인스턴스 메모리 덤프",
                "B. API 호출 로그 및 사용자 활동 기록",
                "C. 데이터베이스 쿼리 로그",
                "D. 네트워크 패킷 데이터"
            ],
            "answer": "B",
            "explanation": "AWS CloudTrail은 AWS 계정의 API 호출, 콘솔 로그인 등 사용자 활동을 기록합니다."
        },
        {
            "question": "디지털 증거 수집 시 '연계 보관성(Chain of Custody)'의 목적은?",
            "options": [
                "A. 증거 복사본 생성",
                "B. 증거의 수집부터 법정 제출까지 모든 취급 과정 문서화",
                "C. 증거 파일의 해시 계산",
                "D. 증거 데이터 암호화"
            ],
            "answer": "B",
            "explanation": "연계 보관성은 증거가 수집된 순간부터 법정 제출까지 모든 취급자와 상태를 문서화하여 증거의 신뢰성을 보장합니다."
        },
    ],
    "2급": [
        {
            "question": "dd 명령어로 디스크 이미지를 생성할 때 올바른 명령은?",
            "options": [
                "A. dd if=/dev/sda of=image.dd bs=512",
                "B. dd of=/dev/sda if=image.dd",
                "C. dd copy /dev/sda image.dd",
                "D. dd src=/dev/sda dst=image.dd"
            ],
            "answer": "A",
            "explanation": "dd 명령에서 if=입력장치, of=출력파일, bs=블록크기를 지정합니다."
        },
        {
            "question": "FAT32 파일 시스템에서 파일 할당 정보를 관리하는 구조는?",
            "options": [
                "A. MFT (Master File Table)",
                "B. FAT (File Allocation Table)",
                "C. inode",
                "D. Superblock"
            ],
            "answer": "B",
            "explanation": "FAT32에서 FAT(File Allocation Table)는 클러스터 체인을 통해 파일 할당 정보를 관리합니다."
        },
        {
            "question": "삭제된 파일이 복구 가능한 이유는?",
            "options": [
                "A. 파일이 자동으로 백업되기 때문",
                "B. 파일 데이터는 남아있고 디렉토리 엔트리만 삭제 표시되기 때문",
                "C. 운영체제가 삭제 파일을 보존하기 때문",
                "D. 하드디스크에 영구 캐시가 존재하기 때문"
            ],
            "answer": "B",
            "explanation": "파일 삭제 시 실제 데이터는 즉시 지워지지 않고 해당 공간이 '사용 가능'으로 표시될 뿐입니다."
        },
        {
            "question": "FTK Imager의 주요 기능이 아닌 것은?",
            "options": [
                "A. 디스크 이미지 생성",
                "B. 파일 미리보기",
                "C. 해시 검증",
                "D. 네트워크 패킷 캡처"
            ],
            "answer": "D",
            "explanation": "FTK Imager는 디스크 이미징, 파일 브라우징, 해시 검증 도구이며 네트워크 캡처는 Wireshark 등을 사용합니다."
        },
        {
            "question": "Windows 이벤트 로그에서 로그온 성공 이벤트 ID는?",
            "options": ["A. 4624", "B. 4625", "C. 4634", "D. 4688"],
            "answer": "A",
            "explanation": "이벤트 ID 4624는 계정 로그온 성공, 4625는 로그온 실패, 4634는 로그오프를 나타냅니다."
        },
        {
            "question": "디지털 포렌식에서 해시값을 사용하는 주된 이유는?",
            "options": [
                "A. 파일을 암호화하기 위해",
                "B. 파일 압축을 위해",
                "C. 데이터 무결성(변조 여부) 검증을 위해",
                "D. 파일 전송 속도 향상을 위해"
            ],
            "answer": "C",
            "explanation": "해시값(MD5, SHA-256 등)은 데이터가 변조되지 않았음을 증명하는 디지털 지문으로 사용됩니다."
        },
        {
            "question": "Autopsy의 주요 기능으로 올바른 것은?",
            "options": [
                "A. 네트워크 트래픽 분석",
                "B. 디스크 이미지 분석 및 삭제 파일 복구",
                "C. 메모리 덤프 분석",
                "D. 암호 해독"
            ],
            "answer": "B",
            "explanation": "Autopsy는 오픈소스 디지털 포렌식 플랫폼으로 디스크 이미지 분석, 파일 복구, 아티팩트 분석에 사용됩니다."
        },
        {
            "question": "이메일 헤더에서 발신자의 실제 IP를 확인할 수 있는 필드는?",
            "options": [
                "A. From",
                "B. Subject",
                "C. Received",
                "D. Reply-To"
            ],
            "answer": "C",
            "explanation": "Received 헤더는 메일 서버를 거칠 때마다 추가되며, 최하단의 Received 헤더에서 발신 IP를 확인할 수 있습니다."
        },
    ]
}


def run_quiz(grade: str, num_questions: int = 5):
    """지정된 급수의 모의고사를 실행합니다."""
    questions = QUESTIONS.get(grade, [])
    if not questions:
        print(f"{grade} 문제를 찾을 수 없습니다.")
        return

    selected = random.sample(questions, min(num_questions, len(questions)))
    score = 0
    wrong_answers = []

    print(f"\n{'='*55}")
    print(f"  디지털 포렌식 전문가 {grade} 모의고사 ({len(selected)}문항)")
    print(f"  시작 시각: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"{'='*55}\n")

    for i, q in enumerate(selected, 1):
        print(f"[{i}/{len(selected)}] {q['question']}")
        for opt in q["options"]:
            print(f"  {opt}")

        while True:
            answer = input("\n답 입력 (A/B/C/D): ").strip().upper()
            if answer in ("A", "B", "C", "D"):
                break
            print("A, B, C, D 중 하나를 입력하세요.")

        if answer == q["answer"]:
            print("  ✔ 정답!\n")
            score += 1
        else:
            print(f"  ✘ 오답. 정답: {q['answer']}")
            print(f"  해설: {q['explanation']}\n")
            wrong_answers.append(q)

    print(f"\n{'='*55}")
    print(f"  최종 점수: {score}/{len(selected)} ({score/len(selected)*100:.1f}점)")

    if score / len(selected) >= 0.6:
        print("  결과: 합격권 (60점 이상)")
    else:
        print("  결과: 불합격권 (60점 미만) - 추가 학습 필요")

    if wrong_answers:
        print(f"\n  틀린 문항 복습:")
        for q in wrong_answers:
            print(f"  - {q['question']}")
            print(f"    정답 {q['answer']}: {q['explanation']}")
    print(f"{'='*55}\n")


def show_menu():
    print("\n" + "="*55)
    print("   디지털 포렌식 전문가 자격시험 모의고사")
    print("="*55)
    print("  1. 1급 모의고사")
    print("  2. 2급 모의고사")
    print("  3. 1급 + 2급 전체 모의고사")
    print("  0. 종료")
    print("="*55)
    return input("선택: ").strip()


def main():
    while True:
        choice = show_menu()

        if choice == "1":
            n = input("문항 수 (기본 5, 최대 8): ").strip()
            run_quiz("1급", int(n) if n.isdigit() else 5)
        elif choice == "2":
            n = input("문항 수 (기본 5, 최대 8): ").strip()
            run_quiz("2급", int(n) if n.isdigit() else 5)
        elif choice == "3":
            n = input("각 급수별 문항 수 (기본 5): ").strip()
            run_quiz("1급", int(n) if n.isdigit() else 5)
            run_quiz("2급", int(n) if n.isdigit() else 5)
        elif choice == "0":
            print("종료합니다.")
            break
        else:
            print("올바른 번호를 선택하세요.")


if __name__ == "__main__":
    main()
