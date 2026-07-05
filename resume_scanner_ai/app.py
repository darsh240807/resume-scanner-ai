import pandas as pd
import streamlit as st

from mcp_client import rank_resumes_via_mcp


st.set_page_config(
    page_title="Resume Scanner AI",
    page_icon="🧠",
    layout="wide"
)


st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at top left, rgba(99,102,241,0.30), transparent 34%),
        radial-gradient(circle at top right, rgba(6,182,212,0.22), transparent 30%),
        radial-gradient(circle at bottom left, rgba(236,72,153,0.10), transparent 28%),
        linear-gradient(135deg, #050816 0%, #08111f 48%, #0f172a 100%);
    color: #f8fafc;
}

.block-container {
    padding-top: 2rem;
    max-width: 1500px;
}

.hero-card {
    padding: 38px;
    border-radius: 32px;
    background:
        linear-gradient(135deg, rgba(15,23,42,0.96), rgba(30,41,59,0.82)),
        linear-gradient(135deg, rgba(99,102,241,0.16), rgba(6,182,212,0.10));
    border: 1px solid rgba(148,163,184,0.28);
    box-shadow: 0 28px 80px rgba(0,0,0,0.50);
    margin-bottom: 30px;
}

.platform-label {
    color: #38bdf8;
    font-size: 15px;
    font-weight: 900;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 10px;
}

.main-title {
    font-size: 58px;
    font-weight: 950;
    letter-spacing: -1.8px;
    margin-bottom: 8px;
}

.subtitle {
    font-size: 18px;
    color: #cbd5e1;
    line-height: 1.7;
    max-width: 1150px;
}

.source-card, .glass-card {
    padding: 24px;
    border-radius: 24px;
    background: rgba(15,23,42,0.86);
    border: 1px solid rgba(148,163,184,0.22);
    box-shadow: 0 18px 50px rgba(0,0,0,0.30);
    margin-bottom: 18px;
}

.section-heading {
    font-size: 27px;
    font-weight: 950;
    margin-top: 30px;
    margin-bottom: 16px;
}

.metric-card {
    padding: 24px;
    border-radius: 24px;
    background: rgba(15,23,42,0.92);
    border: 1px solid rgba(148,163,184,0.22);
    text-align: center;
    box-shadow: 0 16px 42px rgba(0,0,0,0.28);
}

.metric-number {
    font-size: 38px;
    font-weight: 950;
}

.metric-label {
    color: #94a3b8;
    font-size: 14px;
    margin-top: 5px;
}

.top-card {
    padding: 30px;
    border-radius: 28px;
    background:
        linear-gradient(135deg, rgba(250,204,21,0.13), rgba(99,102,241,0.14)),
        rgba(15,23,42,0.94);
    border: 1px solid rgba(250,204,21,0.28);
    box-shadow: 0 22px 60px rgba(0,0,0,0.36);
    margin-bottom: 24px;
}

.candidate-header {
    padding: 26px;
    border-radius: 26px;
    background: rgba(15,23,42,0.92);
    border: 1px solid rgba(148,163,184,0.24);
    box-shadow: 0 16px 46px rgba(0,0,0,0.30);
    margin-bottom: 16px;
}

.badge {
    display: inline-block;
    padding: 8px 16px;
    border-radius: 999px;
    font-weight: 900;
    font-size: 13px;
}

.strong {
    background: rgba(34,197,94,0.16);
    color: #86efac;
    border: 1px solid rgba(34,197,94,0.38);
}

.moderate {
    background: rgba(234,179,8,0.16);
    color: #fde68a;
    border: 1px solid rgba(234,179,8,0.38);
}

.weak {
    background: rgba(239,68,68,0.16);
    color: #fca5a5;
    border: 1px solid rgba(239,68,68,0.38);
}

.chip {
    display: inline-block;
    padding: 8px 13px;
    border-radius: 999px;
    margin: 5px 6px 5px 0px;
    font-size: 13px;
    font-weight: 800;
}

.match-chip {
    background: rgba(34,197,94,0.14);
    color: #86efac;
    border: 1px solid rgba(34,197,94,0.32);
}

.missing-chip {
    background: rgba(239,68,68,0.14);
    color: #fca5a5;
    border: 1px solid rgba(239,68,68,0.32);
}

.small-muted {
    color: #94a3b8;
    font-size: 14px;
}

.big-score {
    font-size: 56px;
    font-weight: 950;
    line-height: 1;
}

.star-text {
    color: #facc15;
    font-size: 26px;
    letter-spacing: 2px;
}

.compare-winner {
    padding: 24px;
    border-radius: 24px;
    background: linear-gradient(135deg, rgba(34,197,94,0.14), rgba(6,182,212,0.12));
    border: 1px solid rgba(34,197,94,0.30);
    margin-bottom: 20px;
}

div.stButton > button {
    width: 100%;
    height: 54px;
    border-radius: 18px;
    border: none;
    font-weight: 950;
    background: linear-gradient(135deg, #6366f1, #06b6d4);
    color: white;
    box-shadow: 0 14px 34px rgba(6,182,212,0.24);
}

div.stDownloadButton > button {
    border-radius: 15px;
    height: 46px;
    font-weight: 850;
}

input {
    border-radius: 14px !important;
}
</style>
""", unsafe_allow_html=True)


def badge_html(recommendation):
    rec = recommendation.lower()
    if rec == "strong":
        return '<span class="badge strong">Strong Match</span>'
    if rec == "moderate":
        return '<span class="badge moderate">Moderate Match</span>'
    return '<span class="badge weak">Weak Match</span>'


def chips_html(skills, chip_class):
    if not skills:
        return '<span class="small-muted">None</span>'
    return " ".join(
        f'<span class="chip {chip_class}">{skill}</span>'
        for skill in skills
    )


def stars(score):
    filled = round(score / 20)
    filled = max(1, min(5, filled))
    return "★" * filled + "☆" * (5 - filled)


def professional_explanation(candidate):
    recommendation = candidate.get("recommendation", "Weak")
    score = candidate.get("score", 0)
    matched = candidate.get("matched_skills", [])
    missing = candidate.get("missing_skills", [])

    matched_text = ", ".join(matched[:6]) if matched else "no major required skills"
    missing_text = ", ".join(missing[:6]) if missing else "no major missing skills"

    return (
        f"Overall Assessment: This candidate is a {recommendation} match with an overall score of {score}%. "
        f"The candidate shows alignment in {matched_text}. "
        f"Areas to verify or improve include {missing_text}. "
        f"Recommendation: {'Move forward to technical screening.' if recommendation in ['Strong', 'Moderate'] else 'Keep as backup unless the role requirements are flexible.'}"
    )


def winner_reason(candidate_a, candidate_b):
    if candidate_a["score"] > candidate_b["score"]:
        winner = candidate_a
        loser = candidate_b
    elif candidate_b["score"] > candidate_a["score"]:
        winner = candidate_b
        loser = candidate_a
    else:
        return "Tie", "Both candidates have the same overall score. Review missing skills and semantic score before deciding."

    reason = (
        f"{winner.get('candidate_name')} is stronger because their final score is "
        f"{winner.get('score')}% compared to {loser.get('score')}%. "
        f"They also have a skill match of {winner.get('keyword_score')}% and semantic match of {winner.get('semantic_score')}%."
    )

    return winner.get("candidate_name"), reason


st.markdown("""
<div class="hero-card">
    <div class="platform-label">InfoBeans AI/ML Internship Project</div>
    <div class="main-title">🧠 Resume Scanner AI</div>
    <div class="subtitle">
        A recruiter-focused MCP-powered hiring assistant that fetches resumes through the MCP layer,
        parses CVs and JDs, ranks candidates using hybrid semantic matching, explains fit, exports shortlists,
        and compares candidates side-by-side.
    </div>
</div>
""", unsafe_allow_html=True)


st.markdown('<div class="section-heading">📂 Candidate Source</div>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="source-card">', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        resume_folder = st.text_input(
            "Resume Folder Path",
            value="data/resumes",
            help="Folder containing candidate resumes. Example: data/resumes"
        )

    with col2:
        jd_path = st.text_input(
            "Job Description File Path",
            value="data/jds/sample_jd.txt",
            help="Path to the JD file. Example: data/jds/sample_jd.txt"
        )

    st.markdown(
        '<p class="small-muted">Current source: Local folder through MCP. Next extension: Google Drive folder through a Drive MCP tool.</p>',
        unsafe_allow_html=True
    )

    st.markdown('</div>', unsafe_allow_html=True)


analyze_clicked = st.button("🚀 Analyze Candidates via MCP")


if "results" not in st.session_state:
    st.session_state.results = None


if analyze_clicked:

    if not resume_folder.strip():
        st.error("Please enter a resume folder path.")
        st.stop()

    if not jd_path.strip():
        st.error("Please enter a JD file path.")
        st.stop()

    with st.spinner("MCP is fetching resumes, parsing files, calculating semantic scores, and ranking candidates..."):
        results = rank_resumes_via_mcp(
            resume_folder.strip(),
            jd_path.strip()
        )

    if not results:
        st.warning("No resumes found or no candidates could be processed.")
        st.stop()

    results.sort(key=lambda x: x["score"], reverse=True)
    st.session_state.results = results


results = st.session_state.results


if results:

    dashboard_tab, compare_tab = st.tabs(["📊 Dashboard", "⚔️ Compare Candidates"])

    with dashboard_tab:

        strong_count = len([r for r in results if r["recommendation"] == "Strong"])
        moderate_count = len([r for r in results if r["recommendation"] == "Moderate"])
        weak_count = len([r for r in results if r["recommendation"] == "Weak"])
        best_score = results[0]["score"]
        top_candidate = results[0]

        st.markdown('<div class="section-heading">🏆 Top Candidate</div>', unsafe_allow_html=True)

        st.markdown(f"""
        <div class="top-card">
            <div style="display:flex; justify-content:space-between; gap:20px; align-items:flex-start;">
                <div>
                    <div style="font-size:18px; color:#facc15; font-weight:950;">BEST MATCH</div>
                    <div style="font-size:36px; font-weight:950;">{top_candidate.get("candidate_name", "Unknown Candidate")}</div>
                    <div class="small-muted">{top_candidate.get("email", "")} | {top_candidate.get("phone", "")} | {top_candidate.get("file_name", "")}</div>
                    <br>
                    {badge_html(top_candidate.get("recommendation", "Weak"))}
                </div>
                <div style="text-align:right;">
                    <div class="star-text">{stars(top_candidate.get("score", 0))}</div>
                    <div class="big-score">{top_candidate.get("score", 0)}%</div>
                    <div class="small-muted">AI Match Confidence</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="section-heading">📊 Screening Summary</div>', unsafe_allow_html=True)

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-number">{len(results)}</div>
                <div class="metric-label">Candidates Analyzed</div>
            </div>
            """, unsafe_allow_html=True)

        with c2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-number">{strong_count}</div>
                <div class="metric-label">Strong Matches</div>
            </div>
            """, unsafe_allow_html=True)

        with c3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-number">{moderate_count}</div>
                <div class="metric-label">Moderate Matches</div>
            </div>
            """, unsafe_allow_html=True)

        with c4:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-number">{best_score}%</div>
                <div class="metric-label">Top Candidate Score</div>
            </div>
            """, unsafe_allow_html=True)

        table = []

        for index, candidate in enumerate(results, start=1):
            table.append({
                "Rank": index,
                "Candidate": candidate.get("candidate_name", "Unknown"),
                "Email": candidate.get("email", ""),
                "Phone": candidate.get("phone", ""),
                "Score": candidate.get("score", 0),
                "Skill Match": candidate.get("keyword_score", 0),
                "Semantic Match": candidate.get("semantic_score", 0),
                "Recommendation": candidate.get("recommendation", ""),
                "File": candidate.get("file_name", "")
            })

        df = pd.DataFrame(table)

        st.markdown('<div class="section-heading">🏁 Candidate Leaderboard</div>', unsafe_allow_html=True)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        csv_data = df.to_csv(index=False)

        d1, d2 = st.columns([1, 1])

        with d1:
            st.download_button(
                label="⬇️ Download Full Ranking CSV",
                data=csv_data,
                file_name="candidate_ranking.csv",
                mime="text/csv"
            )

        with d2:
            shortlist_df = df[df["Recommendation"].isin(["Strong", "Moderate"])]
            shortlist_csv = shortlist_df.to_csv(index=False)

            st.download_button(
                label="⭐ Download Shortlist Only",
                data=shortlist_csv,
                file_name="candidate_shortlist.csv",
                mime="text/csv"
            )

        st.markdown('<div class="section-heading">🔎 Candidate Review</div>', unsafe_allow_html=True)

        for rank, candidate in enumerate(results, start=1):

            recommendation = candidate.get("recommendation", "Weak")
            score = candidate.get("score", 0)
            keyword_score = candidate.get("keyword_score", 0)
            semantic_score = candidate.get("semantic_score", 0)

            st.markdown(f"""
            <div class="candidate-header">
                <div style="display:flex; justify-content:space-between; gap:20px; align-items:flex-start;">
                    <div>
                        <div style="font-size:30px; font-weight:950;">
                            #{rank} {candidate.get("candidate_name", "Unknown Candidate")}
                        </div>
                        <div class="small-muted">
                            {candidate.get("email", "")} | {candidate.get("phone", "")} | {candidate.get("file_name", "")}
                        </div>
                    </div>
                    <div>
                        {badge_html(recommendation)}
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Final Score", f"{score}%")
            col2.metric("Skill Match", f"{keyword_score}%")
            col3.metric("Semantic Match", f"{semantic_score}%")
            col4.metric("Rating", stars(score))

            st.progress(score / 100)

            skill_left, skill_right = st.columns(2)

            with skill_left:
                st.markdown("#### ✅ Matched Skills")
                st.markdown(
                    chips_html(candidate.get("matched_skills", []), "match-chip"),
                    unsafe_allow_html=True
                )

            with skill_right:
                st.markdown("#### ⚠️ Missing Skills")
                st.markdown(
                    chips_html(candidate.get("missing_skills", []), "missing-chip"),
                    unsafe_allow_html=True
                )

            st.markdown("#### 🧾 Recruiter Explanation")
            st.info(professional_explanation(candidate))

            st.divider()

    with compare_tab:

        st.markdown('<div class="section-heading">⚔️ Candidate Comparison</div>', unsafe_allow_html=True)

        if len(results) < 2:
            st.warning("Add at least two resumes to compare candidates.")
        else:
            candidate_names = [
                f"{index + 1}. {candidate.get('candidate_name', 'Unknown')} ({candidate.get('score', 0)}%)"
                for index, candidate in enumerate(results)
            ]

            col_a, col_b = st.columns(2)

            with col_a:
                selected_a = st.selectbox(
                    "Candidate A",
                    candidate_names,
                    index=0
                )

            with col_b:
                selected_b = st.selectbox(
                    "Candidate B",
                    candidate_names,
                    index=1
                )

            index_a = candidate_names.index(selected_a)
            index_b = candidate_names.index(selected_b)

            candidate_a = results[index_a]
            candidate_b = results[index_b]

            winner, reason = winner_reason(candidate_a, candidate_b)

            st.markdown(f"""
            <div class="compare-winner">
                <div style="font-size:18px; color:#86efac; font-weight:950;">COMPARISON VERDICT</div>
                <div style="font-size:32px; font-weight:950;">Winner: {winner}</div>
                <div class="small-muted">{reason}</div>
            </div>
            """, unsafe_allow_html=True)

            a_col, b_col = st.columns(2)

            with a_col:
                st.markdown(f"### {candidate_a.get('candidate_name')}")
                st.metric("Final Score", f"{candidate_a.get('score')}%")
                st.metric("Skill Match", f"{candidate_a.get('keyword_score')}%")
                st.metric("Semantic Match", f"{candidate_a.get('semantic_score')}%")
                st.markdown(badge_html(candidate_a.get("recommendation", "Weak")), unsafe_allow_html=True)
                st.markdown("#### ✅ Matched Skills")
                st.markdown(chips_html(candidate_a.get("matched_skills", []), "match-chip"), unsafe_allow_html=True)
                st.markdown("#### ⚠️ Missing Skills")
                st.markdown(chips_html(candidate_a.get("missing_skills", []), "missing-chip"), unsafe_allow_html=True)

            with b_col:
                st.markdown(f"### {candidate_b.get('candidate_name')}")
                st.metric("Final Score", f"{candidate_b.get('score')}%")
                st.metric("Skill Match", f"{candidate_b.get('keyword_score')}%")
                st.metric("Semantic Match", f"{candidate_b.get('semantic_score')}%")
                st.markdown(badge_html(candidate_b.get("recommendation", "Weak")), unsafe_allow_html=True)
                st.markdown("#### ✅ Matched Skills")
                st.markdown(chips_html(candidate_b.get("matched_skills", []), "match-chip"), unsafe_allow_html=True)
                st.markdown("#### ⚠️ Missing Skills")
                st.markdown(chips_html(candidate_b.get("missing_skills", []), "missing-chip"), unsafe_allow_html=True)

else:
    st.info("Enter the resume folder path and JD file path, then click Analyze Candidates via MCP.")