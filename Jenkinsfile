@Library('platform@main') _

// BUILD_TARGET: auto | all | chat-api | chat-web
// First run: choose BUILD_TARGET=chat-api or all (auto needs prior commits/diff).

platformPipeline([
  project: 'ai-cyber-defense',
  // Reuse platform Harbor robot via Vault path platform/harbor (same as banking-demo).
  // Override only if you create a dedicated Vault secret later:
  // vaultHarborPath: 'ai-cyber-defense/harbor',
])
