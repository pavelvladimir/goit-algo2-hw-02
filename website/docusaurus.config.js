const config = {
  title: "GoIT Algorithms 2 Homework 02",
  tagline: "Greedy and dynamic-programming solutions with generated Python API docs",
  url: "https://example.com",
  baseUrl: "/",
  organizationName: "paveltravnicek",
  projectName: "goit-algo2-hw-02",
  onBrokenLinks: "throw",
  markdown: {
    hooks: {
      onBrokenMarkdownLinks: "warn",
    },
  },
  i18n: {
    defaultLocale: "en",
    locales: ["en"],
  },
  presets: [
    [
      "classic",
      {
        docs: {
          sidebarPath: require.resolve("./sidebars.js"),
          routeBasePath: "/",
        },
        blog: false,
        theme: {
          customCss: require.resolve("./src/css/custom.css"),
        },
      },
    ],
  ],
  themeConfig: {
    navbar: {
      title: "GoIT Algorithms 2 HW 02",
      items: [
        {
          type: "docSidebar",
          sidebarId: "tutorialSidebar",
          position: "left",
          label: "Docs",
        },
        {
          to: "/api",
          label: "API",
          position: "left",
        },
      ],
    },
    footer: {
      style: "dark",
      links: [
        {
          title: "Documentation",
          items: [
            {
              label: "Overview",
              to: "/",
            },
            {
              label: "Python API",
              to: "/api",
            },
          ],
        },
      ],
      copyright: `Copyright © ${new Date().getFullYear()} GoIT Algorithms 2 HW 02.`,
    },
  },
};

module.exports = config;
