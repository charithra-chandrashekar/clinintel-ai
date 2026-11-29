import { FormEvent, useState } from "react";

type Trial = {
  nct_id: string;
  brief_title: string;
  overall_status?: string | null;
  phases: string[];
  study_type?: string | null;
  conditions: string[];
  interventions: string[];
  brief_summary?: string | null;
  minimum_age?: string | null;
  maximum_age?: string | null;
  sex?: string | null;
  url: string;
};

type ResearchResponse = {
  question: string;
  parsed_query: {
    condition?: string | null;
    intervention?: string | null;
    recruiting_only: boolean;
    clarification_needed: boolean;
    clarification_question?: string | null;
  };
  total_count: number;
  trials: Trial[];
  message: string;
  model: string;
};

const API_URL = "http://localhost:8000";

export default function App() {
  const [question, setQuestion] = useState(
    "Find recruiting clinical trials for non-small cell lung cancer involving immunotherapy."
  );
  const [data, setData] = useState<ResearchResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function submit(event: FormEvent) {
    event.preventDefault();
    setLoading(true);
    setError("");
    setData(null);

    try {
      const response = await fetch(`${API_URL}/api/research`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question })
      });
      const payload = await response.json();
      if (!response.ok) {
        throw new Error(payload.detail || "Research request failed.");
      }
      setData(payload);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unexpected error.");
    } finally {
      setLoading(false);
    }
  }


  return (
    <main className="shell">
      <header className="topbar">
        <div className="brand-mark">C</div>
        <div>
          <div className="brand">ClinIntel <span>AI</span></div>
          <div className="subbrand">Clinical Research Intelligence</div>
        </div>
        <div className="local-pill"><i /> Local model</div>
      </header>

      <section className="hero">
        <div className="eyebrow">ONCOLOGY RESEARCH WORKSPACE</div>
        <h1>Explore clinical evidence.<br /><em>Find the trials that matter.</em></h1>
        <p>Search the ClinicalTrials.gov registry using natural language. Results are retrieved from the public registry and linked to their original records.</p>
      </section>

      <section className="search-panel">
        <form onSubmit={submit}>
          <label htmlFor="question">What would you like to investigate?</label>
          <textarea
            id="question"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            rows={3}
            minLength={8}
            maxLength={1000}
          />
          <div className="form-footer">
            <span>Example: disease, intervention, recruitment status</span>
            <button disabled={loading || question.trim().length < 8}>
              {loading ? "Investigating…" : "Run research search"}
              {!loading && <span>→</span>}
            </button>
          </div>
        </form>
      </section>

      {loading && (
        <div className="notice"><div className="spinner" /> Interpreting your question and searching the clinical trial registry…</div>
      )}
      {error && <div className="error">{error}</div>}

      {data && (
        <section className="results">
          <div className="results-heading">
            <div>
              <div className="eyebrow">RESEARCH RESULTS</div>
              <h2>{data.message}</h2>
              <p>Interpreted by {data.model}</p>
            </div>
            <div className="count"><strong>{data.total_count}</strong><span>registry records</span></div>
          </div>

          {data.parsed_query.clarification_needed && (
            <div className="notice">{data.message}</div>
          )}

          <div className="filters">
            <span>Condition: <b>{data.parsed_query.condition || "Not identified"}</b></span>
            {data.parsed_query.intervention && <span>Intervention: <b>{data.parsed_query.intervention}</b></span>}
            {data.parsed_query.recruiting_only && <span className="status">Recruiting only</span>}
          </div>

          <div className="trial-list">
            {data.trials.map((trial) => (
              <article className="trial-card" key={trial.nct_id}>
                <div className="trial-top">
                  <span className="nct">{trial.nct_id}</span>
                  <span className={`status ${trial.overall_status === "RECRUITING" ? "active" : ""}`}>
                    {trial.overall_status || "Status unavailable"}
                  </span>
                </div>
                <h3>{trial.brief_title}</h3>
                <div className="metadata">
                  {trial.study_type && <span>{trial.study_type}</span>}
                  {trial.phases.map((phase) => <span key={phase}>{phase.replaceAll("_", " ")}</span>)}
                  {trial.minimum_age && <span>Min. age: {trial.minimum_age}</span>}
                </div>
                {trial.brief_summary && <p className="summary">{trial.brief_summary}</p>}
                {trial.interventions.length > 0 && (
                  <p className="detail"><b>Interventions:</b> {trial.interventions.join(", ")}</p>
                )}
                {trial.conditions.length > 0 && (
                  <p className="detail"><b>Conditions:</b> {trial.conditions.join(", ")}</p>
                )}
                <a href={trial.url} target="_blank" rel="noreferrer">View original registry record ↗</a>
              </article>
            ))}
          </div>
          <p className="disclaimer">Research support only. Registry information may be incomplete or change over time. Verify all details in the original study record. This tool does not assess individual patient eligibility or provide medical advice.</p>
        </section>
      )}

      <footer>CLININTEL AI · PROTOTYPE · PUBLIC REGISTRY DATA</footer>
    </main>
  );
}
