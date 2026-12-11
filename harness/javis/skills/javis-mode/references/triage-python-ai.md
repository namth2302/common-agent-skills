# Python and AI Pipeline Triage

Use this reference when the diff modifies `.py` files, LLM API wrappers, rerankers, or MCP/agent tooling.

## Default to Fix (High-Risk Signals)
Fix immediately when a review comment identifies:
* Blocking synchronous I/O (`requests`, `time.sleep`, heavy file reads) inside an `async def` event loop.
* Unbounded token context or missing timeout parameters on external or local LLM inference calls.
* Missing rejection thresholds in retrieval pipelines that pass low-similarity noise into prompt context.
* Unpinned dependency additions when a zero-dependency standard library implementation suffices.

## Verified Skip Patterns

### Explicit type narrowing already enforced at boundary
* **Confidence:** `candidate`
* **Skip when:** The reviewer warns about `None` or untyped dictionary access inside an internal function, and a boundary validator or explicit type guard already rejects invalid shapes before calling it.
* **Do not skip when:** External webhook or LLM JSON output reaches the function without schema validation.
* **Example signal:** "Dictionary key access may raise `KeyError`."