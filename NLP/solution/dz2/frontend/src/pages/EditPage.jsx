import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { api } from "../api/client";
import { useAuth } from "../auth/AuthContext";

const empty = { path: "", title: "", body_md: "", tags: "public" };

export function EditPage() {
  const { "*": pagePath } = useParams();
  const isNew = !pagePath || pagePath === "new";
  const { canWrite } = useAuth();
  const navigate = useNavigate();
  const [form, setForm] = useState(empty);
  const [preview, setPreview] = useState(false);
  const [previewHtml, setPreviewHtml] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    if (!canWrite) return;
    if (isNew) {
      setForm(empty);
      return;
    }
    api(`/api/pages/${pagePath}`)
      .then((p) =>
        setForm({
          path: p.path,
          title: p.title,
          body_md: p.body_md,
          tags: (p.tags || []).join(", "),
        }),
      )
      .catch((e) => setError(e.message));
  }, [pagePath, isNew, canWrite]);

  if (!canWrite) {
    return (
      <main className="content">
        <div className="forbidden">
          <h2>Нет прав на редактирование</h2>
          <Link className="btn btn-primary" to="/login">
            Войти как editor
          </Link>
        </div>
      </main>
    );
  }

  function tagsList() {
    return form.tags
      .split(",")
      .map((t) => t.trim())
      .filter(Boolean);
  }

  async function onPreview() {
    setError("");
    // Preview via create dry-run is not available; show markdown as temporary
    // by posting to a throwaway — instead use client-side note: backend preview
    // happens on save. For mock fidelity, fetch after temp save is heavy.
    // Use a lightweight approach: call create on a preview path? Better: show
    // body_md in a pre and note HTML after save. Or use /api/pages if we had preview.
    // Simplest: GET nothing — render note. Actually backend returns body_html on GET/POST.
    // For unsaved: show body_md only in preview mode with message.
    setPreviewHtml("");
    setPreview(true);
  }

  async function onSave(event) {
    event.preventDefault();
    setError("");
    const payload = {
      path: form.path,
      title: form.title,
      body_md: form.body_md,
      tags: tagsList(),
    };
    try {
      let page;
      if (isNew) {
        page = await api("/api/pages", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload),
        });
      } else {
        page = await api(`/api/pages/${pagePath}`, {
          method: "PUT",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload),
        });
      }
      navigate(`/p/${page.path}`);
    } catch (e) {
      setError(e.message);
    }
  }

  if (preview) {
    return (
      <>
        <nav className="breadcrumb">
          <Link to="/">⌂</Link>
          <span> / </span>
          <span className="here">предпросмотр</span>
        </nav>
        <main className="content">
          <div className="page-actions">
            <button className="btn btn-ghost" type="button" onClick={() => setPreview(false)}>
              К правке
            </button>
            <button className="btn btn-primary" type="button" onClick={onSave}>
              Сохранить
            </button>
          </div>
          <h1 className="page-title">{form.title || "Без заголовка"}</h1>
          <p className="page-meta">
            {tagsList().map((t) => (
              <span key={t} className="tag">
                {t}
              </span>
            ))}
          </p>
          <hr className="hr" />
          <article className="md-body">
            <p className="muted">Предпросмотр исходника (HTML после сохранения через nh3 на сервере):</p>
            <pre>{form.body_md}</pre>
            {previewHtml ? <div dangerouslySetInnerHTML={{ __html: previewHtml }} /> : null}
          </article>
        </main>
      </>
    );
  }

  return (
    <>
      <nav className="breadcrumb">
        <Link to="/">⌂</Link>
        <span> / </span>
        <span className="here">{isNew ? "новая страница" : "правка"}</span>
      </nav>
      <main className="content">
        <h1 className="page-title">{isNew ? "Новая страница" : form.title || "Редактирование"}</h1>
        <div className="page-actions">
          <button className="btn btn-ghost" type="button" onClick={onPreview}>
            Предпросмотр
          </button>
          <button className="btn btn-primary" type="button" onClick={onSave}>
            {isNew ? "Создать" : "Сохранить"}
          </button>
        </div>
        <hr className="hr" />
        {error ? <div className="flash-error">{error}</div> : null}
        <form className="editor-grid" onSubmit={onSave}>
          <label>
            Путь
            <input
              value={form.path}
              onChange={(e) => setForm({ ...form, path: e.target.value })}
              placeholder="docs/new-topic"
              required
              disabled={!isNew}
            />
          </label>
          <label>
            Заголовок
            <input
              value={form.title}
              onChange={(e) => setForm({ ...form, title: e.target.value })}
              required
            />
          </label>
          <label>
            Теги (через запятую)
            <input value={form.tags} onChange={(e) => setForm({ ...form, tags: e.target.value })} />
          </label>
          <label>
            Markdown
            <textarea
              value={form.body_md}
              onChange={(e) => setForm({ ...form, body_md: e.target.value })}
              rows={14}
            />
          </label>
        </form>
      </main>
    </>
  );
}
