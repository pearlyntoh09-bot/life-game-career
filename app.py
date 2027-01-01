import streamlit as st

st.set_page_config(page_title="LIFE GAME | Career & Money", page_icon="🎮", layout="wide")

CAREERS = ["MNC", "SME / Startup", "Self-employed"]
YEARS = {
    2028: {
        "stage1_title": "Singapore's economy starts on solid footing",
        "stage1": "Businesses are expanding and graduate hiring remains active. Large employers are opening structured entry-level roles, while smaller firms are looking for people who can take on broader responsibilities.",
        "prompt1": "Would you prioritise structure, breadth of experience or independence?",
        "stage2_title": "A strong start does not look the same for everyone",
        "stage2": "Large organisations offer more predictable pay and clearer progression. Smaller businesses offer wider exposure but fewer resources. Independent professionals must build trust, find customers and establish a steady pipeline from scratch.",
        "outcome": {"MNC": 12, "SME / Startup": 10, "Self-employed": 4},
    },
    2029: {
        "stage1_title": "A new global health crisis disrupts daily life",
        "stage1": "International travel slows, supply chains are disrupted and consumer behaviour changes quickly. Businesses begin reviewing costs and adapting their operations.",
        "prompt1": "Which types of work or businesses do you think might be more resilient?",
        "stage2_title": "The disruption creates winners and losers",
        "stage2": "Large corporations have resources to absorb the shock. Smaller businesses face tighter margins and weaker demand. Some independent professionals adapt quickly, finding new customer needs and opportunities in the changing market.",
        "outcome": {"MNC": 12, "SME / Startup": 4, "Self-employed": 16},
    },
    2030: {
        "stage1_title": "AI adoption accelerates across industries",
        "stage1": "Businesses are adopting AI tools to automate routine tasks, improve productivity and reduce operating costs. Employees are being encouraged to learn new tools and rethink how they work.",
        "prompt1": "Which career path might benefit most from this change?",
        "stage2_title": "Companies begin reshaping their workforce",
        "stage2": "Large corporations review headcount and compensation as roles change. Smaller firms use AI to operate more efficiently and compete with larger players. Independent professionals gain access to cheaper tools, but competition increases as more people enter the market.",
        "outcome": {"MNC": 10, "SME / Startup": 12, "Self-employed": 10},
    },
    2031: {
        "stage1_title": "A second wave of restructuring begins",
        "stage1": "After years of automation and cost reviews, major corporations announce further workforce restructuring. Some departments are consolidated and roles are made redundant.",
        "prompt1": "If your role disappeared, would you seek another employer in the same industry or change direction?",
        "stage2_title": "Your position is made redundant",
        "stage2": "Your MNC employer confirms that your role has been eliminated. You must leave your current employer. You may pay the switching cost to join another MNC, move to an SME / Startup, or become self-employed. Participants already outside MNC continue in their chosen career.",
        "outcome": {"MNC": 0, "SME / Startup": 2, "Self-employed": 6},
    },
    2032: {
        "stage1_title": "The economy begins adjusting to a new normal",
        "stage1": "Businesses that adapted to technological change are beginning to see productivity gains. Demand is recovering, and new opportunities are emerging across several sectors.",
        "prompt1": "Where might the next wave of growth come from?",
        "stage2_title": "Lean and adaptable businesses begin to benefit",
        "stage2": "Large corporations resume hiring and improve compensation for valuable skills. Smaller businesses benefit from leaner operations and renewed demand. Independent professionals with established customer relationships enjoy steadier income.",
        "outcome": {"MNC": 14, "SME / Startup": 16, "Self-employed": 12},
    },
}

def init_game():
    st.session_state.update({
        "started": False,
        "career": None,
        "year_index": 0,
        "stage": "setup",
        "fp": 0,
        "history": [],
        "year_start_career": None,
        "switched_this_year": False,
        "switch_cost": 0,
        "stage1_choice": None,
    })

if "started" not in st.session_state:
    init_game()

st.title("🎮 LIFE GAME")
st.subheader("Your career. Your choices. Your future.")
st.caption("A five-year simulation of work, money and decisions under uncertainty | 2028 to 2032")

with st.sidebar:
    st.header("Game dashboard")
    st.metric("Financial Points", f"{st.session_state.fp} FP")
    st.caption(f"Equivalent to ${st.session_state.fp * 2000:,.0f}")
    if st.session_state.started:
        st.metric("Current career", st.session_state.career)
        st.metric("Year", min(2028 + st.session_state.year_index, 2032))
    st.divider()
    st.markdown("**Game rules**")
    st.write("1 FP = $2,000")
    st.write("Annual living expenses assumed: $24,000")
    st.write("Stage 1 switch: 3 FP")
    st.write("Stage 2 switch: 6 FP")
    st.write("Maximum one voluntary switch per year.")
    if st.button("Restart game", use_container_width=True):
        init_game()
        st.rerun()

if not st.session_state.started:
    st.info("Every year, you decide before you know the outcome.")
    st.markdown("### Choose your starting career")
    st.write("Would you begin with the structure of a large organisation, the breadth of a smaller business, or the independence of working for yourself?")
    chosen = st.radio("Your 2028 career", CAREERS, horizontal=True)
    if st.button("Start the game", type="primary", use_container_width=True):
        st.session_state.started = True
        st.session_state.career = chosen
        st.session_state.stage = "stage1"
        st.session_state.year_start_career = chosen
        st.rerun()
    st.stop()

year = 2028 + st.session_state.year_index
data = YEARS[year]

st.progress((st.session_state.year_index + ({"stage1": 0.15, "stage2": 0.45, "outcome": 0.8}.get(st.session_state.stage, 0))) / 5)
st.markdown(f"## {year}  |  {st.session_state.stage.replace('stage1', 'STAGE 1: EARLY SIGNAL').replace('stage2', 'STAGE 2: FULL STORY').replace('outcome', 'ANNUAL OUTCOME').upper()}")
st.caption(f"Your current career: **{st.session_state.career}**")

if st.session_state.stage == "stage1":
    st.markdown(f"### {data['stage1_title']}")
    st.markdown("#### THE NEWS")
    st.write(data["stage1"])
    st.info(data["prompt1"])
    st.markdown("### Your decision")
    if st.session_state.switched_this_year:
        st.success("You have already used your one switch this year. You must stay with your current career for now.")
    else:
        new_career = st.selectbox("Keep your career, or switch now for 3 FP:", ["Stay with current career"] + [c for c in CAREERS if c != st.session_state.career], key=f"s1_{year}")
        if st.button("Confirm Stage 1 decision", type="primary"):
            if new_career != "Stay with current career":
                st.session_state.career = new_career
                st.session_state.fp -= 3
                st.session_state.switch_cost += 3
                st.session_state.switched_this_year = True
                st.session_state.stage1_choice = f"Switched to {new_career} at Stage 1, cost 3 FP"
            else:
                st.session_state.stage1_choice = "Stayed in current career at Stage 1"
            st.session_state.stage = "stage2"
            st.rerun()
    if st.session_state.switched_this_year and st.button("Continue to Stage 2", type="primary"):
        st.session_state.stage = "stage2"
        st.rerun()

elif st.session_state.stage == "stage2":
    st.markdown(f"### {data['stage2_title']}")
    st.markdown("#### THE NEWS")
    st.write(data["stage2"])
    st.markdown("### Your decision")
    forced_2031 = year == 2031 and st.session_state.year_start_career == "MNC" and not st.session_state.switched_this_year and st.session_state.career == "MNC"
    if forced_2031:
        st.warning("Your MNC role has been made redundant. You must choose a new career or join another MNC. The Stage 2 transition cost is 6 FP.")
        options = [c for c in CAREERS if c != "MNC"] + ["MNC (another employer)"]
        target = st.radio("Choose your next career", options)
        if st.button("Confirm mandatory transition", type="primary"):
            st.session_state.career = "MNC" if target == "MNC (another employer)" else target
            st.session_state.fp -= 6
            st.session_state.switch_cost += 6
            st.session_state.switched_this_year = True
            st.session_state.stage = "outcome"
            st.rerun()
    elif st.session_state.switched_this_year:
        st.success("You have already switched this year. No further switch is available.")
        if st.button("Reveal annual outcome", type="primary"):
            st.session_state.stage = "outcome"
            st.rerun()
    else:
        st.write("You may switch now for 6 FP, or stay with your current path.")
        target = st.selectbox("Your decision", ["Stay with current career"] + [c for c in CAREERS if c != st.session_state.career], key=f"s2_{year}")
        if st.button("Confirm Stage 2 decision", type="primary"):
            if target != "Stay with current career":
                st.session_state.career = target
                st.session_state.fp -= 6
                st.session_state.switch_cost += 6
                st.session_state.switched_this_year = True
                st.session_state.stage1_choice = (st.session_state.stage1_choice or "") + f"; switched to {target} at Stage 2, cost 6 FP"
            st.session_state.stage = "outcome"
            st.rerun()

elif st.session_state.stage == "outcome":
    starting_career = st.session_state.year_start_career
    earned = data["outcome"][starting_career]
    st.markdown("### Career FP revealed")
    cols = st.columns(3)
    for col, career in zip(cols, CAREERS):
        with col:
            st.metric(career, f"+{data['outcome'][career]} FP")
    st.divider()
    st.write(f"Your career at the **start of {year}** was **{starting_career}**.")
    st.write(f"FP earned this year: **+{earned} FP**")
    st.write(f"Switching costs this year: **-{st.session_state.switch_cost} FP**")
    st.session_state.fp += earned
    net = earned - st.session_state.switch_cost
    st.success(f"Your net change for {year}: {net:+d} FP")
    st.metric("Updated total", f"{st.session_state.fp} FP", f"${st.session_state.fp * 2000:,.0f}")
    if not st.session_state.history or st.session_state.history[-1]["year"] != year:
        st.session_state.history.append({
            "year": year,
            "starting_career": starting_career,
            "ending_career": st.session_state.career,
            "earned": earned,
            "switch_cost": st.session_state.switch_cost,
            "net": net,
            "total": st.session_state.fp,
        })
    if year < 2032:
        if st.button("Continue to next year", type="primary", use_container_width=True):
            st.session_state.year_index += 1
            st.session_state.year_start_career = st.session_state.career
            st.session_state.switched_this_year = False
            st.session_state.switch_cost = 0
            st.session_state.stage1_choice = None
            st.session_state.stage = "stage1"
            st.rerun()
    else:
        st.balloons()
        st.markdown("## 🏁 Your five-year journey is complete!")
        st.metric("Final Financial Points", f"{st.session_state.fp} FP")
        st.metric("Illustrative value", f"${st.session_state.fp * 2000:,.0f}")
        st.write(f"Your final career: **{st.session_state.career}**")
        st.markdown("### Your journey")
        st.dataframe(st.session_state.history, use_container_width=True, hide_index=True)
        st.caption("This is a simulation. FP values and living expense assumptions follow the supplied presentation.")
        if st.button("Play again", type="primary"):
            init_game()
            st.rerun()

if st.session_state.history and st.session_state.stage != "outcome":
    with st.expander("View completed years"):
        st.dataframe(st.session_state.history, use_container_width=True, hide_index=True)
