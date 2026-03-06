# 유전체 파일 데이터

- **FASTQ** (Sequence Data Format)
    - **용도**: 주로 시퀀싱 데이터가 포함되어 있는 파일 형식으로, DNA 또는 RNA 시퀀싱 결과를 저장합니다.
    - **내용**: 각 읽기(read) 데이터와 해당 품질(score)을 포함합니다.
- **GVCF** (Genomic Variant Call Format)
    - **용도**: 주로 변이 분석 결과를 저장하는 파일로, 개체 간의 변이(예: SNPs, Indels 등)를 나타냅니다.
    - **내용**: 변이가 발생한 위치와 종류에 대한 정보를 포함합니다.
- **BAM** (Binary Alignment/Map)
    - **용도**: 시퀀싱 데이터가 레퍼런스 유전체에 정렬된 결과를 저장하는 바이너리 형식입니다.
    - **내용**: 읽기 및 정렬 정보, 품질, 염기서열 정보 등을 포함하며, 변이 분석을 위한 주요 자료입니다.
- **VCF** (Variant Call Format)
    - **용도**: GVCF와 유사하지만, 변이만 포함하며, 주로 변이 결과를 저장하는 데 사용됩니다.
    - **내용**: 변이 위치, 참/변이 염기, 유전자 정보 등을 포함합니다.
- **BAM index (.bai)**
    - **용도**: BAM 파일의 색인 파일로, BAM 파일의 빠른 접근을 가능하게 합니다.
    - **내용**: BAM 파일의 각 위치에 대한 인덱스를 포함하여, 특정 위치로 빠르게 접근할 수 있습니다.
- **CRAM**
    - **용도**: BAM 파일의 압축 형식으로, 공간을 절약하면서도 유사한 정보를 제공합니다.
    - **내용**: BAM 파일과 비슷하지만 압축된 형식으로 저장됩니다.
- **OMICS**
    - **용도**: 다양한 ‘omics’ 데이터 (예: 유전체, 전사체, 단백질체 등)에 대한 정보를 포함하는 포괄적인 형식입니다.
    - **내용**: 일반적으로 여러 가지 오믹스 데이터를 통합하여 분석하는 데 사용됩니다.
- **BED** (Browser Extensible Data)
    - **용도**: 유전체의 특정 영역에 대한 정보를 저장하는 형식으로, 주로 유전자 또는 유전자 영역에 대한 정보를 포함합니다.
    - **내용**: 유전자 영역, 각 영역의 시작/끝 위치 등을 포함합니다.
- **GFF/GTF** (General Feature Format / Gene Transfer Format)
    - **용도**: 유전자와 그 특성(예: 전사체, 엑손, 인트론 등)에 대한 구조적 정보 저장에 사용됩니다.
    - **내용**: 유전자와 그 기능적 요소들에 대한 메타데이터를 포함합니다.
- **FASTA**
    - **용도**: 염기서열 데이터를 저장하는 기본 형식입니다. FASTQ와 비슷하지만 품질 점수가 포함되지 않습니다.
    - **내용**: DNA, RNA 또는 단백질의 염기서열이나 아미노산 서열을 포함합니다.
- **MAF** (Mutation Annotation Format)
    - **용도**: 변이 데이터, 특히 암 연구에서 흔히 사용되는 형식입니다.
    - **내용**: 변이의 위치, 변이 유형 및 해당 변이에 대한 추가 정보를 포함합니다.
- **WIG** (Wiggle Format)
    - **용도**: 주로 유전자 발현 수준이나 다른 연속적인 데이터를 저장하는 데 사용됩니다.
    - **내용**: 유전체의 특정 위치에서의 값(예: 발현 강도)을 포함합니다.

| **도메인** | **코드 (CHAR7)** | **값** |
| --- | --- | --- |
| GENOME_FILE_TYPE | C7 | FASTQ |
| GENOME_FILE_TYPE | C7 | GVCF |
| GENOME_FILE_TYPE | C7 | BAM |
| GENOME_FILE_TYPE | C7 | VCF |
| GENOME_FILE_TYPE | C7 | CRAM |
| GENOME_FILE_TYPE | C7 | OMICS |
| GENOME_FILE_TYPE | C7 | BED |
| GENOME_FILE_TYPE | C7 | GFF/GTF |
| GENOME_FILE_TYPE | C7 | FASTA |
| GENOME_FILE_TYPE | C7 | MAF |
| GENOME_FILE_TYPE | C7 | WIG |