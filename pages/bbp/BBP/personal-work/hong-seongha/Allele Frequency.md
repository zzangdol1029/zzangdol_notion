# Allele Frequency

특정 대립유전자가 한 집단 내에서 얼마나 자주 나타나는지를 나타내는 비율.

- **대립유전자 : 유전자 자리(위치)에서 서로 다른 형태를 가진 유전자들**

                                (**부모로부터 각각 한 개씩 상속받게되며, 이 유전자가 우성(dominant)과 열성**

                                **(recessive)으로 나뉨)**

유전자 좌위에서 선택된 두 개 이상의 대립유전자 중 특정 대립유전자가 전체 유전자 풀에서 차지하는 비율.

- 예를 들어, 특정 유전자 좌위에서 두 가지 대립유전자(A와 a)가 있을 때, 대립유전자 A가 집단 내에서 70%의 비율로 나타난다면, **A 대립유전자의 빈도는 0.7**이 됩니다.

- **수학적 표현**:
    - *Allele Frequency (p 또는 q)**는 다음과 같이 계산됩니다:
    p=전체 대립유전자 수대립유전자 A의 수q=1−p(두 번째 대립유전자가 있을 경우, p와 q는 합이 1)
        
        p=대립유전자 A의 수전체 대립유전자 수p = \frac{\text{대립유전자 A의 수}}{\text{전체 대립유전자 수}}
        
        q=1−p(두 번째 대립유전자가 있을 경우, p와 q는 합이 1)q = 1 - p \quad (\text{두 번째 대립유전자가 있을 경우, p와 q는 합이 1})
        
    
    여기서 **p**는 대립유전자 A의 빈도, **q**는 대립유전자 a의 빈도입니다. 예를 들어, 한 개체가 A와 a의 두 대립유전자를 가지고 있으면, A는 p로, a는 q로 계산할 수 있습니다.
    

1. **그룹 정보**: 질환군, 정상군 구분
2. **유전자 좌위(locus) 정보**: 분석하려는 유전자 위치
3. **대립유전자 정보**: 각 개체의 대립유전자 유형 (A, a 등)
4. **유전자형(Genotype)**: AA, Aa, aa 등 개체별 유전자형 정보
5. **샘플 크기 (Sample Size)**: 각 그룹의 샘플 개수
6. **대립유전자 빈도 계산**: 각 대립유전자의 빈도
7. **통계적 검정**: 그룹 간 차이를 비교하기 위한 유의미성 분석 (p-value 등)
8. **보정 정보**: 나이, 성별 등 인구 집단 구조 관련 정보

### Allele Frequency 통계에 필요한 주요 항목들

1. **변이 유형 (Variant Type)**
    - Allele Frequency를 계산하기 위해서는 **변이 유형**(예: SNP, Indel, CNV 등)을 구분하는 것이 중요합니다.
    - **공통코드 항목**: `VARIANT_TYPE`
        - 예시 값: `SNP`, `Indel`, `CNV`, `Insertion`, `Deletion`, `Frame Shift`
2. **대립 유전자 (Allele)**
    - 대립 유전자 자체의 정보를 관리합니다. 유전자 변이의 두 가지 형질을 관리할 수 있도록 해야 합니다.
    - **공통코드 항목**: `ALLELE_TYPE`
        - 예시 값: `A`, `T`, `G`, `C`, `Alternate Allele`, `Reference Allele`
3. **유전자 이름 (Gene)**
    - 대립 유전자 빈도를 계산할 때 특정 유전자에 대한 변이를 추적해야 하므로 **유전자 이름**도 중요한 항목입니다.
    - **공통코드 항목**: `GENE_NAME`
        - 예시 값: `BRCA1`, `TP53`, `EGFR`, `KRAS`
4. **변이 위치 (Variant Position)**
    - 변이가 발생한 **염기서열 위치**를 관리하는 항목입니다. 이 정보는 특정 대립 유전자 빈도를 계산하는 데 필수적입니다.
    - **공통코드 항목**: `VARIANT_POSITION`
        - 예시 값: `chr17:41242962`, `chr12:25315034`
5. **개체군 (Population)**
    - Allele Frequency는 **특정 개체군**에서 계산되므로, 해당 개체군에 대한 정보를 관리해야 합니다.
    - **공통코드 항목**: `POPULATION_TYPE`
        - 예시 값: `European`, `Asian`, `African`, `Hispanic`, `Mixed`
6. **서열 (Sequence)**
    - 유전자 서열의 정보는 변이를 추적하는 데 필요한 기본적인 데이터를 제공합니다.
    - **공통코드 항목**: `SEQUENCE_TYPE`
        - 예시 값: `Whole Genome`, `Exome`, `Targeted Sequencing`
7. **변이의 임상적 의미 (Clinical Significance)**
    - 변이가 **질병과의 연관성**이 있는지 없는지의 정보는 Allele Frequency를 해석할 때 중요합니다.
    - **공통코드 항목**: `CLINICAL_SIGNIFICANCE`
        - 예시 값: `Pathogenic`, `Benign`, `Likely Pathogenic`, `Variant of Unknown Significance`
8. **빈도 정보 (Frequency)**
    - Allele Frequency는 **특정 변이의 빈도**를 나타냅니다. 예를 들어, 특정 대립 유전자가 얼마나 자주 나타나는지를 나타내는 정보입니다.
    - **공통코드 항목**: `FREQUENCY_TYPE`
        - 예시 값: `MAF (Minor Allele Frequency)`, `AF (Allele Frequency)`
9. **참고 데이터베이스 (Reference Database)**
    - Allele Frequency 통계를 내기 위해서는 **참고 데이터베이스**에 대한 정보도 관리해야 합니다. 예를 들어, `dbSNP`나 `1000 Genomes`와 같은 데이터베이스의 정보가 필요할 수 있습니다.
    - **공통코드 항목**: `REFERENCE_DATABASE`
        - 예시 값: `dbSNP`, `1000 Genomes`, `ExAC`, `gnomAD`

### 공통코드 예시 테이블

| **도메인** | **코드 (CHAR7)** | **값** |
| --- | --- | --- |
| VARIANT_TYPE | SNP | Single Nucleotide Polymorphism |
| VARIANT_TYPE | Indel | Insertion/Deletion |
| ALLELE_TYPE | A | Reference Allele |
| ALLELE_TYPE | T | Alternate Allele |
| GENE_NAME | BRCA1 | BRCA1 Gene |
| GENE_NAME | TP53 | TP53 Gene |
| VARIANT_POSITION | chr17:41242962 | Chromosome 17, position 41242962 |
| POPULATION_TYPE | European | European Population |
| POPULATION_TYPE | Asian | Asian Population |
| SEQUENCE_TYPE | Whole Genome | Whole Genome Sequencing |
| SEQUENCE_TYPE | Exome | Exome Sequencing |
| CLINICAL_SIGNIFICANCE | Pathogenic | Pathogenic |
| CLINICAL_SIGNIFICANCE | Benign | Benign |
| FREQUENCY_TYPE | MAF | Minor Allele Frequency |
| FREQUENCY_TYPE | AF | Allele Frequency |
| REFERENCE_DATABASE | dbSNP | dbSNP Database |