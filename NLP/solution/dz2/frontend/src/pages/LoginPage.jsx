import { useState } from "react";
import { Navigate, useNavigate } from "react-router-dom";
import { useAuth } from "../auth/AuthContext";

export function LoginPage() {
  const { user, login } = useAuth();
  const navigate = useNavigate();
  const [username, setUsername] = useState("editor");
  const [password, setPassword] = useState("editor");
  const [error, setError] = useState("");

  if (user) return <Navigate to="/" replace />;

  async function onSubmit(event) {
    event.preventDefault();
    setError("");
    try {
      await login(username, password);
      navigate("/");
    } catch {
      setError("Неверный логин или пароль");
    }
  }

  return (
    <div className="auth-page">
      <form className="auth-card" onSubmit={onSubmit}>
        <div style={{ display: "flex", justifyContent: "center", marginBottom: 12 }}>
          <img className="brand-mark lg" src="/miniwiki-mark.svg" width="48" height="48" alt="MiniWiki" />
        </div>
        <h1>MiniWiki</h1>
        <p className="sub">Войдите, чтобы редактировать страницы</p>
        {error ? <div className="flash-error">{error}</div> : null}
        <div className="field">
          <label htmlFor="user">Логин</label>
          <input id="user" value={username} onChange={(e) => setUsername(e.target.value)} required />
        </div>
        <div className="field">
          <label htmlFor="pass">Пароль</label>
          <input
            id="pass"
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />
          {error ? <span className="hint-error">Проверьте пароль и попробуйте снова</span> : null}
        </div>
        <button className="btn btn-primary" type="submit">
          Войти
        </button>
        <p className="auth-hint">
          Демо: <code>admin/admin</code>, <code>editor/editor</code>, <code>reader/reader</code>.
          <br />
          Без входа доступны только страницы с тегом <code>public</code>.
        </p>
      </form>
    </div>
  );
}
