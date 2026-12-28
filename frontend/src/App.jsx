import {
  BarChart3,
  CalendarDays,
  CreditCard,
  Dumbbell,
  FileUp,
  GraduationCap,
  IdCard,
  LayoutDashboard,
  LogIn,
  MessageSquareText,
  Moon,
  QrCode,
  Receipt,
  Sun,
  UserRound,
  Users,
  WalletCards,
} from "lucide-react";
import { useEffect, useMemo, useState } from "react";

import { Button, Empty, Error, Notice } from "./components/ui.jsx";
import { fetchSession, navGroups, signInPath, visibleNavigationGroups } from "./navigation.js";

const iconComponents = {
  BarChart3,
  CalendarDays,
  CreditCard,
  Dumbbell,
  FileUp,
  GraduationCap,
  IdCard,
  LayoutDashboard,
  MessageSquareText,
  QrCode,
  Receipt,
  Users,
  WalletCards,
};

const routeHeadings = new Map(
  navGroups.flatMap((group) => group.items.map((item) => [item.path, { title: item.label, group: group.label }])),
);

export default function App() {
  const [state, setState] = useState({ status: "loading", session: null });
  const [theme, setTheme] = useState("light");
  const [activePath, setActivePath] = useState(() => globalThis.location?.pathname || "/");

  useEffect(() => {
    let active = true;

    async function loadSession() {
      try {
        const session = await fetchSession();
        if (active) {
          setState({ status: "ready", session });
        }
      } catch {
        if (active) {
          setState({ status: "error", session: null });
        }
      }
    }

    loadSession();
    return () => {
      active = false;
    };
  }, []);

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
  }, [theme]);

  const visibleGroups = useMemo(() => {
    return visibleNavigationGroups(state.session);
  }, [state.session]);

  function navigate(path) {
    globalThis.history?.pushState({}, "", path);
    setActivePath(path);
  }

  const page = routeHeadings.get(activePath) || {
    title: "UI foundation",
    group: "Foundation",
  };

  return (
    <>
      <a className="skip" href="#content">
        Skip to content
      </a>
      <header className="top">
        <div className="brand" aria-label="Gym Management Preview">
          <span className="mark">
            <Dumbbell className="icon" aria-hidden="true" />
          </span>
          <span>Gym Management Preview</span>
        </div>
        <div className="tools">
          <Button
            type="button"
            variant="icon"
            aria-label={theme === "dark" ? "Use light theme" : "Use dark theme"}
            onClick={() => setTheme((current) => (current === "dark" ? "light" : "dark"))}
          >
            {theme === "dark" ? (
              <Sun className="icon" aria-hidden="true" />
            ) : (
              <Moon className="icon" aria-hidden="true" />
            )}
          </Button>
          <AccountEntry state={state} />
        </div>
      </header>
      <div className="shell">
        <Navigation groups={visibleGroups} activePath={activePath} onNavigate={navigate} />
        <main id="content">
          <section className="screen">
            <div className="notice-area">
              <SessionState state={state} />
            </div>
            <div className="intro">
              <div>
                <p className="eyebrow">{page.group}</p>
                <h1 tabIndex="-1">{page.title}</h1>
                <p>Shared layout, navigation, states, dialogs, and formatting are ready for feature screens.</p>
              </div>
            </div>
            <Empty
              title="Feature screen pending"
              body="This foundation route intentionally leaves domain records to the feature tasks."
            />
          </section>
        </main>
      </div>
    </>
  );
}

function Navigation({ groups, activePath, onNavigate }) {
  return (
    <nav className="nav" aria-label="Application sections">
      {groups.map((group) => (
        <NavGroup key={group.label} group={group} activePath={activePath} onNavigate={onNavigate} />
      ))}
      <div className="nav-foot">
        <span className="avatar">
          <UserRound className="icon" aria-hidden="true" />
        </span>
        <span>Account</span>
      </div>
    </nav>
  );
}

function NavGroup({ group, activePath, onNavigate }) {
  return (
    <>
      <span className="nav-label">{group.label}</span>
      {group.items.map((item) => {
        const Icon = iconComponents[item.icon] || LayoutDashboard;
        return (
          <Button
            key={item.path}
            type="button"
            variant="ghost"
            aria-current={activePath === item.path ? "page" : undefined}
            onClick={() => onNavigate(item.path)}
          >
            <Icon className="icon" aria-hidden="true" />
            {item.label}
          </Button>
        );
      })}
    </>
  );
}

function AccountEntry({ state }) {
  if (state.status === "loading") {
    return <span className="tag info">Loading account</span>;
  }

  if (state.session?.signedIn) {
    return (
      <span className="row">
        <span className="avatar">
          <UserRound className="icon" aria-hidden="true" />
        </span>
        <span>{state.session.actor?.displayName || state.session.actor?.id || "Signed in"}</span>
      </span>
    );
  }

  return (
    <a className="btn btn-primary" href={signInPath}>
      <LogIn className="icon" aria-hidden="true" />
      Sign in
    </a>
  );
}

function SessionState({ state }) {
  if (state.status === "loading") {
    return <Notice>Loading session...</Notice>;
  }

  if (state.status === "error") {
    return <Error>Session endpoint unavailable.</Error>;
  }

  if (!state.session?.signedIn) {
    return <Notice>Signed out. Identity redirects are handled by the API.</Notice>;
  }

  return <Notice tone="success">Session loaded from backend identity.</Notice>;
}
