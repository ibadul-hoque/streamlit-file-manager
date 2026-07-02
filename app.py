"""
Terminal File Manager — a Streamlit UI for basic file CRUD operations.

Run locally with:
    streamlit run file_manager_app.py
"""

import streamlit as st
from pathlib import Path
from datetime import datetime

# ─────────────────────────────────────────────────────────────────
# Page config
# ─────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="filemgr — terminal file manager",
    page_icon="📁",
    layout="wide",
    initial_sidebar_state="expanded",
)

# All operations are sandboxed to this folder so the app is safe to
# demo publicly — it never touches files outside of it.
WORKSPACE = Path("file_workspace")
WORKSPACE.mkdir(exist_ok=True)

# ─────────────────────────────────────────────────────────────────
# Styling — terminal / IDE inspired dark theme
# ─────────────────────────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap');

    :root {
        --bg: #0d0f13;
        --panel: #14171d;
        --panel-2: #1a1e26;
        --border: #262b35;
        --text: #e7e9ee;
        --muted: #838a99;
        --accent: #7dd3c0;
        --accent-dim: #4d8a7c;
        --amber: #f2b134;
        --red: #ef6461;
    }

    html, body, [class*="css"]  {
        font-family: 'Inter', sans-serif;
        color: var(--text);
    }

    .stApp {
        background: var(--bg);
    }

    code, pre, .mono {
        font-family: 'JetBrains Mono', monospace !important;
    }

    /* Hide default streamlit chrome */
    #MainMenu, footer, header {visibility: hidden;}

    /* Terminal title bar */
    .term-bar {
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 10px 10px 0 0;
        padding: 10px 16px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .dot { width: 11px; height: 11px; border-radius: 50%; display: inline-block; }
    .dot-red { background: #ef6461; }
    .dot-amber { background: #f2b134; }
    .dot-green { background: #7dd3c0; }
    .term-title {
        margin-left: 10px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 13px;
        color: var(--muted);
    }

    .term-body {
        background: var(--panel);
        border: 1px solid var(--border);
        border-top: none;
        border-radius: 0 0 10px 10px;
        padding: 28px 32px 8px 32px;
        margin-bottom: 28px;
    }

    .hero-title {
        font-family: 'JetBrains Mono', monospace;
        font-weight: 700;
        font-size: 34px;
        letter-spacing: -0.5px;
        color: var(--text);
        margin-bottom: 2px;
    }
    .hero-title .prompt { color: var(--accent); }
    .hero-sub {
        color: var(--muted);
        font-size: 15px;
        margin-bottom: 18px;
    }

    /* Cards */
    .card {
        background: var(--panel-2);
        border: 1px solid var(--border);
        border-radius: 10px;
        padding: 20px 22px;
        margin-bottom: 14px;
    }
    .card-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 12px;
        color: var(--accent);
        text-transform: uppercase;
        letter-spacing: 1.5px;
        margin-bottom: 6px;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: var(--panel);
        border-right: 1px solid var(--border);
    }
    section[data-testid="stSidebar"] .block-container {
        padding-top: 24px;
    }

    /* Buttons */
    .stButton > button {
        background: var(--accent);
        color: #0d0f13;
        border: none;
        border-radius: 7px;
        font-family: 'JetBrains Mono', monospace;
        font-weight: 600;
        padding: 8px 18px;
        transition: all 0.15s ease;
    }
    .stButton > button:hover {
        background: #94ddce;
        color: #0d0f13;
        transform: translateY(-1px);
    }

    /* Inputs */
    .stTextInput input, .stTextArea textarea {
        background: var(--bg) !important;
        color: var(--text) !important;
        border: 1px solid var(--border) !important;
        border-radius: 7px !important;
        font-family: 'JetBrains Mono', monospace !important;
    }
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 1px var(--accent) !important;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background: var(--panel-2);
        border-radius: 8px;
        padding: 4px;
    }
    .stTabs [data-baseweb="tab"] {
        font-family: 'JetBrains Mono', monospace;
        font-size: 13px;
        border-radius: 6px;
        color: var(--muted);
    }
    .stTabs [aria-selected="true"] {
        background: var(--accent) !important;
        color: #0d0f13 !important;
    }

    /* Radio (used for update mode) */
    div[role="radiogroup"] label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 13px;
    }

    /* File list entries */
    .file-row {
        display: flex;
        justify-content: space-between;
        padding: 8px 10px;
        border-radius: 6px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 13px;
        color: var(--text);
        border-bottom: 1px solid var(--border);
    }
    .file-row:last-child { border-bottom: none; }
    .file-size { color: var(--muted); font-size: 12px; }

    .status-ok {
        border-left: 3px solid var(--accent);
        background: rgba(125, 211, 192, 0.08);
        padding: 10px 14px;
        border-radius: 6px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 13px;
        margin-top: 8px;
    }
    .status-err {
        border-left: 3px solid var(--red);
        background: rgba(239, 100, 97, 0.08);
        padding: 10px 14px;
        border-radius: 6px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 13px;
        margin-top: 8px;
    }
    .status-warn {
        border-left: 3px solid var(--amber);
        background: rgba(242, 177, 52, 0.08);
        padding: 10px 14px;
        border-radius: 6px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 13px;
        margin-top: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────────
def safe_path(name: str) -> Path:
    """Resolve a user-supplied filename inside the sandboxed workspace."""
    name = name.strip()
    p = (WORKSPACE / name).resolve()
    if WORKSPACE.resolve() not in p.parents and p != WORKSPACE.resolve():
        raise ValueError("File must stay inside the workspace folder.")
    return p


def human_size(num_bytes: int) -> str:
    for unit in ["B", "KB", "MB", "GB"]:
        if num_bytes < 1024:
            return f"{num_bytes:.0f} {unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f} TB"


def list_files():
    return sorted([f for f in WORKSPACE.iterdir() if f.is_file()])


# ─────────────────────────────────────────────────────────────────
# Sidebar — workspace file tree
# ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        '<div class="card-label">workspace</div>'
        f'<div class="mono" style="font-size:13px; color:#838a99; margin-bottom:14px;">./{WORKSPACE.name}/</div>',
        unsafe_allow_html=True,
    )

    files = list_files()
    if files:
        rows = ""
        for f in files:
            size = human_size(f.stat().st_size)
            rows += f'<div class="file-row"><span>📄 {f.name}</span><span class="file-size">{size}</span></div>'
        st.markdown(f'<div class="card">{rows}</div>', unsafe_allow_html=True)
    else:
        st.markdown(
            '<div class="card" style="color:#838a99; font-family:\'JetBrains Mono\',monospace; font-size:13px;">'
            "empty — create a file to get started</div>",
            unsafe_allow_html=True,
        )

    st.markdown(
        f'<div style="font-family:\'JetBrains Mono\',monospace; font-size:12px; color:#4d8a7c; margin-top:10px;">'
        f"{len(files)} file(s) · updated {datetime.now().strftime('%H:%M:%S')}</div>",
        unsafe_allow_html=True,
    )

# ─────────────────────────────────────────────────────────────────
# Header — terminal window chrome
# ─────────────────────────────────────────────────────────────────
st.markdown(
    """
    <div class="term-bar">
        <span class="dot dot-red"></span>
        <span class="dot dot-amber"></span>
        <span class="dot dot-green"></span>
        <span class="term-title">filemgr — zsh</span>
    </div>
    <div class="term-body">
        <div class="hero-title"><span class="prompt">$</span> file-manager --ui</div>
        <div class="hero-sub">create · read · update · delete — a simple file toolkit, wrapped in a proper interface.</div>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_create, tab_read, tab_update, tab_delete = st.tabs(
    ["📝  create", "📖  read", "✏️  update", "🗑️  delete"]
)

# ─────────────────────────────────────────────────────────────────
# CREATE
# ─────────────────────────────────────────────────────────────────
with tab_create:
    st.markdown('<div class="card-label">new file</div>', unsafe_allow_html=True)
    col1, col2 = st.columns([1, 2])
    with col1:
        name = st.text_input("filename", placeholder="notes.txt", key="create_name", label_visibility="collapsed")
    with col2:
        st.markdown(
            '<div style="font-family:\'JetBrains Mono\',monospace; font-size:12px; color:#838a99; padding-top:8px;">'
            "saved inside ./file_workspace/</div>",
            unsafe_allow_html=True,
        )
    content = st.text_area("content", placeholder="Start typing...", height=180, key="create_content", label_visibility="collapsed")

    if st.button("▶  create file", key="btn_create"):
        try:
            if not name:
                st.markdown('<div class="status-err">✗ enter a filename first</div>', unsafe_allow_html=True)
            else:
                path = safe_path(name)
                if path.exists():
                    st.markdown(f'<div class="status-warn">⚠ "{name}" already exists</div>', unsafe_allow_html=True)
                else:
                    path.write_text(content or "")
                    st.markdown(f'<div class="status-ok">✓ created "{name}" successfully</div>', unsafe_allow_html=True)
                    st.rerun()
        except Exception as err:
            st.markdown(f'<div class="status-err">✗ error: {err}</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────
# READ
# ─────────────────────────────────────────────────────────────────
with tab_read:
    st.markdown('<div class="card-label">open file</div>', unsafe_allow_html=True)
    files = list_files()
    if not files:
        st.markdown('<div class="status-warn">⚠ no files in the workspace yet</div>', unsafe_allow_html=True)
    else:
        choice = st.selectbox("choose a file", [f.name for f in files], label_visibility="collapsed")
        if st.button("▶  read file", key="btn_read"):
            try:
                path = safe_path(choice)
                text = path.read_text()
                st.markdown(f'<div class="status-ok">✓ loaded "{choice}"</div>', unsafe_allow_html=True)
                st.code(text if text else "(empty file)", language="text")
            except Exception as err:
                st.markdown(f'<div class="status-err">✗ error: {err}</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────
# UPDATE
# ─────────────────────────────────────────────────────────────────
with tab_update:
    st.markdown('<div class="card-label">modify file</div>', unsafe_allow_html=True)
    files = list_files()
    if not files:
        st.markdown('<div class="status-warn">⚠ no files in the workspace yet</div>', unsafe_allow_html=True)
    else:
        target = st.selectbox("choose a file", [f.name for f in files], key="update_choice", label_visibility="collapsed")
        mode = st.radio(
            "mode",
            ["rename", "append", "overwrite"],
            horizontal=True,
            label_visibility="collapsed",
        )

        if mode == "rename":
            new_name = st.text_input("new filename", placeholder="new_name.txt", key="rename_input")
            if st.button("▶  rename", key="btn_rename"):
                try:
                    old_path = safe_path(target)
                    new_path = safe_path(new_name)
                    if not new_name:
                        st.markdown('<div class="status-err">✗ enter a new filename</div>', unsafe_allow_html=True)
                    elif new_path.exists():
                        st.markdown('<div class="status-warn">⚠ that filename is already taken</div>', unsafe_allow_html=True)
                    else:
                        old_path.rename(new_path)
                        st.markdown(f'<div class="status-ok">✓ renamed to "{new_name}"</div>', unsafe_allow_html=True)
                        st.rerun()
                except Exception as err:
                    st.markdown(f'<div class="status-err">✗ error: {err}</div>', unsafe_allow_html=True)

        elif mode == "append":
            add_text = st.text_area("text to append", height=140, key="append_input")
            if st.button("▶  append", key="btn_append"):
                try:
                    path = safe_path(target)
                    with open(path, "a") as fs:
                        fs.write("\n" + add_text)
                    st.markdown(f'<div class="status-ok">✓ appended to "{target}"</div>', unsafe_allow_html=True)
                except Exception as err:
                    st.markdown(f'<div class="status-err">✗ error: {err}</div>', unsafe_allow_html=True)

        else:  # overwrite
            new_text = st.text_area("new content (replaces everything)", height=140, key="overwrite_input")
            if st.button("▶  overwrite", key="btn_overwrite"):
                try:
                    path = safe_path(target)
                    path.write_text(new_text)
                    st.markdown(f'<div class="status-ok">✓ overwrote "{target}"</div>', unsafe_allow_html=True)
                except Exception as err:
                    st.markdown(f'<div class="status-err">✗ error: {err}</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────
# DELETE
# ─────────────────────────────────────────────────────────────────
with tab_delete:
    st.markdown('<div class="card-label">remove file</div>', unsafe_allow_html=True)
    files = list_files()
    if not files:
        st.markdown('<div class="status-warn">⚠ no files in the workspace yet</div>', unsafe_allow_html=True)
    else:
        target = st.selectbox("choose a file", [f.name for f in files], key="delete_choice", label_visibility="collapsed")
        confirm = st.checkbox(f'confirm permanent deletion of "{target}"')
        if st.button("▶  delete file", key="btn_delete", disabled=not confirm):
            try:
                path = safe_path(target)
                path.unlink()
                st.markdown(f'<div class="status-ok">✓ deleted "{target}"</div>', unsafe_allow_html=True)
                st.rerun()
            except Exception as err:
                st.markdown(f'<div class="status-err">✗ error: {err}</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────
# Footer
# ─────────────────────────────────────────────────────────────────
st.markdown(
    '<div style="text-align:center; color:#4d8a7c; font-family:\'JetBrains Mono\',monospace; '
    'font-size:12px; margin-top:40px; padding-bottom:20px;">built with streamlit · python file I/O toolkit</div>',
    unsafe_allow_html=True,
)
