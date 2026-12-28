export const sessionEndpoint = "/api/v1/session";
export const signInPath = "/api/v1/auth/login";

export const navGroups = [
  {
    label: "Management portal",
    roles: ["manager"],
    items: [
      { label: "Operational reports", path: "/reports", icon: "BarChart3", exposed: true },
      { label: "Branches", path: "/branches", icon: "LayoutDashboard", exposed: true },
      { label: "Membership plans", path: "/plans", icon: "WalletCards", exposed: true },
      { label: "Class schedule", path: "/schedule", icon: "CalendarDays", exposed: true },
      { label: "Commissions", path: "/commissions", icon: "Receipt", exposed: true },
      { label: "Expiry reminders", path: "/reminders", icon: "MessageSquareText", exposed: false },
      { label: "Launch import", path: "/migration", icon: "FileUp", exposed: true },
      { label: "Member feedback", path: "/feedback-review", icon: "MessageSquareText", exposed: true },
    ],
  },
  {
    label: "Member app",
    roles: ["member"],
    items: [
      { label: "Membership", path: "/membership", icon: "IdCard", exposed: true },
      { label: "Classes", path: "/classes", icon: "Dumbbell", exposed: true },
      { label: "Check-in code", path: "/check-in-code", icon: "QrCode", exposed: true },
      { label: "Email updates", path: "/member-emails", icon: "MessageSquareText", exposed: false },
      { label: "Private feedback", path: "/feedback", icon: "MessageSquareText", exposed: true },
    ],
  },
  {
    label: "Front desk app",
    roles: ["front_desk", "front-desk", "frontdesk"],
    items: [
      { label: "Members", path: "/members", icon: "Users", exposed: true },
      { label: "Transactions", path: "/transactions", icon: "CreditCard", exposed: true },
      { label: "Branch closeout", path: "/closeout", icon: "Receipt", exposed: true },
      { label: "QR check-in", path: "/scanner", icon: "QrCode", exposed: true },
      {
        label: "Personal training",
        path: "/personal-training",
        icon: "GraduationCap",
        exposed: true,
      },
    ],
  },
  {
    label: "Trainer app",
    roles: ["trainer"],
    items: [
      {
        label: "My schedule",
        path: "/trainer-schedule",
        icon: "CalendarDays",
        exposed: true,
      },
    ],
  },
];

export async function fetchSession(fetchImpl = globalThis.fetch) {
  const response = await fetchImpl(sessionEndpoint, { credentials: "include" });
  if (!response.ok) {
    throw new Error("Session request failed");
  }
  return response.json();
}

export function visibleNavigationGroups(session) {
  const scope = new Set(
    (session?.scope || []).map((entry) => String(entry).toLowerCase().replace(":", "_")),
  );
  if (!session?.signedIn) {
    return [];
  }
  return navGroups
    .filter((group) => group.roles.some((role) => scope.has(role)))
    .map((group) => ({
      ...group,
      items: group.items.filter((item) => item.exposed),
    }))
    .filter((group) => group.items.length > 0);
}
