import { useEffect, useState } from "react";
import { Link, NavLink, Outlet, useLocation, useNavigate } from "react-router-dom";
import { api } from "../api/client";
import { useAuth } from "../auth/AuthContext";
import { Tree } from "./Tree";

export function Shell() {
  const { user, logout, canWrite, canExport } = useAuth();
  const [tree, setTree] = useState([]);
  const [navOpen, setNavOpen] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);
  const [error, setError] = useState("");
  const location = useLocation();
  const navigate = useNavigate();

  const activePath = location.pathname.startsWith("/p/")
    ? location.pathname.slice(3)
    : "";

  useEffect(() => {
    setNavOpen(false);
    setMenuOpen(false);
  }, [location.pathname]);

  useEffect(() => {
    api("/api/pages/tree")
      .then(setTree)
      .catch(() => setTree([]));
  }, [user, location.pathname]);

  async function onExport() {
    setError("");
    setMenuOpen(false);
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
      setError(e.message || "Экспорт недоступен");
    }
  }

  async function onSearch(event) {
    event.preventDefault();
    const q = new FormData(event.target).get("q") || "";
    navigate(`/search?q=${encodeURIComponent(String(q))}`);
  }

  const initial = (user?.username || "?").slice(0, 1).toUpperCase();

  return (
    <div className={navOpen ? "app-root nav-open" : "app-root"}>
      <header className="app-header">
        <button
          className="icon-btn menu-toggle"
          type="button"
          title="Меню"
          onClick={() => setNavOpen((v) => !v)}
        >
          ☰
        </button>
        <Link className="brand" to="/">
          <img className="brand-mark" src="/miniwiki-mark.svg" width="32" height="32" alt="" />
          <span>MiniWiki</span>
        </Link>
        <form className="search" onSubmit={onSearch}>
          <span aria-hidden>⌕</span>
          <input name="q" type="search" placeholder="Поиск..." defaultValue="" />
        </form>
        <div className="header-actions">
          <Link className="icon-btn search-icon" to="/search" title="Поиск">
            ⌕
          </Link>
          {user ? (
            <div className="user-menu">
              <button
                type="button"
                className="user-chip"
                onClick={() => setMenuOpen((v) => !v)}
              >
                <span className="avatar">{initial}</span>
                <span>{user.username}</span>
                <span className="role-pill">{user.role}</span>
              </button>
              {menuOpen ? (
                <div className="menu" style={{ display: "block" }}>
                  {canExport ? (
                    <button type="button" onClick={onExport}>
                      Экспорт ZIP
                    </button>
                  ) : null}
                  <button type="button" onClick={() => logout().then(() => navigate("/login"))}>
                    Выйти
                  </button>
                </div>
              ) : null}
            </div>
          ) : (
            <Link className="icon-btn" to="/login" title="Войти">
              👤
            </Link>
          )}
        </div>
      </header>

      <div className="shell">
        <aside className="sidebar">
          <div className="side-actions">
            <NavLink className={({ isActive }) => `side-btn icon-only${isActive ? " active" : ""}`} to="/" end>
              ⌂
            </NavLink>
            <span className="side-btn active">Обзор</span>
          </div>
          <div className="side-sep" />
          <Tree nodes={tree} activePath={activePath} />
          {canWrite ? (
            <>
              <div className="side-sep" />
              <div style={{ padding: "8px 16px" }}>
                <Link className="side-btn" to="/edit/new" style={{ textDecoration: "none", width: "100%" }}>
                  + Новая страница
                </Link>
              </div>
            </>
          ) : null}
        </aside>

        <div className="main">
          {error ? <p className="flash-error" style={{ margin: "12px 24px 0" }}>{error}</p> : null}
          <Outlet context={{ setError, reloadTree: () => api("/api/pages/tree").then(setTree) }} />
          <footer className="footer">MiniWiki · учебный аналог Wiki.js</footer>
        </div>
      </div>
    </div>
  );
}
