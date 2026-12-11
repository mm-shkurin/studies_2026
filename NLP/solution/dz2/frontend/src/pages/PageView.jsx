import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { api } from "../api/client";
import { useAuth } from "../auth/AuthContext";

export function PageView() {
  const { "*": pagePath } = useParams();
  const { canWrite, canExport } = useAuth();
  const navigate = useNavigate();
  const [page, setPage] = useState(null);
  const [error, setError] = useState("");
  const [forbidden, setForbidden] = useState(false);

  useEffect(() => {
    setError("");
    setForbidden(false);
    setPage(null);
    if (!pagePath) return;
    api(`/api/pages/${pagePath}`)
      .then(setPage)
      .catch((e) => {
        if (e.status === 404 || e.status === 403) setForbidden(true);
        else setError(e.message);
      });
  }, [pagePath]);

  async function onDelete() {
    if (!pagePath || !window.confirm(`Удалить ${pagePath}?`)) return;
    try {
      await api(`/api/pages/${pagePath}`, { method: "DELETE" });
      navigate("/");
    } catch (e) {
      setError(e.message);
    }
  }

  async function onExport() {
    try {
      const response = await api("/api/export");
      const blob = await response.blob();
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "miniwiki-export.zip";
      a.click();
      URL.revokeObjectURL(url);
    } catch (e) {
      setError(e.message);
    }
  }

  const crumbs = (pagePath || "").split("/").filter(Boolean);

  if (forbidden) {
    return (
      <>
        <nav className="breadcrumb">
          <Link to="/">⌂</Link>
          {crumbs.map((c, i) => (
            <span key={`${c}-${i}`}>
              <span> / </span>
              <span className={i === crumbs.length - 1 ? "here" : ""}>{c}</span>
            </span>
          ))}
        </nav>
        <main className="content">
          <div className="forbidden">
            <h2>Страница недоступна</h2>
            <p style={{ color: "var(--muted)", maxWidth: 360, margin: "0 auto 20px" }}>
              Нет такой страницы или роль не видит её (reader/гость — только тег <code>public</code>).
            </p>
            <Link className="btn btn-primary" to="/login">
              Войти
            </Link>
          </div>
        </main>
      </>
    );
  }

  if (!page && !error) {
    return (
      <main className="content">
        <p className="muted">Загрузка…</p>
      </main>
    );
  }

  return (
    <>
      <nav className="breadcrumb">
        <Link to="/">⌂</Link>
        {crumbs.map((c, i) => (
          <span key={`${c}-${i}`}>
            <span> / </span>
            <span className={i === crumbs.length - 1 ? "here" : ""}>{c}</span>
          </span>
        ))}
      </nav>
      <main className="content">
        {error ? <div className="flash-error">{error}</div> : null}
        {page ? (
          <>
            <h1 className="page-title">{page.title}</h1>
            <p className="page-meta">
              {page.tags.map((t) => (
                <span key={t} className="tag">
                  {t}
                </span>
              ))}
            </p>
            {canWrite || canExport ? (
              <div className="page-actions">
                {canWrite ? (
                  <Link className="btn btn-ghost" to={`/edit/${page.path}`}>
                    Править
                  </Link>
                ) : null}
                {canExport ? (
                  <button className="btn btn-ghost" type="button" onClick={onExport}>
                    Экспорт ZIP
                  </button>
                ) : null}
                {canWrite ? (
                  <button className="btn btn-danger" type="button" onClick={onDelete}>
                    Удалить
                  </button>
                ) : null}
              </div>
            ) : null}
            <hr className="hr" />
            <article className="md-body" dangerouslySetInnerHTML={{ __html: page.body_html }} />
            <details style={{ marginTop: 24 }}>
              <summary>Исходный Markdown</summary>
              <pre>{page.body_md}</pre>
            </details>
          </>
        ) : null}
      </main>
    </>
  );
}
