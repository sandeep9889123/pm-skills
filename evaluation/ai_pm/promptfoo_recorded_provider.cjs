module.exports = class RecordedFixtureProvider {
  id() {
    return "pm-skills-recorded-fixture";
  }

  async callApi(_prompt, context) {
    const output = context?.vars?.fixture_output;
    if (typeof output !== "string") {
      return { error: "fixture_output string is required" };
    }
    return { output };
  }
};
