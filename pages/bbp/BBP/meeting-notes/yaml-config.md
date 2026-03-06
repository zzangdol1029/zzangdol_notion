# yaml 설정

생성자: WANSOO KIM
최종 편집자: WANSOO KIM
회의일: 2025년 1월 15일

1. PV (Persistent Volume)

클러스터에서 관리되는 스토리지 리소스를 나타냅니다.

사용자가 요청(PVC)하면 스토리지 자원을 할당받아 데이터를 지속적으로 저장할 수 있습니다.

예: NFS, AWS EBS, GCE Persistent Disk 등.

1. PVC (Persistent Volume Claim)

사용자가 필요로 하는 스토리지 요청을 정의하는 객체입니다.

PVC를 통해 필요한 스토리지 크기, 접근 모드(Read/Write 등)를 요청하며, PV와 연결됩니다.

요약:

PV: 스토리지 자원(공급자 관점).

PVC: 스토리지 요청(사용자 관점).