import { existsSync, readFileSync } from 'node:fs';

const required = [
  'README.md', 'rules/obe.yml', 'rules/quality-gates.yml',
  'templates/course.yml', 'templates/lesson.yml',
  'courses/sistem-linear/course.yml',
  'courses/sistem-linear/modules/module-01-state-space.yml'
];
const missing = required.filter((path) => !existsSync(path));
if (missing.length) {
  console.error(`Missing required files: ${missing.join(', ')}`);
  process.exit(1);
}
const course = readFileSync('courses/sistem-linear/course.yml', 'utf8');
const module = readFileSync('courses/sistem-linear/modules/module-01-state-space.yml', 'utf8');
for (const token of ['CPMK-1', 'CPMK-2', 'assessments:', 'quality_gates:']) {
  if (!course.includes(token)) throw new Error(`Course lacks ${token}`);
}
for (const token of ['CPMK-1', 'assessment:', 'evidence_id:']) {
  if (!module.includes(token)) throw new Error(`Module lacks ${token}`);
}
console.log('EE-Learning structure validation passed.');
