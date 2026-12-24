![Anil Kumar Nayak — Python backend engineer exploring AI applications. Open to work.](assets/banners/anil.svg)

## About me

I'm **Anil Kumar Nayak**, a Python backend engineer with about two years of experience, including a paid internship. I build REST APIs, multi-tenant applications and event-driven services on AWS.

**Open to work** · Python backend and AI application engineering

**Email me** at [anil.nayak.dev@proton.me](mailto:anil.nayak.dev@proton.me) · [LinkedIn](https://www.linkedin.com/in/anil-kumar-nayak) · [Portfolio](https://anilzportfolio.netlify.app/)

### What I care about as an engineer

**What happens after the API returns?** I enjoy working through the parts of a system that users rarely see. When a request starts a background job, I want to know how it gets queued, what happens if processing fails and how the team can investigate it.

**Can a user trust the answer?** That question drew me to AI application engineering. In [Nexus](https://github.com/Anilnayak126/nexus-core-rag), I'm exploring how to retrieve the right passage from a document even when the user phrases their question differently. My next focus is evaluating when an assistant should ask for clarification.

**How does the software fit into someone's day?** I'm interested in working directly with customers, learning how they use their existing tools and building AI features that solve a specific problem in that workflow.

## Selected projects

<table>
<tr><td>

**[Nexus Knowledge Engine ↗](https://github.com/Anilnayak126/nexus-core-rag)** · Document retrieval

How do you find the right passage when a question uses different words than the source PDF? Nexus combines keyword and vector search, then reranks the candidates before generating an answer.

<code>FastAPI</code> <code>PostgreSQL</code> <code>pgvector</code> <code>Prometheus</code>

</td></tr>
<tr><td>

**[MCP Server ↗](https://github.com/Anilnayak126/MCP-Server)** · In progress

A prototype for connecting AI clients to an existing REST API. It mounts an MCP server alongside user and health routes and registers additional tools.

<code>Python</code> <code>FastAPI</code> <code>FastApiMCP</code> <code>Docker</code>

</td></tr>
<tr><td>

**[HuTech E-Commerce ↗](https://github.com/Anilnayak126/HuetchAssessment)** · Technical assessment

An e-commerce app with a React client and a Django REST API. The backend separates authentication, request handling and data serialization.

<code>Django REST Framework</code> <code>SQLite</code> <code>React</code>

</td></tr>
</table>

## Professional experience

I build REST APIs with typed request validation and work on asynchronous processing in AWS. For example, I’ve used SQS and dead-letter queues to isolate failed messages so they can be investigated separately.

| Area | Technologies and practices |
| --- | --- |
| ![](assets/icons/api.svg) Languages and backend | Python, SQL, FastAPI, Django, Pydantic |
| ![](assets/icons/data.svg) Data and storage | PostgreSQL, SQLAlchemy, Redis, Amazon RDS, RDS Proxy, S3 |
| ![](assets/icons/cloud.svg) Cloud infrastructure | AWS Lambda, API Gateway, EventBridge, SQS, ECS, ECR, EC2, Batch |
| ![](assets/icons/ops.svg) DevOps | Docker, Nginx, GitHub Actions, CI/CD |
| ![](assets/icons/design.svg) Architecture and practices | System design, distributed systems, multi-tenancy, microservices, event-driven and serverless applications |

## ![](assets/icons/ai.svg) AI application engineering · learning in public

I'm studying how to take a generative AI application from a working demo to a service a customer can depend on.

**Reference architecture** · A design I'm exploring for a knowledge assistant.

![A request passes through API Gateway and FastAPI to an agent router. It can call an LLM, use MCP tools or search pgvector before returning a response. AWS identity controls, guardrails and tracing support the flow.](assets/architecture/request.svg)

| Learning area | What I'm exploring |
| --- | --- |
| LLM integration and retrieval | Prompt engineering, embeddings, vector databases and retrieval-augmented generation (RAG) with LangChain |
| Agentic systems | Tool access through Model Context Protocol (MCP), multi-agent coordination with LangGraph and Google ADK |
| Deployment and observability | Production deployment on Amazon Bedrock and AgentCore, LLM evaluation and tracing with Langfuse, service metrics with Prometheus and Grafana |

**Why Forward Deployed Engineering interests me**

I want to work directly with enterprise customers to understand where a workflow breaks down. For a support team, that could mean finding out which questions take the longest to answer, integrating retrieval with their existing tools, then measuring answer quality and latency after cloud deployment.

## GitHub activity

[![Stars received, pull requests authored and merged, active days and contribution streaks](assets/generated/stats.svg)](https://github.com/Anilnayak126?tab=repositories)

[Public repositories](https://github.com/Anilnayak126?tab=repositories) · [All pull requests](https://github.com/pulls?q=is%3Apr+author%3AAnilnayak126) · [Merged pull requests](https://github.com/pulls?q=is%3Apr+author%3AAnilnayak126+is%3Amerged)

Stars count public repositories I own, excluding forks. Streaks count consecutive contribution days within the last year.

### GitHub trophies

[![Public GitHub achievements](assets/generated/trophies.svg)](https://github.com/Anilnayak126?tab=achievements)

### Contribution calendar · 26 weeks

[![Isometric contribution calendar for the last 26 calendar weeks, including the current week. Taller, brighter columns indicate higher GitHub activity levels.](assets/generated/activity.svg)](https://github.com/Anilnayak126)

<h2 align="center">Get in touch</h2>

<p align="center">
  I'd love to hear about backend roles, AI integrations or your experience using one of my projects.
</p>

<p align="center">
  <a href="mailto:anil.nayak.dev@proton.me"><img src="assets/contact/email.svg" alt="Email me" width="140"></a>
  <a href="https://anilzportfolio.netlify.app/"><img src="assets/contact/portfolio.svg" alt="Portfolio" width="140"></a>
</p>

<p align="center">
  <a href="mailto:anil.nayak.dev@proton.me">anil.nayak.dev@proton.me</a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/anil-kumar-nayak">LinkedIn</a> ·
  <a href="https://github.com/Anilnayak126">GitHub</a> ·
  <a href="https://medium.com/@nayakanil43603">Medium</a> ·
  <a href="https://www.hackerrank.com/nayakanil43603">HackerRank</a> ·
  <a href="https://buymeacoffee.com/anilnayak">Buy Me a Coffee</a>
</p>
