module.exports = {
  testEnvironment: "node",
  testMatch: ["**/*.test.cjs", "**/*.test.js"],
  transform: {
    "^.+\\.[jt]sx?$": "<rootDir>/jest.esbuild-transformer.cjs",
  },
};
