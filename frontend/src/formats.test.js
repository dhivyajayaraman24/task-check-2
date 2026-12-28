import { date, dateTime, period } from "./formats.js";

// feature_id: 2d4a83920d6d49b8be0a4ef3d3d105a2; task_id: TASK-002; AC-003; verifies the 2026 date example.
test("AC-003 formats 2026-01-04 as Jan 4, 2026", () => {
  expect(date("2026-01-04")).toBe("Jan 4, 2026");
});

// feature_id: 2d4a83920d6d49b8be0a4ef3d3d105a2; task_id: TASK-002; AC-003; verifies the 2027 date example.
test("AC-003 formats 2027-01-04 as Jan 4, 2027", () => {
  expect(date("2027-01-04")).toBe("Jan 4, 2027");
});

// feature_id: 2d4a83920d6d49b8be0a4ef3d3d105a2; task_id: TASK-002; AC-003; verifies the UTC date-time example.
test("AC-003 formats 1799055000000 as Jan 4, 2027, 9:30 AM UTC", () => {
  expect(dateTime(1799055000000)).toBe("Jan 4, 2027, 9:30 AM UTC");
});

// feature_id: 2d4a83920d6d49b8be0a4ef3d3d105a2; task_id: TASK-002; AC-003; verifies the period example.
test("AC-003 formats [2027, 1] as Q1 2027", () => {
  expect(period([2027, 1])).toBe("Q1 2027");
});
