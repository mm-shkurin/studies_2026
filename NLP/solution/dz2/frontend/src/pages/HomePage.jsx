import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../api/client";
import { useAuth } from "../auth/AuthContext";

export function HomePage() {
  const { canWrite } = useAuth();
  const [pages, setPages] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    api("/api/pages")
      .then(setPages)
      .catch((e) => setError(e.message));
  }, []);

  return (
    <>
      <nav className="breadcrumb">
        <span>⌂</span>
        <span>/</span>
        <span className="here">обзор</span>
      </nav>
      <main className="content">
        <h1 className="page-title">Домашняя страница</h1>
        <p className="page-meta">
          Выберите страницу в дереве{canWrite ? " или создайте новую" : ""} · на телефоне — меню ☰
        </p>
        <hr className="hr" />
        {error ? <div className="flash-error">{error}</div> : null}
        <h2
          style={{
            color: "var(--accent)",
            fontWeight: 500,
            fontSize: "1.15rem",
            marginBottom: 12,
            borderBottom: "2px solid var(--accent)",
            paddingBottom: 4,
          }}
        >
          Разделы
        </h2>
        {pages.length === 0 ? (
          <p className="empty">Пока нет страниц{canWrite ? " — создайте первую" : ""}.</p>
        ) : (
          <ul className="card-list">
            {pages.map((p) => (
              <li key={p.id}>
                <Link to={`/p/${p.path}`}>
                  {p.path} — {p.title}
                </Link>
              </li>
            ))}
          </ul>
        )}
      </main>
    </>
  );
}
