import { useEffect, useState } from "react";

const sessionEndpoint = "/api/v1/session";

export default function App() {
  const [state, setState] = useState({ status: "loading", session: null });

  useEffect(() => {
    let active = true;

    async function loadSession() {
      try {
        const response = await fetch(sessionEndpoint, { credentials: "include" });
        if (!response.ok) {
          throw new Error("Session request failed");
        }
        const session = await response.json();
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

  return (
    <main className="app-shell">
      <section className="status-panel" aria-labelledby="page-title">
        <p className="eyebrow">Managed session boundary</p>
        <h1 id="page-title">Gym Management Preview</h1>
        <p className="lede">
          Backend-controlled identity, durable job, and audit extension points are ready for
          feature work.
        </p>
        <SessionState state={state} />
      </section>
    </main>
  );
}

function SessionState({ state }) {
  if (state.status === "loading") {
    return <p className="callout">Loading session...</p>;
  }

  if (state.status === "error") {
    return <p className="callout error">Session endpoint unavailable.</p>;
  }

  if (!state.session?.signedIn) {
    return <p className="callout">Signed out. Identity redirects are handled by the API.</p>;
  }

  return (
    <p className="callout success">
      Signed in as {state.session.actor?.displayName || state.session.actor?.id}.
    </p>
  );
}
