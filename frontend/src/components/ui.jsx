import { X } from "lucide-react";

const buttonClasses = {
  primary: "btn-primary",
  secondary: "btn-secondary",
  ghost: "btn-ghost",
  icon: "btn-icon",
};

const tagToneClasses = {
  neutral: "",
  success: "success",
  error: "error",
  warning: "warning",
  info: "info",
};

export function Button({ variant = "secondary", className = "", children, ...props }) {
  const variantClass = buttonClasses[variant] || buttonClasses.secondary;
  return (
    <button className={["btn", variantClass, className].filter(Boolean).join(" ")} {...props}>
      {children}
    </button>
  );
}

export function Tag({ tone = "neutral", children }) {
  return <span className={["tag", tagToneClasses[tone]].filter(Boolean).join(" ")}>{children}</span>;
}

export function Table({ label, columns, rows, renderCell }) {
  return (
    <div className="table-wrap" role="region" aria-label={label} tabIndex="0">
      <table className="table" aria-label={label}>
        <thead>
          <tr>
            {columns.map((column) => (
              <th key={column} scope="col">
                {column}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((row) => (
            <tr key={row.id}>
              {columns.map((column) => (
                <td key={column}>{renderCell(row, column)}</td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export function Panel({ children, className = "" }) {
  return <section className={["surface", className].filter(Boolean).join(" ")}>{children}</section>;
}

export function FiltersBar({ children, onSubmit, error }) {
  return (
    <form className="surface actions" onSubmit={onSubmit}>
      {children}
      {error ? (
        <div className="note error" role="alert">
          {error}
        </div>
      ) : null}
    </form>
  );
}

export function Tabs({ label, tabs, activeId, onSelect }) {
  return (
    <div className="tabs" role="navigation" aria-label={label}>
      {tabs.map((tab) => (
        <Button
          key={tab.id}
          type="button"
          variant="ghost"
          aria-current={tab.id === activeId ? "true" : "false"}
          onClick={() => onSelect(tab.id)}
        >
          {tab.label}
        </Button>
      ))}
    </div>
  );
}

export function MetricCard({ icon: Icon, title, value, body }) {
  return (
    <article className="card">
      {Icon ? (
        <span className="tile">
          <Icon className="icon" aria-hidden="true" />
        </span>
      ) : null}
      <h3 className="card-title">{title}</h3>
      <p className="card-body">
        {value ? <span className="metric">{value}</span> : body}
      </p>
    </article>
  );
}

export function Notice({ tone = "info", children, role = "status" }) {
  if (!children) {
    return null;
  }
  return (
    <div className={["note", tone === "info" ? "" : tone].filter(Boolean).join(" ")} role={role}>
      {children}
    </div>
  );
}

export function Error({ children }) {
  return (
    <Notice tone="error" role="alert">
      {children}
    </Notice>
  );
}

export function Empty({ title, body }) {
  return (
    <Panel className="stack">
      <h2>{title}</h2>
      <p className="muted">{body}</p>
    </Panel>
  );
}

export function Dialog({
  open,
  title,
  children,
  cancelLabel = "Cancel",
  primaryLabel,
  onCancel,
  onPrimary,
}) {
  if (!open) {
    return null;
  }

  return (
    <dialog open aria-labelledby="dialog-title">
      <div className="dialog">
        <div className="section-head">
          <h2 className="dialog-title" id="dialog-title">
            {title}
          </h2>
          <Button type="button" variant="icon" aria-label="Close dialog" onClick={onCancel}>
            <X className="icon" aria-hidden="true" />
          </Button>
        </div>
        <div className="dialog-body stack">{children}</div>
        <div className="dialog-actions">
          <Button type="button" variant="secondary" onClick={onCancel}>
            {cancelLabel}
          </Button>
          {primaryLabel ? (
            <Button type="button" variant="primary" onClick={onPrimary}>
              {primaryLabel}
            </Button>
          ) : null}
        </div>
      </div>
    </dialog>
  );
}
