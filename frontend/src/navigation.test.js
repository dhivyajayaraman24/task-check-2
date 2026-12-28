import {
  fetchSession,
  sessionEndpoint,
  signInPath,
  visibleNavigationGroups,
} from "./navigation.js";

// feature_id: 2d4a83920d6d49b8be0a4ef3d3d105a2; run_id: 2d4a83920d6d49b8be0a4ef3d3d105a2
// task_id: TASK-002; acceptance_criterion=AC-002
// Verifies the session endpoint drives visible navigation and sign-in uses the relative API login path.
test("AC-002 session response drives navigation and sign-in uses relative login", async () => {
  const managerSession = {
    signedIn: true,
    actor: { id: "manager-1", displayName: "Riley Manager" },
    scope: ["manager"],
  };
  const fetchMock = jest.fn(async () => ({
    ok: true,
    json: async () => managerSession,
  }));

  await expect(fetchSession(fetchMock)).resolves.toEqual(managerSession);
  expect(fetchMock).toHaveBeenCalledWith(sessionEndpoint, { credentials: "include" });

  const groups = visibleNavigationGroups(managerSession);
  expect(groups.map((group) => group.label)).toEqual(["Management portal"]);
  expect(groups[0].items.map((item) => item.label)).toEqual([
    "Operational reports",
    "Branches",
    "Membership plans",
    "Class schedule",
    "Commissions",
    "Launch import",
    "Member feedback",
  ]);
  expect(signInPath).toBe("/api/v1/auth/login");
});
