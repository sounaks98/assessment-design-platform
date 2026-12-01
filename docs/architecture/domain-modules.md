# Domain modules

| Module | Responsibility |
|--------|----------------|
| Curriculum | Hierarchy, learning outcomes, competencies (independent of exam patterns) |
| Board profiles | Patterns, sections, marking/style profiles, versioning |
| Question bank | Questions, metadata, lifecycle, media |
| Solutions | Model answers, rubrics, step marks |
| Blueprints | Allocations, constraints, validation |
| Paper generation | Selection, assembly, variants |
| Answer keys | Marking schemes, board rendering |
| Workflow | Reviews and approvals |
| Quality | Automated validation rules |
| Analytics | Item and outcome analytics (future) |
| Tenants | Isolation and school configuration |
| Audit | Immutable activity log |

Each module under `backend/src/assessment_platform/modules/<name>/` documents its intent in `README.md`.