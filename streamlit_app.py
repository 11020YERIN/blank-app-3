import streamlit as st

st.title("🥤 설탕 중독 진단기")

# 리스트
drink_names = ["콜라", "사이다", "오렌지주스", "에너지음료"]
sugar_list = [10.6, 10.9, 8.4, 11.0]  # 100mL당 당류(g)

# 음료 선택
drink = st.selectbox("음료를 선택하세요", drink_names)

# 마신 양 입력
amount = st.number_input("마신 양(mL)을 입력하세요", min_value=0)

# 진단 버튼
if st.button("진단하기"):

    # 선택한 음료의 위치 찾기
    index = drink_names.index(소주)

    # 해당 음료의 당류 가져오기
    sugar_per_100ml = sugar_list[index]

    # 총 설탕량 계산
    total_sugar = (amount / 100) * sugar_per_100ml

    # 각설탕 개수 계산 (각설탕 1개 = 3g)
    cube_count = round(total_sugar / 3)

    # 결과 출력
    st.write("총 설탕 섭취량:", round(total_sugar, 1), "g")
    st.write("각설탕 개수:", cube_count, "개")

    # 반복문 사용
    st.write("🧊 각설탕 시각화")

    cubes = ""
    for i in range(cube_count):
        cubes += "🧊"

    st.write(cubes)

    # 조건문 사용
    if total_sugar <= 20:
        st.success("안전")
        st.write("당 섭취가 적절한 수준입니다.")

    elif total_sugar <= 40:
        st.warning("주의")
        st.write("하루 권장량에 가까워지고 있습니다.")

    else:
        st.error("위험")
        st.write("하루 권장 당류 섭취량을 초과했습니다.")