G = {}
G['h2'] = dict(
title="connect claude or chatgpt to your ehr with a fhir mcp server or ai agent",
tags=["healthcare ai agent","fhir mcp server","mcp server","ai ehr integration","hipaa ai"],
desc="""Want Claude, ChatGPT or your own AI agent to answer questions from real EHR data, without copy-pasting patient records? I build FHIR MCP servers and AI agents that connect AI models to Epic, Cerner (Oracle Health), athenahealth or any FHIR R4 server, safely.

What I build
- FHIR MCP server: Patient, Encounter, Observation, MedicationRequest and more exposed as AI tools
- AI agents that summarize charts, find care gaps or draft notes from FHIR data
- SMART on FHIR OAuth2, so the AI only sees what the signed-in user may see
- Read-only by default; any write-back needs human approval
- Works with Claude, ChatGPT, Cursor or your own app

Built for healthcare: no PHI or tokens in logs, an audit trail of every AI tool call, and deployment in your own cloud (Azure or AWS) so data stays under your BAA.

Stack: Node.js/TypeScript or .NET (C#), official MCP SDKs, HAPI FHIR, Firely SDK.

Why me: 3+ years building production FHIR R4 integrations with Epic and athenahealth, SMART on FHIR apps and OpenAI-powered products. I work as a Full Stack AI Engineer.

Message me with your EHR, AI tool and use case before ordering, and I'll confirm scope.""",
pk=[("FHIR MCP Starter","Read-only MCP server on 1 FHIR sandbox with up to 5 FHIR resources as AI tools",7,450),
    ("EHR AI Agent","MCP server and AI agent for 1 EHR, SMART on FHIR login, up to 10 resources, audit log",14,1200),
    ("Production AI Layer","Up to 3 EHRs, approved write-back, PHI-safe logging, cloud deployment and handover",30,2800)],
fast=[(4,150),(10,300),(21,600)],
faq=[("What is an MCP server?","Model Context Protocol (MCP) is the open standard that Claude, ChatGPT and other AI tools use to call external tools. A FHIR MCP server turns EHR data into well-defined tools the AI can use, instead of giving it raw database access."),
("Which EHRs and AI tools do you support?","EHRs: Epic, Cerner (Oracle Health), athenahealth or any FHIR R4 server. AI: Claude, ChatGPT, Cursor, or your own app using the OpenAI or Anthropic API."),
("Is it HIPAA compliant?","I build it with HIPAA safeguards: least-privilege scopes, encrypted tokens, no PHI in logs and an audit trail. Full compliance also depends on your hosting and on BAAs with your AI and cloud vendors, which I'll help you check."),
("Can the AI write data back to the EHR?","Read-only by default. Write-back, such as draft notes, is available in Premium, always behind a human approval step and only where the EHR's API allows it."),
("Do you work with real patient data?","No. I build and test with sandbox and synthetic data. You connect production data after review, inside your own environment."),
("How long does it take?","Basic 7 days, Standard 14 days, Premium 30 days. Production access to an EHR also depends on the vendor's app approval, which is outside my control.")],
req=[("Which EHR system(s) should the AI connect to?","mc",["Epic","Cerner (Oracle Health)","athenahealth","Other FHIR R4 server"],True,True),
("Which AI tool will use the data?","mc",["Claude","ChatGPT","Cursor","My own app","Not sure yet"],True,True),
("What should the AI be able to do? (e.g. summarize a patient's chart, find overdue screenings)","text",None,False,True),
("Where should it run?","mc",["Azure","AWS","Google Cloud","On-premise","Not sure yet"],False,True),
("Upload any API docs, app registration details or architecture notes. Please do not send passwords or client secrets in chat.","att",None,False,False)])
G['n1'] = dict(
title="build a custom mcp server to connect claude or chatgpt to your app or api",
tags=["mcp server","model context protocol","claude integration","ai agent tools","chatgpt app"],
desc="""Want Claude, ChatGPT or Cursor to work with your own product: read your data, call your API, run your workflows? I build custom MCP (Model Context Protocol) servers that turn your app or API into reliable AI tools.

What I build
- MCP servers in TypeScript (Node.js) or C# (.NET) with the official SDKs
- Tools, resources and prompts mapped to your REST API, database or internal services
- Local servers for Claude Desktop and Cursor, or remote HTTP servers for your whole team
- Authentication (API keys or OAuth), input validation, rate limits and logging
- Docker deployment to AWS, Azure or your own server

Why it works: every tool gets a clear name, description and input schema, so the AI calls the right action with valid input instead of guessing.

Why me: 7+ years building production backends and APIs in Node.js, NestJS and .NET, plus OpenAI-powered products. I work as a Full Stack AI Engineer.

You receive source code, a setup guide and a recorded demo of the AI using your tools.

Message me with your app, the AI tool you use and what you want it to do, and I'll confirm scope before you order.""",
pk=[("Starter MCP Server","Local MCP server with up to 5 tools from your API, for Claude Desktop or Cursor, setup guide",3,150),
    ("Remote MCP Server","Remote HTTP MCP server with up to 15 tools, API key or OAuth auth and Docker deployment",7,450),
    ("AI Agent and MCP","Up to 30 tools, an AI agent workflow, logging, rate limits, cloud deployment and docs",14,1000)],
fast=[(2,50),(4,150),(10,300)],
faq=[("What is MCP?","Model Context Protocol is the open standard Claude, ChatGPT, Cursor and other AI tools use to connect to external tools and data. One MCP server can work with all of them."),
("Which AI tools will it work with?","Claude (desktop and web), Cursor, VS Code and any client that supports MCP. ChatGPT works where custom MCP connectors are available on your plan."),
("Do I need to give you my production database?","No. I prefer to build against your API or a staging copy. The MCP server only gets the access its tools need."),
("TypeScript or C#?","Either. I use whichever fits your existing stack so your team can maintain it."),
("Is it secure?","Tools are scoped and validated, secrets stay in environment variables, and remote servers use API keys or OAuth with rate limits and request logging."),
("How long does it take?","Basic 3 days, Standard 7 days, Premium 14 days. Bigger APIs are quoted after I review your docs.")],
req=[("Which app or API should the AI connect to? Share a link or a short description.","text",None,False,True),
("Which AI tool will use it?","mc",["Claude","ChatGPT","Cursor","My own app","Other"],True,True),
("List the actions you want the AI to perform (e.g. look up an order, create an invoice).","text",None,False,True),
("Upload your API docs (OpenAPI/Swagger) or any notes. Please do not send passwords or secret keys in chat.","att",None,False,False)])
G['n2'] = dict(
title="migrate your dot net framework or dot net 8 app to dot net 10",
tags=["dotnet migration","net framework migration","dotnet 10","dotnet core","asp net core"],
desc="""Stuck on .NET Framework 4.x, or on .NET 8 now that its support has ended? I migrate ASP.NET MVC, Web API and class library projects to .NET 10, step by step, without breaking what already works.

What I migrate
- ASP.NET MVC and Web API to ASP.NET Core
- Entity Framework 6 to EF Core (SQL Server, PostgreSQL or MySQL)
- web.config to appsettings.json, built-in dependency injection and logging
- Outdated NuGet packages to supported versions, or replacements where none exist
- Windows-only hosting to Linux, Docker or Azure App Service

How I work: a dependency and compatibility audit first, then a migration plan, then the migration project by project, keeping the app building and running at each step. You get a report of everything that changed.

Why me: 7+ years as a full stack engineer, including 3+ years designing production .NET Core backends with EF Core and SQL Server.

You receive the migrated source code, a change report and instructions to build and run it.

Send me your solution structure or repo access before ordering, and I'll confirm scope and price.""",
pk=[("Migration Audit","Compatibility and dependency audit of your solution with a step-by-step migration plan",3,100),
    ("Single Project","Migrate 1 web project (MVC or Web API, up to 20 controllers) to .NET 10",10,450),
    ("Full Solution","Up to 5 projects, EF6 to EF Core, tests building and Docker or Azure deployment",21,1200)],
fast=[(1,50),(7,150),(14,300)],
faq=[(".NET 8 or .NET 10?",".NET 10 is the current long-term support release, supported until November 2028. .NET 8 reached end of support in November 2026, so I recommend .NET 10."),
("Will my app behave the same after migration?","That's the goal. I keep behaviour the same and check each step. Anything with no direct .NET 10 equivalent is flagged in the audit, with options, before work starts."),
("What about Web Forms and WCF?","Web Forms has no direct equivalent and needs a rewrite to Razor Pages, Blazor or MVC, quoted separately. WCF services can move to CoreWCF or to REST APIs."),
("Do you need my database?","A test database or a copy helps me verify data access. I never need production credentials."),
("How do you price a migration?","By size: the number of projects, controllers and third-party dependencies. The Basic audit gives you the exact effort."),
("Can you upgrade from .NET 6 or .NET 8?","Yes. Upgrades between modern .NET versions are usually faster and fit the Standard package.")],
req=[("Which .NET version and project types do you have now? (e.g. .NET Framework 4.8 MVC + class libraries)","text",None,False,True),
("Which target version do you want?","mc",[".NET 10",".NET 8","Not sure yet"],False,True),
("Where will the app run after migration?","mc",["Azure","AWS","Windows server","Linux or Docker","Not sure yet"],False,True),
("How will you share the code? (GitHub, GitLab, Azure DevOps or a zip)","text",None,False,True),
("Upload a screenshot of your solution structure or any notes. Please do not send passwords in chat.","att",None,False,False)])
