/* ==========================================================================
   TariQA site configuration
   --------------------------------------------------------------------------
   Central place for every external link and contact detail shown on the
   site (index.html, guidelines.html, paper.html).  Leave a value empty ("")
   and the corresponding button/link shows a small "soon" badge instead of a
   broken link.  Values starting with http open in a new tab.
   ========================================================================== */
window.SITE_CONFIG = {
  taskName: "TariQA",

  links: {
    register:   "https://forms.gle/5oSqZTBDqWiDqh5w7",   // Registration form (e.g. a Google Form)
    github:     "",   // Official GitHub repository: data, baselines, scorer
    codabenchMorocco: "https://www.codabench.org/competitions/18887/",   // Codabench, Subtask 1: Morocco
    codabenchSaudi:   "https://www.codabench.org/competitions/18897/",   // Codabench, Subtask 2: Saudi Arabia
    slack:      "https://join.slack.com/t/tariqasharedtask/shared_invite/zt-4fynqtlv7-NOL1M3opQcX0~GF6jM9_pw",   // Slack workspace invite link
    mailing:    "",   // Mailing list / Google Group
    openreview: "",   // OpenReview venue for system-description papers
    sample:     "data/sample_train.csv",        // Public sample of the data format
    sampleSubmission: "data/sample_submission.csv", // Sample predictions file

    workshop:       "https://wp.lancs.ac.uk/abjad/",
    aclStyle:       "https://github.com/acl-org/acl-style-files",
    antiHarassment: "https://www.aclweb.org/adminwiki/index.php?title=Anti-Harassment_Policy"
  },

  organizersCsv: "assets/organizers.csv",   // Source of the organizer cards

  contactEmail: ""   // e.g. "tariqqa.organizers@example.org"
};
