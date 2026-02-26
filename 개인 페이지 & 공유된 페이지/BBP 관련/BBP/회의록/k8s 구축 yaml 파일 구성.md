# k8s 구축 yaml 파일 구성

생성자: WANSOO KIM
최종 편집자: WANSOO KIM
회의일: 2025년 1월 16일

1. **Meeting**: 일반적인 회의를 의미합니다.
    - 예: "We have a team meeting at 10 AM."
2. **Conference**: 더 규모가 크거나 공식적인 회의를 의미합니다.
    - 예: "The annual conference will be held next month."
3. **Discussion**: 토론이나 논의에 초점이 맞춰진 회의를 나타낼 때 사용합니다.
    - 예: "Let's have a discussion about the project updates."
4. **Session**: 특정 목적의 회의나 강연 등을 나타낼 때 사용합니다.
    - 예: "The training session starts at 2 PM."

1. K8S 구축 유사사례 기반으로 설명

("Explain based on similar cases of K8S implementation.")

1. Yaml 파일에 대한 구조 설명

PersistentVolume(PV) : POD에서 사용할 영구적인 Storage Area

PersistentVolumeClaim(PVC) : POD와 PV 간에 연결을 위한 서비스

PVC(Persistent Volume Claim)**는 Kubernetes에서 제공하는 **스토리지 요청** 객체이지, 서비스는 아닙니다. PVC는 애플리케이션이 필요로 하는 스토리지의 크기와 접근 모드를 정의하여 Persistent Volume(PV)을 요청하는 역할을 합니다.

### 개념 간단 정리:

- **서비스(Service)**: Pod에 네트워크를 통해 접근할 수 있도록 연결하는 Kubernetes 리소스입니다. (예: 로드 밸런싱)
- **PVC**: 애플리케이션이 스토리지를 동적으로 요청하기 위해 사용하는 Kubernetes 리소스입니다.
    - PVC는 스토리지 클래스(StorageClass)와 연동하여 스토리지를 자동으로 프로비저닝하거나, 이미 프로비저닝된 PV와 바인딩됩니다.

따라서 PVC는 스토리지 관리와 관련된 객체이며, 네트워크 서비스와는 별개의 개념입니다.

Deployment : 현 사업에 가장 적합한 샘플

k8s 계층적 구조

---

### **1. 클라이언트 계층 (외부 접근)**

- **사용자 요청 및 외부 트래픽 관리**
    - **Load Balancer**: 클러스터 외부에서 들어오는 트래픽을 Ingress로 전달합니다.
        - 클라우드 제공자의 로드 밸런서 또는 외부의 로드 밸런싱 시스템 사용.
    - **Ingress**: HTTP(S) 요청을 서비스로 라우팅하며, 도메인 기반 및 경로 기반 트래픽 관리, TLS/SSL 인증 설정을 담당.

---

### **2. 서비스 계층 (네트워크 및 트래픽 관리)**

- **Service**: 클러스터 내부에서 Pod로 트래픽을 전달하는 네트워크 추상화 계층.
    - **ClusterIP**: 클러스터 내부 통신에 사용.
    - **NodePort**: 노드의 특정 포트를 외부에 노출.
    - **LoadBalancer**: 클라우드 제공자의 외부 로드 밸런서를 통해 노출.
    - 서비스는 **Label Selector**를 사용하여 특정 Pod에 트래픽을 전달.

---

### **3. 애플리케이션 계층 (워크로드 관리)**

- **Deployment**: 애플리케이션 배포 및 관리.
    - 선언적으로 Pod의 복제본 수, 이미지 버전, 업데이트 전략 등을 정의.
    - 롤링 업데이트 및 롤백 지원.
- **ReplicaSet**: 동일한 Pod의 복제본을 관리하는 컨트롤러.
    - Deployment가 관리하는 구성 요소 중 하나.
- **Pod**: 애플리케이션의 최소 실행 단위로, 하나 이상의 컨테이너를 포함.
    - 각 Pod는 고유한 IP를 가지고 있으며, 서비스와의 연결로 트래픽 수신.

---

### **4. 데이터 계층 (스토리지 관리)**

- **Persistent Volume Claim (PVC)**: 애플리케이션에서 스토리지를 요청하기 위한 선언적 리소스.
    - PV와 연결되어 실제 스토리지를 프로비저닝.
- **Persistent Volume (PV)**: 클러스터의 스토리지 자원.
    - 클라우드 디스크, 네트워크 파일 시스템(NFS) 등을 기반으로 동작.
- **StorageClass**: 동적 스토리지 프로비저닝을 위한 클래스.
    - PVC 요청 시 특정 스토리지 클래스를 지정 가능.

---

### **5. 노드 계층 (클러스터 인프라 관리)**

- **Node**: 클러스터를 구성하는 물리적/가상 서버.
    - 각 노드는 여러 Pod를 실행.
    - **Kubelet**: 각 노드에서 Pod를 관리하는 에이전트.
    - **Kube-proxy**: 서비스 네트워크 통신을 지원하는 네트워크 프록시.

---

### **6. 클러스터 관리 계층**

- **API Server**: 클러스터의 모든 명령과 작업 요청을 처리하는 중심 컴포넌트.
- **Controller Manager**: 클러스터 상태를 원하는 상태로 유지하는 컨트롤러 관리.
- **Scheduler**: 적절한 노드에 Pod를 할당.
- **etcd**: 클러스터의 상태 정보를 저장하는 키-값 데이터베이스.

---

### **구조 요약**

1. **클라이언트 계층**: 사용자와 외부 트래픽 관리 (Load Balancer, Ingress).
2. **서비스 계층**: 내부 네트워크와 Pod 연결 (Service).
3. **애플리케이션 계층**: 애플리케이션 워크로드 관리 (Deployment, Pod).
4. **데이터 계층**: 스토리지 요청 및 관리 (PVC, PV).
5. **노드 계층**: 클러스터의 물리적 실행 환경 (Node, Kubelet).
6. **클러스터 관리 계층**: 클러스터 상태와 스케줄링 관리 (API Server, Scheduler).

이 계층 구조를 바탕으로 Kubernetes를 전체적으로 관리할 수 있습니다.

ingress is likely  proxy service

docker is a container, pod is group of container.

pod is abalerble make many pods

k8s 프로메테우스, 랜처 등을 설치하여 모니터링이 가능함

cpu의 사용 단위 :  ms, ns 등에 사용되는 양에 따라서 사용량

volume, pv 등

25년 3월 개발 시작, 6월 개발서버 구성

6, 7,8 3개월

3, 4, 5, 6, 7, 8 6개월

3,4,5 pc로 개발 → 6~6월 중순 까지 dmz 개발서버 구성

내부에서 구성하여 개발시작??

8월 말 open 

개발서버 PC1 :  redmine, nexus, jenkins

개발서버 PC2 : gitlab, postgresql, was4개

1. 자원제약에 대한 재기동시 처리 전략
    
    요건 제공(기능에 대한 옵션 필요)
    
2. 생성프로세스 등 각 요구사항에 대한 흐름도(시나리오)