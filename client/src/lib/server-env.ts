/**
 * Validated server-side environment variables.
 * Values are resolved lazily so module-level imports don't throw during
 * Next.js build (where runtime env vars aren't available).
 */

function requiredInProduction(name: string): string {
  const value = process.env[name];
  const appEnv = process.env.SWARNALATHA_ENV || process.env.NODE_ENV || 'development';
  if (!value && appEnv === 'production') {
    throw new Error(
      `FATAL: ${name} is not set and SWARNALATHA_ENV="${appEnv}". ` +
      `Refusing to start without authentication secrets in production.`
    );
  }
  return value || '';
}

export const env = {
  get BACKEND_URL() { return process.env.BACKEND_URL || ''; },
  get INTERNAL_API_SECRET() { return requiredInProduction('INTERNAL_API_SECRET'); },
};
