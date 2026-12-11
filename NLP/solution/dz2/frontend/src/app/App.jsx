import { Navigate, Route, Routes } from "react-router-dom";
import { AuthProvider, useAuth } from "../auth/AuthContext";
import { Shell } from "../components/Shell";
import { EditPage } from "../pages/EditPage";
import { HomePage } from "../pages/HomePage";
import { LoginPage } from "../pages/LoginPage";
import { PageView } from "../pages/PageView";
import { SearchPage } from "../pages/SearchPage";

function AppRoutes() {
  const { ready } = useAuth();
  if (!ready) {
    return (
      <div className="auth-page">
        <p style={{ color: "#fff" }}>Загрузка…</p>
      </div>
    );
  }
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route element={<Shell />}>
        <Route index element={<HomePage />} />
        <Route path="p/*" element={<PageView />} />
        <Route path="edit/new" element={<EditPage />} />
        <Route path="edit/*" element={<EditPage />} />
        <Route path="search" element={<SearchPage />} />
      </Route>
      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}

export function App() {
  return (
    <AuthProvider>
      <AppRoutes />
    </AuthProvider>
  );
}
