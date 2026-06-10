import streamlit as st
from pathlib import Path
import os
import time
from datetime import datetime

# ── Page config ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="File Manager",
    page_icon="🗂️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* Global */
[data-testid="stAppViewContainer"] { background: #f8f9fb; }
[data-testid="stSidebar"] { background: #ffffff; border-right: 1px solid #e8eaed; }

/* Header */
.fm-header {
    background: #ffffff;
    border-bottom: 1px solid #e8eaed;
    padding: 18px 24px 14px;
    margin: -1rem -1rem 1.5rem -1rem;
    display: flex;
    align-items: center;
    gap: 12px;
}
.fm-header h1 { font-size: 20px; font-weight: 600; margin: 0; color: #1a1a2e; }
.fm-header p  { font-size: 13px; color: #6b7280; margin: 0; }

/* Metric cards */
.metric-row { display: flex; gap: 12px; margin-bottom: 20px; }
.metric-card {
    flex: 1;
    background: #ffffff;
    border: 1px solid #e8eaed;
    border-radius: 10px;
    padding: 14px 18px;
}
.metric-card .label { font-size: 12px; color: #6b7280; font-weight: 500; text-transform: uppercase; letter-spacing: .5px; }
.metric-card .value { font-size: 26px; font-weight: 700; color: #1a1a2e; margin-top: 2px; }
.metric-card .sub   { font-size: 12px; color: #9ca3af; margin-top: 2px; }

/* File cards in sidebar */
.file-card {
    background: #f4f6f9;
    border: 1px solid #e8eaed;
    border-radius: 8px;
    padding: 10px 12px;
    margin-bottom: 6px;
    cursor: pointer;
    transition: background .15s;
}
.file-card:hover { background: #edf0f7; }
.file-card.selected { background: #eff6ff; border-color: #3b82f6; }
.file-card .fc-name { font-size: 13px; font-weight: 600; color: #1a1a2e; }
.file-card .fc-meta { font-size: 11px; color: #9ca3af; margin-top: 2px; }

/* Section titles */
.section-title {
    font-size: 13px;
    font-weight: 600;
    color: #374151;
    text-transform: uppercase;
    letter-spacing: .5px;
    margin-bottom: 10px;
    padding-bottom: 6px;
    border-bottom: 1px solid #e8eaed;
}

/* Content card */
.content-card {
    background: #ffffff;
    border: 1px solid #e8eaed;
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 16px;
}

/* File viewer */
.file-viewer {
    background: #1e1e2e;
    border-radius: 8px;
    padding: 16px 20px;
    font-family: 'Courier New', monospace;
    font-size: 13px;
    color: #cdd6f4;
    white-space: pre-wrap;
    word-break: break-word;
    min-height: 120px;
    max-height: 340px;
    overflow-y: auto;
    line-height: 1.6;
}

/* Status badges */
.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 600;
}
.badge-green  { background: #d1fae5; color: #065f46; }
.badge-blue   { background: #dbeafe; color: #1e40af; }
.badge-red    { background: #fee2e2; color: #991b1b; }
.badge-yellow { background: #fef9c3; color: #854d0e; }

/* Notification */
.notif {
    padding: 12px 16px;
    border-radius: 8px;
    font-size: 13px;
    font-weight: 500;
    margin-bottom: 12px;
}
.notif-success { background: #d1fae5; color: #065f46; border-left: 4px solid #10b981; }
.notif-error   { background: #fee2e2; color: #991b1b; border-left: 4px solid #ef4444; }
.notif-info    { background: #dbeafe; color: #1e40af; border-left: 4px solid #3b82f6; }

/* Streamlit tweaks */
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
    border-radius: 8px !important;
    border: 1px solid #d1d5db !important;
    font-size: 14px !important;
}
div[data-testid="stButton"] > button {
    border-radius: 8px !important;
    font-weight: 500 !important;
    font-size: 13px !important;
}
div[data-testid="stRadio"] label { font-size: 13px; }
div[data-testid="stSelectbox"] select { border-radius: 8px !important; }
</style>
""", unsafe_allow_html=True)

# ── Helpers ──────────────────────────────────────────────────────────────────
WORK_DIR = Path("fm_files")
WORK_DIR.mkdir(exist_ok=True)

def get_all_files():
    return sorted(WORK_DIR.glob("*"), key=lambda f: f.stat().st_mtime, reverse=True)

def fmt_size(b):
    if b < 1024: return f"{b} B"
    if b < 1024**2: return f"{b/1024:.1f} KB"
    return f"{b/1024**2:.1f} MB"

def fmt_time(ts):
    return datetime.fromtimestamp(ts).strftime("%d %b %Y, %H:%M")

def notif(msg, kind="success"):
    icons = {"success": "✅", "error": "❌", "info": "ℹ️"}
    st.markdown(f'<div class="notif notif-{kind}">{icons[kind]} {msg}</div>', unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
for k, v in {"selected": None, "tab": "create", "msg": None, "msg_kind": "success"}.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:16px 4px 8px;">
      <div style="font-size:22px; font-weight:700; color:#1a1a2e;">🗂️ File Manager</div>
      <div style="font-size:12px; color:#9ca3af; margin-top:2px;">CRUD Project — Python + Streamlit</div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # Navigation
    st.markdown('<div class="section-title">Navigation</div>', unsafe_allow_html=True)
    tabs = {
        "➕  Create File":  "create",
        "📖  Read File":    "read",
        "✏️  Update File":  "update",
        "🗑️  Delete File":  "delete",
    }
    for label, key in tabs.items():
        if st.button(label, use_container_width=True,
                     type="primary" if st.session_state.tab == key else "secondary"):
            st.session_state.tab = key
            st.session_state.msg = None
            st.rerun()

    st.divider()

    # File list
    files = get_all_files()
    st.markdown(f'<div class="section-title">All Files ({len(files)})</div>', unsafe_allow_html=True)

    if not files:
        st.caption("No files yet. Create one above.")
    else:
        for f in files:
            stat = f.stat()
            is_sel = st.session_state.selected == f.name
            css = "file-card selected" if is_sel else "file-card"
            st.markdown(f"""
            <div class="{css}">
              <div class="fc-name">📄 {f.name}</div>
              <div class="fc-meta">{fmt_size(stat.st_size)} · {fmt_time(stat.st_mtime)}</div>
            </div>""", unsafe_allow_html=True)
            if st.button(f"Open", key=f"open_{f.name}", use_container_width=True):
                st.session_state.selected = f.name
                st.session_state.tab = "read"
                st.session_state.msg = None
                st.rerun()

# ── Main content ──────────────────────────────────────────────────────────────
files = get_all_files()
total_size = sum(f.stat().st_size for f in files)

# Header
st.markdown("""
<div class="fm-header">
  <div>
    <h1>🗂️ File Manager</h1>
    <p>Create · Read · Update · Delete — your files, all in one place</p>
  </div>
</div>
""", unsafe_allow_html=True)

# Metrics
st.markdown(f"""
<div class="metric-row">
  <div class="metric-card">
    <div class="label">Total Files</div>
    <div class="value">{len(files)}</div>
    <div class="sub">in workspace</div>
  </div>
  <div class="metric-card">
    <div class="label">Total Size</div>
    <div class="value">{fmt_size(total_size)}</div>
    <div class="sub">all files combined</div>
  </div>
  <div class="metric-card">
    <div class="label">Active File</div>
    <div class="value" style="font-size:16px; padding-top:6px;">{st.session_state.selected or "—"}</div>
    <div class="sub">currently selected</div>
  </div>
</div>
""", unsafe_allow_html=True)

# Notification
if st.session_state.msg:
    notif(st.session_state.msg, st.session_state.msg_kind)
    st.session_state.msg = None

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab = st.session_state.tab

# ── CREATE ────────────────────────────────────────────────────────────────────
if tab == "create":
    st.markdown('<div class="section-title">➕ Create New File</div>', unsafe_allow_html=True)
    with st.container():
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        col1, col2 = st.columns([1, 2])
        with col1:
            fname = st.text_input("File name", placeholder="e.g. notes.txt", key="create_name")
            ext_help = st.caption("Tip: include an extension like .txt, .md, .csv")
        with col2:
            content = st.text_area("File content", height=180,
                                   placeholder="Write your file content here...", key="create_content")

        col_a, col_b = st.columns([1, 4])
        with col_a:
            if st.button("✅ Create File", type="primary", use_container_width=True):
                if not fname.strip():
                    st.session_state.msg = "Please enter a file name."
                    st.session_state.msg_kind = "error"
                else:
                    target = WORK_DIR / fname.strip()
                    if target.exists():
                        st.session_state.msg = f'"{fname}" already exists. Choose a different name.'
                        st.session_state.msg_kind = "error"
                    else:
                        target.write_text(content, encoding="utf-8")
                        st.session_state.selected = fname.strip()
                        st.session_state.msg = f'File "{fname}" created successfully!'
                        st.session_state.msg_kind = "success"
                st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# ── READ ──────────────────────────────────────────────────────────────────────
elif tab == "read":
    st.markdown('<div class="section-title">📖 Read File</div>', unsafe_allow_html=True)

    file_names = [f.name for f in files]
    default_idx = file_names.index(st.session_state.selected) if st.session_state.selected in file_names else 0

    if not file_names:
        st.info("No files found. Create a file first.")
    else:
        selected = st.selectbox("Choose a file", file_names, index=default_idx, key="read_select")
        st.session_state.selected = selected

        if selected:
            target = WORK_DIR / selected
            stat = target.stat()
            content = target.read_text(encoding="utf-8", errors="replace")
            lines = content.count("\n") + 1

            # File info bar
            st.markdown(f"""
            <div style="display:flex; gap:10px; margin-bottom:10px; flex-wrap:wrap;">
              <span class="badge badge-blue">📄 {selected}</span>
              <span class="badge badge-green">{fmt_size(stat.st_size)}</span>
              <span class="badge badge-yellow">{lines} lines</span>
              <span class="badge badge-green">Modified: {fmt_time(stat.st_mtime)}</span>
            </div>
            """, unsafe_allow_html=True)

            st.markdown('<div class="file-viewer">' +
                        (content.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;") or
                         '<span style="color:#6b7280; font-style:italic">(empty file)</span>') +
                        '</div>', unsafe_allow_html=True)

            # Download
            st.download_button("⬇️ Download file", data=content,
                               file_name=selected, mime="text/plain")

# ── UPDATE ────────────────────────────────────────────────────────────────────
elif tab == "update":
    st.markdown('<div class="section-title">✏️ Update File</div>', unsafe_allow_html=True)

    file_names = [f.name for f in files]
    default_idx = file_names.index(st.session_state.selected) if st.session_state.selected in file_names else 0

    if not file_names:
        st.info("No files found. Create a file first.")
    else:
        selected = st.selectbox("Choose a file to update", file_names, index=default_idx, key="update_select")
        st.session_state.selected = selected

        target = WORK_DIR / selected
        existing = target.read_text(encoding="utf-8", errors="replace")

        mode = st.radio("Update mode", ["✏️ Overwrite — replace all content",
                                        "➕ Append — add to existing content"],
                        horizontal=True, key="update_mode")

        if "Overwrite" in mode:
            new_content = st.text_area("New content", value=existing, height=200, key="update_content")
            if st.button("💾 Save Changes", type="primary"):
                target.write_text(new_content, encoding="utf-8")
                st.session_state.msg = f'"{selected}" overwritten successfully!'
                st.session_state.msg_kind = "success"
                st.rerun()
        else:
            st.markdown('<div class="file-viewer" style="max-height:120px; margin-bottom:10px;">' +
                        (existing.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;") or
                         '<span style="color:#6b7280; font-style:italic">(empty)</span>') +
                        '</div>', unsafe_allow_html=True)
            append_text = st.text_area("Text to append", height=130, key="append_content",
                                       placeholder="This will be added at the end of the file...")
            if st.button("➕ Append Content", type="primary"):
                if not append_text.strip():
                    st.session_state.msg = "Nothing to append."
                    st.session_state.msg_kind = "error"
                else:
                    with open(target, "a", encoding="utf-8") as f:
                        f.write(("\n" if existing and not existing.endswith("\n") else "") + append_text)
                    st.session_state.msg = f'Content appended to "{selected}"!'
                    st.session_state.msg_kind = "success"
                st.rerun()

# ── DELETE ────────────────────────────────────────────────────────────────────
elif tab == "delete":
    st.markdown('<div class="section-title">🗑️ Delete File</div>', unsafe_allow_html=True)

    file_names = [f.name for f in files]
    default_idx = file_names.index(st.session_state.selected) if st.session_state.selected in file_names else 0

    if not file_names:
        st.info("No files found. Nothing to delete.")
    else:
        selected = st.selectbox("Choose a file to delete", file_names, index=default_idx, key="delete_select")
        st.session_state.selected = selected

        if selected:
            target = WORK_DIR / selected
            stat = target.stat()
            content_preview = target.read_text(encoding="utf-8", errors="replace")[:200]

            st.markdown(f"""
            <div class="content-card" style="border-left: 4px solid #ef4444;">
              <div style="font-size:14px; font-weight:600; color:#991b1b; margin-bottom:8px;">
                ⚠️ You are about to permanently delete this file
              </div>
              <div style="display:flex; gap:10px; margin-bottom:10px; flex-wrap:wrap;">
                <span class="badge badge-red">📄 {selected}</span>
                <span class="badge badge-yellow">{fmt_size(stat.st_size)}</span>
                <span class="badge badge-yellow">Modified: {fmt_time(stat.st_mtime)}</span>
              </div>
              <div style="font-size:12px; color:#6b7280; margin-bottom:6px;">Preview:</div>
              <div class="file-viewer" style="max-height:100px; font-size:12px;">{
                  (content_preview.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;") + ("…" if len(content_preview)==200 else ""))
                  or '<span style="color:#6b7280;">(empty)</span>'
              }</div>
            </div>
            """, unsafe_allow_html=True)

            confirm = st.checkbox(f'Yes, I want to permanently delete "{selected}"', key="delete_confirm")
            col_a, col_b = st.columns([1, 4])
            with col_a:
                if st.button("🗑️ Delete File", type="primary", disabled=not confirm):
                    os.remove(target)
                    st.session_state.selected = None
                    st.session_state.msg = f'"{selected}" was deleted.'
                    st.session_state.msg_kind = "info"
                    st.session_state.tab = "create"
                    st.rerun()

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="margin-top:3rem; padding-top:16px; border-top:1px solid #e8eaed;
            font-size:12px; color:#9ca3af; text-align:center;">
  File Manager · CRUD Project · Built with Python &amp; Streamlit
</div>
""", unsafe_allow_html=True)
