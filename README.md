# Job Application Tracker

취업 준비 중 지원 현황을 한눈에 관리하기 위해 직접 만든 데스크탑 애플리케이션입니다.
스프레드시트 대신 직접 만든 도구를 쓰고 싶어서 시작한 프로젝트로,
Flask 백엔드와 PyWebView를 결합해 별도 설치 없이 `.exe` 하나로 실행되도록 구성했습니다.

---

## 주요 기능

- 지원 내역 추가 / 수정 / 삭제
- 상태별 필터링 (Applied / Interview / Offer / Rejected)
- 상태별 통계 카드 (대시보드 상단)
- 메모 입력 (레퍼럴, 면접 내용, 마감일 등)
- SQLite 로컬 저장 — 인터넷 연결 불필요
- `.exe` 단일 파일 실행 (Python 미설치 환경에서도 동작)

---

## 기술 스택

| 역할 | 기술 |
|---|---|
| 백엔드 | Python, Flask |
| 데이터베이스 | SQLite |
| 데스크탑 래핑 | PyWebView |
| 프론트엔드 | HTML, CSS (Jinja2 템플릿) |
| 패키징 | PyInstaller |

---

## 프로젝트 구조

```
job-application-tracker/
├── app.py              # Flask 라우터 및 DB 로직
├── desktop.py          # PyWebView 진입점
├── static/
│   └── style.css
├── templates/
│   ├── base.html
│   ├── index.html      # 대시보드
│   ├── add.html
│   └── edit.html
├── database/
│   └── schema.sql
└── dist/
    └── JobApplicationTracker.exe
```

---

## 실행 방법

### 실행 파일 (.exe) 사용
`dist/JobApplicationTracker.exe`를 실행하면 됩니다. Python 설치 불필요.

> 최초 실행 시 같은 폴더에 `applications.db`가 자동 생성됩니다.

### 소스에서 직접 실행
```bash
pip install flask pywebview pyinstaller
python app.py
```

### .exe 재빌드
```bash
pyinstaller JobApplicationTracker.spec --noconfirm
```

---

## 설계 결정 및 배운 점

- **Flask + PyWebView 조합** — Electron처럼 무거운 런타임 없이 Python만으로 데스크탑 앱을 만들 수 있다는 걸 확인했습니다.
- **PyInstaller 패키징** — `sys._MEIPASS`를 통해 번들 내부 리소스(templates, static)를 런타임에 정확히 참조하는 경로 처리가 핵심이었습니다.
- **단일 파일 `.exe`** — 외부 의존성 없이 배포 가능한 형태로 만드는 경험을 했습니다.

---

## 개발 환경

- Python 3.13
- Windows 11
