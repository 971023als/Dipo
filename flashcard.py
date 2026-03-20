#!/usr/bin/env python3
"""디지털 포렌식 핵심 용어 플래시카드"""

import random

CARDS = [
    {"term": "MFT (Master File Table)", "desc": "NTFS 파일 시스템에서 모든 파일과 디렉토리의 메타데이터를 저장하는 핵심 데이터 구조"},
    {"term": "파일 카빙 (File Carving)", "desc": "파일 시스템 메타데이터 없이 파일의 헤더/푸터 시그니처를 이용해 데이터를 복구하는 기법"},
    {"term": "연계 보관성 (Chain of Custody)", "desc": "디지털 증거가 수집된 시점부터 법정 제출까지 모든 취급 과정을 문서화한 기록"},
    {"term": "해시값 (Hash Value)", "desc": "데이터의 무결성을 검증하기 위한 고정 길이 디지털 지문 (MD5, SHA-1, SHA-256 등)"},
    {"term": "스테가노그래피 (Steganography)", "desc": "이미지, 오디오 등의 파일 안에 비밀 데이터를 숨기는 기술"},
    {"term": "Volatility", "desc": "메모리 포렌식 도구. RAM 덤프에서 프로세스, 네트워크 연결, 레지스트리 등을 분석"},
    {"term": "Wireshark", "desc": "네트워크 패킷 캡처 및 분석 도구. 필터를 이용해 특정 트래픽만 선별 분석 가능"},
    {"term": "FTK Imager", "desc": "디스크 이미지 생성 및 파일 미리보기, 해시 검증 기능을 제공하는 포렌식 도구"},
    {"term": "Autopsy", "desc": "오픈소스 디지털 포렌식 플랫폼. 디스크 이미지 분석, 삭제 파일 복구, 아티팩트 분석 지원"},
    {"term": "dd 명령어", "desc": "유닉스 계열에서 디스크 또는 파티션을 비트 단위로 복사해 포렌식 이미지를 생성하는 도구"},
    {"term": "이벤트 ID 4624", "desc": "Windows 보안 이벤트 로그에서 계정 로그온 성공을 나타내는 이벤트"},
    {"term": "이벤트 ID 4625", "desc": "Windows 보안 이벤트 로그에서 계정 로그온 실패를 나타내는 이벤트"},
    {"term": "Plaso / Log2timeline", "desc": "여러 소스의 로그를 수집해 시간 순서의 슈퍼 타임라인을 생성하는 포렌식 도구"},
    {"term": "AWS CloudTrail", "desc": "AWS 계정의 API 호출 및 사용자 활동을 기록하는 클라우드 감사 로그 서비스"},
    {"term": "FAT (File Allocation Table)", "desc": "FAT12/16/32 파일 시스템에서 클러스터 체인으로 파일 할당 정보를 관리하는 구조"},
    {"term": "슬랙 공간 (Slack Space)", "desc": "파일이 클러스터를 완전히 사용하지 못해 남는 공간으로 이전 데이터 흔적이 남을 수 있음"},
    {"term": "메모리 덤프", "desc": "컴퓨터의 RAM 내용을 파일로 저장한 것. 실행 중 프로세스, 암호화 키, 네트워크 연결 정보 포함"},
    {"term": "타임스탬프 (Timestamp)", "desc": "파일의 생성(Created), 수정(Modified), 접근(Accessed) 시간 정보. 포렌식 타임라인 분석에 핵심"},
]


def run_flashcards():
    cards = CARDS.copy()
    random.shuffle(cards)

    print("\n" + "="*55)
    print("   디지털 포렌식 핵심 용어 플래시카드")
    print(f"   총 {len(cards)}개 카드")
    print("="*55)
    print("  Enter: 설명 보기 | 'q': 종료\n")

    for i, card in enumerate(cards, 1):
        print(f"[{i}/{len(cards)}] 용어: {card['term']}")
        cmd = input("  Enter를 눌러 설명 보기... ").strip().lower()
        if cmd == "q":
            print("종료합니다.")
            break
        print(f"  설명: {card['desc']}\n")

    print("\n플래시카드 학습 완료!")


if __name__ == "__main__":
    run_flashcards()
