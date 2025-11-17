import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

st.title("도형의 닮음 체험하기")

# 탭 선택
tab1, tab2 = st.tabs(["📐 삼각형 버전", "▭ 사각형 버전"])

# ==================== 삼각형 버전 ====================
with tab1:
    st.markdown("""
    ### 1. 크기만 바꿔보며 닮음을 느껴보자 ✨  
    왼쪽 삼각형을 기준으로, 오른쪽 삼각형은 **k배 확대/축소**한 도형이에요.  
    슬라이더를 움직여 보면서,  
    > *모양은 그대로인데 크기만 변한다*  
    는 느낌을 학생들이 직접 보게 해 주세요!
    """)

    # 🔹 1) 닮음비(배율) 선택
    k_tri = st.slider("확대/축소 배율 k (삼각형)", 0.5, 3.0, 1.5, 0.1, key="tri_slider")
    
    # 🔹 1-1) 각 B와 C 조정 슬라이더
    col1, col2 = st.columns(2)
    with col1:
        angle_B_deg = st.slider("꼭짓점 B의 각도 조정 (도)", 30, 120, 60, 5, key="tri_angle_B_slider")
    with col2:
        angle_C_deg = st.slider("꼭짓점 C의 각도 조정 (도)", 30, 120, 60, 5, key="tri_angle_C_slider")
    
    angle_B_rad = np.radians(angle_B_deg)
    angle_C_rad = np.radians(angle_C_deg)

    # 🔹 2) 기준 삼각형 좌표 (각도 조정 포함)
    # A를 원점에, B를 x축 위에 배치
    base_tri = np.array([
        [0, 0],    # A
        [2, 0],    # B
        [2 - 2 * np.cos(angle_B_rad), 2 * np.sin(angle_B_rad)] # C (각 B에 따라 결정)
    ])

    # 🔹 3) 닮은 삼각형 좌표
    offset_tri = np.array([3.5, 0])
    scaled_tri = base_tri * k_tri + offset_tri

    def plot_triangles(base, scaled, k):
        fig, ax = plt.subplots(figsize=(10, 6))
        
        base_closed = np.vstack([base, base[0]])
        scaled_closed = np.vstack([scaled, scaled[0]])

        ax.plot(base_closed[:, 0], base_closed[:, 1], marker="o", linewidth=2, label="원래 삼각형", markersize=8)
        ax.plot(scaled_closed[:, 0], scaled_closed[:, 1], marker="o", linewidth=2, label=f"{k}배 삼각형", markersize=8)

        labels = ["A", "B", "C"]
        for i, (x, y) in enumerate(base):
            ax.text(x - 0.15, y - 0.25, labels[i], fontsize=11, fontweight='bold')
        for i, (x, y) in enumerate(scaled):
            ax.text(x - 0.15, y - 0.25, labels[i] + "'", fontsize=11, fontweight='bold')

        # 각도 계산 및 표시 함수
        def add_angle_arc(ax, p1, vertex, p2, radius=0.3, color='blue', label_offset=0.15):
            """세 점으로 이루어진 각을 호로 표시"""
            v1 = p1 - vertex
            v2 = p2 - vertex
            angle1 = np.arctan2(v1[1], v1[0])
            angle2 = np.arctan2(v2[1], v2[0])
            
            # 각도 계산
            angle_diff = np.degrees(angle2 - angle1)
            if angle_diff < 0:
                angle_diff += 360
            
            # 호 그리기
            angles = np.linspace(angle1, angle2, 50)
            arc_x = vertex[0] + radius * np.cos(angles)
            arc_y = vertex[1] + radius * np.sin(angles)
            ax.plot(arc_x, arc_y, color=color, linewidth=1.5, alpha=0.7)
            
            # 각도 텍스트 표시
            mid_angle = (angle1 + angle2) / 2
            text_x = vertex[0] + (radius + label_offset) * np.cos(mid_angle)
            text_y = vertex[1] + (radius + label_offset) * np.sin(mid_angle)
            ax.text(text_x, text_y, f'{angle_diff:.0f}°', fontsize=9, ha='center', color=color, fontweight='bold')
            
            return angle_diff
        
        # 원래 삼각형의 각도 표시
        add_angle_arc(ax, base[1], base[0], base[2], color='blue', label_offset=0.2)
        add_angle_arc(ax, base[2], base[1], base[0], color='blue', label_offset=0.2)
        add_angle_arc(ax, base[0], base[2], base[1], color='blue', label_offset=0.2)
        
        # 확대된 삼각형의 각도 표시
        add_angle_arc(ax, scaled[1], scaled[0], scaled[2], color='red', label_offset=0.2)
        add_angle_arc(ax, scaled[2], scaled[1], scaled[0], color='red', label_offset=0.2)
        add_angle_arc(ax, scaled[0], scaled[2], scaled[1], color='red', label_offset=0.2)

        ax.set_aspect("equal", "box")
        # 그래프페이퍼(모눈종이) 스타일 설정: 전체 범위는 넓게 잡아 모든 도형 표시
        xmin, xmax, ymin, ymax = -2, 14, -2, 10
        ax.set_xlim(xmin, xmax)
        ax.set_ylim(ymin, ymax)
        # 주 눈금 (1칸)과 보조 눈금 (0.5칸)을 설정해 모눈종이처럼 보이게 함
        ax.set_xticks(np.arange(xmin, xmax + 1, 1))
        ax.set_yticks(np.arange(ymin, ymax + 1, 1))
        ax.set_xticks(np.arange(xmin, xmax + 0.5, 0.5), minor=True)
        ax.set_yticks(np.arange(ymin, ymax + 0.5, 0.5), minor=True)
        # 보조눈금(연한 선)과 주눈금(좀 더 진한 선)을 각각 그림
        ax.grid(which='minor', color='#e9eef6', linewidth=0.6)
        ax.grid(which='major', color='#cbd6e9', linewidth=1.0)
        ax.set_facecolor('#fbfcff')
        ax.legend(loc="upper right", fontsize=11)
        ax.set_xlabel("X", fontsize=11)
        ax.set_ylabel("Y", fontsize=11)
        return fig

    fig_tri = plot_triangles(base_tri, scaled_tri, k_tri)
    st.pyplot(fig_tri)

    # 🔹 4) 변의 길이와 비
    def side_lengths(tri):
        return [
            np.linalg.norm(tri[0] - tri[1]),
            np.linalg.norm(tri[1] - tri[2]),
            np.linalg.norm(tri[2] - tri[0]),
        ]
    
    def calculate_angles(tri):
        """삼각형의 세 내각을 계산"""
        angles = []
        for i in range(3):
            p1 = tri[(i - 1) % 3]
            vertex = tri[i]
            p2 = tri[(i + 1) % 3]
            
            v1 = p1 - vertex
            v2 = p2 - vertex
            
            cos_angle = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
            cos_angle = np.clip(cos_angle, -1, 1)
            angle_rad = np.arccos(cos_angle)
            angle_deg = np.degrees(angle_rad)
            angles.append(angle_deg)
        
        return angles

    base_len_tri = side_lengths(base_tri)
    scaled_len_tri = side_lengths(scaled_tri)
    ratio_tri = [scaled_len_tri[i] / base_len_tri[i] for i in range(3)]
    
    base_angles_tri = calculate_angles(base_tri)
    scaled_angles_tri = calculate_angles(scaled_tri)

    df_tri = pd.DataFrame({
        "변": ["AB - A'B'", "BC - B'C'", "CA - C'A'"],
        "원래 삼각형 길이": np.round(base_len_tri, 2),
        f"{k_tri}배 삼각형 길이": np.round(scaled_len_tri, 2),
        "길이의 비 (오른쪽 / 왼쪽)": np.round(ratio_tri, 2)
    })
    
    df_angles_tri = pd.DataFrame({
        "꼭짓점": ["A", "B", "C"],
        "원래 삼각형 각도": np.round(base_angles_tri, 1),
        f"{k_tri}배 삼각형 각도": np.round(scaled_angles_tri, 1)
    })

    st.markdown("### 2. 각 변의 길이와 비를 확인해 보자 📏")
    st.dataframe(df_tri, use_container_width=True)
    
    st.markdown("### 3. 각의 크기를 확인해 보자 ∠")
    st.dataframe(df_angles_tri, use_container_width=True)

    st.markdown(f"""
    지금 배율 **k = {k_tri}** 이고,  
    각 변의 길이 비도 거의 **모두 {k_tri}에 가깝게** 나오고 있어요.
    그리고 **모든 대응각의 크기가 같다**는 것도 확인할 수 있어요!

    > ✅ 세 변의 길이 비가 모두 같고, 대응각이 모두 같다 → 두 삼각형은 **닮음**이다!  
    이걸 눈으로 직접 확인시키면서,  
    "**닮음은 길이의 비가 일정하고, 각의 크기가 같은 도형**"이라는 정의로 자연스럽게 연결하면 좋아요.
    
    각도를 슬라이더로 조정해서 삼각형의 모양을 바꾼 후 배율을 조정해보세요! 
    비율은 달라져도 각도는 같아야 닮음이에요! 🎯
    """)

# ==================== 사각형 버전 ====================
with tab2:
    st.markdown("""
    ### 1. 크기만 바꿔보며 닮음을 느껴보자 ✨  
    왼쪽 사각형을 기준으로, 오른쪽 사각형은 **k배 확대/축소**한 도형이에요.  
    슬라이더를 움직여 보면서,  
    > *모양은 그대로인데 크기만 변한다*  
    는 느낌을 학생들이 직접 보게 해 주세요!
    """)

    # 🔹 1) 닮음비(배율) 선택
    k_rect = st.slider("확대/축소 배율 k (사각형)", 0.5, 3.0, 1.5, 0.1, key="rect_slider")

    # 🔹 1-1) 두 각(C와 D 각) 조정 슬라이더
    col1, col2 = st.columns(2)
    with col1:
        angle_C_deg = st.slider("꼭짓점 C의 각도 조정 (도)", 60, 120, 90, 5, key="rect_angle_C_slider")
    with col2:
        angle_D_deg = st.slider("꼭짓점 D의 각도 조정 (도)", 60, 120, 90, 5, key="rect_angle_D_slider")

    # 🔹 2) 기준 사각형 좌표 (각도 조정 포함)
    angle_C_rad = np.radians(angle_C_deg)
    angle_D_rad = np.radians(angle_D_deg)
    
    base_rect = np.array([
        [0, 0],                              # A (원점)
        [2.5, 0],                            # B (오른쪽)
        [2.5 + 1.5 * np.cos(angle_C_rad), 1.5 * np.sin(angle_C_rad)],    # C (각 C에 따라 조정)
        [1.5 * np.cos(angle_D_rad), 1.5 * np.sin(angle_D_rad)]           # D (각 D에 따라 조정)
    ])
    
    # 각도를 사용하여 D 위치 조정
    angle_D_rad = np.radians(angle_D_deg)
    D_x = 1.25 * np.cos(np.pi - angle_D_rad / 2)
    D_y = 1.25 * np.sin(np.pi - angle_D_rad / 2)
    
    base_rect[3] = [D_x, D_y]

    # 🔹 3) 닮은 사각형 좌표
    offset_rect = np.array([5, 0])
    scaled_rect = base_rect * k_rect + offset_rect

    def plot_rectangles(base, scaled, k):
        fig, ax = plt.subplots(figsize=(10, 6))
        
        base_closed = np.vstack([base, base[0]])
        scaled_closed = np.vstack([scaled, scaled[0]])

        ax.plot(base_closed[:, 0], base_closed[:, 1], marker="o", linewidth=2, label="원래 사각형", markersize=8)
        ax.plot(scaled_closed[:, 0], scaled_closed[:, 1], marker="o", linewidth=2, label=f"{k}배 사각형", markersize=8)

        labels = ["A", "B", "C", "D"]
        for i, (x, y) in enumerate(base):
            ax.text(x - 0.15, y - 0.25, labels[i], fontsize=11, fontweight='bold')
        for i, (x, y) in enumerate(scaled):
            ax.text(x - 0.15, y - 0.25, labels[i] + "'", fontsize=11, fontweight='bold')

        # 각도 표시 함수
        def add_angle_arc(ax, p1, vertex, p2, radius=0.3, color='blue', label_offset=0.15):
            """세 점으로 이루어진 각을 호로 표시"""
            v1 = p1 - vertex
            v2 = p2 - vertex
            angle1 = np.arctan2(v1[1], v1[0])
            angle2 = np.arctan2(v2[1], v2[0])
            
            # 각도 계산
            angle_diff = np.degrees(angle2 - angle1)
            if angle_diff < 0:
                angle_diff += 360
            
            # 호 그리기
            angles = np.linspace(angle1, angle2, 50)
            arc_x = vertex[0] + radius * np.cos(angles)
            arc_y = vertex[1] + radius * np.sin(angles)
            ax.plot(arc_x, arc_y, color=color, linewidth=1.5, alpha=0.7)
            
            # 각도 텍스트 표시
            mid_angle = (angle1 + angle2) / 2
            text_x = vertex[0] + (radius + label_offset) * np.cos(mid_angle)
            text_y = vertex[1] + (radius + label_offset) * np.sin(mid_angle)
            ax.text(text_x, text_y, f'{angle_diff:.0f}°', fontsize=9, ha='center', color=color, fontweight='bold')
            
            return angle_diff
        
        # 원래 사각형의 각도 표시
        for i in range(4):
            add_angle_arc(ax, base[(i-1)%4], base[i], base[(i+1)%4], color='blue', label_offset=0.2)
        
        # 확대된 사각형의 각도 표시
        for i in range(4):
            add_angle_arc(ax, scaled[(i-1)%4], scaled[i], scaled[(i+1)%4], color='red', label_offset=0.2)

        ax.set_aspect("equal", "box")
        # 그래프페이퍼(모눈종이) 스타일 설정: 동일한 전체 범위 사용
        xmin, xmax, ymin, ymax = -2, 14, -2, 10
        ax.set_xlim(xmin, xmax)
        ax.set_ylim(ymin, ymax)
        ax.set_xticks(np.arange(xmin, xmax + 1, 1))
        ax.set_yticks(np.arange(ymin, ymax + 1, 1))
        ax.set_xticks(np.arange(xmin, xmax + 0.5, 0.5), minor=True)
        ax.set_yticks(np.arange(ymin, ymax + 0.5, 0.5), minor=True)
        ax.grid(which='minor', color='#e9eef6', linewidth=0.6)
        ax.grid(which='major', color='#cbd6e9', linewidth=1.0)
        ax.set_facecolor('#fbfcff')
        ax.legend(loc="upper right", fontsize=11)
        ax.set_xlabel("X", fontsize=11)
        ax.set_ylabel("Y", fontsize=11)
        return fig

    fig_rect = plot_rectangles(base_rect, scaled_rect, k_rect)
    st.pyplot(fig_rect)

    # 🔹 4) 변의 길이와 비
    def side_lengths_rect(rect):
        return [
            np.linalg.norm(rect[0] - rect[1]),  # AB
            np.linalg.norm(rect[1] - rect[2]),  # BC
            np.linalg.norm(rect[2] - rect[3]),  # CD
            np.linalg.norm(rect[3] - rect[0]),  # DA
        ]
    
    def calculate_angles_quad(quad):
        """사각형의 네 내각을 계산"""
        angles = []
        for i in range(4):
            p1 = quad[(i - 1) % 4]
            vertex = quad[i]
            p2 = quad[(i + 1) % 4]
            
            v1 = p1 - vertex
            v2 = p2 - vertex
            
            cos_angle = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
            cos_angle = np.clip(cos_angle, -1, 1)
            angle_rad = np.arccos(cos_angle)
            angle_deg = np.degrees(angle_rad)
            angles.append(angle_deg)
        
        return angles

    base_len_rect = side_lengths_rect(base_rect)
    scaled_len_rect = side_lengths_rect(scaled_rect)
    ratio_rect = [scaled_len_rect[i] / base_len_rect[i] for i in range(4)]
    
    base_angles_rect = calculate_angles_quad(base_rect)
    scaled_angles_rect = calculate_angles_quad(scaled_rect)

    df_rect = pd.DataFrame({
        "변": ["AB - A'B'", "BC - B'C'", "CD - C'D'", "DA - D'A'"],
        "원래 사각형 길이": np.round(base_len_rect, 2),
        f"{k_rect}배 사각형 길이": np.round(scaled_len_rect, 2),
        "길이의 비 (오른쪽 / 왼쪽)": np.round(ratio_rect, 2)
    })
    
    df_angles_rect = pd.DataFrame({
        "꼭짓점": ["A", "B", "C", "D"],
        "원래 사각형 각도": np.round(base_angles_rect, 1),
        f"{k_rect}배 사각형 각도": np.round(scaled_angles_rect, 1)
    })

    st.markdown("### 2. 각 변의 길이와 비를 확인해 보자 📏")
    st.dataframe(df_rect, use_container_width=True)
    
    st.markdown("### 3. 각의 크기를 확인해 보자 ∠")
    st.dataframe(df_angles_rect, use_container_width=True)

    st.markdown(f"""
    지금 배율 **k = {k_rect}** 이고,  
    각 변의 길이 비도 거의 **모두 {k_rect}에 가깝게** 나오고 있어요.
    그리고 **모든 대응각의 크기가 같다**는 것도 확인할 수 있어요!

    > ✅ 네 변의 길이 비가 모두 같고, 대응각이 모두 같다 → 두 사각형은 **닮음**이다!  
    이걸 눈으로 직접 확인시키면서,  
    "**닮음은 길이의 비가 일정하고, 각의 크기가 같은 도형**"이라는 정의로 자연스럽게 연결하면 좋아요.
    
    각도를 슬라이더로 조정해서 사각형의 모양을 바꾼 후 배율을 조정해보세요! 
    비율은 달라져도 각도는 같아야 닮음이에요! 🎯
    """)
