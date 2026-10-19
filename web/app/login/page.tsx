export default function LoginPage() {
  return (
    <main className="authPage">
      <section className="panel" aria-labelledby="login-heading">
        <p className="eyebrow">Retedai IT Support Platform</p>
        <h1 id="login-heading">Sign in to your workspace</h1>
        <p className="muted">Continue securely with your organization’s sign-in service.</p>
        <button type="button" disabled title="Sign-in will be enabled when authentication is connected">
          Continue with Keycloak
        </button>
        <p className="muted" role="status">
          Sign-in will be enabled when authentication integration is connected.
        </p>
      </section>
    </main>
  );
}
