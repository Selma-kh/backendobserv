export default () => ({
  port: parseInt(process.env.PORT, 10) || 3000,
  environment: process.env.ENVIRONMENT || 'development',
  jwt: {
    secret: process.env.JWT_SECRET_KEY || 'your-secret-key',
    expiresIn: process.env.ACCESS_TOKEN_EXPIRE_MINUTES || '90m',
    algorithm: process.env.JWT_ALGORITHM || 'HS256',
  },
  observability: {
    otelServiceName: process.env.OTEL_SERVICE_NAME || 'backend-api',
    otelExporterEndpoint:
      process.env.OTEL_EXPORTER_OTLP_ENDPOINT || 'http://localhost:4318',
  },
});
