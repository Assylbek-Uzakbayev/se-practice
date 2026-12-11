import { useState } from 'react';
import { explainAvailability, mockAdapter } from './explain';

function failingAdapter() {
  throw new Error('Simulated adapter failure.');
}

export default function ExplanationPanel({ input }) {
  const [simulateFailure, setSimulateFailure] = useState(false);
  const [pending, setPending] = useState(false);
  const [output, setOutput] = useState(null);

  async function explain() {
    setPending(true);
    setOutput(null);
    try {
      const adapter = simulateFailure ? failingAdapter : mockAdapter;
      setOutput(await explainAvailability(input, adapter));
    } catch {
      setOutput({ explanation: 'An explanation is unavailable for these inputs.', isFallback: true });
    } finally {
      setPending(false);
    }
  }

  return (
    <section className="explain-panel" aria-label="Availability explanation">
      <div className="actions">
        <button type="button" className="btn btn-secondary" onClick={explain} disabled={pending}>
          Explain availability
        </button>
        <label className="field-hint">
          <input
            type="checkbox"
            checked={simulateFailure}
            disabled={pending}
            onChange={(event) => {
              setSimulateFailure(event.target.checked);
              setOutput(null);
            }}
          />
          Simulate API failure
        </label>
      </div>
      <div aria-live="polite">
        {pending && <p className="field-hint">Preparing explanation…</p>}
        {output && (
          <>
            <p className="field-label">
              {output.isFallback ? 'Local fallback explanation' : 'Generated explanation (mock)'}
            </p>
            <p className="result-detail">{output.explanation}</p>
          </>
        )}
      </div>
    </section>
  );
}
