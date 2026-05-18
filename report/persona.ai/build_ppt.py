import html
import zipfile
from pathlib import Path
from datetime import datetime, timezone


OUT_DIR = Path(__file__).resolve().parent
OUT = OUT_DIR / "PersonaAI_Technical_DD_Report.pptx"
OUTLINE = OUT_DIR / "PersonaAI_Technical_DD_Report_outline.md"
IMG_DIR = OUT_DIR / "assets" / "official_images"

EMU = 914400
SLIDE_W = 12192000
SLIDE_H = 6858000


def esc(s):
    return html.escape(str(s), quote=True)


def emu(inch):
    return int(inch * EMU)


COLORS = {
    "bg": "F7F8FA",
    "ink": "172033",
    "muted": "5F6B7A",
    "blue": "245B8F",
    "teal": "1D7F75",
    "orange": "B86B1E",
    "red": "A83F39",
    "green": "3F7D4D",
    "line": "D8DEE8",
    "white": "FFFFFF",
    "soft_blue": "EAF1F8",
    "soft_teal": "E8F4F2",
    "soft_orange": "F7EFE5",
    "soft_red": "F7E9E8",
}


slides = [
    {
        "title": "Persona AI 기술 실사 사전 보고",
        "subtitle": "산업용 휴머노이드 기술 수준, Physical AI 리스크, 실사 질문 정리",
        "kind": "title",
        "footer": "내부 보고용 | 2026-05-17 | 공개자료 및 사용자 제공 자료 기반",
    },
    {
        "title": "Executive Summary",
        "bullets": [
            "Persona AI는 조선·에너지·건설 등 중공업 현장용 휴머노이드를 지향하는 초기 스타트업",
            "NASA/JSC, IHMC 계열의 하드웨어·보행·전신제어·손/도구사용 인력 풀은 강한 긍정 신호",
            "HD Hyundai 용접 MOU, ABS 검사/데이터 표준 협력은 산업 vertical 관점에서 의미 있음",
            "다만 공개자료 기준 상용 현장 KPI, 용접 NDT pass rate, autonomy ratio, MTBF는 확인되지 않음",
            "권고: 대규모 투자보다 milestone-gated PoC로 접근하고, AI 학습 구조와 공정 KPI를 집중 확인",
        ],
        "callout": "핵심 판단: 하드웨어·제어 신뢰도는 높게 보되, Physical AI와 산업 공정 품질은 실사에서 숫자로 검증해야 함",
    },
    {
        "title": "보고서의 판단 프레임",
        "cards": [
            ("확인된 사실", "회사 위치, 창업자, 투자, HD Hyundai/ABS MOU, 공식 로드맵"),
            ("합리적 추론", "채용·팀 구성, Gen-1 batch 표현, simulation/teleop/MLOps 조직 신호"),
            ("검증 필요", "실제 작업 KPI, AI architecture, 데이터 규모, failure log, safety case"),
        ],
        "callout": "채용 공고와 LinkedIn 관찰은 제품 성능 증거가 아니라 개발 방향을 보여주는 간접 근거로 취급",
    },
    {
        "title": "회사 개요 및 최근 동향",
        "image": "nasa_valkyrie_r5.jpg",
        "caption": "Official NASA image: Valkyrie/R5 humanoid heritage context",
        "bullets": [
            "설립: 2024년, Houston 본사 및 Pensacola 오피스",
            "포지션: skilled industrial work를 위한 rugged humanoid labor platform",
            "투자: 2025년 $27M pre-seed 발표",
            "파트너십: HD Hyundai 조선소 용접 휴머노이드, ABS 검사/인증 데이터 표준 협력",
            "로드맵: 2026년 말 prototype/pre-production, 2027년 field testing/deployment 목표",
            "주의: 공식 사이트는 제품이 아직 commercial availability 전이며 개발 목표임을 명시",
        ],
    },
    {
        "title": "창업자·핵심 인력: 강한 로봇 heritage",
        "image": "nasa_t2_robonaut2_technologies.jpg",
        "caption": "Official NASA Technology Transfer image: Robonaut 2 technologies",
        "cards": [
            ("Nicolaus Radford", "NASA Valkyrie, Nauticus/Aquanaut 등 극한환경 로봇 경험"),
            ("Jerry Pratt", "IHMC locomotion, humanoid balance, whole-body control 계열 핵심 인력"),
            ("Jide Akinyode", "운영/사업화 축의 공동창업자"),
            ("Team signal", "hand, locomotion, manipulation, controls, manufacturing, teleoperation, MLOps 역할 확인"),
        ],
        "callout": "투자 가점은 분명하지만, 연구 플랫폼 경험이 곧 저비용·고가동률 제품을 의미하지는 않음",
    },
    {
        "title": "하드웨어 최신 동향: Gen-1 batch 관찰 포인트",
        "bullets": [
            "사용자 제공 LinkedIn URL: Nicolaus Radford의 Gen-1 robot batch 포스트",
            "사용자 제공 YouTube URL: kmD-JbJV40o. 로컬 요약문 기준 제목은 'Persona AI: What’s Different in Their Waist Design'",
            "YouTube 분석문은 timestamp가 있으나 원문 transcript가 아니므로 low~medium 보조 근거로 표기",
            "'Gen-1 robot batch' 표현은 단일 lab prototype을 넘어 여러 대 반복 제작 단계일 가능성을 시사",
            "영상 분석문은 double bearing joint, 독특한 waist axis, 단순화된 arm DOF, Gen 2 hand teaser를 언급",
            "확인 필요: 실제 수량, 동일 설계 반복성, integration completeness, 테스트 시간, failure rate, Gen 1/Gen 2 구분",
        ],
        "callout": "하드웨어 설계 방향성 근거로는 유용하나 field-ready·용접 품질·autonomy 성능 증거는 아님",
    },
    {
        "title": "채용·팀 구성으로 추론되는 개발 우선순위",
        "table": [
            ("공개 신호", "추론", "근거 등급"),
            ("Teleoperation Lead/Intern", "데이터 수집, remote supervision, fallback 운용", "Medium"),
            ("Simulation Engineer", "Isaac/Omniverse/OpenUSD 기반 digital twin·CI", "Medium"),
            ("MLOps / ML", "BC/RL/world models/VLA, 모델 모니터링 가능성", "Medium"),
            ("Manufacturing/Procurement", "prototype에서 early productization으로 이동 중", "Medium"),
            ("Softgoods/Industrial Design", "외피, 현장성, 사용성, 정비성 개선 신호", "Medium"),
        ],
        "callout": "조직 신호는 개발 방향 추론에는 유용하지만, 성능 KPI로 해석하면 안 됨",
    },
    {
        "title": "하드웨어·제어 기술 평가",
        "image": "nasa_robonaut_tools.jpg",
        "caption": "Official NASA image: Robonaut tool-use context",
        "cards": [
            ("보행/전신제어", "동적 묘기보다 현장에서는 안정 이동, 자세 유지, 반력 대응이 핵심"),
            ("손/도구사용", "torch, grinder, sensor payload를 다루는 grasp/tactile/force control이 차별점 후보"),
            ("Gen 1 design signal", "double bearing joint, waist rigidity, simplified arm DOF는 산업 현장 강성 우선 설계로 해석"),
            ("Industrial hardening", "열, 스패터, EMI, 분진, 충격, 낙상, 정비성 요구가 매우 큼"),
            ("제품화 리스크", "MTBF, 긴 shift, spare parts, field service, unit economics는 별도 검증 필요"),
        ],
    },
    {
        "title": "Physical AI 관점: 공개된 스택과 빈칸",
        "table": [
            ("Layer", "공개 신호", "확인해야 할 빈칸"),
            ("Perception", "LiDAR/camera/depth/IMU fusion", "weld seam, defect, smoke/arc robustness"),
            ("Manipulation", "force/motion, visual/tactile servoing", "tool reaction, vibration, contact benchmark"),
            ("Learning", "BC/RL/world models/VLA 키워드", "data scale, action representation, policy update"),
            ("Simulation", "Isaac Sim, Omniverse, OpenUSD", "sim-to-real gap, hardware deployment gate"),
            ("Operations", "MLOps, model monitoring", "field failure loop, rollback, safety case"),
        ],
    },
    {
        "title": "추론 가능한 학습 구조",
        "flow": [
            ("Teleoperation", "시연·실패 데이터"),
            ("Digital Twin", "현장·공정 시뮬레이션"),
            ("BC/RL/VLA", "skill policy 학습"),
            ("Behavior Coordination", "작업 sequence 실행"),
            ("Field Monitoring", "failure log·모델 개선"),
        ],
        "callout": "이 구조는 채용/팀 구성상 그럴듯한 추론일 뿐, 실제 architecture와 데이터 규모는 미공개",
    },
    {
        "title": "왜 산업 작업은 물류보다 어렵나",
        "cards": [
            ("작업 길이", "용접·그라인딩은 긴 sequence와 이전/이후 상태 의존성이 큼"),
            ("인지 난이도", "seam 위치, 결함, 체결 정도, 표면 상태 등 고정밀 perception 필요"),
            ("공정 노이즈", "arc glare, smoke, spatter, vibration, dust, EMI 등 센서/제어를 흔드는 요소"),
            ("품질 기준", "겉보기 성공이 아니라 NDT, WPS/PQR, rework rate 같은 공정 KPI가 최종 기준"),
        ],
    },
    {
        "title": "Use Case Readiness",
        "table": [
            ("Use case", "공개 성숙도", "판단"),
            ("조선소 용접", "C", "HD Hyundai MOU. 2026 prototype, 2027 field test 목표"),
            ("파이프/6G 용접", "D", "개발 목표는 구체적이나 공개 KPI 없음"),
            ("검사/remote survey", "C", "ABS와 데이터 품질·remote survey 표준 협력"),
            ("그라인딩/표면처리", "D~E", "간접 언급 수준. demo/KPI 미확인"),
            ("제조/물류/건설", "D", "목표 시장이나 경쟁사 대비 공개 실적 부족"),
        ],
        "callout": "A=상용 현장 반복 KPI, B=파일럿, C=MOU/공동개발, D=목표/채용, E=근거 부족",
    },
    {
        "title": "용접·그라인딩: 실사에서 숫자로 볼 KPI",
        "table": [
            ("공정", "핵심 KPI", "왜 중요한가"),
            ("용접", "NDT/X-ray pass rate, rework rate", "bead 외관보다 품질 보증이 중요"),
            ("용접", "arc-on time, seam tracking error", "실제 작업 지속성과 인지/제어 정확도"),
            ("용접", "torch angle, travel speed, WPS compliance", "공정 조건 준수 여부"),
            ("그라인딩", "force tracking error, surface roughness", "접촉력과 표면 품질이 핵심"),
            ("그라인딩", "removal rate, tool wear, dust/spark ingress", "생산성과 ruggedization 판단"),
        ],
    },
    {
        "title": "경쟁사 대비 포지셔닝",
        "table": [
            ("회사", "공개 강점", "Persona 대비 시사점"),
            ("Figure AI", "BMW 현장 KPI, 제조 deployment narrative", "AI/현장 KPI 공개가 상대적으로 강함"),
            ("Agility Robotics", "GXO 물류 상용 운전 KPI", "물류 deployment evidence 강함"),
            ("Apptronik", "Mercedes/Jabil/Google DeepMind 협력", "파트너·자금·AI 협력 강함"),
            ("Boston Dynamics", "하드웨어 동역학 최고 수준", "상용 노동 플랫폼은 별도 검증 중"),
            ("Persona AI", "조선·용접·에너지 vertical depth", "AI architecture·현장 KPI 공개는 아직 약함"),
        ],
    },
    {
        "title": "실사 핵심 질문",
        "bullets": [
            "Gen-1 batch의 생산 수량, 동일 설계 반복성, 테스트 항목, failure log는?",
            "YouTube/LinkedIn 공개 영상의 각 장면은 실제 robot hardware, CAD/render, simulation, teleop, autonomous 중 무엇인가?",
            "Gen 1 waist/arm/hand 설계가 제품 전략인지 빠른 prototype tradeoff인지?",
            "현재 hardware가 실제 수행 가능한 작업과 render/simulation/teleop/autonomy를 구분할 수 있는가?",
            "teleoperation 데이터가 BC/RL/VLA 학습에 실제 사용되는가? 데이터 규모와 labeling 방식은?",
            "simulation에서 통과한 behavior가 hardware deployment gate로 쓰이는가?",
            "용접은 어느 공법/자세/소재에서 arc-on 테스트를 했고 NDT 결과가 있는가?",
            "RaaS 단가, uptime SLA, field service, data/IP rights는 어떻게 설계되어 있는가?",
        ],
    },
    {
        "title": "Milestone-Gated PoC 권고",
        "flow": [
            ("Gate 1", "Internal benchmark 공개"),
            ("Gate 2", "Use case 1개 고정"),
            ("Gate 3", "성공 KPI 합의"),
            ("Gate 4", "데이터/IP 권리"),
            ("Gate 5", "현장 economics"),
        ],
        "callout": "1차 PoC는 용접 전체 자동화보다 inspection/data collection 또는 제한된 welding subtask가 현실적",
    },
    {
        "title": "권고 결론",
        "bullets": [
            "방문/기술 협력 가치는 높음: 하드웨어·제어·산업 vertical 지식은 배울 포인트가 큼",
            "단, AI 학습 구조와 현장 공정 KPI는 공개 근거가 부족하므로 실사 최우선 확인 필요",
            "보고서 톤은 '유망하나 검증 전'으로 유지: 팀 신뢰도와 제품 성숙도를 분리",
            "투자/본계약은 NDT pass rate, autonomy ratio, intervention rate, MTBF, unit economics 확인 후 강화",
        ],
    },
    {
        "title": "Appendix: 로봇 제어 기초",
        "cards": [
            ("Whole-body control", "발·팔·몸통·momentum을 동시에 배분해 균형과 작업 자세를 유지"),
            ("Force/torque control", "도구 반력, 접촉력, 사람 주변 안전을 다루는 핵심 제어"),
            ("Series elastic actuation", "순응성과 힘 제어에 유리하지만 bandwidth·열·내구성 검증 필요"),
            ("Dynamic agility", "화려한 동작보다 산업 현장에서는 안정 이동·정지·tracking이 더 중요"),
        ],
    },
    {
        "title": "Appendix: Physical AI 용어",
        "cards": [
            ("Teleoperation", "사람이 원격 조작해 데이터 수집·fallback 운용에 활용"),
            ("Behavior cloning", "시연 데이터를 모방해 skill policy 학습"),
            ("Reinforcement learning", "시뮬레이션/환경 보상으로 정책 개선"),
            ("VLA / pi0류", "vision-language-action 형태로 perception과 action을 연결"),
            ("Action chunking", "짧은 동작 묶음을 예측해 연속 제어 안정성·효율을 높이는 접근"),
            ("Sim-to-real", "시뮬레이션에서 학습/검증한 동작을 실제 로봇으로 이전"),
        ],
    },
    {
        "title": "출처 및 근거 등급",
        "bullets": [
            "High: Persona 공식 사이트, PRNewswire, ABS/BusinessWire, 공식 파트너 발표",
            "Medium: Ashby 채용 공고, 공식 팀 페이지, 사용자 제공 PPT 분석 자료",
            "Medium: YouTube kmD-JbJV40o의 로컬 timestamp 분석문. 단, 원문 transcript가 아닌 2차 분석",
            "Low~Medium: LinkedIn/social observation, 공개 이미지/영상 기반 관찰",
            "Needs verification: POSCO/Under Armour/SSE 등 원문 미확보 claim, Gen-1 batch 세부 수량·성능",
            "원문과 해석 계층은 raw/persona-ai/sources 및 wiki/persona-ai에 분리 보관",
        ],
    },
]


def solid_fill(color):
    return f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill>'


def line(color="D8DEE8", width=12700):
    return f'<a:ln w="{width}"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill></a:ln>'


def shape_xml(shape_id, x, y, w, h, text="", font_size=18, color=None, fill=None, border=None, bold=False, radius=False, align="l"):
    color = color or COLORS["ink"]
    body = ""
    for idx, raw_line in enumerate(str(text).split("\n")):
        if raw_line == "":
            raw_line = " "
        body += (
            f'<a:p><a:pPr algn="{align}"/>'
            f'<a:r><a:rPr lang="ko-KR" sz="{font_size * 100}" dirty="0" b="{1 if bold else 0}">'
            f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill>'
            f'<a:latin typeface="Malgun Gothic"/><a:ea typeface="Malgun Gothic"/>'
            f'</a:rPr><a:t>{esc(raw_line)}</a:t></a:r></a:p>'
        )
    fill_xml = solid_fill(fill) if fill else '<a:noFill/>'
    line_xml = line(border) if border else '<a:ln><a:noFill/></a:ln>'
    prst = "roundRect" if radius else "rect"
    return f"""
      <p:sp>
        <p:nvSpPr><p:cNvPr id="{shape_id}" name="Shape {shape_id}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm><a:prstGeom prst="{prst}"><a:avLst/></a:prstGeom>{fill_xml}{line_xml}</p:spPr>
        <p:txBody><a:bodyPr wrap="square" lIns="137160" tIns="91440" rIns="137160" bIns="91440"><a:spAutoFit/></a:bodyPr><a:lstStyle/>{body}</p:txBody>
      </p:sp>
    """


def rect_xml(shape_id, x, y, w, h, fill, border=None, radius=False):
    line_xml = line(border) if border else '<a:ln><a:noFill/></a:ln>'
    prst = "roundRect" if radius else "rect"
    return f"""
      <p:sp>
        <p:nvSpPr><p:cNvPr id="{shape_id}" name="Rect {shape_id}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
        <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm><a:prstGeom prst="{prst}"><a:avLst/></a:prstGeom>{solid_fill(fill)}{line_xml}</p:spPr>
      </p:sp>
    """


def pic_xml(shape_id, x, y, w, h, rel_id, name="Source image"):
    return f"""
      <p:pic>
        <p:nvPicPr><p:cNvPr id="{shape_id}" name="{esc(name)}"/><p:cNvPicPr/><p:nvPr/></p:nvPicPr>
        <p:blipFill><a:blip r:embed="{rel_id}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>
        <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:ln><a:noFill/></a:ln></p:spPr>
      </p:pic>
    """


def bullet_text(bullets):
    return "\n".join([f"• {b}" for b in bullets])


def slide_xml(slide, idx, image_rel_id=None):
    parts = []
    sid = 2
    parts.append(rect_xml(sid, 0, 0, SLIDE_W, SLIDE_H, COLORS["bg"])); sid += 1
    parts.append(rect_xml(sid, 0, 0, emu(0.16), SLIDE_H, COLORS["blue"])); sid += 1

    if slide.get("kind") == "title":
        parts.append(shape_xml(sid, emu(0.65), emu(1.25), emu(10.8), emu(0.85), slide["title"], 34, COLORS["ink"], bold=True)); sid += 1
        parts.append(shape_xml(sid, emu(0.68), emu(2.12), emu(10.7), emu(0.72), slide["subtitle"], 18, COLORS["muted"])); sid += 1
        parts.append(rect_xml(sid, emu(0.68), emu(3.15), emu(2.1), emu(0.08), COLORS["teal"])); sid += 1
        parts.append(shape_xml(sid, emu(0.68), emu(5.95), emu(10.2), emu(0.35), slide["footer"], 9, COLORS["muted"])); sid += 1
    else:
        parts.append(shape_xml(sid, emu(0.5), emu(0.28), emu(11.5), emu(0.5), slide["title"], 23, COLORS["ink"], bold=True)); sid += 1
        parts.append(rect_xml(sid, emu(0.5), emu(0.86), emu(1.1), emu(0.045), COLORS["teal"])); sid += 1

        if "bullets" in slide:
            if image_rel_id:
                parts.append(shape_xml(sid, emu(0.65), emu(1.18), emu(6.6), emu(4.55), bullet_text(slide["bullets"]), 13, COLORS["ink"], fill=COLORS["white"], border=COLORS["line"], radius=True)); sid += 1
            else:
                parts.append(shape_xml(sid, emu(0.65), emu(1.18), emu(11.45), emu(4.55), bullet_text(slide["bullets"]), 15, COLORS["ink"], fill=COLORS["white"], border=COLORS["line"], radius=True)); sid += 1
        elif "cards" in slide:
            cards = slide["cards"]
            if image_rel_id:
                cols = 1
                rows = len(cards)
                start_x, start_y = 0.62, 1.12
                gap_x, gap_y = 0.0, 0.15
                card_w = 6.15
                card_h = min(1.02, (4.72 - (rows - 1) * gap_y) / rows)
            else:
                cols = 2 if len(cards) <= 4 else 3
                rows = (len(cards) + cols - 1) // cols
                start_x, start_y = 0.62, 1.2
                gap_x, gap_y = 0.22, 0.22
                card_w = (12.0 - start_x - (cols - 1) * gap_x) / cols
                card_h = 1.25 if rows >= 3 else 1.55
            for i, (head, body) in enumerate(cards):
                c = i % cols
                r = i // cols
                x = emu(start_x + c * (card_w + gap_x))
                y = emu(start_y + r * (card_h + gap_y))
                parts.append(rect_xml(sid, x, y, emu(card_w), emu(card_h), COLORS["white"], COLORS["line"], True)); sid += 1
                parts.append(shape_xml(sid, x + emu(0.05), y + emu(0.05), emu(card_w - 0.1), emu(0.35), head, 14, COLORS["blue"], bold=True)); sid += 1
                parts.append(shape_xml(sid, x + emu(0.05), y + emu(0.43), emu(card_w - 0.1), emu(card_h - 0.45), body, 11, COLORS["ink"])); sid += 1
        elif "table" in slide:
            rows = slide["table"]
            x0, y0, w0 = emu(0.58), emu(1.15), emu(11.65)
            row_h = emu(0.58 if len(rows) <= 6 else 0.48)
            col_fracs = [0.25, 0.55, 0.20] if len(rows[0]) == 3 else [0.28, 0.36, 0.36]
            y = y0
            for r, row in enumerate(rows):
                x = x0
                fill = COLORS["blue"] if r == 0 else (COLORS["white"] if r % 2 else COLORS["soft_blue"])
                tcolor = COLORS["white"] if r == 0 else COLORS["ink"]
                for ci, cell in enumerate(row):
                    cw = int(w0 * col_fracs[ci])
                    parts.append(rect_xml(sid, x, y, cw, row_h, fill, COLORS["line"], False)); sid += 1
                    parts.append(shape_xml(sid, x + emu(0.02), y + emu(0.03), cw - emu(0.04), row_h - emu(0.04), cell, 10 if r else 11, tcolor, bold=(r == 0))); sid += 1
                    x += cw
                y += row_h
        elif "flow" in slide:
            items = slide["flow"]
            x = 0.7
            y = 2.15
            box_w = 2.0
            for i, (head, body) in enumerate(items):
                bx = emu(x + i * 2.35)
                parts.append(rect_xml(sid, bx, emu(y), emu(box_w), emu(1.2), COLORS["white"], COLORS["line"], True)); sid += 1
                parts.append(shape_xml(sid, bx + emu(0.05), emu(y + 0.12), emu(box_w - 0.1), emu(0.33), head, 13, COLORS["blue"], bold=True, align="ctr")); sid += 1
                parts.append(shape_xml(sid, bx + emu(0.05), emu(y + 0.52), emu(box_w - 0.1), emu(0.55), body, 10, COLORS["ink"], align="ctr")); sid += 1
                if i < len(items) - 1:
                    parts.append(shape_xml(sid, emu(x + i * 2.35 + box_w + 0.05), emu(y + 0.35), emu(0.28), emu(0.3), "→", 18, COLORS["muted"], bold=True, align="ctr")); sid += 1

        if "callout" in slide:
            parts.append(shape_xml(sid, emu(0.65), emu(6.03), emu(11.3), emu(0.62), slide["callout"], 12, COLORS["ink"], fill=COLORS["soft_orange"], border="E2C49B", radius=True)); sid += 1
        else:
            parts.append(shape_xml(sid, emu(0.65), emu(6.3), emu(11.3), emu(0.25), f"{idx:02d} | Persona AI Technical DD", 8, COLORS["muted"])); sid += 1

        if image_rel_id:
            if "bullets" in slide:
                ix, iy, iw, ih = emu(7.55), emu(1.25), emu(4.15), emu(2.75)
            elif "table" in slide:
                ix, iy, iw, ih = emu(7.75), emu(4.55), emu(3.95), emu(1.65)
            else:
                ix, iy, iw, ih = emu(7.1), emu(1.25), emu(4.55), emu(2.8)
            parts.append(rect_xml(sid, ix - emu(0.03), iy - emu(0.03), iw + emu(0.06), ih + emu(0.06), COLORS["white"], COLORS["line"], False)); sid += 1
            parts.append(pic_xml(sid, ix, iy, iw, ih, image_rel_id, slide.get("image", "Source image"))); sid += 1
            if slide.get("caption"):
                parts.append(shape_xml(sid, ix, iy + ih + emu(0.08), iw, emu(0.33), slide["caption"], 7, COLORS["muted"])); sid += 1

    sp_tree = "\n".join(parts)
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
      {sp_tree}
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>"""


def static_files():
    slide_overrides = "\n".join([
        f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
        for i in range(1, len(slides) + 1)
    ])
    rels = "\n".join([
        f'<Relationship Id="rId{i+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>'
        for i in range(1, len(slides) + 1)
    ])
    sld_ids = "\n".join([
        f'<p:sldId id="{255+i}" r:id="rId{i+1}"/>'
        for i in range(1, len(slides) + 1)
    ])
    return {
        "[Content_Types].xml": f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Default Extension="jpg" ContentType="image/jpeg"/>
  <Default Extension="jpeg" ContentType="image/jpeg"/>
  <Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
  <Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
  <Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>
  <Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>
  <Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>
  <Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>
  {slide_overrides}
</Types>""",
        "_rels/.rels": """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>""",
        "docProps/app.xml": f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">
  <Application>Codex OpenXML Generator</Application><PresentationFormat>On-screen Show (16:9)</PresentationFormat><Slides>{len(slides)}</Slides>
</Properties>""",
        "docProps/core.xml": f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <dc:title>Persona AI Technical DD Report</dc:title><dc:creator>Codex</dc:creator><cp:lastModifiedBy>Codex</cp:lastModifiedBy>
  <dcterms:created xsi:type="dcterms:W3CDTF">{datetime.now(timezone.utc).isoformat()}</dcterms:created>
  <dcterms:modified xsi:type="dcterms:W3CDTF">{datetime.now(timezone.utc).isoformat()}</dcterms:modified>
</cp:coreProperties>""",
        "ppt/presentation.xml": f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>
  <p:sldIdLst>{sld_ids}</p:sldIdLst>
  <p:sldSz cx="{SLIDE_W}" cy="{SLIDE_H}" type="wide"/><p:notesSz cx="6858000" cy="9144000"/>
</p:presentation>""",
        "ppt/_rels/presentation.xml.rels": f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>
  {rels}
</Relationships>""",
        "ppt/slideMasters/slideMaster1.xml": """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>
  <p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>
  <p:txStyles><p:titleStyle/><p:bodyStyle/><p:otherStyle/></p:txStyles>
</p:sldMaster>""",
        "ppt/slideMasters/_rels/slideMaster1.xml.rels": """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>
</Relationships>""",
        "ppt/slideLayouts/slideLayout1.xml": """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank" preserve="1">
  <p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sldLayout>""",
        "ppt/slideLayouts/_rels/slideLayout1.xml.rels": """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>
</Relationships>""",
        "ppt/theme/theme1.xml": """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="Persona Theme">
  <a:themeElements>
    <a:clrScheme name="Persona"><a:dk1><a:srgbClr val="172033"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="245B8F"/></a:dk2><a:lt2><a:srgbClr val="F7F8FA"/></a:lt2><a:accent1><a:srgbClr val="245B8F"/></a:accent1><a:accent2><a:srgbClr val="1D7F75"/></a:accent2><a:accent3><a:srgbClr val="B86B1E"/></a:accent3><a:accent4><a:srgbClr val="A83F39"/></a:accent4><a:accent5><a:srgbClr val="3F7D4D"/></a:accent5><a:accent6><a:srgbClr val="5F6B7A"/></a:accent6><a:hlink><a:srgbClr val="245B8F"/></a:hlink><a:folHlink><a:srgbClr val="5F6B7A"/></a:folHlink></a:clrScheme>
    <a:fontScheme name="Malgun"><a:majorFont><a:latin typeface="Malgun Gothic"/><a:ea typeface="Malgun Gothic"/></a:majorFont><a:minorFont><a:latin typeface="Malgun Gothic"/><a:ea typeface="Malgun Gothic"/></a:minorFont></a:fontScheme>
    <a:fmtScheme name="Persona"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst><a:lnStyleLst><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst><a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst><a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst></a:fmtScheme>
  </a:themeElements>
</a:theme>""",
    }


def build():
    with zipfile.ZipFile(OUT, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for name, content in static_files().items():
            z.writestr(name, content)
        for i, slide in enumerate(slides, start=1):
            rels_extra = ""
            image_rel_id = None
            if slide.get("image"):
                src = IMG_DIR / slide["image"]
                if src.exists():
                    media_name = f"source_slide_{i}{src.suffix.lower()}"
                    z.write(src, f"ppt/media/{media_name}")
                    image_rel_id = "rId2"
                    rels_extra = f'\n  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/{media_name}"/>'
            z.writestr(f"ppt/slides/slide{i}.xml", slide_xml(slide, i, image_rel_id))
            z.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>{rels_extra}
</Relationships>""")

    lines = ["# PersonaAI_Technical_DD_Report Outline", ""]
    for i, slide in enumerate(slides, start=1):
        lines.append(f"## {i}. {slide['title']}")
        if "bullets" in slide:
            lines.extend([f"- {b}" for b in slide["bullets"]])
        elif "cards" in slide:
            lines.extend([f"- **{h}**: {b}" for h, b in slide["cards"]])
        elif "table" in slide:
            for row in slide["table"][1:]:
                lines.append("- " + " | ".join(row))
        if "callout" in slide:
            lines.append(f"- Callout: {slide['callout']}")
        lines.append("")
    OUTLINE.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    build()
    print(OUT)
