"use client";

import { authenticatedFetch } from "@/lib/authenticated-fetch";

import { type FormEvent, type ReactNode, useEffect, useState } from "react";

type SearchResult = {
  id: string;
  title: string;
  content: string;
  score: number;
  type?: string;
  snippet?: string;
  relevanceScore?: number;
};

function hasTitle(value: unknown): value is { title: string } {
  return typeof value === "object" && value !== null && "title" in value && typeof value.title === "string";
}

function renderSnippet(snippet: string): ReactNode[] {
  const parts = snippet.split(/(<mark>|<\/mark>)/g);
  let highlighted = false;

  return parts.map((part, index) => {
    if (part === "<mark>") {
      highlighted = true;
      return null;
    }
    if (part === "</mark>") {
      highlighted = false;
      return null;
    }

    const text = part.replace(/&(lt|gt|quot|#x27|amp);/g, (entity) => {
      switch (entity) {
        case "&lt;": return "<";
        case "&gt;": return ">";
        case "&quot;": return '"';
        case "&#x27;": return "'";
        default: return "&";
      }
    });

    return highlighted ? <mark key={index}>{text}</mark> : text;
  });
}

export default function KnowledgePage() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<SearchResult[]>([]);
  const [suggestions, setSuggestions] = useState<string[]>([]);
  const [suggestionsUnavailable, setSuggestionsUnavailable] = useState(false);
  const [searched, setSearched] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    const trimmedQuery = query.trim();
    setSuggestions([]);
    setSuggestionsUnavailable(false);

    if (trimmedQuery.length < 2) return;

    const controller = new AbortController();
    const timeout = window.setTimeout(async () => {
      try {
        const response = await authenticatedFetch(
          `/api/knowledge/search?q=${encodeURIComponent(trimmedQuery)}`,
          { signal: controller.signal },
        );
        if (!response.ok) throw new Error("Suggestions are temporarily unavailable.");

        const payload: unknown = await response.json();
        if (!Array.isArray(payload) || !payload.every(hasTitle)) {
          throw new Error("Suggestions are temporarily unavailable.");
        }
        if (!controller.signal.aborted) {
          setSuggestions([...new Set(payload.map(({ title }) => title))].slice(0, 5));
        }
      } catch {
        if (!controller.signal.aborted) setSuggestionsUnavailable(true);
      }
    }, 300);

    return () => {
      window.clearTimeout(timeout);
      controller.abort();
    };
  }, [query]);

  async function search(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const trimmedQuery = query.trim();
    if (!trimmedQuery) return;

    setLoading(true);
    setError("");
    try {
      const response = await authenticatedFetch(
        `/api/knowledge/search?q=${encodeURIComponent(trimmedQuery)}`,
      );
      if (!response.ok) {
        throw new Error("Search is temporarily unavailable. Please try again.");
      }
      setResults(await response.json());
      setSearched(true);
    } catch {
      setResults([]);
      setSearched(true);
      setError("Search is temporarily unavailable. Please try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="knowledgePage" aria-labelledby="knowledge-search-heading">
      <div className="knowledgeIntro">
        <p className="eyebrow">Search workspace</p>
        <h2 id="knowledge-search-heading">Find helpful support guidance</h2>
        <p>Search runbooks and previous support cases. Results match any word in your query.</p>
      </div>

      <form className="knowledgeSearch" onSubmit={search}>
        <label className="knowledgeQuery" htmlFor="knowledge-query">
          <span>Keywords</span>
          <input
            id="knowledge-query"
            name="q"
            type="search"
            value={query}
            onChange={(event) => setQuery(event.target.value)}
            placeholder="For example, VPN connection timeout"
            list="knowledge-suggestions"
            required
          />
          <datalist id="knowledge-suggestions">
            {suggestions.map((title) => <option key={title} value={title} />)}
          </datalist>
          <small>
            {suggestionsUnavailable
              ? "Suggestions are temporarily unavailable."
              : "Enter one or more words. Suggestions appear after two characters."}
          </small>
        </label>
        <label className="knowledgeSourceFilter" htmlFor="knowledge-source">
          <span>Source type</span>
          <select id="knowledge-source" disabled defaultValue="all">
            <option value="all">All sources</option>
            <option value="runbook">Runbooks</option>
            <option value="case">Previous cases</option>
          </select>
          <small>Source filtering will be available when the search API supports it.</small>
        </label>
        <button className="knowledgeSearchButton" type="submit" disabled={loading}>
          {loading ? "Searching…" : "Search"}
        </button>
      </form>

      <div className="knowledgeResultsHeader" aria-live="polite">
        <h2>Search results</h2>
        {searched && !error && (
          <span>{results.length} {results.length === 1 ? "result" : "results"}</span>
        )}
      </div>

      {error && <p className="knowledgeMessage knowledgeError" role="alert">{error}</p>}
      {loading && <p className="knowledgeMessage" role="status">Searching the knowledge base…</p>}
      {searched && !loading && !error && results.length === 0 && (
        <div className="knowledgeMessage knowledgeEmpty">
          <h3>No matching guidance found</h3>
          <p>Try different keywords or a broader description of the issue.</p>
        </div>
      )}
      {results.length > 0 && (
        <section className="knowledgeResults" aria-label="Knowledge search results">
          {results.map((result) => (
            <article className="knowledgeResult" key={result.id}>
              <div className="knowledgeResultMeta">
                <span className="knowledgeType">{result.type ?? "Knowledge result"}</span>
                <span className="knowledgeRelevance">
                  Relevance {(result.relevanceScore ?? result.score).toFixed(2)}
                </span>
              </div>
              <h3>{result.title}</h3>
              <p>{result.snippet !== undefined ? renderSnippet(result.snippet) : result.content}</p>
              <span className="knowledgeResultId">ID: {result.id}</span>
            </article>
          ))}
        </section>
      )}
    </section>
  );
}
