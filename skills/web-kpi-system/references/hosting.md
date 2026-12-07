# Prepare or release a dashboard

Use this procedure after the customer chooses a private website or live data. First prepare the implementation guide. Execute only the operations the customer authorizes.

Use the [Phase 5 release procedure](delivery.md) for the app changes. A later Phase 6 request to host the sample needs its own destination and authority.

The offline file has no network connection. Its **Save a copy** button downloads a file. It cannot publish a site or write secrets.

## Tailor the implementation guide

Use the project instructions and approved architecture. Ask 1 unanswered question at a time. Explain each choice in plain language.

For a draft without questions, mark missing details **Unknown**. Prepare the plan only. Do not assume access or a destination.

| Ask when needed | What to record in the private guide |
| --- | --- |
| Where should this dashboard run? | Project, host, exact application, account, and environment. Suggest the existing test environment if permitted. |
| Who can open it? | Sign-in method, permitted roles, account limits, and whether users can download reports. |
| Should the totals stay fixed or update? | Dated copy or connected app. For updates, record the source, schedule, cutoff, and behavior during delays. |
| Which report or service confirms each result? | Approved measure, rule version, source alias, permitted aggregate, unit, period, and independent check. |
| Who manages the connection? | Responsible person, server identity, setting names, and secret store if needed. Never request credentials in chat. |
| Who can authorize the release? | Release owner, required permissions, tests, and recovery procedure. |

Add the project plan to the new `IMPLEMENTATION.md`. Remove generic suggestions that conflict with the customer's restrictions. Include the chosen path, responsible person, prerequisites, and next action.

Start with the [source instructions](sources.md) for each rule. Group measures that use the same protected read. Identify the server file, operation, and setting names from the inspected project version.

Describe each step from the permitted source to the dashboard. Mark a new operation or setting as proposed. For an unknown source, name the missing evidence and who can check it.

Mark planned operations **Prepared only**. Keep unknown fields open. A traced source does not confirm a working connection.

Display untrusted names as plain text. Keep raw records, private addresses, and secret values out of the guide. Give a plain summary in chat if the customer cannot open the guide.

## Implement the selected path

| Path | Work to do when authorized |
| --- | --- |
| Private file | Deliver the dashboard and guide. No connection or hosting change is necessary. |
| Private website | Build a fresh dated file for 1 permitted audience. Protect the page and direct file access before release. |
| Connected app | Implement the approved screen and a server operation in the existing app. Reuse the project's sign-in and data access controls. |

For either online path, use trusted code. Never deploy an uploaded HTML file, raw records, the guide, or the full skill archive. Rebuild from authorized data and presentation choices.

If the customer prohibits downloads, do not host the portable file. Use the app's protected screen. Explain that users can still copy information they see.

For the connected app, use the following steps.

1. Check the current user's role and account on the server for every request.
2. Apply that scope to every query, including earlier periods. Deny access when the scope is unknown.
3. Reuse the approved server read or implement the authorized calculation. Bind query values as parameters. Reject client requests for arbitrary queries.
4. Return only the permitted aggregates and display fields. Include the rule version, period, cutoff, unit, and result status.
5. Show the time of the last successful update. Label stale results. Never replace a failed read with zero.
6. Use the approved layout and display. Keep personal edits separate from shared definitions.
7. Run each acceptance test in the guide with local records. Include a failed read, incomplete history, and an account with the same record key.
8. Compare each result on the screen with an independent calculation. Record the test and any unresolved difference.

Record who checks failed updates, how to retry safely, and how to disable the new read. Keep credentials and private records on the server.

Do not enable browser network access in the offline template to make a live connection. Build the connection in the app. Avoid shared caches for private reports.

## Set up the server connection

Prefer an existing read-only app identity that can access the source without a password. Use the project's secret store when credentials are necessary.

1. List the exact source, environment, server identity, and minimum permissions for the customer.
2. Separate ordinary settings from secrets. For example, a time zone can be a server setting.
3. Identify each secret by name and destination only. Prefer a reference to an existing secret.
4. Obtain authorization for the named connection and server settings. Obtain separate authorization for secret writes or permission changes.
5. Use the project's approved tools for each authorized change. Bind only the selected settings to the selected server.
6. Test access from that server identity. Report success or failure without exposing the secret.

If a new secret is necessary, use the provider's protected input or an approved secret transfer. If neither is available, let the authorized owner enter it in the protected service. Never copy the entire environment.

Keep credentials out of files, command arguments, logs, chat, and browser code. Do not read back secret values to check the setup. Check reference resolution and a permitted read instead.

Changing settings can restart an app or trigger a deployment. Check those effects before the change. Include them in the authorization request if they apply.

### Provider examples

- [Azure App Service with Azure Key Vault](https://learn.microsoft.com/en-us/azure/app-service/app-service-key-vault-references). Bind a server setting to a vault reference. Use an app identity with permission to read that secret.
- [Amazon Elastic Container Service with Secrets Manager](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/secrets-envvar-secrets-manager.html). Bind the selected secret to a server variable. Check the task execution role and the restart procedure.

For another provider, follow its current documentation and the project's release process. Record setting names and their purpose. Do not invent a working connection.

## Release only the authorized version

1. Show the exact version, destination, audience, changes, side effects, and rollback plan.
2. Check the authorization for each operation. A code push can trigger a deployment.
3. Use the existing project tools for the approved environment. Never assume production or create a new environment by default.
4. Verify the active version and access at the agreed destination. Check the totals, history, and cutoff with permitted evidence.
5. If verification fails, follow the authorized recovery plan. Do not restore a revoked credential.
6. Record each operation as **Prepared only**, **Applied**, **Verified**, **Failed**, or **Blocked**. Include the remaining work.

Before release, test denial of anonymous access, access from another account, and access by an unauthorized role. Check direct links, exports, browser bundles, and logs. Keep test side effects local.

Stop if an operation lacks authorization or safe tools. Continue independent work. Identify the specific missing permission or connection without changing the destination.
