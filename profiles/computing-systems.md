# Profile: computing and software systems papers

Use for operating systems, distributed systems, networking, databases, programming languages implementation, software systems, and performance-oriented systems research.

## 1. State the system problem and contribution

- Define the workload or operating condition that motivates the work.
- Identify the system bottleneck, design challenge, or practical limitation.
- State the technical contribution and what is new relative to the closest systems.
- Distinguish an implemented system from a conceptual architecture or prototype.
- Explain the scope of the intended deployment environment.

## 2. Describe the system sufficiently

Report material details such as:

- architecture and component boundaries;
- implementation language, dependencies, version, and configuration;
- hardware, operating system, network, storage, and deployment topology;
- workload generator, traces, input characteristics, and workload intensity;
- tuning decisions, warm-up, caching, concurrency, and background load;
- failure handling, recovery, resource limits, and operational assumptions.

Do not omit details that can materially change measured performance.

## 3. Design fair evaluations

- Choose baselines that represent realistic alternatives and explain configuration choices.
- Compare equivalent functionality and quality levels.
- State whether baselines were reimplemented, reused, or configured from published instructions.
- Make hardware and software conditions comparable or explain differences.
- Separate microbenchmarks from end-to-end evaluations.
- Include workloads that represent the claimed use cases and disclose limitations in coverage.

## 4. Measure performance responsibly

As relevant, report:

- throughput, latency distributions (not only averages), tail latency, resource use, cost, energy, availability, or correctness;
- repetitions, warm-up, run duration, confidence intervals or other variability measures;
- measurement tools, clocking, sampling, and aggregation;
- system state, cache state, concurrency, and environmental controls;
- failed runs, outliers, exclusions, and their rationale.

Avoid presenting a single favorable run as representative. Do not infer scalability from a small workload range.

## 5. Explain trade-offs and failure modes

- Identify where the design improves one dimension by sacrificing another.
- Include bottlenecks, saturation points, resource limits, and failure scenarios.
- Explain when a simpler baseline may be preferable.
- Distinguish measured results from expected deployment benefits.
- Do not imply production readiness based only on a prototype or controlled benchmark.

## 6. Reproducibility and artifacts

- Preserve scripts, configuration, deployment instructions, and benchmark inputs where rights allow.
- Pin versions and document environment assumptions.
- Provide enough instructions to repeat the main evaluation.
- Describe artifact availability and its status accurately.
- Remove secrets and private data before release.

## 7. Review questions

1. Is the workload representative of the claim?
2. Are baselines fair and sufficiently strong?
3. Are the hardware, software, and configuration details complete?
4. Are repeated measurements and tail behavior reported where relevant?
5. Are bottlenecks and trade-offs explained?
6. Do conclusions match the evaluated scale and environment?
7. Can the central result be independently reproduced?

## Output

Separate correctness issues, evaluation-design weaknesses, reproducibility gaps, and presentation issues. Recommend new experiments only when they address a material claim or threat to validity.
