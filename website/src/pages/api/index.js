import React from "react";
import Layout from "@theme/Layout";

const frameStyle = {
  width: "100%",
  minHeight: "calc(100vh - 220px)",
  border: "1px solid rgba(53, 95, 79, 0.14)",
  borderRadius: "18px",
  background: "#ffffff",
};

const shellStyle = {
  padding: "2rem 0 3rem",
};

export default function ApiPage() {
  return (
    <Layout title="Python API" description="Embedded Sphinx API reference">
      <main className="container" style={shellStyle}>
        <h1>Python API Reference</h1>
        <p>
          This page loads the Sphinx-generated API reference for the Python
          package used in this project.
        </p>
        <iframe
          src="/python-api/index.html"
          title="Python API Reference"
          style={frameStyle}
        />
      </main>
    </Layout>
  );
}
