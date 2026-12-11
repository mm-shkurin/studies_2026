import { useEffect, useState } from "react";
import { Link, useSearchParams } from "react-router-dom";
import { api } from "../api/client";

export function SearchPage() {
  const [params, setParams] = useSearchParams();
  const q = params.get("q") || "";
  const [input, setInput] = useState(q);
  const [hits, setHits] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    setInput(q);
    if (!q.trim()) {
      setHits([]);
      return;
    }
    api(`/api/search?q=${encodeURIComponent(q)}`)
      .then(setHits)
      .catch((e) => setError(e.message));
  }, [q]);

  function onSubmit(event) {
    event.preventDefault();
    setParams(input.trim() ? { q: input.trim() } : {});
  }

  return (
    <>
      <nav className="breadcrumb">
        <span className="here">поиск{q ? ` · «${q}»` : ""}</span>
      </nav>
      <main className="content">
        <form className="search" style={{ maxWidth: "100%", marginBottom: 24, background: "#eee" }} onSubmit={onSubmit}>
          <input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Поиск по заголовку и тексту"
            style={{ color: "#212121" }}
          />
          <button className="btn btn-primary" type="submit">
            Найти
          </button>
        </form>
        {error ? <div className="flash-error">{error}</div> : null}
        {!q.trim() ? (
          <p className="empty">Введите запрос</p>
        ) : hits.length === 0 ? (
          <div className="empty">
            <p>Ничего не найдено по запросу «{q}»</p>
          </div>
        ) : (
          <>
            <h1 className="page-title" style={{ textAlign: "left", fontSize: "1.35rem" }}>
              Результаты: {hits.length}
            </h1>
            <hr className="hr" />
            <div style={{ display: "grid", gap: 12 }}>
              {hits.map((p) => (
                <Link key={p.id} className="hit" to={`/p/${p.path}`} style={{ color: "inherit", textDecoration: "none" }}>
                  <strong>{p.title}</strong>
                  <div className="path">{p.path}</div>
                </Link>
              ))}
            </div>
          </>
        )}
      </main>
    </>
  );
}
