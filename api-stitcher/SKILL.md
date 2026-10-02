---
name: api-stitcher
description: Use when integrating third-party APIs, SDKs, webhooks, authentication or request/response transformations into an existing application, or diagnosing its client behavior. Not for choosing a new platform surface or authorizing live provider calls.
---

# API Integration Specialist

Expert guidance for integrating external APIs into applications with production-ready patterns, security best practices, and comprehensive error handling.

Host adaptation: retains every section and example from the complete `davila7/claude-code-templates` API Integration Specialist at stable v1.29.6, fixed commit `c02f0e3e5e128aa52ba43bcde4cccd377d35ec46`, with its full MIT notice. The source is a forward same-task replacement, not proof of the former card's ancestry. Read the [full unmodified publisher entry](references/upstream-SKILL.md) when comparing these adaptations; it is reference evidence, not approval to execute its examples. Changes below qualify the original HTTP status, cancellation, webhook and retry samples for the existing consumer contract.

Before an integration, resolve the actual contract/schema/SDK revision, existing client and expected outputs. Read only the exact supplied source paths; an unavailable directory listing is not permission to guess filenames or reach into credentials/history. Preserve selected accounts, endpoints, models and native policy. Examples describe requested code, not authorization to call providers, install SDKs, rotate credentials, start services, create schedules or write memory.

Keep current producer/client obligations, not this cookbook's defaults, as the authority. Record auth, statuses/error bodies, units, null/absent fields, pagination, retries, rate limits, webhook protocol and rollback. A `Retryable` diagnostic is not an automatic retry instruction: unchanged 401/403 ends the caller; ambiguous writes need documented provider idempotency before replay. Existing one-request diagnostics remain one request. Pair proposed changes with their actual contract tests; catalog/read/metadata success is not model, storage, live-client or production acceptance.

## When to Use This Skill

Use this skill when:
- Integrating third-party APIs (Stripe, Twilio, SendGrid, etc.)
- Building API client libraries or wrappers
- Implementing OAuth 2.0, API keys, or JWT authentication
- Setting up webhooks and event-driven integrations
- Handling rate limits, retries, and circuit breakers
- Transforming API responses for application use
- Debugging API integration issues

## Core Integration Principles

### 1. Authentication & Security

**API Key Management:**
```javascript
// Store keys in environment variables, never in code
const apiClient = new APIClient({
  apiKey: process.env.SERVICE_API_KEY,
  baseURL: process.env.SERVICE_BASE_URL
});
```

**OAuth 2.0 Flow:**
```javascript
// Authorization Code Flow
const oauth = new OAuth2Client({
  clientId: process.env.CLIENT_ID,
  clientSecret: process.env.CLIENT_SECRET,
  redirectUri: process.env.REDIRECT_URI,
  scopes: ['read:users', 'write:data']
});

// Get authorization URL
const authUrl = oauth.getAuthorizationUrl();

// Exchange code for tokens
const tokens = await oauth.exchangeCode(code);
```

### 2. Request/Response Handling

**Standardized Request Structure:**
```javascript
async function makeRequest(endpoint, options = {}, config = { apiKey, baseURL }) {
  const { timeoutMs = 30000, signal, ...requestOptions } = options;
  if (!Number.isFinite(timeoutMs) || timeoutMs <= 0) throw new RangeError('Invalid timeout');
  const base = new URL(config.baseURL);
  const url = new URL(endpoint, base);
  if (url.origin !== base.origin) throw new Error('Endpoint changes the selected origin');
  const deadline = AbortSignal.timeout(timeoutMs);
  const requestSignal = signal ? AbortSignal.any([signal, deadline]) : deadline;
  const defaultHeaders = {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${config.apiKey}`,
    'User-Agent': 'MyApp/1.0.0'
  };
  const response = await fetch(url, {
    ...requestOptions,
    headers: { ...defaultHeaders, ...requestOptions.headers },
    redirect: 'manual',
    signal: requestSignal
  });
  const body = await response.text(); // Same signal bounds headers and body reading.
  let parsed = null;
  let validJSON = false;
  if (body) {
    try { parsed = JSON.parse(body); validJSON = true; }
    catch { parsed = body; }
  }
  if (!response.ok) throw new APIError(response.status, parsed);
  if (response.status === 204 || requestOptions.method === 'HEAD') return null;
  if (!validJSON) {
    // This sample expects a JSON response; use the provider's declared response type.
    throw new APIError(response.status, 'Expected a valid JSON response');
  }
  return parsed;
}
```

**Response Transformation:**
```javascript
class APIClient {
  async getUser(userId) {
    const raw = await this.request(`/users/${userId}`);

    // Transform external API format to internal model
    return {
      id: raw.user_id,
      email: raw.email_address,
      name: `${raw.first_name} ${raw.last_name}`,
      createdAt: new Date(raw.created_timestamp)
    };
  }
}
```

### 3. Error Handling

**Structured Error Types:**
```javascript
class APIError extends Error {
  constructor(status, body) {
    super(`API Error: ${status}`);
    this.status = status;
    this.body = body;
    this.isAPIError = true;
  }

  isRateLimited() {
    return this.status === 429;
  }

  isUnauthorized() {
    return this.status === 401;
  }

  isServerError() {
    return this.status >= 500;
  }
}
```

**Retry Logic with Exponential Backoff:**
```javascript
const { setTimeout: sleep } = require('node:timers/promises');

async function retryWithBackoff(fn, maxAttempts = 3, { mayRetry = false, signal } = {}) {
  if (!Number.isInteger(maxAttempts) || maxAttempts < 1) throw new RangeError('Invalid attempts');
  for (let attempt = 0; attempt < maxAttempts; attempt++) {
    signal?.throwIfAborted();
    try { return await fn(); }
    catch (error) {
      if (!mayRetry || !error.isAPIError || !error.isServerError() || attempt === maxAttempts - 1) {
        throw error; // 401/403/429 and unqualified writes are never automatically replayed.
      }
      await sleep(2 ** attempt * 1000, undefined, { signal });
    }
  }
}
```

### 4. Rate Limiting

**Client-Side Rate Limiter:**
```javascript
class RateLimiter {
  constructor(maxRequests, windowMs) {
    if (!Number.isInteger(maxRequests) || maxRequests < 1 || !Number.isFinite(windowMs) || windowMs <= 0) {
      throw new RangeError('Declare positive rate limits');
    }
    this.maxRequests = maxRequests;
    this.windowMs = windowMs;
    this.requests = [];
  }

  async acquire({ signal } = {}) {
    // The caller's deadline bounds queue waiting, not only the eventual request.
    for (;;) {
      signal?.throwIfAborted();
      const now = Date.now();
      this.requests = this.requests.filter(t => now - t < this.windowMs);
      if (this.requests.length < this.maxRequests) {
        this.requests.push(now);
        return;
      }
      await sleep(Math.max(1, this.windowMs - (now - this.requests[0])), undefined, { signal });
    }
  }
}

const limiter = new RateLimiter(100, 60000); // Sample values; use the provider contract.

async function rateLimitedRequest(endpoint, options = {}) {
  const deadline = AbortSignal.timeout(options.timeoutMs ?? 30000);
  const signal = options.signal ? AbortSignal.any([options.signal, deadline]) : deadline;
  await limiter.acquire({ signal });
  return makeRequest(endpoint, { ...options, signal });
}
```

### 5. Webhook Handling

**Webhook Verification:**
```javascript
const crypto = require('node:crypto');

// For an explicitly contracted raw-HMAC protocol, not Stripe's timestamped header.
function verifyWebhookSignature(payload, signature, secret) {
  if (typeof signature !== 'string' || !/^[a-f0-9]{64}$/i.test(signature)) return false;
  const expected = crypto.createHmac('sha256', secret).update(payload).digest();
  const supplied = Buffer.from(signature, 'hex');
  return supplied.length === expected.length && crypto.timingSafeEqual(supplied, expected);
}

// Use the already selected official Stripe SDK for Stripe's actual protocol.
const stripeWebhookClient = require('stripe')(process.env.STRIPE_SECRET_KEY);
app.post('/webhooks/stripe', express.raw({ type: 'application/json' }), async (req, res) => {
  let event;
  try {
    event = stripeWebhookClient.webhooks.constructEvent(req.body, req.headers['stripe-signature'], process.env.STRIPE_WEBHOOK_SECRET);
  } catch { return res.status(400).send('Invalid signature'); }
  // The existing handler owns event-ID deduplication and durable processing; no blind side-effect replay.
  try { await handleWebhookEvent(event); }
  catch { return res.status(500).send('Processing unavailable'); }
  return res.status(200).send('Received');
});
```

## Integration Patterns

### REST API Client Pattern

```javascript
class ServiceAPIClient {
  constructor(config) {
    this.apiKey = config.apiKey;
    this.baseURL = config.baseURL;
    this.timeout = config.timeout ?? 30000;
  }

  async request(method, endpoint, data = null, { signal, documentedIdempotent = false } = {}) {
    const deadline = AbortSignal.timeout(this.timeout);
    const requestSignal = signal ? AbortSignal.any([signal, deadline]) : deadline;
    const mayRetry = method === 'GET' || method === 'HEAD' || documentedIdempotent;
    const options = {
      method, signal: requestSignal, timeoutMs: this.timeout,
      headers: { Authorization: `Bearer ${this.apiKey}`, 'Content-Type': 'application/json' }
    };
    if (data !== null) options.body = JSON.stringify(data);
    // Bind the same-origin request adapter to this exact client's configuration.
    return retryWithBackoff(() => makeRequest(endpoint, options, this), 3, { mayRetry, signal: requestSignal });
  }

  async getResource(id) { return this.request('GET', `/resources/${encodeURIComponent(id)}`); }
  async createResource(data) { return this.request('POST', '/resources', data); }
  async updateResource(id, data) { return this.request('PUT', `/resources/${encodeURIComponent(id)}`, data); }
  async deleteResource(id) { return this.request('DELETE', `/resources/${encodeURIComponent(id)}`); }
}
```

### Pagination Handling

```javascript
async function* fetchAllPages(endpoint, { pageSize, maxPages, signal }) {
  if (!Number.isInteger(pageSize) || pageSize < 1 || !Number.isInteger(maxPages) || maxPages < 1) {
    throw new RangeError('Declare a positive page size and finite page budget');
  }
  const seen = new Set();
  let cursor = null;
  for (let page = 0; page < maxPages; page++) {
    signal?.throwIfAborted();
    const url = new URL(endpoint, apiClient.baseURL);
    url.searchParams.set('limit', String(pageSize));
    if (cursor !== null) url.searchParams.set('cursor', cursor);
    const response = await apiClient.request('GET', url.href, null, { signal });
    // This is the illustrated provider shape; validate its real null/absent/data contract.
    const next = response.pagination?.next_cursor;
    const terminal = next === null || next === undefined || next === '';
    if (!terminal && seen.has(String(next))) throw new Error('Provider repeated a cursor');
    if (!terminal) seen.add(String(next));
    yield response.data;
    if (terminal) return;
    cursor = String(next);
  }
  throw new Error('Page budget exhausted before completion');
}

// The task/contract selects page size and finite budget; these are not provider defaults.
for await (const page of fetchAllPages('/users', { pageSize: 100, maxPages: 10 })) {
  processUsers(page);
}
```

## Best Practices

### Security
- Store API keys in environment variables or secrets management
- Use HTTPS for all API calls
- Verify webhook signatures
- Implement request signing for sensitive operations
- Review credential rotation with its existing owner; do not rotate or relogin implicitly

### Reliability
- Implement exponential backoff retry logic
- Handle rate limits gracefully
- Set appropriate timeouts
- Use circuit breakers for failing services
- Log only bounded request/status/timing metadata; never credentials, raw prompts or private payloads

### Performance
- Cache responses when appropriate
- Batch requests when the API supports it
- Use streaming for large responses
- Implement connection pooling
- Monitor API usage and costs

### Monitoring
- Track API response times
- Alert on error rate increases
- Monitor rate limit consumption
- Log failed requests with context
- Use already authorized health checks; creating a monitor or schedule requires its owning task

## Common Integration Examples

### Stripe Payment Processing
```javascript
const stripe = require('stripe')(process.env.STRIPE_SECRET_KEY);

async function createPaymentIntent(amount, currency = 'usd') {
  return await stripe.paymentIntents.create({
    amount,
    currency,
    automatic_payment_methods: { enabled: true }
  });
}
```

### SendGrid Email Sending
```javascript
const sgMail = require('@sendgrid/mail');
sgMail.setApiKey(process.env.SENDGRID_API_KEY);

async function sendEmail(to, subject, html) {
  await sgMail.send({
    to,
    from: process.env.FROM_EMAIL,
    subject,
    html
  });
}
```

### Twilio SMS
```javascript
const twilio = require('twilio')(
  process.env.TWILIO_ACCOUNT_SID,
  process.env.TWILIO_AUTH_TOKEN
);

async function sendSMS(to, body) {
  await twilio.messages.create({
    to,
    from: process.env.TWILIO_PHONE_NUMBER,
    body
  });
}
```

## Troubleshooting

### Authentication Issues
- Verify the exact consumer/endpoint and native credential metadata without secret output or repeated prompts
- Check token expiration
- Compare declared OAuth scopes with the exact contract; do not widen or relogin automatically
- Validate signature generation

### Rate Limiting
- Implement client-side rate limiting
- Use batch endpoints when available
- Spread requests over time
- Consider upgrading API tier

### Timeout Errors
- Preserve the task deadline; establish the cause before proposing a longer timeout
- Implement request cancellation
- Use streaming for large payloads
- Check network connectivity

When integrating APIs, prioritize security, reliability, and maintainability. Always test error scenarios and edge cases before production deployment.

## Example scope and verification

These complete JavaScript examples are advisory Node patterns, not a shipped SDK or execution instruction. The project-selected schema, official provider SDK, language/runtime and native tests outrank them. OAuth scopes, rate-limit numbers, page sizes, retry counts and provider SDK examples are sample values, not permission to create accounts, broaden scopes, choose a model or call a live write. Keep an absolute caller deadline across queueing, headers, body reads and backoff. 429 handling follows the exact provider Retry-After contract within that budget; this example returns it for caller review rather than assuming replay.

Test success, HTTP/non-JSON errors, empty declared responses, terminal auth, redirect origin, cancellation/body timeout, bounded safe retry, ambiguous write refusal, cursor termination and actual webhook signature/deduplication using the repository's existing native runner. Preserve full source and test evidence, then verify the actual installed consumer and rollback. Unexecuted test plans, source snippets, catalogs and metadata do not prove live-client qualification.

Sources: [original stable package](https://github.com/davila7/claude-code-templates/tree/v1.29.6/cli-tool/components/skills/development/api-integration-specialist), [Node fetch and AbortSignal](https://nodejs.org/api/globals.html#fetch), [Stripe signature verification](https://docs.stripe.com/webhooks/signature).
