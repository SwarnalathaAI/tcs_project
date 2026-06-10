export async function register() {
  if (process.env.NEXT_RUNTIME === 'nodejs') {
    const { env } = await import('@/lib/server-env');
    // Backend is optional for frontend-only development.
    Boolean(env.INTERNAL_API_SECRET);
  }
}
