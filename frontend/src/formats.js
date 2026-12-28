const utcDateFormatter = new Intl.DateTimeFormat("en-US", {
  month: "short",
  day: "numeric",
  year: "numeric",
  timeZone: "UTC",
});

const utcDateTimeFormatter = new Intl.DateTimeFormat("en-US", {
  month: "short",
  day: "numeric",
  year: "numeric",
  hour: "numeric",
  minute: "2-digit",
  hour12: true,
  timeZone: "UTC",
  timeZoneName: "short",
});

function dateValue(value) {
  if (typeof value === "string") {
    const [year, month, day] = value.split("-").map(Number);
    return new Date(Date.UTC(year, month - 1, day));
  }
  return new Date(value);
}

export function date(value) {
  return utcDateFormatter.format(dateValue(value));
}

export function dateTime(value) {
  return utcDateTimeFormatter.format(new Date(value));
}

export function period([year, quarter]) {
  return `Q${quarter} ${year}`;
}

export const formats = {
  date,
  dateTime,
  period,
};
